"""Compare decoded pixels rather than platform-specific PNG compression."""
from io import BytesIO
from pathlib import Path
import subprocess

from PIL import Image, ImageChops

from .quality import PROJECT_ROOT


def verify_images():
    names = subprocess.check_output(
        ["git", "ls-files", "results/evidence/*.png"], cwd=PROJECT_ROOT, text=True).splitlines()
    if not names:
        raise ValueError("No reference images")
    for name in names:
        data = subprocess.check_output(["git", "show", f"HEAD:{name}"], cwd=PROJECT_ROOT)
        ref = Image.open(BytesIO(data)).convert("RGB")
        actual = Image.open(Path(PROJECT_ROOT, name)).convert("RGB")
        if ref.size != actual.size:
            raise ValueError(f"{name} dimensions changed")
        delta = ImageChops.difference(ref, actual)
        if delta.getbbox():
            raise ValueError(f"{name} pixel drift {delta.getbbox()} {delta.getextrema()}")
        print(name, "identical pixels")


if __name__ == "__main__":
    verify_images()
