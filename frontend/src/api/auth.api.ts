import { api } from "./client";
import { LoginRequest, LoginResponse, User } from "../types/auth.types";

export async function loginUser(payload: LoginRequest): Promise<LoginResponse> {
  const response = await api.post<LoginResponse>("/auth/login", {
    email: payload.email,
    password: payload.password,
  });

  return response.data;
}

export async function getCurrentUser(): Promise<User> {
  const response = await api.get<User>("/auth/me");
  return response.data;
}