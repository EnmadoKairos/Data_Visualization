"""Package the offline article and both reports. Use --check to verify existing files."""
import argparse
import hashlib
import io
import zipfile
from pathlib import Path

from pypdf import PdfReader

OUT = Path(__file__).resolve().parent
ROOT = OUT.parent
ARCHIVE = OUT / 'Orbital-Atlas.zip'
FILES = {
    'D2-Dataset-Report.pdf': OUT / '02-technical-report/D2.pdf',
    'D3-Orbital-Atlas.html': OUT / '03-visualization/index.html',
    'D4-Process-Report.pdf': OUT / '04-process-report/D4.pdf',
}


def viewing_note():
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    title, instructions = readme.split('## Open the article\n\n')
    instructions = instructions.split('\n\n', 1)[1].split('## Data and limits')[0]
    return (title.removeprefix('# ') + instructions +
            'https://github.com/EnmadoKairos/Data_Visualization\n').encode('utf-8')


def package(path, files, check):
    if not check:
        with zipfile.ZipFile(path, 'w') as archive:
            for name, body in files.items():
                entry = zipfile.ZipInfo(name, date_time=(2026, 12, 22, 0, 0, 0))
                entry.create_system = 0
                entry.external_attr = 32
                archive.writestr(entry, body)

    with zipfile.ZipFile(path) as archive:
        if archive.namelist() != list(files) or archive.testzip() is not None:
            raise ValueError(f'Unexpected entries or failed CRC in {path}')
        for name, body in files.items():
            if archive.read(name) != body:
                raise ValueError(f'Archive differs from source for {name}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    check = parser.parse_args().check
    files = {name: path.read_bytes() for name, path in FILES.items()}
    files['README.txt'] = viewing_note()
    for name, body in files.items():
        if name.endswith('.pdf'):
            pages = 9 if name.startswith('D2') else 8
            assert len(PdfReader(io.BytesIO(body), strict=True).pages) == pages
        else:
            for term in ('Andrea Sanfilippo', 'Caterina Tettamanti', 'How high is an orbit?',
                         'github.com/EnmadoKairos/Data_Visualization'):
                assert term in body.decode('utf-8')
    package(ARCHIVE, files, check)
    hashes = ''.join(f'{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(ROOT).as_posix()}\n'
                     for p in [*FILES.values(), ARCHIVE])
    manifest = OUT / 'SHA256SUMS'
    if not check:
        manifest.write_bytes(hashes.encode('ascii'))
    if manifest.read_bytes() != hashes.encode('ascii'):
        raise ValueError('Checksum manifest is out of date')
    print('Verified both reports, the offline article, viewing instructions and SHA-256 checksums.')


if __name__ == '__main__':
    main()
