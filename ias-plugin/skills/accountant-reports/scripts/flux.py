#!/usr/bin/env python3
"""Close pack helper for /accountant-reports. Python 3.10+, standard library only.

  flux.py flag PACK            print flagged flux lines, headline figures and lines to look at, as JSON
  flux.py build PACK NOTES OUT write the close pack page (template + data) to OUT

QuickBooks' P&L "prior period" is the same number of days, not the prior calendar month, so P&L
changes are computed here from a 13-month P&L by month, in Decimal. Balance Sheet changes are
QuickBooks' own columns. The model never does the arithmetic.
"""
import html
import json
import re
import sys
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parent.parent / "assets" / "close-pack.html"
CENT = Decimal("0.01")
FLAGGABLE = {"Data", "Header"}
ATTENTION = re.compile(r"\b(?:Uncategori[sz]ed|Ask My Accountant|Reconciliation Discrepancies)\b")
COMMENT = "Flux comment"
CHG_PP, PCT_PP = "Change vs prior month", "% Change vs prior month"
CHG_PY, PCT_PY = "Change vs prior year", "% Change vs prior year"
BS_KEYS = ("total", "subcol_pp", "subcol_pp_chg", "subcol_pp_pct_chg", "subcol_py", "subcol_py_chg", "subcol_py_pct_chg")
BS_ADDITIVE_KEYS = ("total", "subcol_pp", "subcol_pp_chg", "subcol_py", "subcol_py_chg")
BS_TITLES = {"subcol_pp_chg": CHG_PP, "subcol_pp_pct_chg": PCT_PP, "subcol_py_chg": CHG_PY, "subcol_py_pct_chg": PCT_PY}


def fail(message):
    sys.exit(f"flux.py: {message}")


def read_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f, parse_float=Decimal)


def load(path):
    try:
        return read_json(path)
    except (OSError, ValueError) as error:
        fail(f"cannot read {path}: {error}")


def load_pack(path):
    pack = load(path)
    base = Path(path).resolve().parent
    for found in sections(pack):
        if not isinstance(found, dict) or "report_file" not in found:
            continue
        sid, reference = found.get("id", "<unknown>"), found["report_file"]
        if not isinstance(reference, str) or not reference:
            fail(f'section {sid} needs "report_file" as a non-empty path')
        if "report" in found:
            fail(f'section {sid} cannot have both "report" and "report_file"')
        report_path = Path(reference)
        if report_path.is_absolute():
            fail(f"section {sid} report_file must be relative to the pack")
        report_path = (base / report_path).resolve()
        if not report_path.is_relative_to(base):
            fail(f"section {sid} report_file must stay within the pack directory")
        try:
            found["report"] = read_json(report_path)
        except (OSError, ValueError) as error:
            fail(f"cannot read section {sid} report_file {reference}: {error}")
        del found["report_file"]
    return pack


def num(value):
    if isinstance(value, bool) or not isinstance(value, (int, Decimal)):
        return None
    return Decimal(value)


def delta(current, base):
    """Change and % Change of current against base; % has the sign of Change (divides by |base|)."""
    if current is None and base is None:
        return None, None
    change = ((current or Decimal(0)) - (base or Decimal(0))).quantize(CENT)
    pct = (change / abs(base) * 100).quantize(CENT, ROUND_HALF_UP) if base else None
    return change, pct


def generated(section):
    report = section.get("report") if isinstance(section, dict) else None
    return (isinstance(report, dict) and section.get("status", "generated") == "generated"
            and not (report.get("meta") or {}).get("no_data"))


def sections(pack):
    found = pack.get("sections")
    if not isinstance(found, list) or not found:
        fail('the pack needs a non-empty "sections" list')
    return found


def section(pack, sid):
    return next((s for s in sections(pack) if isinstance(s, dict) and s.get("id") == sid and generated(s)), None)


def thresholds(pack):
    t = pack.get("thresholds") or {}
    found = (num(t.get("amount", 500)), num(t.get("percent", 25))) if isinstance(t, dict) else (None, None)
    if any(v is None or v < 0 for v in found):
        fail('"thresholds" needs "amount" and "percent" as numbers of 0 or more, e.g. {"amount": 500, "percent": 25}')
    return found


def pnl_months(report):
    columns = report["columns"]
    months = [c for c in columns[1:] if c.get("col_key") != "total"]
    if len(months) != 13:
        fail(f"the P&L needs 13 monthly columns (summarize_by Month over 13 months), got {len(months)}")
    return months


def columns_by_key(report):
    return {c.get("col_key"): c["key"] for c in report["columns"]}


