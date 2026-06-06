import { api } from "./client";
import { CampusSignal, CreateSignalRequest } from "../types/signal.types";

export async function getSignals(): Promise<CampusSignal[]> {
  const response = await api.get<CampusSignal[]>("/signals");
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