#!/usr/bin/env python3
"""Tighten the e->three pair to the same gap e has with the other digits.

Three has a wider left sidebearing than the rest, so after the digit scaling
"se3ex" had a visibly larger gap than e+any other digit. The value is derived
from the font itself instead of hardcoded, so it works for every weight.
"""
import argparse
from pathlib import Path

import ufoLib2
from fontTools.misc.roundTools import otRound
from fontTools.pens.boundsPen import BoundsPen

DIGITS = ('zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine')


def bounds(font, name):
    glyph = font[name]
    pen = BoundsPen(font.layers.defaultLayer)
    glyph.draw(pen)
    return glyph.width, pen.bounds


def tighten(font):
    ew, eb = bounds(font, 'e')
    gaps = {name: (ew - eb[2]) + bounds(font, name)[1][0] for name in DIGITS}
    target = sum(v for name, v in gaps.items() if name != 'three') / (len(DIGITS) - 1)
    kern = otRound(target - gaps['three'])
    font.kerning[('e', 'three')] = kern
    return kern


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--dir', type=Path, required=True, help='tree from digit_scale.py')
    args = ap.parse_args()

    for sub in ('static', 'masters'):
        for path in sorted((args.dir / sub).glob('*.ufo')):
            font = ufoLib2.Font.open(path)
            kern = tighten(font)
            font.save(path, overwrite=True)
            print(f'{path.relative_to(args.dir)}: e/three {kern:+d}', flush=True)


if __name__ == '__main__':
    main()
