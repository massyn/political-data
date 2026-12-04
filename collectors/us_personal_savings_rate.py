"""US Personal Savings Rate (monthly, %) - BEA via FRED.

FRED series PSAVERT: personal saving as a percentage of disposable personal income.

Run directly: python -m collectors.us_personal_savings_rate
"""

from collectors.fred import monthly

_SINCE = "1990-01-01"


def collect() -> list[tuple]:
    return [(d, round(v, 1)) for d, v in monthly("PSAVERT") if d >= _SINCE]


if __name__ == "__main__":
    rows = collect()
    print(f"{len(rows)} rows, {rows[0][0]} to {rows[-1][0]}")
    for row in rows[-5:]:
        print("	".join(str(c) for c in row))
