"""US Real Wage Growth (quarterly, annual %) - BLS real median usual weekly earnings, via FRED.

FRED series LES1252881600Q (full-time wage and salary workers, 1982-84 dollars); the value is the change over 4 quarters.

Run directly: python -m collectors.us_real_wage_growth
"""

from collectors.fred import annual_change, quarterly

_SINCE = "1990-01-01"


def collect() -> list[tuple]:
    return annual_change(quarterly("LES1252881600Q"), _SINCE)


if __name__ == "__main__":
    rows = collect()
    print(f"{len(rows)} rows, {rows[0][0]} to {rows[-1][0]}")
    for row in rows[-5:]:
        print("	".join(str(c) for c in row))
