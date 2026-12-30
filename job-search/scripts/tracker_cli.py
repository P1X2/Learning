#!/usr/bin/env python3
"""CLI spinające pipeline ofert/CV z plikiem job-search/job-search-tracker.xlsx."""

import argparse
import datetime
import re
import sys
from pathlib import Path

import openpyxl
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side

JOB_SEARCH_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = JOB_SEARCH_DIR.parent
DEFAULT_XLSX = JOB_SEARCH_DIR / "job-search-tracker.xlsx"
CS_ROOT = REPO_ROOT / "topics" / "computer-science"

TIER_SHEETS = {
    "1": "Aplikacje Tier 1 (Docelowe)",
    "2": "Aplikacje Tier 2 (Rozgrzewka)",
}

THIN_BORDER = Border(
    left=Side(style="thin", color="CBD5E1"),
    right=Side(style="thin", color="CBD5E1"),
    top=Side(style="thin", color="CBD5E1"),
    bottom=Side(style="thin", color="CBD5E1"),
)
BODY_FONT = Font(name="Calibri", size=10, color="1E293B")
ZEBRA_FILL = PatternFill("solid", fgColor="F8FAFC")


def slugify(text: str) -> str:
    s = text.lower().strip()
    s = re.sub(r"[^a-z0-9]+", "-", s)
    return s.strip("-") or "company"


def scaffold_application(company: str, role: str, url: str) -> Path:
    today = datetime.date.today().isoformat()
    app_dir = JOB_SEARCH_DIR / "applications" / f"{today}-{slugify(company)}"
    app_dir.mkdir(parents=True, exist_ok=True)
    files = {
        "posting.md": f"# {company} — {role}\n\nURL: {url or '—'}\n\n<!-- Wklej treść ogłoszenia -->\n",
        "analysis.md": f"# Analiza dopasowania: {company} — {role}\n\n<!-- Uruchom prompt 01-score-job-posting.md -->\n",
        "cv.md": "<!-- Wygeneruj dopasowane CV promptem 02-tailor-cv.md wyłącznie na bazie profile/master-cv.md -->\n",
        "message.md": f"# Wiadomość do rekrutera / referral: {company}\n\n<!-- Uruchom prompt 03-cover-message.md -->\n",
    }
    for fname, content in files.items():
        fpath = app_dir / fname
        if not fpath.exists():
            fpath.write_text(content, encoding="utf-8")
    return app_dir


def find_next_empty_row(ws, start_row: int = 6) -> int:
    row = start_row
    while ws.cell(row=row, column=2).value not in (None, ""):
        row += 1
    return row


def cmd_list(args):
    wb = openpyxl.load_workbook(args.xlsx, data_only=True)
    tiers = ["1", "2"] if args.tier == "all" else [args.tier]
    for t in tiers:
        ws = wb[TIER_SHEETS[t]]
        print(f"\n=== {TIER_SHEETS[t]} ===")
        count = 0
        for r in range(6, ws.max_row + 1):
            company = ws.cell(r, 2).value
            if not company:
                continue
            count += 1
            role = ws.cell(r, 3).value or ""
            cloud = ws.cell(r, 6).value or ""
            status = ws.cell(r, 13).value or ""
            smin = ws.cell(r, 9).value or ""
            smax = ws.cell(r, 10).value or ""
            curr = ws.cell(r, 11).value or ""
            print(f"  [{count}] {company} | {role} | {cloud} | {smin}-{smax} {curr} | {status}")
        if count == 0:
            print("  (brak wpisów)")


def cmd_add(args):
    wb = openpyxl.load_workbook(args.xlsx)
    ws = wb[TIER_SHEETS[args.tier]]
    r = find_next_empty_row(ws)
    values = [
        r - 5,
        args.company,
        args.role,
        args.market,
        args.url,
        args.cloud,
        args.stack,
        args.contract,
        args.min_salary,
        args.max_salary,
        args.currency,
        datetime.date.today().isoformat() if args.applied_today else "",
        args.status,
        args.next_step,
        args.notes,
    ]
    for c_idx, val in enumerate(values, 1):
        cell = ws.cell(r, c_idx, value=val)
        cell.font = BODY_FONT
        cell.border = THIN_BORDER
        if r % 2 == 1:
            cell.fill = ZEBRA_FILL
        if c_idx == 1:
            cell.alignment = Alignment(horizontal="center", vertical="top")
        elif c_idx in (9, 10):
            cell.alignment = Alignment(horizontal="right", vertical="top")
            cell.number_format = "#,##0"
        else:
            cell.alignment = Alignment(vertical="top", wrap_text=True)
    ws.row_dimensions[r].height = 28
    wb.save(args.xlsx)
    print(f"Dodano wiersz #{r - 5} do '{TIER_SHEETS[args.tier]}': {args.company} — {args.role}")

    if args.scaffold:
        app_dir = scaffold_application(args.company, args.role, args.url)
        print(f"Utworzono paczkę aplikacyjną: {app_dir.relative_to(REPO_ROOT)}")


