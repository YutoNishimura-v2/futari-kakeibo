"""Build side-by-side critique images: our screenshot on the left, a store screenshot on the right.

Usage: python tools/critique/build-compare.py WORK_DIR OUT_DIR

Needs Pillow (do not use ``python -I``: isolated mode hides user-site packages).
Missing inputs are downloaded into WORK_DIR/ours (latest ci-shots run) and
WORK_DIR/refs (Japan App Store screenshots, URLs below). Third-party images stay
local: OUT_DIR (docs/critique/compare) is git-ignored for that reason.
"""
from __future__ import annotations

import sys
import urllib.request
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HEIGHT = 900
GAP = 24
MARGIN = 24
MIN_WIDTH = 1100
FONT_PATHS = ("C:/Windows/Fonts/YuGothB.ttc", "C:/Windows/Fonts/meiryob.ttc")

OURS_URL = "https://raw.githubusercontent.com/YutoNishimura-v2/futari-kakeibo/ci-shots/{}"
STORE_URL = "https://is1-ssl.mzstatic.com/image/thumb/{}/1290x0w.png"

SHAREROO = ("シェアルー", "https://apps.apple.com/jp/app/id1475406336")
OSIDORI = ("OsidOri", "https://apps.apple.com/jp/app/id1473751623")

# Store screenshot name -> path under STORE_URL (from itunes.apple.com/lookup?id=...&country=jp).
REFS = {
    "share-1.png": "PurpleSource211/v4/57/ac/74/57ac7487-6efa-83a3-c7a7-118e4453ffa5/ScreenShot_iPhone6.7_v18_resize.001.png",
    "share-4.png": "PurpleSource211/v4/80/26/36/802636b1-aea9-4843-20f2-b64384523e60/ScreenShot_iPhone6.7_v18_resize.004.png",
    "osid-2.png": "PurpleSource221/v4/38/51/4d/38514d1e-5404-5765-d550-c111f4a8c49d/screenshot_02.png",
    "osid-3.png": "PurpleSource221/v4/e0/22/40/e0224039-7265-690a-84cd-9a4b4b255f9a/screenshot_03.png",
    "osid-4.png": "PurpleSource211/v4/f5/65/80/f56580c9-eff3-979c-10b8-865345846fdf/screenshot_04.png",
    "osid-7.png": "PurpleSource211/v4/7d/e0/e3/7de0e343-7ed7-cc2f-5a79-21acb1cf6890/screenshot_05.png",
}

# (output, our file, our caption, store file, app, store caption, crop of store image as x fractions or None)
PAIRS = (
    ("home-vs-shareroo", "home-light.png", "ホーム", "share-1.png", SHAREROO, "掲載画像1（支出の円グラフ）", (0.64, 1.0)),
    ("home-vs-osidori", "home-light.png", "ホーム", "osid-2.png", OSIDORI, "掲載画像2（家族ホーム）", None),
    ("entry-vs-shareroo", "entry-light.png", "支出入力", "share-4.png", SHAREROO, "掲載画像4（レシートAI入力）", (0.59, 1.0)),
    ("entry-vs-osidori", "entry-light.png", "支出入力", "osid-3.png", OSIDORI, "掲載画像3（取引明細の作成）", None),
    ("settlement-vs-osidori", "settlement-light.png", "月の精算", "osid-4.png", OSIDORI, "掲載画像4（精算・割り勘）", None),
    ("paywall-vs-shareroo", "paywall-light.png", "購入画面", "share-4.png", SHAREROO, "掲載画像4（有料機能の見せ方）", (0.59, 1.0)),
    ("paywall-vs-osidori", "paywall-light.png", "購入画面", "osid-7.png", OSIDORI, "掲載画像（多様な機能の訴求）", None),
)


def load_font(size: int) -> ImageFont.FreeTypeFont:
    for path in FONT_PATHS:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    raise SystemExit("no Japanese font found")


def fetch(url: str, dest: Path) -> None:
    if dest.exists():
        return
    dest.parent.mkdir(parents=True, exist_ok=True)
    with urllib.request.urlopen(url, timeout=30) as response:  # noqa: S310 (fixed https URLs above)
        dest.write_bytes(response.read())


def fit_height(image: Image.Image, crop: tuple[float, float] | None = None) -> Image.Image:
    image = image.convert("RGB")
    if crop:
        image = image.crop((round(image.width * crop[0]), 0, round(image.width * crop[1]), image.height))
    return image.resize((round(image.width * HEIGHT / image.height), HEIGHT), Image.LANCZOS)


def wrap(draw: ImageDraw.ImageDraw, text: str, font: ImageFont.FreeTypeFont, width: int) -> list[str]:
    lines, line = [], ""
    for char in text:
        if line and draw.textlength(line + char, font=font) > width:
            lines.append(line)
            line = ""
        line += char
    return lines + [line]


def build(pair: tuple, work: Path, out_dir: Path) -> Path:
    name, ours_file, ours_caption, ref_file, (app, url), ref_caption, crop = pair
    fetch(OURS_URL.format(ours_file), work / "ours" / ours_file)
    fetch(STORE_URL.format(REFS[ref_file]), work / "refs" / ref_file)
    ours = fit_height(Image.open(work / "ours" / ours_file))
    ref = fit_height(Image.open(work / "refs" / ref_file), crop)
    width = max(MIN_WIDTH, MARGIN * 2 + ours.width + GAP + ref.width)
    big, small = load_font(32), load_font(24)
    scratch = ImageDraw.Draw(Image.new("RGB", (1, 1)))
    notes = ("購入画面は両社ともストア掲載なし。" if name.startswith("paywall") else "") + (
        "右は掲載画像の画面部分を切り出し。" if crop else ""
    ) + f"左右とも高さ{HEIGHT}pxに揃えて縮尺。左={ours_file} 右={ref_file}"
    rows = [
        (f"左：ふたりの家計簿｜{ours_caption}（シミュレータの実画面・ライト）", big, "black"),
        (f"右：{app}｜{ref_caption}", big, "black"),
        (f"右の出典 {url}", small, "#444444"),
    ] + [(line, small, "#444444") for line in wrap(scratch, notes, small, width - MARGIN * 2)]
    header = 14 + sum(52 if font is big else 34 for _, font, _ in rows) + 20
    canvas = Image.new("RGB", (width, header + HEIGHT + MARGIN), "white")
    draw = ImageDraw.Draw(canvas)
    y = 14
    for text, font, fill in rows:
        draw.text((MARGIN, y), text, fill=fill, font=font)
        y += 52 if font is big else 34
    ref_x = MARGIN + ours.width + GAP
    canvas.paste(ours, (MARGIN, header))
    canvas.paste(ref, (ref_x, header))
    draw.line([(ref_x - GAP // 2, header), (ref_x - GAP // 2, header + HEIGHT)], fill="#999999", width=2)
    out = out_dir / f"{name}.png"
    canvas.save(out)
    return out


def main(argv: list[str]) -> None:
    if len(argv) != 3:
        raise SystemExit(__doc__)
    work, out_dir = Path(argv[1]), Path(argv[2])
    out_dir.mkdir(parents=True, exist_ok=True)
    for pair in PAIRS:
        print(build(pair, work, out_dir))


if __name__ == "__main__":
    main(sys.argv)