def additive_value(row, key, statement, column):
    value = (row.get("values") or {}).get(key)
    if value is None:
        return Decimal(0)
    found = num(value)
    if found is None:
        fail(f"the {statement} has a non-number in {row.get('label') or '<unlabelled>'}, column {column}")
    return found


def require_value(statement, row, key, column, expected, source="summary"):
    actual = additive_value(row, key, statement, column)
    if abs(actual - expected) > CENT:
        fail(f"the {statement} {source} {row.get('label') or '<unlabelled>'}, column {column}, "
             f"does not add up: expected {expected:.2f}, got {actual:.2f}")


def validate_summaries(statement, report, keys):
    """Check structural summaries, duplicate totals and derived P&L headlines."""
    rows = report["rows"]
    columns = {c["key"]: c.get("title") or c["key"] for c in report["columns"]}
    headers = []
    for index, row in enumerate(rows):
        kind, level, group = row.get("kind"), row.get("level"), row.get("group")
        if kind == "Header":
            headers = [header for header in headers if header[1] < level]
            headers.append((index, level, group))
            continue
        if kind != "Summary":
            continue
        opening = next((header for header in reversed(headers)
                        if header[1] == level and header[2] == group), None)
        if opening is None:
            continue
        start = opening[0]
        for key in keys:
            column = columns.get(key, key)
            expected = additive_value(rows[start], key, statement, column)
            for child in rows[start + 1:index]:
                if child.get("level") == level + 1 and child.get("kind") in {"Data", "Summary"}:
                    expected += additive_value(child, key, statement, column)
            require_value(statement, row, key, column, expected)
        headers = [header for header in headers if header[1] < level]

    summaries = {(row.get("group"), row.get("level"), row.get("label")): row
                 for row in rows if row.get("kind") == "Summary"}
    for total in report.get("totals") or []:
        if total.get("kind") != "Summary":
            continue
        matching = summaries.get((total.get("group"), total.get("level"), total.get("label")))
        if matching is None:
            continue
        for key in keys:
            column = columns.get(key, key)
            require_value(statement, total, key, column,
                          additive_value(matching, key, statement, column), "total")

    if statement != "P&L":
        return
    top = {row.get("group"): row for row in rows
           if row.get("kind") == "Summary" and row.get("level") == 0}
    for key in keys:
        column = columns.get(key, key)

        def value(group):
            return additive_value(top[group], key, statement, column) if group in top else Decimal(0)

        gross = value("Income") - value("COGS")
        if "GrossProfit" in top:
            require_value(statement, top["GrossProfit"], key, column, gross)
            gross = value("GrossProfit")
        operating = gross - value("Expenses")
        if "NetOperatingIncome" in top:
            require_value(statement, top["NetOperatingIncome"], key, column, operating)
            operating = value("NetOperatingIncome")
        other = value("OtherIncome") - value("OtherExpenses")
        if "NetOtherIncome" in top:
            require_value(statement, top["NetOtherIncome"], key, column, other)
            other = value("NetOtherIncome")
        if "NetIncome" in top:
            require_value(statement, top["NetIncome"], key, column, operating + other)


def pnl_flux(report, period):
    """The P&L section: month, prior month and same month last year, with exact changes."""
    columns = report["columns"]
    months = pnl_months(report)
    py, prior, cur = months[0], months[-2], months[-1]

    def row(r):
        v = r.get("values") or {}
        a, p, y = (num(v.get(c["key"])) for c in (cur, prior, py))
        chg_p, pct_p = delta(a, p)
        chg_y, pct_y = delta(a, y)
        out = {k: r[k] for k in ("kind", "group", "level", "label", "id") if k in r}
        out["values"] = {cur["key"]: a, prior["key"]: p, CHG_PP: chg_p, PCT_PP: pct_p,
                         py["key"]: y, CHG_PY: chg_y, PCT_PY: pct_y}
        return out

    money = lambda key, title: {"key": key, "title": title, "type": "Money"}
    return {
        # col_key total on the current month makes the page's key figures show the month itself.
        "meta": {**report["meta"], "period": period},
        "columns": [columns[0], {**money(cur["key"], cur.get("title")), "col_key": "total"},
                    money(prior["key"], prior.get("title")), money(CHG_PP, CHG_PP),
                    {"key": PCT_PP, "title": PCT_PP, "type": "Percent"}, money(py["key"], py.get("title")),
                    money(CHG_PY, CHG_PY), {"key": PCT_PY, "title": PCT_PY, "type": "Percent"}],
        "rows": [row(r) for r in report["rows"]],
        "totals": [row(r) for r in report.get("totals") or []],
    }


