#!/usr/bin/env python3
"""Builds what this repository publishes with GitHub Pages: the heavy 3D data the application reads.

Pages and code are published by the application (diasostiki-spoudi), which fetches this repository
at a pinned commit. Only data is served from here, at the same paths below the site root.

    python3 ci/data-site.py <empty output folder>
"""
import shutil
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SITE = REPO / 'site'
APP = 'https://6d9757cmp5-creator.github.io/diasostiki-spoudi/ui-tools/anatomy-3d/index.html'
FOLDERS = ('tools/anatomy-3d/resources', 'tools/anatomy-library/resources/nih3d-library',
           'ui-tools/anatomy-3d/exploded')
TYPES = ('.glb', '.bin', '.gz', '.json', '.jpg', '.png', '.txt')
# The application does not publish these either: downloaded sources and superseded copies.
SKIP = ('tools/anatomy-3d/resources/nih3d-approved/', 'tools/anatomy-3d/resources/bp3d40/atlases/bp3d40/raw/')
LIMIT = 1_000_000_000  # GitHub Pages published-site limit

INDEX = f'''<!doctype html>
<html lang="el">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex">
<title>Ανατομία 3D · δεδομένα</title>
</head>
<body>
<p>Εδώ βρίσκονται μόνο τα αρχεία δεδομένων της 3D ανατομίας. <a href="{APP}">Άνοιξε την Ανατομία 3D στη Διασωστική Σπουδή</a>.</p>
</body>
</html>
'''


def main(argv):
    if len(argv) != 2:
        raise SystemExit('Usage: python3 ci/data-site.py <empty output folder>')
    out = Path(argv[1]).resolve()
    if out.exists() and any(out.iterdir()):
        raise SystemExit('Use an empty output folder')
    out.mkdir(parents=True, exist_ok=True)
    total = count = 0
    for folder in FOLDERS:
        for path in sorted((SITE / folder).rglob('*')):
            rel = path.relative_to(SITE).as_posix()
            if not path.is_file() or path.suffix.lower() not in TYPES or rel.startswith(SKIP):
                continue
            target = out / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(path, target)
            total += path.stat().st_size
            count += 1
    (out / '.nojekyll').touch()
    shutil.copyfile(REPO / 'LICENSE', out / 'LICENSE.txt')
    (out / 'index.html').write_text(INDEX, encoding='utf-8')
    if total > LIMIT:
        raise SystemExit(f'Data site is {total:,} bytes, {total - LIMIT:,} bytes over the {LIMIT:,} byte limit')
    print(f'{count} data files, {total:,} bytes ({LIMIT - total:,} bytes free)')


if __name__ == '__main__':
    main(sys.argv)
