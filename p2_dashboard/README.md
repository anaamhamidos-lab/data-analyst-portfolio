# P2: Power BI-style Sales Dashboard (practice project, synthetic data)
`sales_dashboard.png` is a one-page dashboard layout (4 KPI cards, monthly trend, category, country, category x quarter heatmap). It is built in Python/Matplotlib from the P1 dataset so it can be reproduced from code. It is NOT a .pbix file. To make the Power BI version: import `../p1_ecommerce/orders_clean.csv`, create the same 4 cards and 4 visuals, add slicers for country and category.
## Insights
- Revenue peaks in Q4 (Nov-Dec) across every category.
- Electronics leads revenue; US is the largest market.
- Suggested slicers: country, category, month, so a manager can drill into any dip.
