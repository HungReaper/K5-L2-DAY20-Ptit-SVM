"""Gộp 5 nháp slide (markdown) thành present.pdf, mỗi tệp một trang 16:9.

Chạy từ thư mục gốc repo:
    py slides/build_present.py                 # ghi submission/present.pdf
    py slides/build_present.py --out x.pdf     # ghi nơi khác để xem thử
Cần Google Chrome hoặc Microsoft Edge (in PDF chế độ headless). Chỉ dùng thư viện chuẩn.
"""
from __future__ import annotations

import argparse
import html
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ORDER = ["slide1_*.md", "slide2_*.md", "slide3_*.md", "slide4_*.md", "slide5_*.md"]
BROWSERS = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "google-chrome", "chromium", "msedge",
]


def inline(text: str) -> str:
    text = html.escape(text, quote=False)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", text)
    text = re.sub(r"(?<![*\w])\*([^*]+)\*(?!\w)", r"<i>\1</i>", text)
    return text


def md_to_html(md: str) -> str:
    md = re.sub(r"<!--.*?-->", "", md, flags=re.S)
    out, table, lst = [], [], False

    def flush_table():
        if not table:
            return
        rows = [r for r in table if not re.fullmatch(r"\|?[\s|:-]+\|?", r)]
        cells = [[inline(c.strip()) for c in r.strip().strip("|").split("|")] for r in rows]
        head = "".join(f"<th>{c}</th>" for c in cells[0])
        body = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in cells[1:])
        out.append(f"<table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>")
        table.clear()

    for line in md.splitlines():
        s = line.rstrip()
        if s.lstrip().startswith("|"):
            table.append(s)
            continue
        flush_table()
        if re.match(r"\s*[-*] ", s):
            if not lst:
                out.append("<ul>")
                lst = True
            out.append(f"<li>{inline(re.sub(r'^\s*[-*] ', '', s))}</li>")
            continue
        if lst:
            out.append("</ul>")
            lst = False
        if not s.strip():
            continue
        m = re.match(r"(#{1,3}) (.*)", s)
        if m:
            n = len(m.group(1))
            out.append(f"<h{n}>{inline(m.group(2))}</h{n}>")
        else:
            out.append(f"<p>{inline(s)}</p>")
    flush_table()
    if lst:
        out.append("</ul>")
    return "\n".join(out)


CSS = """
@page { size: 13.333in 7.5in; margin: 0; }
* { box-sizing: border-box; }
body { margin: 0; font-family: "Segoe UI", Arial, sans-serif; color: #1d2433; }
section { width: 13.333in; height: 7.5in; padding: 0.45in 0.6in; overflow: hidden;
          page-break-after: always; position: relative; font-size: 19px; line-height: 1.35; }
section:last-child { page-break-after: auto; }
h1 { font-size: 1.75em; margin: 0 0 0.45em; color: #0b3d6e; border-bottom: 3px solid #0b3d6e; padding-bottom: 0.15em; }
h2 { font-size: 1.2em; margin: 0.6em 0 0.25em; color: #0b3d6e; }
h3 { font-size: 1.05em; margin: 0.5em 0 0.2em; }
p { margin: 0.3em 0; }
ul { margin: 0.2em 0 0.3em 1.2em; padding: 0; }
table { border-collapse: collapse; margin: 0.35em 0; width: 100%; }
th, td { border: 1px solid #b8c2d1; padding: 0.22em 0.5em; text-align: left; vertical-align: top; }
th { background: #e8eef6; }
code { font-family: Consolas, monospace; background: #f1f3f6; padding: 0 0.2em; font-size: 0.92em; }
.num { position: absolute; right: 0.5in; bottom: 0.25in; font-size: 13px; color: #6b7585; }
"""
# thu nhỏ chữ đến khi nội dung vừa một trang
FIT = """
for (const s of document.querySelectorAll('section')) {
  let size = 19;
  while (s.scrollHeight > s.clientHeight + 1 && size > 9) { size -= 0.5; s.style.fontSize = size + 'px'; }
}
"""


def find_browser() -> str:
    for b in BROWSERS:
        if Path(b).exists() or shutil.which(b):
            return shutil.which(b) or b
    sys.exit("Không tìm thấy Chrome/Edge để in PDF.")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out", type=Path, default=HERE.parent / "submission" / "present.pdf")
    args = ap.parse_args()

    sections = []
    for i, pattern in enumerate(ORDER, start=1):
        files = sorted(HERE.glob(pattern))
        if not files:
            print(f"[CẢNH BÁO] thiếu nháp slide {i} ({pattern})")
            body = f"<h1>Slide {i}</h1><p>(chưa có nội dung)</p>"
        else:
            body = "\n".join(md_to_html(f.read_text(encoding="utf-8")) for f in files)
            print(f"slide {i}: {', '.join(f.name for f in files)}")
        sections.append(f'<section>{body}<div class="num">N07 · Day 20 · {i}/5</div></section>')
    doc = (f'<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><style>{CSS}</style></head>'
           f'<body>{"".join(sections)}<script>{FIT}</script></body></html>')

    with tempfile.TemporaryDirectory() as tmp:
        page = Path(tmp) / "present.html"
        page.write_text(doc, encoding="utf-8")
        args.out.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run([find_browser(), "--headless", "--disable-gpu", "--no-pdf-header-footer",
                        f"--user-data-dir={Path(tmp) / 'profile'}",
                        f"--print-to-pdf={args.out.resolve()}", page.as_uri()],
                       check=True, capture_output=True)
    print(f"Đã ghi {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
