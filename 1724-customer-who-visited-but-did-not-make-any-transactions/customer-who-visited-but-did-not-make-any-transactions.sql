SELECT v.customer_id, count(v.visit_id) as count_no_trans
FROM Visits v
Left JOIN Transactions t 
ON v.visit_id = t.visit_id
where transaction_id is NULL
Group by customer_id