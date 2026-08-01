-- Xom Data · Classify student academic performance
-- Problem: https://xomdata.com/practice/medium-case-124
-- Solved: 2026-08-01

select full_name, student_code, round(avg(final_score), 2) as avg_score, 
case when avg(final_score) >= 9 then 'Excellent'
when avg(final_score) >= 8 then 'Good'
when avg(final_score) >= 7 then 'Fair'
when avg(final_score) >= 5 then 'Average'
else 'Poor' end as grade,
dense_rank() over(order by avg(final_score) desc) as class_rank
from students st
inner join scores sc on st.id = sc.student_id
group by sc.student_id, st.full_name, st.student_code
order by avg(final_score) desc, st.id
limit 20;
