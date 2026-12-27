"""Compare decoded RGB pixels from two independently rendered Blender runs."""
import json
import sys
from pathlib import Path
from PIL import Image, ImageChops, ImageStat

a, b = map(Path, sys.argv[1:3])
results = []
for left, right in [(f"frame_{i:02d}.png", f"frame_{i:02d}.png") for i in range(3)] + [("frame_01.png", "frame_01_repeat.png")]:
    with Image.open(a / left) as im1, Image.open(b / right) as im2:
        diff = ImageChops.difference(im1.convert("RGB"), im2.convert("RGB"))
        results.append({"left": left, "right": right, "equal_pixels": diff.getbbox() is None, "mean_absolute_rgb": ImageStat.Stat(diff).mean})
print(json.dumps(results, indent=2))
