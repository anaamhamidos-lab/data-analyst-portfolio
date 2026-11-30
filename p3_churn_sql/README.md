# P3: SQL Customer Churn Analysis (practice project, synthetic data)
Files: schema.sql, build_db.py (creates churn.db, 5,000 simulated subscribers), queries.sql (10 queries), results.md (outputs).
## Findings
- Churn is 45.4% overall. Basic plan churns 56.2%, Pro 35.8%, Business 20.2%.
- Customers from Ads churn most (51.0%), Referral least (41.3%).
- Churn rises with support tickets: 33.6% with none, 60.7% with 3, 64.4% with 5.
## Recommendations
1. Push Basic users to an annual or Pro upgrade offer in the first 60 days.
2. Cut spend on the Ads channel until retention improves, and shift budget to Referral.
3. Route 3+ ticket customers to a proactive success call (Q9 gives the active save-list).
