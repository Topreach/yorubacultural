/**
 * Mobile App State Management
 * Shared state management for mobile app (compatible with web version)
 */

import { create } from 'zustand'
import { persist, createJSONStorage } from 'zustand/middleware'
import AsyncStorage from '@react-native-async-storage/async-storage'

// Type definitions
export interface User {
  id: string
  username: string
  email: string
  cultural_level: 'beginner' | 'intermediate' | 'advanced' | 'scholar'
  preferences: Record<string, any>
  created_at: string
  updated_at: string
}

export interface Notification {
  id: string
  type: 'info' | 'success' | 'warning' | 'error'
  title: string
  message: string
  timestamp: string
  read: boolean
}

export interface SearchFilters {
  contentType: string[]
  element: string[]
  numberRange: [number, number]
  difficultyLevel: string
  culturalLevel: string
  language: string
}

export interface AppState {
  // User state
  user: User | null
  isAuthenticated: boolean
  isLoading: boolean
  
  // UI state
  language: 'en' | 'yo'
  theme: 'light' | 'dark' | 'system'
  isOnline: boolean
  
  // Notifications
  notifications: Notification[]
  
  // Search state
  searchFilters: SearchFilters
  searchHistory: string[]
  
  // Content state
  savedOdu: string[]
  userProgress: Record<string, any>
  downloadedContent: string[] // For offline access
  
  // Mobile-specific state
  pushNotificationsEnabled: boolean
  locationServicesEnabled: boolean
  cameraPermissionGranted: boolean
  microphonePermissionGranted: boolean
  
  // Actions
  setUser: (user: User | null) => void
  setAuthenticated: (isAuthenticated: boolean) => void
  setLoading: (isLoading: boolean) => void
  setLanguage: (language: 'en' | 'yo') => void
  setTheme: (theme: 'light' | 'dark' | 'system') => void
  setOnlineStatus: (isOnline: boolean) => void
  addNotification: (notification: Omit<Notification, 'id' | 'timestamp' | 'read'>) => void
  markNotificationRead: (notificationId: string) => void
  clearNotifications: () => void
  setSearchFilters: (filters: SearchFilters) => void
  addToSearchHistory: (query: string) => void
  clearSearchHistory: () => void
  toggleSavedOdu: (oduId: string) => void
  updateUserProgress: (contentId: string, progress: any) => void
  addDownloadedContent: (contentId: string) => void
  removeDownloadedContent: (contentId: string) => void
  setPushNotificationsEnabled: (enabled: boolean) => void
  setLocationServicesEnabled: (enabled: boolean) => void
  setCameraPermissionGranted: (granted: boolean) => void
  setMicrophonePermissionGranted: (granted: boolean) => void
  logout: () => void
}

// AsyncStorage adapter for Zustand persistence
const AsyncStorageAdapter = {
  getItem: async (name: string) => {
    try {
      const value = await AsyncStorage.getItem(name)
      return value || null
    } catch (error) {
      console.error('AsyncStorage getItem error:', error)
      return null
    }
  },
  setItem: async (name: string, value: string) => {
    try {
      await AsyncStorage.setItem(name, value)
    } catch (error) {
      console.error('AsyncStorage setItem error:', error)
    }
  },
  removeItem: async (name: string) => {
    try {
      await AsyncStorage.removeItem(name)
    } catch (error) {
      console.error('AsyncStorage removeItem error:', error)
    }
  },
}