def cmd_update(args):
    wb = openpyxl.load_workbook(args.xlsx)
    ws = wb[TIER_SHEETS[args.tier]]
    needle = args.company.lower()
    matched = None
    for r in range(6, ws.max_row + 1):
        val = str(ws.cell(r, 2).value or "")
        if needle in val.lower():
            matched = r
            break
    if matched is None:
        print(f"Nie znaleziono firmy pasującej do '{args.company}' w {TIER_SHEETS[args.tier]}.", file=sys.stderr)
        sys.exit(1)

    if args.status:
        ws.cell(matched, 13, value=args.status)
    if args.applied_today:
        ws.cell(matched, 12, value=datetime.date.today().isoformat())
    if args.next_step is not None:
        ws.cell(matched, 14, value=args.next_step)
    if args.notes is not None:
        prev = str(ws.cell(matched, 15).value or "").strip()
        ws.cell(matched, 15, value=(f"{prev} | {args.notes}" if prev and args.append_notes else args.notes))

    wb.save(args.xlsx)
    print(f"Zaktualizowano '{ws.cell(matched, 2).value}' (wiersz {matched}) → status: {ws.cell(matched, 13).value}")


def cmd_sync_cs(args):
    wb = openpyxl.load_workbook(args.xlsx)
    ws = wb["Postęp nauki CS"]
    updated = 0
    for r in range(5, ws.max_row + 1):
        rel_dir = ws.cell(r, 3).value
        if not rel_dir or not str(rel_dir).startswith("topics/computer-science/"):
            continue
        domain_path = REPO_ROOT / str(rel_dir).rstrip("/")
        if not domain_path.exists():
            continue
        # Count actual items in notes/, exercises/, quizzes/
        total = 0
        for sub in ("notes", "exercises", "quizzes"):
            sub_dir = domain_path / sub
            if sub_dir.exists():
                total += sum(1 for p in sub_dir.glob("*.md"))
        ws.cell(r, 4, value=total)

        # Count checked roadmap checkboxes for progress estimate if roadmap.md exists
        roadmap = domain_path / "roadmap.md"
        if roadmap.exists():
            txt = roadmap.read_text(encoding="utf-8")
            checked = len(re.findall(r"^\s*-\s*\[[xX]\]", txt, flags=re.M))
            if checked > 0:
                ws.cell(r, 5, value=min(checked, total))
        updated += 1

    wb.save(args.xlsx)
    print(f"Zsynchronizowano liczby plików i postępy roadmap dla {updated} dziedzin w 'Postęp nauki CS'.")


def cmd_summary(args):
    wb = openpyxl.load_workbook(args.xlsx, data_only=False)
    print("=== Podsumowanie Rekrutacji ===")
    for t in ("1", "2"):
        ws = wb[TIER_SHEETS[t]]
        statuses = {}
        total = 0
        for r in range(6, ws.max_row + 1):
            company = ws.cell(r, 2).value
            if not company or str(company).startswith("[Przykład]"):
                continue
            total += 1
            st = ws.cell(r, 13).value or "Brak statusu"
            statuses[st] = statuses.get(st, 0) + 1
        print(f"Tier {t}: {total} realnych ofert | {statuses or 'brak'}")

    ws_cs = wb["Postęp nauki CS"]
    total_items = 0
    done_items = 0
    for r in range(5, 12):
        total_items += int(ws_cs.cell(r, 4).value or 0)
        done_items += int(ws_cs.cell(r, 5).value or 0)
    pct = (done_items / total_items * 100) if total_items else 0
    print(f"Postęp CS: {done_items} / {total_items} elementów ({pct:.1f}%)")


def main():
    parser = argparse.ArgumentParser(description="CLI do job-search/job-search-tracker.xlsx")
    parser.add_argument("--xlsx", default=str(DEFAULT_XLSX), help="Ścieżka do pliku Excela")
    sub = parser.add_subparsers(dest="command", required=True)

    p_list = sub.add_parser("list", help="Pokaż oferty z Excela")
    p_list.add_argument("--tier", choices=["1", "2", "all"], default="all")
    p_list.set_defaults(func=cmd_list)

    p_add = sub.add_parser("add", help="Dodaj nową ofertę do Excela")
    p_add.add_argument("--tier", choices=["1", "2"], required=True)
    p_add.add_argument("--company", required=True)
    p_add.add_argument("--role", required=True)
    p_add.add_argument("--market", default="Produkt / Scale-up")
    p_add.add_argument("--url", default="")
    p_add.add_argument("--cloud", default="GCP")
    p_add.add_argument("--stack", default="")
    p_add.add_argument("--contract", default="B2B")
    p_add.add_argument("--min", dest="min_salary", type=int, default=None)
    p_add.add_argument("--max", dest="max_salary", type=int, default=None)
    p_add.add_argument("--currency", default="PLN netto")
    p_add.add_argument("--status", default="Do zaaplikowania")
    p_add.add_argument("--next-step", default="")
    p_add.add_argument("--notes", default="")
    p_add.add_argument("--applied-today", action="store_true")
    p_add.add_argument("--scaffold", action="store_true", help="Utwórz katalog paczki aplikacyjnej w applications/")
    p_add.set_defaults(func=cmd_add)

    p_upd = sub.add_parser("update", help="Zaktualizuj status istniejącej oferty")
    p_upd.add_argument("--tier", choices=["1", "2"], required=True)
    p_upd.add_argument("--company", required=True)
    p_upd.add_argument("--status")
    p_upd.add_argument("--next-step")
    p_upd.add_argument("--notes")
    p_upd.add_argument("--append-notes", action="store_true")
    p_upd.add_argument("--applied-today", action="store_true")
    p_upd.set_defaults(func=cmd_update)

    p_sync = sub.add_parser("sync-cs", help="Zsynchronizuj liczbę plików CS i postępy roadmap.md z Excelem")
    p_sync.set_defaults(func=cmd_sync_cs)

    p_sum = sub.add_parser("summary", help="Pokaż skrócone podsumowanie lejka i nauki")
    p_sum.set_defaults(func=cmd_summary)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
