"""Render 15s slow-zoom zen videos (v3 params: inner crop, black pad, bt709)."""
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).parent
VF = (
    "crop=iw-8:ih-8:4:4,"
    "scale=w='trunc(1064*(1+0.08*t/15)/2)*2':h='trunc(2300*(1+0.08*t/15)/2)*2':eval=frame,"
    "crop=1064:1904,pad=1080:1920:8:8:black,fps=30"
)


def render(src: Path) -> Path:
    out = HERE / "videos" / (src.stem + ".mp4")
    cmd = [
        "ffmpeg", "-y", "-loop", "1", "-i", str(src), "-vf", VF, "-t", "15",
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18",
        "-color_primaries", "bt709", "-color_trc", "bt709",
        "-colorspace", "bt709", "-color_range", "tv", str(out),
    ]
    subprocess.run(cmd, check=True, capture_output=True)
    return out


def main() -> None:
    srcs = sorted(HERE.glob("zen-minimal_L23_phone_1170x2532_*.jpg"))
    assert len(srcs) == 10, f"expected 10, got {len(srcs)}"
    (HERE / "videos").mkdir(exist_ok=True)
    with ThreadPoolExecutor(max_workers=4) as pool:
        outs = list(pool.map(render, srcs))
    for o in outs:
        print(o.name, o.stat().st_size)


if __name__ == "__main__":
    main()
