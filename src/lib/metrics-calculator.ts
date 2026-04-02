/**
 * Shared logic for the Experiment Portal Dashboard
 */

export interface ExperimentMetrics {
  dauLift: number;
  optOutRate: number;
  sentimentScore: number;
  activeTimeLift: number;
}

export function calculateSuccessScore(metrics: ExperimentMetrics): number {
  // Current PM weighting: 40% Sentiment, 60% Active Time
  // Sentiment is derived from (1 - optOutRate)
  const SENTIMENT_WEIGHT = 0.4;
  const TIME_WEIGHT = 0.6;
  
  return (metrics.sentimentScore * SENTIMENT_WEIGHT) + (metrics.activeTimeLift * TIME_WEIGHT);
}

export function getCohortStatus(score: number): 'green' | 'yellow' | 'red' {
  if (score > 0.05) return 'green';
  if (score > 0) return 'yellow';
  return 'red';
}