-- Xom Data · Students above the subject average
-- Problem: https://xomdata.com/practice/medium-subquery-028
-- Solved: 2026-08-12

WITH
  table_1 AS (
    SELECT
      st.full_name,
      s.subject_name,
      g.final_score,
      round(
        avg(final_score) OVER (
          PARTITION BY
            s.subject_name
        ),
        2
      ) AS subject_avg
    FROM
      students st
      INNER JOIN grades g ON g.student_id = st.id
      INNER JOIN subjects s ON s.id = g.subject_id
  )
SELECT
  full_name,
  subject_name,
  final_score,
  subject_avg,
  round(final_score - subject_avg, 2) AS diff_from_avg
FROM
  table_1
WHERE
  final_score > subject_avg
ORDER BY
  diff_from_avg DESC,
  subject_name,
  full_name;
