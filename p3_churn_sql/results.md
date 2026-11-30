# Results (synthetic data, practice project)

## Q1 Overall churn rate
```sql
SELECT COUNT(*) AS customers, SUM(churn_date IS NOT NULL) AS churned, ROUND(100.0*SUM(churn_date IS NOT NULL)/COUNT(*),1) AS churn_pct FROM customers;
```
| customers | churned | churn_pct |
|---|---|---|
| 5000 | 2268 | 45.4 |

## Q2 Churn by plan
```sql
SELECT plan, COUNT(*) AS customers, ROUND(100.0*SUM(churn_date IS NOT NULL)/COUNT(*),1) AS churn_pct FROM customers GROUP BY plan ORDER BY churn_pct DESC;
```
| plan | customers | churn_pct |
|---|---|---|
| Basic | 2788 | 56.2 |
| Pro | 1632 | 35.8 |
| Business | 580 | 20.2 |

## Q3 Churn by acquisition channel
```sql
SELECT channel, COUNT(*) AS customers, ROUND(100.0*SUM(churn_date IS NOT NULL)/COUNT(*),1) AS churn_pct FROM customers GROUP BY channel ORDER BY churn_pct DESC;
```
| channel | customers | churn_pct |
|---|---|---|
| Ads | 1242 | 51.0 |
| Email | 1279 | 45.1 |
| Organic | 1271 | 44.0 |
| Referral | 1208 | 41.3 |

## Q4 Churn by number of support tickets (JOIN + CTE)
```sql
WITH t AS (SELECT customer_id, COUNT(*) AS n FROM tickets GROUP BY customer_id)
SELECT COALESCE(t.n,0) AS tickets, COUNT(*) AS customers, ROUND(100.0*SUM(c.churn_date IS NOT NULL)/COUNT(*),1) AS churn_pct FROM customers c LEFT JOIN t ON t.customer_id=c.customer_id GROUP BY 1 ORDER BY 1;
```
| tickets | customers | churn_pct |
|---|---|---|
| 0 | 2000 | 33.6 |
| 1 | 1273 | 46.7 |
| 2 | 732 | 52.3 |
| 3 | 590 | 60.7 |
| 5 | 405 | 64.4 |

## Q5 Monthly churned customers and running total (window function)
```sql
SELECT m, churned, SUM(churned) OVER (ORDER BY m) AS running_total FROM (SELECT substr(churn_date,1,7) AS m, COUNT(*) AS churned FROM customers WHERE churn_date IS NOT NULL GROUP BY 1) ORDER BY m LIMIT 12;
```
| m | churned | running_total |
|---|---|---|
| 2024-02 | 16 | 16 |
| 2024-03 | 23 | 39 |
| 2024-04 | 30 | 69 |
| 2024-05 | 56 | 125 |
| 2024-06 | 62 | 187 |
| 2024-07 | 76 | 263 |
| 2024-08 | 73 | 336 |
| 2024-09 | 93 | 429 |
| 2024-10 | 98 | 527 |
| 2024-11 | 93 | 620 |
| 2024-12 | 101 | 721 |
| 2025-01 | 113 | 834 |

## Q6 Revenue lost per month from churned customers (monthly plan price)
```sql
SELECT substr(churn_date,1,7) AS m, SUM(CASE plan WHEN 'Basic' THEN 9 WHEN 'Pro' THEN 29 ELSE 79 END) AS monthly_revenue_lost FROM customers WHERE churn_date IS NOT NULL GROUP BY 1 ORDER BY m DESC LIMIT 6;
```
| m | monthly_revenue_lost |
|---|---|
| 2025-11 | 2561 |
| 2025-10 | 2687 |
| 2025-09 | 2544 |
| 2025-08 | 2996 |
| 2025-07 | 2914 |
| 2025-06 | 2470 |

## Q7 Average lifetime in days of churned customers by plan
```sql
SELECT plan, ROUND(AVG(julianday(churn_date)-julianday(signup_date))) AS avg_days FROM customers WHERE churn_date IS NOT NULL GROUP BY plan;
```
| plan | avg_days |
|---|---|
| Basic | 186.0 |
| Business | 225.0 |
| Pro | 215.0 |

## Q8 Rank channels within each plan by churn (window RANK)
```sql
SELECT plan, channel, churn_pct, RANK() OVER (PARTITION BY plan ORDER BY churn_pct DESC) AS worst_rank FROM (SELECT plan, channel, ROUND(100.0*SUM(churn_date IS NOT NULL)/COUNT(*),1) AS churn_pct FROM customers GROUP BY plan, channel) ORDER BY plan, worst_rank;
```
| plan | channel | churn_pct | worst_rank |
|---|---|---|---|
| Basic | Ads | 61.8 | 1 |
| Basic | Organic | 55.2 | 2 |
| Basic | Email | 55.0 | 3 |
| Basic | Referral | 52.5 | 4 |
| Business | Ads | 27.4 | 1 |
| Business | Email | 19.3 | 2 |
| Business | Organic | 17.4 | 3 |
| Business | Referral | 15.5 | 4 |
| Pro | Ads | 41.4 | 1 |
| Pro | Email | 37.2 | 2 |
| Pro | Organic | 33.1 | 3 |
| Pro | Referral | 32.0 | 4 |

## Q9 Customers with 3+ tickets who are still active (subquery) = save-list
```sql
SELECT c.customer_id, c.plan, c.channel, (SELECT COUNT(*) FROM tickets t WHERE t.customer_id=c.customer_id) AS tickets FROM customers c WHERE c.churn_date IS NULL AND (SELECT COUNT(*) FROM tickets t WHERE t.customer_id=c.customer_id)>=3 ORDER BY tickets DESC, c.customer_id LIMIT 10;
```
| customer_id | plan | channel | tickets |
|---|---|---|---|
| 66 | Business | Referral | 5 |
| 73 | Basic | Email | 5 |
| 92 | Business | Organic | 5 |
| 109 | Pro | Email | 5 |
| 110 | Pro | Email | 5 |
| 168 | Business | Organic | 5 |
| 181 | Basic | Referral | 5 |
| 183 | Pro | Organic | 5 |
| 210 | Basic | Ads | 5 |
| 239 | Pro | Email | 5 |

## Q10 Total revenue collected per plan and share
```sql
SELECT c.plan, ROUND(SUM(p.amount)) AS revenue, ROUND(100.0*SUM(p.amount)/(SELECT SUM(amount) FROM payments),1) AS share_pct FROM payments p JOIN customers c USING(customer_id) GROUP BY c.plan ORDER BY revenue DESC;
```
| plan | revenue | share_pct |
|---|---|---|
| Business | 545021.0 | 42.9 |
| Pro | 509501.0 | 40.1 |
| Basic | 214947.0 | 16.9 |
