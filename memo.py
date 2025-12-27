from datetime import datetime
from pathlib import Path


def prompt(label: str) -> str:
    return input(f"{label}: ").strip()


def prompt_int(label: str, min_v=1, max_v=10) -> int:
    while True:
        try:
            v = int(prompt(label))
            if min_v <= v <= max_v:
                return v
            print(f"Enter a number between {min_v} and {max_v}.")
        except ValueError:
            print("Enter a whole number.")


def prompt_float(label: str) -> float:
    while True:
        try:
            return float(prompt(label))
        except ValueError:
            print("Enter a number.")


def main():
    print("\n=== Investment Memo Generator ===\n")

    company = prompt("Company name")
    ticker = prompt("Ticker (or NA)")
    market = prompt("Market (NYSE/Nasdaq/Private/etc)")
    stage = prompt("Stage (compounder/turnaround/cyclical/etc)")
    horizon = prompt("Time horizon (years)")
    risk = prompt("Risk tolerance (low/medium/high)")

    # --- Quantitative Scorecard ---
    quality = prompt_int("Business quality (1-10)")
    moat = prompt_int("Moat strength (1-10)")
    management = prompt_int("Management quality (1-10)")
    valuation = prompt_int("Valuation attractiveness (1-10)")
    risk_score = prompt_int("Risk score (1-10, higher = riskier)")

    total_score = quality + moat + management + valuation - risk_score

    # --- Expected Value ---
    upside = prompt_float("Expected upside (%)")
    downside = prompt_float("Downside in bad case (%)")
    prob = prompt_float("Probability of success (0-1)")

    expected_value = (upside * prob) - (downside * (1 - prob))
    decision = "INVEST" if expected_value > 0 and total_score >= 25 else "PASS"

    print("\nWrite your investment thesis.")
    print("Type END on a new line to finish:\n")

    thesis_lines = []
    while True:
        line = input()
        if line.strip().upper() == "END":
            break
        thesis_lines.append(line)

    thesis = "\n".join(thesis_lines)

    memo = f"""# Investment Memo: {company} ({ticker})

## Quantitative Assessment
- Business Quality: {quality}/10
- Moat Strength: {moat}/10
- Management Quality: {management}/10
- Valuation: {valuation}/10
- Risk Score: {risk_score}/10

**Total Score:** {total_score}

## Decision
**Final Decision:** {decision}

## Expected Value Analysis
- Upside: {upside}%
- Downside: {downside}%
- Probability of Success: {prob}

**Expected Value:** {expected_value:.2f}%

## Context
- Date: {datetime.now().strftime('%Y-%m-%d')}
- Market: {market}
- Stage: {stage}
- Time Horizon: {horizon} years
- Risk Tolerance: {risk}

---

## Thesis
{thesis}

---

## Checklist
- [ ] Business model in one sentence
- [ ] Why this compounds
- [ ] Key risks
- [ ] What would break the thesis
- [ ] Valuation sanity check
"""

    output_dir = Path("output")
    output_dir.mkdir(exist_ok=True)

    safe_company = company.replace(" ", "_")
    safe_ticker = ticker.replace(" ", "_")
    filename = f"{safe_company}_{safe_ticker}_memo.md"
    filepath = output_dir / filename

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(memo)

    print(f"\nMemo saved to: {filepath.resolve()}")


if __name__ == "__main__":
    main()
