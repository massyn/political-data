"""US Federal Funds Rate (monthly average, %) - Federal Reserve H.15 via FRED.

FRED series FEDFUNDS: effective federal funds rate.

Run directly: python -m collectors.us_federal_funds_rate
"""

from collectors.fred import monthly

_SINCE = "1990-01-01"


def collect() -> list[tuple]:
    return [(d, round(v, 2)) for d, v in monthly("FEDFUNDS") if d >= _SINCE]


if __name__ == "__main__":
    rows = collect()
    print(f"{len(rows)} rows, {rows[0][0]} to {rows[-1][0]}")
    for row in rows[-5:]:
        print("	".join(str(c) for c in row))
