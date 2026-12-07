"""
Retail Customer Analytics - Campaign profitability & waste analysis
Academic case study (fictional company and data). Inputs are summary figures from the case exhibits.
Run: python analysis/campaign_analysis.py
"""
import os
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "charts")
os.makedirs(OUT, exist_ok=True)

COST_PER_CONTACT = 4      # Rs
CONTRIBUTION = 30         # Rs per accepted offer
MEMBERS = 3000

# ---------- 1. Break-even ----------
breakeven = COST_PER_CONTACT / CONTRIBUTION
print(f"Break-even acceptance rate: {breakeven:.2%}")

# ---------- 2. Campaign P&L ----------
campaigns = pd.DataFrame({
    "Campaign": ["Diwali 2024", "Holi 2025", "Monsoon 2025", "Diwali 2025", "Republic Day 2026"],
    "Accepted": [372, 123, 69, 318, 336],
})
campaigns["Rate_%"] = campaigns["Accepted"] / MEMBERS * 100
campaigns["Cost"] = MEMBERS * COST_PER_CONTACT
campaigns["Contribution"] = campaigns["Accepted"] * CONTRIBUTION
campaigns["Profit"] = campaigns["Contribution"] - campaigns["Cost"]
print(campaigns.to_string(index=False))
print("Total profit/loss:", campaigns["Profit"].sum())

# ---------- 3. Targeted scenario (ASSUMPTION: 900 members, 25% response) ----------
targeted_n, targeted_rate = 900, 0.25
targeted_profit = targeted_n * targeted_rate * CONTRIBUTION - targeted_n * COST_PER_CONTACT
actual_rday = campaigns.loc[campaigns["Campaign"] == "Republic Day 2026", "Profit"].iloc[0]
print(f"Targeted scenario profit: {targeted_profit:,.0f} vs actual {actual_rday:,.0f}")

# ---------- 4. Segment response vs break-even ----------
seg = pd.DataFrame({
    "Segment": ["Nuclear", "Joint", "Couple", "Single"],
    "Response_%": [12.8, 7.9, 14.0, 8.6],
})

# ---------- 5. Surat tomato waste ----------
tom = pd.DataFrame({
    "Week": [1, 2, 3, 4, 5, 6],
    "Ordered": [420, 400, 430, 380, 400, 450],
    "Sold": [365, 400, 330, 350, 400, 360],
})
tom["Wasted"] = tom["Ordered"] - tom["Sold"]
print(f"Ordered {tom.Ordered.sum()} kg, sold {tom.Sold.sum()} kg, wasted {tom.Wasted.sum()} kg "
      f"-> {tom.Wasted.sum()/tom.Sold.sum():.1%} of sales")

# ---------- Charts ----------
plt.rcParams.update({"font.size": 11, "axes.spines.top": False, "axes.spines.right": False})

# Chart 1: campaign profit
fig, ax = plt.subplots(figsize=(8, 4.5))
ax.bar(campaigns["Campaign"], campaigns["Profit"], color="#c0392b")
for i, v in enumerate(campaigns["Profit"]):
    ax.text(i, v - 400, f"Rs {v:,.0f}", ha="center", va="top", fontsize=9)
ax.axhline(0, color="black", linewidth=0.8)
ax.set_ylabel("Profit / loss (Rs)")
ax.set_title("Every past campaign lost money (blanket send to 3,000 members)")
ax.set_ylim(campaigns["Profit"].min() - 2500, 1500)
plt.xticks(rotation=15)
plt.tight_layout()
plt.savefig(os.path.join(OUT, "campaign_pnl.png"), dpi=150)
plt.close()

# Chart 2: segment response vs break-even
fig, ax = plt.subplots(figsize=(8, 4.5))
colors = ["#27ae60" if r >= breakeven * 100 else "#c0392b" for r in seg["Response_%"]]
ax.bar(seg["Segment"], seg["Response_%"], color=colors)
ax.axhline(breakeven * 100, color="black", linestyle="--")
ax.text(3.45, breakeven * 100 + 0.3, f"Break-even {breakeven:.1%}", ha="right")
for i, v in enumerate(seg["Response_%"]):
    ax.text(i, v + 0.3, f"{v}%", ha="center")
ax.set_ylabel("Republic Day 2026 acceptance (%)")
ax.set_title("Only Couples (no children) beat break-even")
plt.tight_layout()
plt.savefig(os.path.join(OUT, "segment_vs_breakeven.png"), dpi=150)
plt.close()

# Chart 3: tomato ordered vs sold
fig, ax = plt.subplots(figsize=(8, 4.5))
ax.plot(tom["Week"], tom["Ordered"], marker="o", label="Ordered")
ax.plot(tom["Week"], tom["Sold"], marker="o", label="Sold")
for w in (2, 5):
    ax.annotate("Stockout", (w, 400), textcoords="offset points", xytext=(0, 12), ha="center")
ax.set_xlabel("Week")
ax.set_ylabel("Kg")
ax.set_title("Surat tomatoes: overstock in some weeks, stockouts in others")
ax.legend()
plt.tight_layout()
plt.savefig(os.path.join(OUT, "tomato_ordered_vs_sold.png"), dpi=150)
plt.close()
print("Charts saved.")
