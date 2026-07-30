-- Xom Data · Top 5 highest-paid employees
-- Problem: https://xomdata.com/practice/easy-limit-004
-- Solved: 2026-07-30

select full_name, salaries
from employees
ORDER BY salaries desc
limit 5;
