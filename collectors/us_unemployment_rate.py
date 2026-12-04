"""US Unemployment Rate (monthly, %) - BLS U-3, seasonally adjusted, via FRED.

FRED series UNRATE.

Run directly: python -m collectors.us_unemployment_rate
"""

from collectors.fred import monthly

_SINCE = "1990-01-01"


def collect() -> list[tuple]:
    return [(d, round(v, 1)) for d, v in monthly("UNRATE") if d >= _SINCE]


if __name__ == "__main__":
    rows = collect()
    print(f"{len(rows)} rows, {rows[0][0]} to {rows[-1][0]}")
    for row in rows[-5:]:
        print("	".join(str(c) for c in row))
