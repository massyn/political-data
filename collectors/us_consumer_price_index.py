"""US Consumer Price Index (monthly) - BLS CPI-U all items, seasonally adjusted, via FRED.

FRED series CPIAUCSL. Emits (date, year-over-year %, index value 1982-84 = 100).

Run directly: python -m collectors.us_consumer_price_index
"""

from collectors.fred import annual_change, monthly

_SINCE = "1990-01-01"


def collect() -> list[tuple]:
    index = monthly("CPIAUCSL")
    inflation = dict(annual_change(index, _SINCE))
    return [(d, inflation[d], round(v, 1)) for d, v in index if d in inflation]


if __name__ == "__main__":
    rows = collect()
    print(f"{len(rows)} rows, {rows[0][0]} to {rows[-1][0]}")
    for row in rows[-5:]:
        print("	".join(str(c) for c in row))
