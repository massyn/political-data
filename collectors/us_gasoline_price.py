"""US Gasoline Price (monthly average, US$ per gallon) - US EIA via FRED.

FRED series GASREGW: weekly US regular all-formulations retail price, averaged by month.

Run directly: python -m collectors.us_gasoline_price
"""

from collectors.fred import monthly_mean

_SINCE = "1990-01-01"


def collect() -> list[tuple]:
    return [(d, round(v, 3)) for d, v in monthly_mean("GASREGW") if d >= _SINCE]


if __name__ == "__main__":
    rows = collect()
    print(f"{len(rows)} rows, {rows[0][0]} to {rows[-1][0]}")
    for row in rows[-5:]:
        print("	".join(str(c) for c in row))
