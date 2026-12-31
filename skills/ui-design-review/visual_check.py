"""Read-only comparison of opaque screenshots and sRGB color pairs."""
import argparse
import json
import math
import re
from PIL import Image, ImageChops


def luminance(value):
    if not re.fullmatch(r"#[0-9a-fA-F]{6}", value):
        raise ValueError("Expected #RRGGBB")
    channels = [x / 255 for x in bytes.fromhex(value[1:])]
    linear = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4
              for x in channels]
    return sum(x * w for x, w in zip(linear, (0.2126, 0.7152, 0.0722)))


def contrast(a, b):
    lo, hi = sorted([luminance(a), luminance(b)])
    return (hi + 0.05) / (lo + 0.05)


def opaque(image):
    if image.convert("RGBA").getchannel("A").getextrema()[0] != 255:
        raise ValueError("Use opaque screenshots")
    return image.convert("RGB")


def diff(a, b, threshold):
    if a.size != b.size:
        raise ValueError("Screenshot dimensions differ")
    if not 0 <= threshold <= 255:
        raise ValueError("Invalid threshold")
    r, g, blue = ImageChops.difference(opaque(a), opaque(b)).split()
    peak = ImageChops.lighter(ImageChops.lighter(r, g), blue)
    mask = peak.point(lambda x: 255 if x > threshold else 0)
    count = mask.histogram()[255]
    return dict(changed=count, percent=100 * count / (a.width * a.height),
                bounds=mask.getbbox())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(required=True, dest="mode")
    images = commands.add_parser("diff")
    images.add_argument("before")
    images.add_argument("after")
    images.add_argument("--threshold", type=int, default=0)
    colors = commands.add_parser("contrast")
    colors.add_argument("foreground")
    colors.add_argument("background")
    colors.add_argument("--minimum", type=float, default=4.5)
    args = parser.parse_args()
    try:
        if args.mode == "diff":
            with Image.open(args.before) as a, Image.open(args.after) as b:
                result = diff(a, b, args.threshold)
            print(json.dumps(result))
            return int(result["changed"] > 0)
        if not math.isfinite(args.minimum) or not 1 <= args.minimum <= 21:
            raise ValueError("Minimum must be between 1 and 21")
        ratio = contrast(args.foreground, args.background)
        print(json.dumps(dict(ratio=ratio, meets=ratio >= args.minimum)))
        return int(ratio < args.minimum)
    except (OSError, ValueError, Image.DecompressionBombError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    raise SystemExit(main())
