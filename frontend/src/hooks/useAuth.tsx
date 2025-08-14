import React, { useState, useEffect, createContext, useContext } from 'react';
import { User, LoginCredentials, RegisterData } from '../types';
import { apiService } from '../services/api';

interface AuthContextType {
  user: User | null;
  loading: boolean;
  login: (credentials: LoginCredentials) => Promise<{ success: boolean; error?: string }>;
  register: (data: RegisterData) => Promise<{ success: boolean; error?: string }>;
  logout: () => void;
  isAuthenticated: boolean;
}

const AuthContext = createContext<AuthContextType | undefined>(undefined);

export const useAuth = () => {
  const context = useContext(AuthContext);
  if (context === undefined) {
    throw new Error('useAuth must be used within an AuthProvider');
  }
  return context;
};

export const AuthProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [user, setUser] = useState<User | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    // Check if user is already logged in
    const token = localStorage.getItem('token');
    if (token) {
      // Validate token with backend
      validateToken(token);
    } else {
      setLoading(false);
    }
  }, []);

  const validateToken = async (token: string) => {
    try {
      const response = await apiService.get<User>('/api/v1/auth/me');
      if (response.success && response.data) {
        setUser(response.data);
      } else {
        // Invalid token, remove it
        localStorage.removeItem('token');
      }
    } catch (error) {
      // Invalid token, remove it
      localStorage.removeItem('token');
    } finally {
      setLoading(false);
    }
  };

  const login = async (credentials: LoginCredentials): Promise<{ success: boolean; error?: string }> => {
    try {
      setLoading(true);
      const response = await apiService.post<{ access_token: string; token_type: string }>('/api/v1/auth/login', credentials);
      
      if (response.success && response.data) {
        const { access_token } = response.data;
        localStorage.setItem('token', access_token);
        
        // Get user info
        const userResponse = await apiService.get<User>('/api/v1/auth/me');
        if (userResponse.success && userResponse.data) {
          setUser(userResponse.data);
          return { success: true };
        }
      }
      return { success: false, error: 'Login failed' };
    } catch (error: any) {
      console.error('Login error:', error);
      // Return the specific error message from backend
      if (error.response?.data?.detail) {
        console.error('Backend error:', error.response.data.detail);
        return { success: false, error: error.response.data.detail };
      }
      return { success: false, error: 'An error occurred during login' };
    } finally {
      setLoading(false);
    }
  };

  const register = async (data: RegisterData): Promise<{ success: boolean; error?: string }> => {
    try {
      setLoading(true);
      const response = await apiService.post<{ access_token: string; token_type: string }>('/api/v1/auth/register', data);
      
      if (response.success && response.data) {
        const { access_token } = response.data;
        localStorage.setItem('token', access_token);
        
        // Get user info
        const userResponse = await apiService.get<User>('/api/v1/auth/me');
        if (userResponse.success && userResponse.data) {
          setUser(userResponse.data);
          return { success: true };
        }
      }
      return { success: false, error: 'Registration failed' };
    } catch (error: any) {
      console.error('Register error:', error);
      // Return the specific error message from backend
      if (error.response?.data?.detail) {
        console.error('Backend error:', error.response.data.detail);
        return { success: false, error: error.response.data.detail };
      }
      return { success: false, error: 'An error occurred during registration' };
    } finally {
      setLoading(false);
    }
  };

  const logout = () => {
    localStorage.removeItem('token');
    setUser(null);
  };

  const value: AuthContextType = {
    user,
    loading,
    login,
    register,
    logout,
    isAuthenticated: !!user,
  };

  return (
    <AuthContext.Provider value={value}>
      {children}
    </AuthContext.Provider>
  );
}; 