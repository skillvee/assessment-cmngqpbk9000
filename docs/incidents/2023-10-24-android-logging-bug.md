# Data Incident: Android v12.4 Double Counting

**Date**: 2023-10-24
**Status**: Active
**Reporter**: Chloe Dubois

## Summary
A bug in the Android client (version 12.4.x) is causing `dim_notification_events` to record two 'opt_out' events every time a user disables notifications through the system settings. 

## Impact
- **Affected Segment**: Android users on v12.4.
- **Metric Skew**: Opt-out rates for this segment appear ~20-25% higher than reality.
- **Workaround**: When querying `dim_notification_events`, you MUST join with `dim_user_metadata` and apply a correction factor for `app_version = '12.4'`. Alternatively, use `COUNT(DISTINCT event_id)` if available, though `event_id` is currently null for 10% of these rows.