"""Build the four-file candidate and page proofs. Use --check for read-only verification."""
import argparse
import hashlib
import io
import zipfile
from pathlib import Path

import pypdfium2 as pdfium
from pypdf import PdfReader

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = ROOT / 'deliverables'
CANDIDATE = OUT / 'candidate'
ARCHIVE = CANDIDATE / 'Orbital-Atlas.zip'
FILES = {
    'D2-Dataset-Report.pdf': OUT / '02-technical-report/D2.pdf',
    'D3-Orbital-Atlas.html': OUT / '03-visualization/index.html',
    'D4-Process-Report.pdf': OUT / '04-process-report/D4.pdf',
    'README.txt': CANDIDATE / 'README.txt',
}


def verify(path, content, check):
    if not check:
        path.write_bytes(content)
    if path.read_bytes() != content:
        raise ValueError(f'Unexpected file content in {path}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    check = parser.parse_args().check
    if not check:
        with zipfile.ZipFile(ARCHIVE, 'w') as archive:
            for name, source in FILES.items():
                entry = zipfile.ZipInfo(name, date_time=(2026, 12, 12, 0, 0, 0))
                entry.create_system = 0
                entry.external_attr = 32
                archive.writestr(entry, source.read_bytes())

    pages = HERE / 'pages'
    pages.mkdir(exist_ok=True)
    proofs = []
    with zipfile.ZipFile(ARCHIVE) as archive:
        assert archive.namelist() == list(FILES) and archive.testzip() is None
        for name, source in FILES.items():
            body = archive.read(name)
            assert body == source.read_bytes()
            if name.endswith('.pdf'):
                n = 9 if name.startswith('D2') else 8
                assert len(PdfReader(io.BytesIO(body), strict=True).pages) == n
                with pdfium.PdfDocument(body) as document:
                    for i in range(n):
                        image = document[i].render(scale=2).to_pil()
                        stream = io.BytesIO()
                        image.save(stream, format='PNG', compress_level=6)
                        path = pages / f'{name[:2]}-{i+1:02}.png'
                        verify(path, stream.getvalue(), check)
                        proofs.append(path)
            else:
                text = body.decode('utf-8')
                for term in ('Andrea Sanfilippo', 'Caterina Tettamanti', 'How high is an orbit?',
                             'github.com/EnmadoKairos/Data_Visualization'):
                    assert term in text
    assert set(pages.glob('*.png')) == set(proofs)
    hashes = ''.join(f'{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(ROOT).as_posix()}\n'
                     for p in [*FILES.values(), ARCHIVE, *proofs])
    verify(HERE / 'SHA256SUMS', hashes.encode('ascii'), check)
    print('Four archive entries verified against sources, 17 page images and 22 hashes checked.')


if __name__ == '__main__':
    main()
