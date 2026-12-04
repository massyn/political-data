"""US Prime-Age Employment Ratio (monthly, %) - BLS, aged 25-54, seasonally adjusted, via FRED.

FRED series LNS12300060.

Run directly: python -m collectors.us_prime_age_employment_ratio
"""

from collectors.fred import monthly

_SINCE = "1990-01-01"


def collect() -> list[tuple]:
    return [(d, round(v, 1)) for d, v in monthly("LNS12300060") if d >= _SINCE]


if __name__ == "__main__":
    rows = collect()
    print(f"{len(rows)} rows, {rows[0][0]} to {rows[-1][0]}")
    for row in rows[-5:]:
        print("	".join(str(c) for c in row))
