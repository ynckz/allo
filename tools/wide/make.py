#!/usr/bin/env python3
"""One command from upstream sources to the Allo Wide 2.0 release.

    python tools/wide/make.py            # sources + fonts + zip
    python tools/wide/make.py --sources-only

Steps (each script can also be run on its own):
    1. widen.py      -- 25% X scale, upright only, family "Allo Wide"
    2. digit_scale.py -- extra 20% on digits
    3. tighten.py    -- e/three kerning to match e's gap with other digits
    4. build.py      -- upstream 1.2.4 build pipeline, widened sources
"""
import argparse
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
PY = sys.executable


def run(*args, env=None):
    print('+', ' '.join(str(a) for a in args), flush=True)
    subprocess.run(args, cwd=ROOT, env=env, check=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--sources-only', action='store_true')
    args = ap.parse_args()

    build = ROOT / 'build'
    wide = build / 'wide-sources'
    final = build / 'wide-final'

    run(PY, 'tools/wide/widen.py', '--src', 'sources', '--dst', wide, '--sx', '1.25', '--version', '2.0')
    run(PY, 'tools/wide/digit_scale.py', '--src', wide, '--dst', final, '--sx', '1.2')
    run(PY, 'tools/wide/tighten.py', '--dir', final)
    if args.sources_only:
        return

    env = os.environ.copy()
    env['ALLO_SOURCES'] = str(final)
    env['ALLO_RELEASE'] = str(final / 'release.json')
    env['ALLO_FONTS'] = str(ROOT / 'fonts')
    env['ALLO_UPRIGHT_ONLY'] = '1'
    env['ALLO_ZIP_README'] = str(ROOT / 'tools/wide/README.txt')
    run(PY, 'build.py', env=env)


if __name__ == '__main__':
    main()
