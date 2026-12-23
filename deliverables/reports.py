"""Rebuild both reports, or check the committed PDFs with --check."""
import argparse
import csv
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

import pypdfium2 as pdfium
from PIL import ImageChops
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parent
D2 = ROOT / '02-technical-report'
D4 = ROOT / '04-process-report'
DATA = ROOT.parent / 'results/evidence'


def build(folder, stem):
    for _ in range(2):
        result = subprocess.run(['pdflatex', '-interaction=nonstopmode', '-no-shell-escape',
                                 '-halt-on-error', stem + '.tex'], cwd=folder, stdout=subprocess.PIPE,
                                stderr=subprocess.STDOUT)
        if result.returncode:
            raise RuntimeError(result.stdout[-2000:].decode(errors='replace'))
    log = (folder / (stem + '.log')).read_text(errors='replace')
    errors = re.findall(r'^.*(?:Overfull|undefined|Missing character|Rerun to get|LaTeX Warning:|'
                        r'Package hyperref Warning:|not found).*$', log, re.M | re.I)
    if errors:
        raise ValueError(errors)


def inspect(path, count):
    """Render at one point per pixel and reject marks outside 12 mm margins."""
    doc = PdfReader(path, strict=True)
    links = []
    assert len(doc.pages) == count and len(doc.outline) == count
    with pdfium.PdfDocument(path) as renderer:
        for i, page in enumerate(doc.pages):
            assert abs(float(page.mediabox.width)-595) < 1 and abs(float(page.mediabox.height)-842) < 1
            text = page.extract_text()
            assert 'ORBITAL ATLAS' in text and '??' not in text and len(text) > 900, i
            for annotation in page.get('/Annots', []):
                url = annotation.get_object()['/A']['/URI']
                assert url.startswith('https://') and ' ' not in url
                links.append(url)
            im = renderer[i].render(scale=1).to_pil().convert('RGB')
            blank = im.copy()
            blank.paste('white', (0, 0, im.width, im.height))
            left, top, right, bottom = ImageChops.difference(im, blank).getbbox()
            assert min(left, top, im.width-right, im.height-bottom) >= 34, (path, i)
    print(path.name, count, 'A4 pages,', len(links), 'HTTPS links, sha256',
          hashlib.sha256(path.read_bytes()).hexdigest())
    return doc


def process_checks(doc):
    def read(file, **filters):
        with (DATA / (file+'.csv')).open(encoding='utf8') as f:
            return [r for r in csv.DictReader(f) if all(r[k] == v for k, v in filters.items())]

    def row(file, **filters):
        result, = read(file, **filters)
        return result

    def check(i, *values):
        text = doc.pages[i-1].extract_text().replace(',', '')
        for value in values:
            assert re.search(r'(?<!\d)'+re.escape(str(value))+r'(?!\d)', text), (i, value)

    assert [len(p.images) for p in doc.pages] == [1, 0, 1, 2, 2, 1, 1, 0]
    q = json.loads((DATA / 'quality.json').read_text())
    check(2, q['catalog_launch_dates_fengyun_prefix']['1999-05-10'],
          q['independent_checks_after_exact_repeats']['not_payload'])
    check(3, *(row('sensitivity', rule=r)['selected'] for r in ['contained', 'perigee']))
    for k in ('payload', 'debris'):
        check(3, row('m3/spans', kind=k)['median'])
        check(4, sum(int(r['midpoint']) > 0 for r in read('m3/profiles', kind=k)
                     if int(r['upper'])-int(r['lower']) == 100))
        r = row('m3/contrasts', kind=k, rule='primary')
        check(5, r['whole'], r['midpoint'], r['touches'])
    group = row('m3/ribbons', kind='debris', slice='49')
    check(4, int(group['slice']) + 1, group['n'], group['midpoint_km'])
    check(5, int(r['midpoint'])-int(r['whole']), int(r['touches'])-int(r['midpoint']))
    r = row('m3/contrasts', kind='payload', rule='no_starlink')
    rb = row('m3/boundary', kind='rocket_body')
    check(6, r['midpoint'], r['population'], rb['fraction_lt_10pct'], rb['contained'], rb['crossing'],
          row('m3/boundary', kind='debris')['crossing'])
    check(7, sum(range(201)))
    check(8, *(r['payloads'] for r in read('m3/history')[:2]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Check existing PDFs without TeX')
    if not parser.parse_args().check:
        subprocess.run([sys.executable, 'figures.py'], cwd=D2, check=True)
        for folder, stem in [(D2, 'D2'), (D4, 'D4')]:
            build(folder, stem)
    subprocess.run([sys.executable, 'verify.py'], cwd=D2, check=True)
    inspect(D2 / 'D2.pdf', 9)
    process_checks(inspect(D4 / 'D4.pdf', 8))
    print("Both reports passed structure, rendering and evidence checks.")


if __name__ == '__main__':
    main()
