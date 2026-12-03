import { api } from "./client";
import { CampusSignal } from "../types/signal.types";

export type ReopenSignalRequest = {
  reason: string;
};

export async function reopenSignal(
  signalId: number,
  payload: ReopenSignalRequest
): Promise<CampusSignal> {
  const response = await api.post<CampusSignal>(
    `/signals/${signalId}/reopen`,
    payload
  );

  return response.data;
}