// Create store with persistence
export const useAppStore = create<AppState>()(
  persist(
    (set, get) => ({
      // Initial state
      user: null,
      isAuthenticated: false,
      isLoading: false,
      language: 'en',
      theme: 'system',
      isOnline: true,
      notifications: [],
      searchFilters: {
        contentType: [],
        element: [],
        numberRange: [1, 256],
        difficultyLevel: 'all',
        culturalLevel: 'all',
        language: 'all',
      },
      searchHistory: [],
      savedOdu: [],
      userProgress: {},
      downloadedContent: [],
      pushNotificationsEnabled: true,
      locationServicesEnabled: false,
      cameraPermissionGranted: false,
      microphonePermissionGranted: false,

      // User actions
      setUser: (user) => {
        set({ user, isAuthenticated: !!user })
      },

      setAuthenticated: (isAuthenticated) => {
        set({ isAuthenticated })
      },

      setLoading: (isLoading) => {
        set({ isLoading })
      },

      // UI actions
      setLanguage: (language) => {
        set({ language })
      },

      setTheme: (theme) => {
        set({ theme })
      },

      setOnlineStatus: (isOnline) => {
        set({ isOnline })
      },

      // Notification actions
      addNotification: (notification) => {
        const newNotification: Notification = {
          ...notification,
          id: Date.now().toString(),
          timestamp: new Date().toISOString(),
          read: false,
        }
        
        set((state) => ({
          notifications: [newNotification, ...state.notifications].slice(0, 50)
        }))
      },

      markNotificationRead: (notificationId) => {
        set((state) => ({
          notifications: state.notifications.map((n) =>
            n.id === notificationId ? { ...n, read: true } : n
          ),
        }))
      },

      clearNotifications: () => {
        set({ notifications: [] })
      },

      // Search actions
      setSearchFilters: (filters) => {
        set({ searchFilters: filters })
      },

      addToSearchHistory: (query) => {
        if (!query.trim()) return
        
        set((state) => ({
          searchHistory: [
            query.trim(),
            ...state.searchHistory.filter((q) => q !== query.trim()),
          ].slice(0, 20),
        }))
      },

      clearSearchHistory: () => {
        set({ searchHistory: [] })
      },

      // Content actions
      toggleSavedOdu: (oduId) => {
        set((state) => ({
          savedOdu: state.savedOdu.includes(oduId)
            ? state.savedOdu.filter((id) => id !== oduId)
            : [...state.savedOdu, oduId],
        }))
      },

      updateUserProgress: (contentId, progress) => {
        set((state) => ({
          userProgress: {
            ...state.userProgress,
            [contentId]: progress,
          },
        }))
      },

      addDownloadedContent: (contentId) => {
        set((state) => ({
          downloadedContent: [...new Set([...state.downloadedContent, contentId])],
        }))
      },

      removeDownloadedContent: (contentId) => {
        set((state) => ({
          downloadedContent: state.downloadedContent.filter((id) => id !== contentId),
        }))
      },

      // Permission actions
      setPushNotificationsEnabled: (enabled) => {
        set({ pushNotificationsEnabled: enabled })
      },

      setLocationServicesEnabled: (enabled) => {
        set({ locationServicesEnabled: enabled })
      },

      setCameraPermissionGranted: (granted) => {
        set({ cameraPermissionGranted: granted })
      },

      setMicrophonePermissionGranted: (granted) => {
        set({ microphonePermissionGranted: granted })
      },

      // Logout action
      logout: () => {
        set({
          user: null,
          isAuthenticated: false,
          notifications: [],
          savedOdu: [],
          userProgress: {},
        })
        
        // Clear AsyncStorage
        AsyncStorage.multiRemove(['access_token', 'user_data'])
      },
    }),
    {
      name: 'yoruba-cultural-mobile-store',
      storage: createJSONStorage(() => AsyncStorageAdapter),
      partialize: (state) => ({
        // Only persist these fields
        language: state.language,
        theme: state.theme,
        searchHistory: state.searchHistory,
        savedOdu: state.savedOdu,
        downloadedContent: state.downloadedContent,
        pushNotificationsEnabled: state.pushNotificationsEnabled,
        locationServicesEnabled: state.locationServicesEnabled,
        cameraPermissionGranted: state.cameraPermissionGranted,
        microphonePermissionGranted: state.microphonePermissionGranted,
      }),
    }
  )
)

// Selectors for commonly used state combinations
export const useAuth = () => {
  const { user, isAuthenticated, isLoading } = useAppStore()
  return { user, isAuthenticated, isLoading }
}

export const useNotifications = () => {
  const { notifications, addNotification, markNotificationRead, clearNotifications } = useAppStore()
  const unreadCount = notifications.filter((n) => !n.read).length
  
  return {
    notifications,
    unreadCount,
    addNotification,
    markNotificationRead,
    clearNotifications,
  }
}

export const useSearch = () => {
  const { searchFilters, searchHistory, setSearchFilters, addToSearchHistory, clearSearchHistory } = useAppStore()
  
  return {
    searchFilters,
    searchHistory,
    setSearchFilters,
    addToSearchHistory,
    clearSearchHistory,
  }
}

export const useContent = () => {
  const { savedOdu, userProgress, downloadedContent, toggleSavedOdu, updateUserProgress, addDownloadedContent, removeDownloadedContent } = useAppStore()
  
  return {
    savedOdu,
    userProgress,
    downloadedContent,
    toggleSavedOdu,
    updateUserProgress,
    addDownloadedContent,
    removeDownloadedContent,
  }
}

export const useUI = () => {
  const { language, theme, isOnline, setLanguage, setTheme, setOnlineStatus } = useAppStore()
  
  return {
    language,
    theme,
    isOnline,
    setLanguage,
    setTheme,
    setOnlineStatus,
  }
}

export const usePermissions = () => {
  const { 
    pushNotificationsEnabled, 
    locationServicesEnabled, 
    cameraPermissionGranted, 
    microphonePermissionGranted,
    setPushNotificationsEnabled,
    setLocationServicesEnabled,
    setCameraPermissionGranted,
    setMicrophonePermissionGranted
  } = useAppStore()
  
  return {
    pushNotificationsEnabled,
    locationServicesEnabled,
    cameraPermissionGranted,
    microphonePermissionGranted,
    setPushNotificationsEnabled,
    setLocationServicesEnabled,
    setCameraPermissionGranted,
    setMicrophonePermissionGranted,
  }
}
