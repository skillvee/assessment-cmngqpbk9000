-- SQL to extract Reels Catch-up performance metrics
-- TODO: Apply fix for Android logging bug (see docs/incidents/2023-10-24-android-logging-bug.md)
-- See Issue #3 for context on 18-24 cohort

SELECT 
    u.age_cohort,
    u.platform,
    e.experiment_group,
    COUNT(DISTINCT e.user_id) as total_users,
    SUM(CASE WHEN e.event_type = 'notification_sent' THEN 1 ELSE 0 END) as sent_count,
    SUM(CASE WHEN e.event_type = 'notification_open' THEN 1 ELSE 0 END) as open_count,
    SUM(CASE WHEN e.event_type = 'push_disable' THEN 1 ELSE 0 END) as opt_out_count -- Needs correction for Android v12.4
FROM 
    dim_notification_events e
JOIN 
    dim_user_metadata u ON e.user_id = u.user_id
WHERE 
    e.experiment_id = 'reels_v4_catchup'
    AND e.ds BETWEEN '2023-10-17' AND '2023-10-24'
GROUP BY 1, 2, 3;