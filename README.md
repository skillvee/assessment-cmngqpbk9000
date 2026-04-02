# Reels Experiment Portal

Welcome to the Reels Product Analytics team! This internal tool is used to monitor, analyze, and report on growth experiments within the Reels ecosystem. 

## Quick Setup

1. **Environment**: Copy the example env file:
   bash
   cp .env.example .env
   
2. **Install Dependencies**:
   bash
   npm install
   
3. **Run Dashboard (Local)**:
   bash
   npm run dev
   
4. **Analysis Environment**: Most of our deep-dive work happens in the `analysis/` directory using Python. Ensure you have the internal Meta-Python-Suite installed.

## Project Structure

- `analysis/`: Python scripts and Jupyter notebooks for ad-hoc experiment evaluation.
- `sql/`: Production-ready Presto/Spark SQL queries for data extraction.
- `docs/`: Documentation on our metrics, philosophy, and known data issues.
- `src/lib/`: Shared TypeScript logic for the experiment dashboard.

## Your Team

- **Elena Rodriguez** (EM): Strategic lead. Ask her about our 'Quality DAU' framework and how we prioritize long-term retention over short-term growth.
- **Arjun Mehta** (PM): Lead for Reels Engagement. He defines the success metrics (Sentiment vs. Active Time) for notifications.
- **Chloe Dubois** (Sr. Data Engineer): Infrastructure and logging. Talk to her if you see anomalies in the `dim_notification_events` or `dim_user_metadata` tables.

## Ongoing Task

We are currently evaluating the **Reels Catch-up** notification experiment (Exp ID: `reels_v4_catchup`). Please refer to **GitHub Issue #3** for the primary task. You'll need to synthesize data from our SQL queries and Python models to provide a rollout recommendation.

## Useful Commands

- `npm run dev`: Start the web-based experiment viewer.
- `npm run test`: Run TS unit tests for the metrics engine.
- `python3 -m pytest analysis/`: Run Python tests for the analysis pipeline.

--- 
*Confidential - Meta Internal Use Only*