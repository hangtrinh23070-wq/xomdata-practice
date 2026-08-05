-- Xom Data · Employees paid above their department average
-- Problem: https://xomdata.com/practice/medium-subquery-110
-- Solved: 2026-08-05

WITH
  hahaha AS(
    SELECT
      e.full_name,
      d.dept_name,
      e.salary,
      round(avg(salary) OVER (
        PARTITION BY
          department_id
      , 0)) AS dept_avg_salary
    FROM
      departments d
      INNER JOIN employees e ON d.id = e.department_id
  )
  select full_name, dept_name, salary, dept_avg_salary, round((salary - dept_avg_salary) * 100.0/ dept_avg_salary, 2) as premium_pct
  from hahaha
  where salary > dept_avg_salary
  order by premium_pct desc, dept_name, full_name;
