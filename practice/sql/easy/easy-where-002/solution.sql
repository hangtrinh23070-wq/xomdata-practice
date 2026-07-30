-- Xom Data · High-priced products
-- Problem: https://xomdata.com/practice/easy-where-002
-- Solved: 2026-07-30

select name, price 
from products
where price > 500_000
order by price desc;
