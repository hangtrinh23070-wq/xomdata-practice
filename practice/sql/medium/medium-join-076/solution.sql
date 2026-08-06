-- Xom Data · Showtime count and average ticket price per film
-- Problem: https://xomdata.com/practice/medium-join-076
-- Solved: 2026-08-06

WITH
  table_1 AS (
    SELECT
      m.movie_name,
      m.genres, -- ✅ Thêm m. để chỉ rõ lấy từ bảng movies
      COUNT(*) AS showtime_count,
      ROUND(AVG(s.ticket_price), 0) AS avg_ticket_price, -- ✅ Cũng nên ghi rõ s.ticket_price để chắc chắn
      DENSE_RANK() OVER (
        PARTITION BY m.genres -- ✅ Ghi rõ m.genres
        ORDER BY ROUND(AVG(s.ticket_price), 0) DESC
      ) AS rank_in_genre
    FROM movies m
    INNER JOIN showtimes s ON m.id = s.movie_id
    GROUP BY m.movie_name, m.genres -- ✅ GROUP BY cũng ghi rõ tiền tố
  ),
  table_2 AS (
    SELECT
      genres,
      movie_name AS top_movie_in_genre
    FROM table_1
    WHERE rank_in_genre = 1
  )
SELECT
  t1.movie_name,
  t1.genres,
  t1.showtime_count,
  t1.avg_ticket_price,
  t1.rank_in_genre,
  t2.top_movie_in_genre
FROM table_1 t1
INNER JOIN table_2 t2 ON t1.genres = t2.genres
ORDER BY
  t1.genres ASC,
  t1.rank_in_genre ASC,
  t1.movie_name ASC;