def bs_flux(report):
    """The Balance Sheet section: QuickBooks' own change columns, retitled so the two comparisons differ."""
    by_key = columns_by_key(report)
    missing = [k for k in BS_KEYS if k not in by_key]
    if missing:
        fail(f"the Balance Sheet needs compare prior_period, prior_year, change and pct_change; missing {missing}")
    columns = [{**c, "title": BS_TITLES[c["col_key"]]} if c.get("col_key") in BS_TITLES else c for c in report["columns"]]

    def row(r):
        # QuickBooks prints 0.00% on a zero base; there is no percentage then.
        v = dict(r.get("values") or {})
        for base, pct in (("subcol_pp", "subcol_pp_pct_chg"), ("subcol_py", "subcol_py_pct_chg")):
            if not num(v.get(by_key[base])):
                v[by_key[pct]] = None
        return {**r, "values": v}

    return {**report, "columns": columns, "rows": [row(r) for r in report["rows"]],
            "totals": [row(r) for r in report.get("totals") or []]}


def keyed(report, ck):
    return next(c["key"] for c in report["columns"] if c.get("col_key") == ck)


def comparisons(stmt, report):
    """(vs, current key, base key, change key, % key) for each comparison of a flux section."""
    if stmt == "pnl":
        cols = [c["key"] for c in report["columns"]]
        return [("prior month", cols[1], cols[2], CHG_PP, PCT_PP), ("prior year", cols[1], cols[5], CHG_PY, PCT_PY)]
    k = lambda ck: keyed(report, ck)
    return [("prior month", k("total"), k("subcol_pp"), k("subcol_pp_chg"), k("subcol_pp_pct_chg")),
            ("prior year", k("total"), k("subcol_py"), k("subcol_py_chg"), k("subcol_py_pct_chg"))]


def flaggable(report):
    return [r for r in report["rows"] if r.get("kind", "Data") in FLAGGABLE and r.get("id")]


def compared(v, cur, base, ck, pk):
    """current, base, change, % for one comparison; % is None on a zero or empty base (QuickBooks prints 0.00%)."""
    b = num(v.get(base))
    return num(v.get(cur)), b, num(v.get(ck)), num(v.get(pk)) if b else None


def flags(stmt, report, amount, percent):
    """Flagged accounts, largest change first, each with the comparisons that crossed both thresholds."""
    out = []
    for r in flaggable(report):
        v = r.get("values") or {}
        hits = []
        for vs, *keys in comparisons(stmt, report):
            current, base, change, pct = compared(v, *keys)
            if change is not None and abs(change) >= amount and (pct is None or abs(pct) >= percent):
                hits.append({"vs": vs, "compare": base, "change": change, "pct_change": pct})
        if hits:
            out.append({"key": f"{stmt}:{r['id']}", "label": r.get("label"), "current": current, "flagged": hits})
    return sorted(out, key=lambda f: -max(abs(h["change"]) for h in f["flagged"]))


def flux_sections(pack):
    """{"pnl": report, "bs": report} for the statements that came back with data."""
    out = {}
    pnl, bs = section(pack, "pnl"), section(pack, "bs")
    for name, sec in (("P&L", pnl), ("Balance Sheet", bs)):
        meta = (sec or {}).get("report", {}).get("meta") or {}
        if meta.get("truncated") or (meta.get("page") or {}).get("next_offset") is not None:
            fail(f"the {name} came back cut; a statement must be whole to flag it")
    if pnl:
        period = pack.get("period")
        if not (isinstance(period, dict) and period.get("start") and period.get("end")):
            fail('the pack needs "period": {"start", "end"} for the month being closed')
        got = (pnl["report"].get("meta") or {}).get("period") or {}
        end = str(period["end"])
        first = f"{int(end[:4]) - 1}{end[4:7]}-01"
        if not (str(period["start"]) == f"{end[:7]}-01" and got.get("start") == first and got.get("end") == end):
            fail(f"the P&L must run {first} to {end} by month for the period {period['start']} to {end}; "
                 f"it runs {got.get('start')} to {got.get('end')}")
        months = pnl_months(pnl["report"])
        validate_summaries("P&L", pnl["report"], [month["key"] for month in months])
        out["pnl"] = pnl_flux(pnl["report"], period)
    if bs:
        by_key = columns_by_key(bs["report"])
        missing = [key for key in BS_KEYS if key not in by_key]
        if missing:
            fail(f"the Balance Sheet needs compare prior_period, prior_year, change and pct_change; missing {missing}")
        validate_summaries("Balance Sheet", bs["report"], [by_key[key] for key in BS_ADDITIVE_KEYS])
        out["bs"] = bs_flux(bs["report"])
    return out


