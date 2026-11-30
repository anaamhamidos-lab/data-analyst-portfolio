-- Q1 Overall churn rate
SELECT COUNT(*) AS customers, SUM(churn_date IS NOT NULL) AS churned, ROUND(100.0*SUM(churn_date IS NOT NULL)/COUNT(*),1) AS churn_pct FROM customers;
-- Q2 Churn by plan
SELECT plan, COUNT(*) AS customers, ROUND(100.0*SUM(churn_date IS NOT NULL)/COUNT(*),1) AS churn_pct FROM customers GROUP BY plan ORDER BY churn_pct DESC;
-- Q3 Churn by acquisition channel
SELECT channel, COUNT(*) AS customers, ROUND(100.0*SUM(churn_date IS NOT NULL)/COUNT(*),1) AS churn_pct FROM customers GROUP BY channel ORDER BY churn_pct DESC;
-- Q4 Churn by number of support tickets (JOIN + CTE)
WITH t AS (SELECT customer_id, COUNT(*) AS n FROM tickets GROUP BY customer_id)
SELECT COALESCE(t.n,0) AS tickets, COUNT(*) AS customers, ROUND(100.0*SUM(c.churn_date IS NOT NULL)/COUNT(*),1) AS churn_pct FROM customers c LEFT JOIN t ON t.customer_id=c.customer_id GROUP BY 1 ORDER BY 1;
-- Q5 Monthly churned customers and running total (window function)
SELECT m, churned, SUM(churned) OVER (ORDER BY m) AS running_total FROM (SELECT substr(churn_date,1,7) AS m, COUNT(*) AS churned FROM customers WHERE churn_date IS NOT NULL GROUP BY 1) ORDER BY m LIMIT 12;
-- Q6 Revenue lost per month from churned customers (monthly plan price)
SELECT substr(churn_date,1,7) AS m, SUM(CASE plan WHEN 'Basic' THEN 9 WHEN 'Pro' THEN 29 ELSE 79 END) AS monthly_revenue_lost FROM customers WHERE churn_date IS NOT NULL GROUP BY 1 ORDER BY m DESC LIMIT 6;
-- Q7 Average lifetime in days of churned customers by plan
SELECT plan, ROUND(AVG(julianday(churn_date)-julianday(signup_date))) AS avg_days FROM customers WHERE churn_date IS NOT NULL GROUP BY plan;
-- Q8 Rank channels within each plan by churn (window RANK)
SELECT plan, channel, churn_pct, RANK() OVER (PARTITION BY plan ORDER BY churn_pct DESC) AS worst_rank FROM (SELECT plan, channel, ROUND(100.0*SUM(churn_date IS NOT NULL)/COUNT(*),1) AS churn_pct FROM customers GROUP BY plan, channel) ORDER BY plan, worst_rank;
-- Q9 Customers with 3+ tickets who are still active (subquery) = save-list
SELECT c.customer_id, c.plan, c.channel, (SELECT COUNT(*) FROM tickets t WHERE t.customer_id=c.customer_id) AS tickets FROM customers c WHERE c.churn_date IS NULL AND (SELECT COUNT(*) FROM tickets t WHERE t.customer_id=c.customer_id)>=3 ORDER BY tickets DESC, c.customer_id LIMIT 10;
-- Q10 Total revenue collected per plan and share
SELECT c.plan, ROUND(SUM(p.amount)) AS revenue, ROUND(100.0*SUM(p.amount)/(SELECT SUM(amount) FROM payments),1) AS share_pct FROM payments p JOIN customers c USING(customer_id) GROUP BY c.plan ORDER BY revenue DESC;
