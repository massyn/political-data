"""Shared fetch helper for FRED monthly series (no API key: the public CSV download).

https://fred.stlouisfed.org/graph/fredgraph.csv?id=<SERIES>
Collectors import what they need, e.g. `from collectors.fred import monthly`.
"""

import calendar
import csv
import io
from datetime import date

from collectors.net import get

_URL = "https://fred.stlouisfed.org/graph/fredgraph.csv?id={series}"


def monthly(series: str) -> list[tuple[str, float]]:
    """[(month_end_date, value)] ascending. FRED dates months by their first day; the
    current month is dropped because its average is still being built."""
    # FRED stalls requests that send a custom User-Agent, so use urllib's default.
    text = get(_URL.format(series=series), user_agent=None).decode("utf-8")
    today = date.today()
    rows = []
    for r in csv.DictReader(io.StringIO(text)):
        value = r.get(series, "").strip()
        if not value or value == ".":
            continue
        first = date.fromisoformat(r["observation_date"])
        if (first.year, first.month) >= (today.year, today.month):
            continue
        rows.append((f"{first.year}-{first.month:02d}-{calendar.monthrange(first.year, first.month)[1]:02d}", float(value)))
    return sorted(rows)


def _observations(series: str) -> list[tuple[date, float]]:
    """[(first_day_of_period, value)] ascending, missing values dropped."""
    # FRED stalls requests that send a custom User-Agent, so use urllib's default.
    text = get(_URL.format(series=series), user_agent=None).decode("utf-8")
    rows = []
    for r in csv.DictReader(io.StringIO(text)):
        value = r.get(series, "").strip()
        if value and value != ".":
            rows.append((date.fromisoformat(r["observation_date"]), float(value)))
    return sorted(rows)


def _month_end(year: int, month: int) -> str:
    return f"{year}-{month:02d}-{calendar.monthrange(year, month)[1]:02d}"


def quarterly(series: str) -> list[tuple[str, float]]:
    """[(quarter_end_date, value)] ascending. FRED dates quarters by their first day."""
    return [(_month_end(d.year, d.month + 2), v) for d, v in _observations(series)]


def monthly_mean(series: str) -> list[tuple[str, float]]:
    """[(month_end_date, mean)] ascending, for a weekly series. The current month is
    dropped because its weeks are still arriving."""
    today = date.today()
    sums: dict[tuple[int, int], list[float]] = {}
    for d, v in _observations(series):
        sums.setdefault((d.year, d.month), []).append(v)
    return [
        (_month_end(y, m), sum(vals) / len(vals))
        for (y, m), vals in sorted(sums.items())
        if (y, m) < (today.year, today.month)
    ]


def annual_change(rows: list[tuple[str, float]], since: str) -> list[tuple[str, float]]:
    """Percentage change on the same period a year earlier, rounded to 1 dp, for the dates
    from `since`. A period whose year-ago value was never published (the autumn 2025
    US government shutdown left holes) is skipped, not compared with a neighbour."""
    by_date = dict(rows)
    out = []
    for d, v in rows:
        base = by_date.get(_month_end(int(d[:4]) - 1, int(d[5:7])))
        if base and d >= since:
            out.append((d, round((v / base - 1) * 100, 1)))
    return out
