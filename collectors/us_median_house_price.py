"""US Median House Price (quarterly, US$) - US Census Bureau and HUD via FRED.

FRED series MSPUS: median sales price of houses sold for the United States.

Run directly: python -m collectors.us_median_house_price
"""

from collectors.fred import quarterly

_SINCE = "1990-01-01"


def collect() -> list[tuple]:
    return [(d, round(v)) for d, v in quarterly("MSPUS") if d >= _SINCE]


if __name__ == "__main__":
    rows = collect()
    print(f"{len(rows)} rows, {rows[0][0]} to {rows[-1][0]}")
    for row in rows[-5:]:
        print("	".join(str(c) for c in row))
