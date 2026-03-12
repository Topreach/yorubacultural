/**
 * Mobile Authentication Service
 * Handles authentication for mobile app with secure storage
 */

import * as SecureStore from 'expo-secure-store'
import AsyncStorage from '@react-native-async-storage/async-storage'
import { User } from '../store/appStore'

// API types
export interface LoginCredentials {
  username: string
  password: string
}

export interface RegisterData {
  username: string
  email: string
  password: string
  cultural_answers?: Record<string, any>
}

export interface AuthResponse {
  access_token: string
  token_type: string
  expires_in: number
  user: User
}

// API client (will be created separately)
class APIClient {
  private baseURL: string
  private timeout: number

  constructor() {
    this.baseURL = process.env.EXPO_PUBLIC_API_URL || 'http://localhost:8000'
    this.timeout = 10000
  }

  async request(endpoint: string, options: RequestInit = {}): Promise<Response> {
    const url = `${this.baseURL}${endpoint}`
    
    const config: RequestInit = {
      timeout: this.timeout,
      headers: {
        'Content-Type': 'application/json',
        ...options.headers,
      },
      ...options,
    }

    try {
      const response = await fetch(url, config)
      return response
    } catch (error) {
      console.error('API request failed:', error)
      throw new Error('Network error. Please check your connection.')
    }
  }

  async get(endpoint: string, token?: string) {
    const headers = token ? { Authorization: `Bearer ${token}` } : {}
    return this.request(endpoint, { method: 'GET', headers })
  }

  async post(endpoint: string, data: any, token?: string) {
    const headers = token ? { Authorization: `Bearer ${token}` } : {}
    return this.request(endpoint, {
      method: 'POST',
      headers,
      body: JSON.stringify(data),
    })
  }
}

const apiClient = new APIClient()

export class MobileAuthService {
  private static readonly TOKEN_KEY = 'auth_token'
  private static readonly USER_KEY = 'user_data'
  private static readonly REFRESH_TOKEN_KEY = 'refresh_token'

  /**
   * Login user and store credentials
   */
  static async login(credentials: LoginCredentials): Promise<AuthResponse> {
    try {
      const response = await apiClient.post('/api/auth/login', credentials)
      
      if (!response.ok) {
        const errorData = await response.json()
        throw new Error(errorData.error || 'Login failed')
      }

      const authData: AuthResponse = await response.json()
      
      // Store tokens securely
      await SecureStore.setItemAsync(this.TOKEN_KEY, authData.access_token)
      
      // Store user data
      await SecureStore.setItemAsync(this.USER_KEY, JSON.stringify(authData.user))
      
      // Store in AsyncStorage for easy access
      await AsyncStorage.setItem(this.USER_KEY, JSON.stringify(authData.user))
      
      return authData
    } catch (error) {
      console.error('Login error:', error)
      throw error
    }
  }

  /**
   * Register new user
   */
  static async register(userData: RegisterData): Promise<AuthResponse> {
    try {
      const response = await apiClient.post('/api/auth/register', userData)
      
      if (!response.ok) {
        const errorData = await response.json()
        throw new Error(errorData.error || 'Registration failed')
      }

      const authData: AuthResponse = await response.json()
      
      // Store tokens securely
      await SecureStore.setItemAsync(this.TOKEN_KEY, authData.access_token)
      
      // Store user data
      await SecureStore.setItemAsync(this.USER_KEY, JSON.stringify(authData.user))
      await AsyncStorage.setItem(this.USER_KEY, JSON.stringify(authData.user))
      
      return authData
    } catch (error) {
      console.error('Registration error:', error)
      throw error
    }
  }

  /**
   * Logout user and clear stored data
   */
  static async logout(): Promise<void> {
    try {
      // Get current token
      const token = await this.getAuthToken()
      
      if (token) {
        // Call logout endpoint
        await apiClient.post('/api/auth/logout', {}, token)
      }
    } catch (error) {
      console.error('Logout API call failed:', error)
      // Continue with local cleanup even if API call fails
    }

    // Clear stored data
    await SecureStore.deleteItemAsync(this.TOKEN_KEY)
    await SecureStore.deleteItemAsync(this.USER_KEY)
    await SecureStore.deleteItemAsync(this.REFRESH_TOKEN_KEY)
    
    await AsyncStorage.removeItem(this.USER_KEY)
    await AsyncStorage.removeItem(this.TOKEN_KEY)
  }

