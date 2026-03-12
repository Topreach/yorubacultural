/**
 * Yoruba Cultural Platform Mobile App
 * Main application entry point with React Native and Expo
 */

import React, { useEffect } from 'react'
import { StatusBar, Platform } from 'react-native'
import { NavigationContainer } from '@react-navigation/native'
import { SafeAreaProvider } from 'react-native-safe-area-context'
import { GestureHandlerRootView } from 'react-native-gesture-handler'
import { QueryClient, QueryClientProvider } from '@tanstack/react-query'
import { NativeWindProvider } from 'nativewind'
import { useFonts } from 'expo-font'
import * as Notifications from 'expo-notifications'
import * as SplashScreen from 'expo-splash-screen'

import { AppProvider } from './src/context/AppContext'
import { AppNavigator } from './src/navigation/AppNavigator'
import { NotificationService } from './src/services/NotificationService'
import { MobileAuthService } from './src/services/MobileAuthService'

// Configure notifications
Notifications.setNotificationHandler({
  handleNotification: async () => ({
    shouldShowAlert: true,
    shouldPlaySound: true,
    shouldSetBadge: true,
  }),
})

// React Query client
const queryClient = new QueryClient({
  defaultOptions: {
    queries: {
      retry: 3,
      retryDelay: (attemptIndex) => Math.min(1000 * 2 ** attemptIndex, 30000),
      staleTime: 5 * 60 * 1000, // 5 minutes
    },
  },
})

// Prevent splash screen from auto-hiding
SplashScreen.preventAutoHideAsync()

export default function App() {
  const [fontsLoaded] = useFonts({
    'NotoSans-Regular': require('./assets/fonts/NotoSans-Regular.ttf'),
    'NotoSans-Medium': require('./assets/fonts/NotoSans-Medium.ttf'),
    'NotoSans-SemiBold': require('./assets/fonts/NotoSans-SemiBold.ttf'),
    'NotoSans-Bold': require('./assets/fonts/NotoSans-Bold.ttf'),
    'YorubaCultural-Icons': require('./assets/fonts/YorubaCultural-Icons.ttf'),
  })

  useEffect(() => {
    // Initialize app services
    initializeApp()
  }, [])

  const initializeApp = async () => {
    try {
      // Initialize notifications
      await NotificationService.initializeNotifications()
      
      // Check authentication status
      const isAuthenticated = await MobileAuthService.isAuthenticated()
      
      // Hide splash screen
      if (fontsLoaded) {
        await SplashScreen.hideAsync()
      }
      
      // Schedule daily cultural reminder
      await NotificationService.scheduleCulturalReminder()
      
      console.log('App initialized successfully', { isAuthenticated })
    } catch (error) {
      console.error('App initialization failed:', error)
      await SplashScreen.hideAsync()
    }
  }

  if (!fontsLoaded) {
    return null
  }

  return (
    <GestureHandlerRootView style={{ flex: 1 }}>
      <SafeAreaProvider>
        <NativeWindProvider>
          <QueryClientProvider client={queryClient}>
            <AppProvider>
              <NavigationContainer>
                <StatusBar
                  barStyle={Platform.OS === 'ios' ? 'dark-content' : 'light-content'}
                  backgroundColor="#F59E0B"
                  translucent={false}
                />
                <AppNavigator />
              </NavigationContainer>
            </AppProvider>
          </QueryClientProvider>
        </NativeWindProvider>
      </SafeAreaProvider>
    </GestureHandlerRootView>
  )
}
