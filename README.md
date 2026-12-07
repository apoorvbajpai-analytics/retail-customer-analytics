# Retail Customer Analytics (Academic Case Study)

> Based on a fictional teaching case from my MBA coursework (GD Goenka University, Introduction to Business Analytics).
> The company name has been anonymised and the case text is not included. All calculations, charts and recommendations are my own.

## Problem

A regional grocery chain (48 stores, ~₹1,850 crore revenue) faces three issues:

- Sales growth of only 4%
- Marketing campaigns that the board called "broadly unprofitable"
- Fresh-produce spoilage at 7.1% of fresh sales against a 4% target

The head of data has one month to explain who the best customers are, whether offers can be targeted, and how to cut waste before the next Diwali season.

## What I did

- Calculated the break-even acceptance rate and the profit or loss of each past campaign
- Simulated a targeted campaign against the blanket campaign
- Compared segment response rates against break-even
- Identified data quality problems and defined cleaning rules
- Analysed ordered vs sold vs wasted stock for a sample store (tomatoes)
- Proposed customer segments, channels and a governance approach

## Key findings

| Finding | Result |
|---|---|
| Break-even acceptance rate | 13.33% (₹4 cost per contact ÷ ₹30 contribution per accepted offer) |
| Past 5 campaigns (sent to all 3,000 members) | All five lost money. Net **−₹23,460** |
| Segment response (latest campaign) | Only Couples (no children) at 14.0% beat break-even |
| Targeted scenario (900 members, 25% response, **assumed**) | **+₹3,150** vs actual −₹1,920 |
| Tomatoes at one store (6 weeks) | 2,480 kg ordered, 2,205 kg sold, 275 kg wasted (12.5% of sales). Stockouts in 2 of 6 weeks |

## KPI dashboard

![KPI dashboard](kpi_dashboard.png)

Open `index.html` in a browser to view the interactive version. If GitHub Pages is enabled, the live link is `https://apoorvbajpai-analytics.github.io/retail-customer-analytics/`.

## Charts

![Campaign P&L](campaign_pnl.png)
![Segments vs break-even](segment_vs_breakeven.png)
![Tomato ordered vs sold](tomato_ordered_vs_sold.png)

## Recommendations

1. **Stop blanket campaigns.** Send offers only to members whose predicted response is above the break-even rate.
2. **Redesign weak offers.** The monsoon offer (₹100 off above ₹1,500) was set above the typical basket for most households.
3. **Segment by behaviour.** Use different offers, channels and languages for bulk-buying joint families (WhatsApp and store), app-first couples and singles (app), and busy nuclear families (app and store).
4. **Pilot demand forecasting** in the highest-spoilage region. Include price changes, wedding and festival seasons and stockouts, since manager orders based on last week's sales miss these.
5. **Fix data at the source.** Add validation at the till for city, income and dates.
6. **Use household data responsibly.** Get clear consent, limit data to stated purposes, avoid collecting detailed data on children, and check that offers do not unfairly exclude lower-income customers (India's DPDP Act, 2023).
7. **Prove impact with a holdout group** that receives no offer, then compare net profit per contact.

## How to run

```bash
pip install pandas matplotlib
python campaign_analysis.py
```

## Limitations

- The analysis uses summary exhibits from the case, not the full 3,000-row dataset.
- The targeted scenario (900 members at 25%) is an assumption, not the output of a trained model.
- The company and all data are fictional and were prepared for teaching.

## Tools

Python (pandas, matplotlib)
