#!/usr/bin/env python3
"""Two-swap studio product photo prompt formula.

Writes one reusable fill-in template plus a filled example to
/output/entry.txt (or $OUTPUT_DIR/entry.txt). The seller changes
only the product description and the key detail; every photographic
decision -- style, background, lighting, angle, lens, exclusions --
is locked in the template, so nothing else is rewritten per product.
"""

import os
import stat

ENTRY = (
    "Change only [PRODUCT: material+colour+finish] and [DETAIL]; "
    "every other slot is locked. "
    "Style=photorealistic studio packshot; "
    "background=seamless pure-white #FFFFFF, product fills 85% of 1:1 frame; "
    "lighting=two diffused softboxes at 45°, 5600K, true colours, "
    "faint contact shadow only "
    "(glass/metal: add rear strip light for edge definition); "
    "angle=eye-level three-quarter; "
    "lens=85mm, f/8, sharp focus on [DETAIL]; "
    "exclude props, text, watermark, extra objects. "
    "Example: 50ml amber glass perfume bottle, photorealistic studio "
    "packshot on seamless #FFFFFF, fills 85%, 1:1; "
    "two diffused softboxes 45° 5600K, faint shadow, "
    "rear strip light on glass edges; eye-level three-quarter, "
    "85mm f/8, focus on knurled black cap; no props, text or watermark."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
