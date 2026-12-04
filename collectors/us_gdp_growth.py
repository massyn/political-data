"""US GDP Growth (quarterly, annualised %) - BEA real GDP, via FRED.

FRED series A191RL1Q225SBEA: percent change from the preceding quarter at a seasonally adjusted annual rate.

Run directly: python -m collectors.us_gdp_growth
"""

from collectors.fred import quarterly

_SINCE = "1990-01-01"


def collect() -> list[tuple]:
    return [(d, round(v, 1)) for d, v in quarterly("A191RL1Q225SBEA") if d >= _SINCE]


if __name__ == "__main__":
    rows = collect()
    print(f"{len(rows)} rows, {rows[0][0]} to {rows[-1][0]}")
    for row in rows[-5:]:
        print("	".join(str(c) for c in row))
