#!/usr/bin/env python3
"""Extra X scale for digit glyphs on top of the uniform Allo Wide scale.

Upstream's digits are about 0.73 em wide; the face this fork was matched to
(Benzin) has about 0.88 em digits. The extra 1.2 on top of widen's 1.25 brings
them to 1.5x upstream. Applies to every layer of statics and masters, and to
kerning involving a digit (directly or through a kern group).
"""
import argparse
import shutil
from pathlib import Path

import ufoLib2
from fontTools.misc.roundTools import otRound

DIGITS = {'zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine'}


def scale_x(value, sx):
    return otRound(value * sx)


def scale_digits(font, sx):
    group_factor = {group: sx for group, members in font.groups.items() if DIGITS & set(members)}

    def factor(name):
        if name in DIGITS:
            return sx
        return group_factor.get(name, 1.0)

    default = font.layers.defaultLayer
    for layer in font.layers:
        for glyph in layer:
            if glyph.name not in DIGITS:
                continue
            for contour in glyph.contours:
                for point in contour.points:
                    point.x = scale_x(point.x, sx)
            for component in glyph.components:
                # the base glyph was widened on its own; only the placement moves
                xx, xy, yx, yy, dx, dy = component.transformation
                component.transformation = (xx, xy, yx, yy, scale_x(dx, sx), dy)
            for anchor in glyph.anchors:
                anchor.x = scale_x(anchor.x, sx)
            for guideline in glyph.guidelines:
                guideline.x = scale_x(guideline.x, sx)
            if layer is default:
                glyph.width = scale_x(glyph.width, sx)

    # factor() already carries sx for digit-involved pairs; don't scale again
    font.kerning = {(a, b): otRound(v * factor(a) * factor(b))
                    for (a, b), v in font.kerning.items()}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', type=Path, required=True, help='tree from widen.py, with static/ and masters/')
    ap.add_argument('--dst', type=Path, required=True)
    ap.add_argument('--sx', type=float, default=1.2)
    args = ap.parse_args()

    if args.dst.exists():
        shutil.rmtree(args.dst)
    shutil.copytree(args.src, args.dst)

    for sub in ('static', 'masters'):
        for path in sorted((args.dst / sub).glob('*.ufo')):
            font = ufoLib2.Font.open(path)
            scale_digits(font, args.sx)
            font.save(path, overwrite=True)
            print('scaled digits', path.relative_to(args.dst), flush=True)


if __name__ == '__main__':
    main()
