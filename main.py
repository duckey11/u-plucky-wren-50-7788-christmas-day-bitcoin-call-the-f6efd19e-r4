import os

ENTRY = (
    "BTC $47,700 on Dec 8, up 19% from the $40,800 low after nine straight "
    "weekly declines, 62% below the $126,198 ATH. The bounce is "
    "short-covering: open interest fell $20.03B to $14.49B from Dec 2 "
    "to Dec 7; funding negative Dec 5-6; 87% of liquidations in the last "
    "hour before 06:18 UTC Dec 7 were shorts. The test is ETF flows: US spot "
    "ETFs lost $1.799B, "
    "the second-largest weekly outflow ever; IBIT $1.54B; 34,600 BTC left "
    "reserves. Six straight outflow weeks total $7.8B; $35B unrealized ETF "
    "losses. Fed Dec 9: a 25bp hike to 4.00-4.25% is 97-99% priced; the risk "
    "is the 2027 dot plot. CPI Dec 10. Fear & Greed 6-8, RSI 24: "
    "capitulation, no spot bid. Call: Bitcoin closes Christmas Day 2026 "
    "at $50,000, $45,000-$54,000, confidence 50%. A daily close below "
    "$43,000 or above $55,000 proves it wrong."
)


def main():
    os.makedirs("/output", exist_ok=True)
    try:
        os.chmod("/output", 0o755)
    except OSError:
        pass
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        os.chmod("/output/entry.txt", 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
