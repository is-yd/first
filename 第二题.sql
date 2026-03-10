SELECT 
    COUNT(DISTINCT user_id) AS user_count
FROM 
    event_log
WHERE 
    event_timestamp >= UNIX_TIMESTAMP('2020-09-01 00:00:00')
    AND event_timestamp < UNIX_TIMESTAMP('2020-10-01 00:00:00')
GROUP BY 
    user_id
HAVING 
    COUNT(*) >= 1000 AND COUNT(*) < 2000;