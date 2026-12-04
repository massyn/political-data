"""US Underemployment Rate (monthly, %) - BLS U-6, seasonally adjusted, via FRED.

FRED series U6RATE: unemployed, marginally attached and involuntary part-time workers as a share of the labour force plus marginally attached.

Run directly: python -m collectors.us_underemployment_rate
"""

from collectors.fred import monthly

_SINCE = "1990-01-01"


def collect() -> list[tuple]:
    return [(d, round(v, 1)) for d, v in monthly("U6RATE") if d >= _SINCE]


if __name__ == "__main__":
    rows = collect()
    print(f"{len(rows)} rows, {rows[0][0]} to {rows[-1][0]}")
    for row in rows[-5:]:
        print("	".join(str(c) for c in row))
