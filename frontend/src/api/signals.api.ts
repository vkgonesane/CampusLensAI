import { api } from "./client";
import { CampusSignal, CreateSignalRequest } from "../types/signal.types";

export type SignalsListResponse = {
  total: number;
  page: number;
  per_page: number;
  results: CampusSignal[];
};

export async function getSignals(): Promise<SignalsListResponse> {
  const response = await api.get<SignalsListResponse>("/signals");
  return response.data;
}

export async function getSignalById(id: number): Promise<CampusSignal> {
  const response = await api.get<CampusSignal>(`/signals/${id}`);
  return response.data;
}

export async function createSignal(payload: CreateSignalRequest): Promise<CampusSignal> {
  const response = await api.post<CampusSignal>("/signals", payload);
  return response.data;
}