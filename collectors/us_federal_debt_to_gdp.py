"""US Federal Debt to GDP (quarterly, %) - US Treasury and BEA via FRED.

FRED series GFDEGDQ188S: total public debt as a percentage of GDP.

Run directly: python -m collectors.us_federal_debt_to_gdp
"""

from collectors.fred import quarterly

_SINCE = "1990-01-01"


def collect() -> list[tuple]:
    return [(d, round(v, 1)) for d, v in quarterly("GFDEGDQ188S") if d >= _SINCE]


if __name__ == "__main__":
    rows = collect()
    print(f"{len(rows)} rows, {rows[0][0]} to {rows[-1][0]}")
    for row in rows[-5:]:
        print("	".join(str(c) for c in row))
