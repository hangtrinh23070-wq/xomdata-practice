-- Xom Data · Instructor teaching load
-- Problem: https://xomdata.com/practice/medium-join-029
-- Solved: 2026-08-04

SELECT
  l.full_name,
  l.academic_degree,
  count(s.id) AS subjects_taught,
  rank() OVER (
    ORDER BY
      count(s.id) DESC
  ) AS workload_rank,
  sum(count(s.id)) OVER (
    ORDER BY
      count(s.id) DESC ROWS BETWEEN UNBOUNDED PRECEDING
      AND CURRENT ROW
  ) AS cumulative_subjects
FROM
  lecturers l
  LEFT JOIN subjects s ON l.id = s.lecturer_id
GROUP BY
  l.full_name,
  l.academic_degree,
  l.id
ORDER BY
  workload_rank ASC,
  l.full_name ASC;
