from pathlib import Path

import numpy as np
from PIL import Image


ROOT = Path(__file__).resolve().parents[1]
ORIGINAL = ROOT / "public/images/hero-landscape.png"
BASE = ROOT / "src/hero-landscape-cloudless-variant-2.png"
OUTPUTS = {
    "near": ROOT / "public/images/hero-clouds-near.webp",
    "mid": ROOT / "public/images/hero-clouds-mid.webp",
    "far": ROOT / "public/images/hero-clouds-far.webp",
}


def smoothstep(edge0: float, edge1: float, value: np.ndarray) -> np.ndarray:
    t = np.clip((value - edge0) / (edge1 - edge0), 0, 1)
    return t * t * (3 - 2 * t)


def region_mask(shape: tuple[int, int], regions: list[tuple[int, int, int, int]]) -> np.ndarray:
    mask = np.zeros(shape, dtype=bool)
    for left, top, right, bottom in regions:
        mask[top:bottom, left:right] = True
    return mask


def main() -> None:
    original = np.asarray(Image.open(ORIGINAL).convert("RGB"), dtype=np.int16)
    base = np.asarray(Image.open(BASE).convert("RGB"), dtype=np.int16)

    if original.shape != base.shape:
        raise ValueError(f"Asset dimensions differ: {original.shape} != {base.shape}")

    height, width = original.shape[:2]
    difference = original - base
    # White clouds diverge strongly from the mint sky in red and blue channels.
    cloud_signal = 0.7 * difference[:, :, 0] + 0.1 * difference[:, :, 1] + 0.7 * difference[:, :, 2]
    alpha = (smoothstep(22, 70, cloud_signal) * 255).astype(np.uint8)
    alpha[np.indices((height, width))[0] > 600] = 0

    bands = {
        "near": region_mask((height, width), [(440, 55, 1180, 410)]),
        "mid": region_mask((height, width), [(245, 315, 485, 425), (1040, 355, 1235, 470)]),
    }
    bands["far"] = ~(bands["near"] | bands["mid"])

    for name, allowed in bands.items():
        layer_alpha = np.where(allowed, alpha, 0)
        rgba = np.dstack((original.astype(np.uint8), layer_alpha))
        Image.fromarray(rgba, "RGBA").save(OUTPUTS[name], "WEBP", lossless=True, method=6)


if __name__ == "__main__":
    main()
