import React, { createContext, useEffect, useState } from "react";
import { getCurrentUser, loginUser } from "../api/auth.api";
import { LoginRequest, User } from "../types/auth.types";
import { removeAccessToken, saveAccessToken } from "../utils/storage";

type AuthContextValue = {
  user: User | null;
  isLoading: boolean;
  isAuthenticated: boolean;
  login: (payload: LoginRequest) => Promise<void>;
  logout: () => Promise<void>;
};

export const AuthContext = createContext<AuthContextValue | undefined>(undefined);

export function AuthProvider({ children }: { children: React.ReactNode }) {
  const [user, setUser] = useState<User | null>(null);
  const [isLoading, setIsLoading] = useState(true);

  async function loadUser() {
    try {
      const currentUser = await getCurrentUser();
      setUser(currentUser);
    } catch {
      setUser(null);
    } finally {
      setIsLoading(false);
    }
  }

  async function login(payload: LoginRequest) {
    const response = await loginUser(payload);
    await saveAccessToken(response.access_token);
    const currentUser = await getCurrentUser();
    setUser(currentUser);
  }

  async function logout() {
    await removeAccessToken();
    setUser(null);
  }

  useEffect(() => {
    loadUser();
  }, []);

  return (
    <AuthContext.Provider
      value={{
        user,
        isLoading,
        isAuthenticated: Boolean(user),
        login,
        logout,
      }}
    >
      {children}
    </AuthContext.Provider>
  );
}