#!/usr/bin/env python3
"""Konwerter cv.md -> czysty ATS-friendly HTML (A4 print-ready) -> opcjonalnie PDF przez LibreOffice."""

import argparse
import html
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Optional

CSS = """
@page { size: A4; margin: 14mm 16mm; }
* { box-sizing: border-box; }
body {
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
  color: #0f172a;
  line-height: 1.42;
  font-size: 9.8pt;
  max-width: 820px;
  margin: 0 auto;
  padding: 20px;
}
h1 { font-size: 20pt; margin: 0 0 2px 0; letter-spacing: -0.02em; }
.subtitle { font-size: 11pt; font-weight: 600; color: #1e3a8a; margin: 0 0 3px 0; }
.contact { font-size: 9pt; color: #475569; margin: 0 0 12px 0; }
h2 {
  font-size: 11pt;
  text-transform: uppercase;
  letter-spacing: 0.06em;
  color: #1e293b;
  border-bottom: 1.5px solid #cbd5e1;
  padding-bottom: 2px;
  margin: 14px 0 6px 0;
}
h3 { font-size: 10pt; margin: 8px 0 3px 0; color: #0f172a; }
p { margin: 3px 0 6px 0; }
ul { margin: 3px 0 8px 0; padding-left: 18px; }
li { margin-bottom: 3px; }
a { color: #1d4ed8; text-decoration: none; }
em { color: #475569; }
@media print { body { padding: 0; max-width: none; } }
"""


def inline_md(text: str) -> str:
    esc = html.escape(text)
    esc = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r'<a href="\2">\1</a>', esc)
    esc = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", esc)
    esc = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", esc)
    esc = re.sub(r"`([^`]+)`", r"<code>\1</code>", esc)
    return esc


def md_to_html_body(md: str) -> str:
    lines = md.splitlines()
    out = []
    in_list = False
    after_h1 = 0

    for raw in lines:
        line = raw.strip()
        if line.startswith("<!--"):
            continue
        if not line:
            if in_list:
                out.append("</ul>")
                in_list = False
            continue
        if line.startswith("# "):
            if in_list:
                out.append("</ul>")
                in_list = False
            out.append(f"<h1>{inline_md(line[2:].strip())}</h1>")
            after_h1 = 1
        elif line.startswith("## "):
            if in_list:
                out.append("</ul>")
                in_list = False
            after_h1 = 0
            out.append(f"<h2>{inline_md(line[3:].strip())}</h2>")
        elif line.startswith("### "):
            if in_list:
                out.append("</ul>")
                in_list = False
            after_h1 = 0
            out.append(f"<h3>{inline_md(line[4:].strip())}</h3>")
        elif line.startswith(("- ", "* ")):
            after_h1 = 0
            if not in_list:
                out.append("<ul>")
                in_list = True
            out.append(f"<li>{inline_md(line[2:].strip())}</li>")
        else:
            if in_list:
                out.append("</ul>")
                in_list = False
            if after_h1 == 1:
                out.append(f'<p class="subtitle">{inline_md(line)}</p>')
                after_h1 = 2
            elif after_h1 == 2:
                out.append(f'<p class="contact">{inline_md(line)}</p>')
                after_h1 = 0
            else:
                out.append(f"<p>{inline_md(line)}</p>")

    if in_list:
        out.append("</ul>")
    return "\n".join(out)


def convert_to_pdf(html_path: Path) -> Optional[Path]:
    lo = "/Applications/LibreOffice.app/Contents/MacOS/soffice"
    soffice = lo if Path(lo).exists() else shutil.which("soffice")
    if not soffice:
        print("Uwaga: nie znaleziono LibreOffice — otwórz plik HTML w przeglądarce i użyj Cmd+P -> Save as PDF.")
        return None
    subprocess.run(
        [soffice, "--headless", "--convert-to", "pdf", "--outdir", str(html_path.parent), str(html_path)],
        check=True,
    )
    pdf_path = html_path.with_suffix(".pdf")
    return pdf_path if pdf_path.exists() else None


def main():
    parser = argparse.ArgumentParser(description="Konwerter cv.md -> ATS-friendly HTML (i opcjonalnie PDF)")
    parser.add_argument("--input", "-i", required=True, help="Ścieżka do pliku cv.md")
    parser.add_argument("--output", "-o", required=True, help="Ścieżka wyjściowa cv.html")
    parser.add_argument("--pdf", action="store_true", help="Spróbuj wyeksportować PDF przez LibreOffice")
    args = parser.parse_args()

    in_path = Path(args.input)
    out_path = Path(args.output)
    if not in_path.exists():
        print(f"Błąd: plik nie istnieje: {in_path}", file=sys.stderr)
        sys.exit(1)

    body = md_to_html_body(in_path.read_text(encoding="utf-8"))
    doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <title>CV</title>
  <style>{CSS}</style>
</head>
<body>
{body}
</body>
</html>
"""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(doc, encoding="utf-8")
    print(f"Zapisano HTML: {out_path}")

    if args.pdf:
        pdf = convert_to_pdf(out_path)
        if pdf:
            print(f"Zapisano PDF: {pdf}")


if __name__ == "__main__":
    main()
