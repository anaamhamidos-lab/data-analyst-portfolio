DROP TABLE IF EXISTS customers; DROP TABLE IF EXISTS tickets; DROP TABLE IF EXISTS payments;
CREATE TABLE customers(customer_id INTEGER PRIMARY KEY, signup_date TEXT, plan TEXT, channel TEXT, country TEXT, churn_date TEXT);
CREATE TABLE tickets(ticket_id INTEGER PRIMARY KEY, customer_id INT, created_at TEXT, topic TEXT);
CREATE TABLE payments(payment_id INTEGER PRIMARY KEY, customer_id INT, paid_at TEXT, amount REAL);
