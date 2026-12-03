import { api } from "./client";

export type AnalyticsOverview = {
  total_signals: number;
  open_signals: number;
  closed_signals: number;
  reopened_signals: number;
  high_priority_signals: number;
};

export async function getAnalyticsOverview(): Promise<AnalyticsOverview> {
  const response = await api.get<AnalyticsOverview>("/analytics/overview");
  return response.data;
}