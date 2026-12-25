#!/usr/bin/env python3
"""Fixed-rate loan amortization payment, total interest, and payoff schedule."""
import argparse, json

def amortize(principal: float, apr_pct: float, years: int) -> dict:
    n = years * 12
    r = (apr_pct / 100.0) / 12.0
    if r == 0:
        pmt = principal / n
    else:
        pmt = principal * (r * (1 + r) ** n) / ((1 + r) ** n - 1)
    bal = principal
    tot_int = 0.0
    yr_summary = []
    for m in range(1, n + 1):
        interest = bal * r
        princ = pmt - interest
        bal = max(0.0, bal - princ)
        tot_int += interest
        if m % 12 == 0 and len(yr_summary) < 5:
            yr_summary.append({"year": m // 12, "remaining_balance": round(bal, 2), "cum_interest": round(tot_int, 2)})
    return {"principal": principal, "apr_pct": apr_pct, "years": years, "monthly_payment": round(pmt, 2), "total_interest": round(tot_int, 2), "first_5_years": yr_summary}

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--principal", type=float, default=300000)
    ap.add_argument("--apr", type=float, default=6.5)
    ap.add_argument("--years", type=int, default=30)
    a = ap.parse_args()
    print(json.dumps(amortize(a.principal, a.apr, a.years), indent=2))