  /**
   * Get authentication token
   */
  static async getAuthToken(): Promise<string | null> {
    try {
      return await SecureStore.getItemAsync(this.TOKEN_KEY)
    } catch (error) {
      console.error('Error getting auth token:', error)
      return null
    }
  }

  /**
   * Get stored user data
   */
  static async getUserData(): Promise<User | null> {
    try {
      // Try SecureStore first
      let userData = await SecureStore.getItemAsync(this.USER_KEY)
      
      if (!userData) {
        // Fallback to AsyncStorage
        userData = await AsyncStorage.getItem(this.USER_KEY)
      }
      
      return userData ? JSON.parse(userData) : null
    } catch (error) {
      console.error('Error getting user data:', error)
      return null
    }
  }

  /**
   * Check if user is authenticated
   */
  static async isAuthenticated(): Promise<boolean> {
    try {
      const token = await this.getAuthToken()
      const userData = await this.getUserData()
      
      return !!(token && userData)
    } catch (error) {
      console.error('Error checking authentication status:', error)
      return false
    }
  }

  /**
   * Refresh authentication token
   */
  static async refreshToken(): Promise<string | null> {
    try {
      const refreshToken = await SecureStore.getItemAsync(this.REFRESH_TOKEN_KEY)
      
      if (!refreshToken) {
        throw new Error('No refresh token available')
      }

      const response = await apiClient.post('/api/auth/refresh', {
        refresh_token: refreshToken
      })

      if (!response.ok) {
        throw new Error('Token refresh failed')
      }

      const data = await response.json()
      
      // Store new token
      await SecureStore.setItemAsync(this.TOKEN_KEY, data.access_token)
      
      return data.access_token
    } catch (error) {
      console.error('Token refresh error:', error)
      return null
    }
  }

  /**
   * Update user profile
   */
  static async updateProfile(updates: Partial<User>): Promise<User> {
    try {
      const token = await this.getAuthToken()
      
      if (!token) {
        throw new Error('Not authenticated')
      }

      const response = await apiClient.post('/api/auth/profile', updates, token)
      
      if (!response.ok) {
        const errorData = await response.json()
        throw new Error(errorData.error || 'Profile update failed')
      }

      const updatedUser: User = await response.json()
      
      // Update stored user data
      await SecureStore.setItemAsync(this.USER_KEY, JSON.stringify(updatedUser))
      await AsyncStorage.setItem(this.USER_KEY, JSON.stringify(updatedUser))
      
      return updatedUser
    } catch (error) {
      console.error('Profile update error:', error)
      throw error
    }
  }

  /**
   * Change password
   */
  static async changePassword(currentPassword: string, newPassword: string): Promise<void> {
    try {
      const token = await this.getAuthToken()
      
      if (!token) {
        throw new Error('Not authenticated')
      }

      const response = await apiClient.post('/api/auth/change-password', {
        current_password: currentPassword,
        new_password: newPassword
      }, token)
      
      if (!response.ok) {
        const errorData = await response.json()
        throw new Error(errorData.error || 'Password change failed')
      }
    } catch (error) {
      console.error('Password change error:', error)
      throw error
    }
  }

  /**
   * Reset password
   */
  static async resetPassword(email: string): Promise<void> {
    try {
      const response = await apiClient.post('/api/auth/reset-password', {
        email
      })
      
      if (!response.ok) {
        const errorData = await response.json()
        throw new Error(errorData.error || 'Password reset failed')
      }
    } catch (error) {
      console.error('Password reset error:', error)
      throw error
    }
  }

  /**
   * Validate token
   */
  static async validateToken(): Promise<boolean> {
    try {
      const token = await this.getAuthToken()
      
      if (!token) {
        return false
      }

      const response = await apiClient.get('/api/auth/validate', token)
      
      return response.ok
    } catch (error) {
      console.error('Token validation error:', error)
      return false
    }
  }
}
