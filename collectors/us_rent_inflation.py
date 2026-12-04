"""US Rent Inflation (monthly, annual %) - BLS CPI rent of primary residence, via FRED.

FRED series CUSR0000SEHA (seasonally adjusted index); the value is the change over 12 months.

Run directly: python -m collectors.us_rent_inflation
"""

from collectors.fred import annual_change, monthly

_SINCE = "1990-01-01"


def collect() -> list[tuple]:
    return annual_change(monthly("CUSR0000SEHA"), _SINCE)


if __name__ == "__main__":
    rows = collect()
    print(f"{len(rows)} rows, {rows[0][0]} to {rows[-1][0]}")
    for row in rows[-5:]:
        print("	".join(str(c) for c in row))
