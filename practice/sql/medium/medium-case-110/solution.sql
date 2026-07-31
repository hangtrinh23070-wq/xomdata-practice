-- Xom Data · Classify products by sales velocity
-- Problem: https://xomdata.com/practice/medium-case-110
-- Solved: 2026-07-31

select name, categories, total_sold, classification, rank_in_cat, round(total_sold * 100 / cat_total, 2) as pct_of_cat_total
from (select name, categories, sum(quantity) as total_sold,
case when sum(quantity) >= 100 then 'Best Seller'
when sum(quantity) >= 50 then 'Average'
else 'Slow Mover'
end as classification, 
dense_rank() over(partition by categories order by sum(quantity) desc) as rank_in_cat, 
sum(sum(quantity)) over(PARTITION BY categories) as cat_total 
from products p
inner join transactions t on p.id = t.product_id
group by name, categories) as order_1
order by categories, rank_in_cat, name;
