CREATE TABLE helpdesk_tickets (
ticket_id INT PRIMARY KEY,
employee VARCHAR(50),
department VARCHAR(30),
category VARCHAR(30),
priority VARCHAR(20),
status VARCHAR(20),
resolution_hours INT,
sla_hours INT
);

SELECT COUNT(*) AS total_tickets
FROM helpdesk_tickets;

SELECT COUNT(*) AS open_tickets
FROM helpdesk_tickets
WHERE status='Open';

SELECT COUNT(*) AS closed_tickets
FROM helpdesk_tickets
WHERE status='Closed';

SELECT department,
COUNT(*) AS ticket_count
FROM helpdesk_tickets
GROUP BY department;

SELECT category,
COUNT(*) AS ticket_count
FROM helpdesk_tickets
GROUP BY category;

SELECT AVG(resolution_hours)
AS average_resolution
FROM helpdesk_tickets
WHERE status='Closed';

SELECT ticket_id
FROM helpdesk_tickets
WHERE resolution_hours > sla_hours;

SELECT *
FROM helpdesk_tickets
WHERE priority='Critical';

SELECT department,
COUNT(*) AS ticket_count,
DENSE_RANK() OVER
(ORDER BY COUNT(*) DESC)
AS dept_rank
FROM helpdesk_tickets
GROUP BY department;