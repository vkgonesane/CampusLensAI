import { api } from "./client";

export interface SignalActivity {
  id: number;
  signal_id: number;
  actor_id: number | null;
  action: string;
  from_status: string | null;
  to_status: string | null;
  note: string | null;
  metadata_json: any;
  created_at: string;
}

export async function getSignalActivity(
  signalId: number
): Promise<SignalActivity[]> {
  const response = await api.get<SignalActivity[]>(
    `/signals/${signalId}/activity`
  );

  return response.data;
}