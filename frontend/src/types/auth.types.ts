export type UserRole = "user" | "department_staff" | "supervisor" | "admin";

export type User = {
  id: number;
  email: string;
  full_name?: string;
  role: UserRole;
};

export type LoginRequest = {
  email: string;
  password: string;
};

export type LoginResponse = {
  access_token: string;
  token_type: string;
};