"""総復習のまとめシートを画像にする。

python_book_review.html のシート（article.sheet）を1枚ずつ Chrome で撮影し、
book/review/<id>.png に書き出す。確認問題は book/review.md に文章で載せるので、画像からは外す。

    uv run python src/build_review_sheets.py
"""

from __future__ import annotations

import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "python_book_review.html"
OUT = ROOT / "book" / "review"
MAC_CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
SHEET_WIDTH = 1080
SCALE = 2
PROBE_HEIGHT = 1000
WORKERS = 4

SHEET_CSS = """
nav,.try,.sheet{display:none}
.sheet:target{display:block;margin:0;max-width:none;scroll-margin:0}
html,body{background:#fff;overflow:hidden}
"""
# 撮影サイズを決めるための高さと、右端が切れているコードの数を title に書き出す
MEASURE_JS = """<script>
document.fonts.ready.then(()=>{
  const s=document.querySelector(".sheet:target");
  const clipped=[...s.querySelectorAll("pre,.scroll")].filter(e=>e.scrollWidth>e.clientWidth).length;
  document.title="height="+Math.ceil(s.getBoundingClientRect().height)+" clipped="+clipped;
});
</script>"""


def find_chrome() -> str:
    for name in ("google-chrome", "chromium"):
        if path := shutil.which(name):
            return path
    if Path(MAC_CHROME).exists():
        return MAC_CHROME
    sys.exit("Google Chrome が見つかりません。")


def main() -> None:
    chrome = find_chrome()
    source = SOURCE.read_text()
    ids = re.findall(r'<article class="sheet[^"]*" id="(\w+)"', source)
    if not ids:
        sys.exit(f"{SOURCE} にシートがありません。")
    OUT.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory() as tmp:
        page = Path(tmp) / "sheets.html"
        page.write_text(
            source.replace("</style>", SHEET_CSS + "</style>", 1).replace(
                "</body>", MEASURE_JS + "</body>"
            )
        )

        def run(sheet: str, height: int, *args: str) -> str:
            cmd = [
                chrome,
                "--headless",
                "--disable-gpu",
                "--hide-scrollbars",
                f"--user-data-dir={tmp}/profile-{sheet}",
                f"--force-device-scale-factor={SCALE}",
                f"--window-size={SHEET_WIDTH},{height}",
                "--virtual-time-budget=3000",
                *args,
                f"{page.as_uri()}#{sheet}",
            ]
            return subprocess.run(cmd, check=True, capture_output=True, text=True).stdout

        def shoot(sheet: str) -> str | None:
            """撮影して、問題があればその内容を返す。"""
            match = re.search(
                r"<title>height=(\d+) clipped=(\d+)", run(sheet, PROBE_HEIGHT, "--dump-dom")
            )
            if match is None:
                return f"{sheet} の高さを測れませんでした。"
            height, clipped = int(match[1]), int(match[2])
            if clipped:
                return f"{sheet} で右端が切れているコードか表が {clipped} 個あります。"
            target = OUT / f"{sheet}.png"
            run(sheet, height, f"--screenshot={target}")
            print(f"✅ {target.relative_to(ROOT)} ({SHEET_WIDTH}x{height}, {target.stat().st_size // 1024} KB)")
            return None

        with ThreadPoolExecutor(WORKERS) as pool:
            errors = [error for error in pool.map(shoot, ids) if error]
        if errors:
            sys.exit("\n".join(errors))


if __name__ == "__main__":
    main()
