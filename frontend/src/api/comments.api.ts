import { api } from "./client";

export type SignalComment = {
  id: number;
  signal_id: number;
  author_id: number;
  comment: string;
  created_at: string;
};

export type CreateCommentRequest = {
  comment: string;
};

export async function getSignalComments(
  signalId: number
): Promise<SignalComment[]> {
  const response = await api.get<SignalComment[]>(
    `/signals/${signalId}/comments`
  );

  return response.data;
}

export async function createSignalComment(
  signalId: number,
  payload: CreateCommentRequest
): Promise<SignalComment> {
  const response = await api.post<SignalComment>(
    `/signals/${signalId}/comments`,
    payload
  );

  return response.data;
}