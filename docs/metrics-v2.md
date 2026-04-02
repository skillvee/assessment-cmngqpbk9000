# Product Analytics: Quality DAU Framework

At Meta, we don't just optimize for raw Daily Active Users (DAU). We focus on **Quality DAU (qDAU)**.

## Key Components

1. **Retention Proxy**: Measured as the probability of a user returning within 7 days after a specific interaction.
2. **Sentiment Weighting**: We currently weight 'User Sentiment' (lack of negative actions) at 40% and 'Active Time' at 60%.
3. **Negative Actions**:
   - Push notification disables (the most severe)
   - 'Show less' feedback
   - App uninstalls

## Reels Catch-up Intent
The goal of this specific notification is to re-engage 'dormant' users. However, if we drive a 2% lift in DAU but see a significant spike in 'notification_opt_out', the net impact on qDAU might be negative over a 365-day horizon.