def headline(flux):
    out = []
    for stmt, groups in (("pnl", ("Income", "GrossProfit", "NetIncome")), ("bs", ("BankAccounts",))):
        report = flux.get(stmt)
        if not report:
            continue
        pm, py = comparisons(stmt, report)
        for r in (report.get("totals") or []) + report["rows"]:
            if r.get("kind") == "Summary" and r.get("group") in groups:
                v = r.get("values") or {}
                current, prior_month, change_pm, pct_pm = compared(v, *pm[1:])
                _, prior_year, change_py, pct_py = compared(v, *py[1:])
                out.append({"label": r.get("label"), "current": current,
                            "prior_month": prior_month, "change_vs_prior_month": change_pm, "pct_vs_prior_month": pct_pm,
                            "prior_year": prior_year, "change_vs_prior_year": change_py, "pct_vs_prior_year": pct_py})
                groups = tuple(g for g in groups if g != r.get("group"))
    return out


def attention(flux):
    out = []
    for stmt, report in flux.items():
        cur = comparisons(stmt, report)[0][1]
        for r in flaggable(report):
            label, value = str(r.get("label") or ""), num((r.get("values") or {}).get(cur))
            if value and (ATTENTION.search(label) or label.endswith("(deleted)")):
                out.append({"key": f"{stmt}:{r['id']}", "label": label, "current": value})
    return out


def cmd_flag(pack_path):
    pack = load_pack(pack_path)
    amount, percent = thresholds(pack)
    flux = flux_sections(pack)
    out = {"thresholds": {"amount": amount, "percent": percent},
           "flagged": {stmt: flags(stmt, report, amount, percent) for stmt, report in flux.items()},
           "headline": headline(flux), "attention": attention(flux)}
    out["counts"] = {stmt: {"flagged": len(found), "not_drilled": max(len(found) - 8, 0)}
                     for stmt, found in out["flagged"].items()}
    # Exact two-decimal strings for the model to quote; the page keeps numbers.
    print(json.dumps(out, default=lambda d: f"{d:.2f}", ensure_ascii=False, indent=1))


def with_comments(stmt, report, comments):
    mine = {key.split(":", 1)[1]: text for key, text in comments.items() if key.startswith(f"{stmt}:")}
    if not mine:
        return report
    add = lambda r: {**r, "cells": {**(r.get("cells") or {}), COMMENT: mine[str(r["id"])]}} if str(r.get("id")) in mine else r
    return {**report, "columns": report["columns"] + [{"key": COMMENT, "title": COMMENT}],
            "rows": [add(r) for r in report["rows"]]}


def cmd_build(pack_path, notes_path, out_path):
    Path(out_path).unlink(missing_ok=True)  # a failed build must not leave an earlier page to publish
    pack, notes = load_pack(pack_path), load(notes_path)
    if not isinstance(pack.get("title"), str) or not pack["title"]:
        fail('the pack needs a "title"')
    flux = flux_sections(pack)
    comments = notes.get("comments") or {}
    known = {f"{stmt}:{r['id']}" for stmt, report in flux.items() for r in flaggable(report)}
    unknown = sorted(set(comments) - known)
    if unknown:
        fail(f"comments for lines that are not in the P&L or Balance Sheet: {unknown}")
    built, trend = [], None
    for s in sections(pack):
        sid = s.get("id") if isinstance(s, dict) else None
        public = {k: v for k, v in s.items() if k != "id"} if isinstance(s, dict) else s
        if sid in flux:
            heading = "Profit and Loss — flux" if sid == "pnl" else "Balance Sheet — flux"
            built.append({"heading": heading, "report": with_comments(sid, flux[sid], comments)})
            if sid == "pnl":
                trend = {"heading": "Profit and Loss by month", "report": s["report"]}
        else:
            built.append(public)
    page = {"title": pack["title"], "company": pack.get("company"), "status": pack.get("status", "final"),
            "summary": notes.get("summary") or [], "open_items": notes.get("open_items") or [],
            "notes": pack.get("notes") or [], "sections": built + ([trend] if trend else [])}
    data = json.dumps(page, default=float, ensure_ascii=False).replace("<", "\\u003c")
    text = f"<title>{html.escape(page['title'])}</title>\n{TEMPLATE.read_text(encoding='utf-8')}{data}\n</script>\n"
    Path(out_path).write_text(text, encoding="utf-8")
    print(f"{len(text.encode('utf-8'))} {out_path}")


if __name__ == "__main__":
    args = sys.argv[1:]
    if args[:1] == ["flag"] and len(args) == 2:
        cmd_flag(args[1])
    elif args[:1] == ["build"] and len(args) == 4:
        cmd_build(*args[1:])
    else:
        fail("usage: flux.py flag PACK | flux.py build PACK NOTES OUT")
