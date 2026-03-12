/**
 * Main Navigation for Yoruba Cultural Platform Mobile App
 * Tab navigation with authentication flow
 */

import React, { useEffect } from 'react'
import { createBottomTabNavigator } from '@react-navigation/bottom-tabs'
import { createStackNavigator } from '@react-navigation/stack'
import { useAppStore } from '../store/appStore'
import { MobileAuthService } from '../services/MobileAuthService'

// Import screens
import { AuthNavigator } from './AuthNavigator'
import { HomeScreen } from '../screens/home/HomeScreen'
import { OduInsightNavigator } from './OduInsightNavigator'
import { CultureScreen } from '../screens/culture/CultureScreen'
import { CommunityScreen } from '../screens/community/CommunityScreen'
import { ProfileScreen } from '../screens/profile/ProfileScreen'
import { LoadingScreen } from '../components/common/LoadingScreen'
import { LoginScreen } from '../screens/auth/LoginScreen'
import { RegisterScreen } from '../screens/auth/RegisterScreen'

// Import icons
import { Home, Compass, Users, User, Sparkles } from 'lucide-react-native'

const Tab = createBottomTabNavigator()
const Stack = createStackNavigator()

// Main tab navigator for authenticated users
function MainTabNavigator() {
  const { theme, language } = useAppStore()
  
  return (
    <Tab.Navigator
      screenOptions={({ route }) => ({
        tabBarIcon: ({ focused, color, size }) => {
          let IconComponent

          if (route.name === 'Home') {
            IconComponent = Home
          } else if (route.name === 'OduInsight') {
            IconComponent = Sparkles
          } else if (route.name === 'Culture') {
            IconComponent = Compass
          } else if (route.name === 'Community') {
            IconComponent = Users
          } else if (route.name === 'Profile') {
            IconComponent = User
          }

          return <IconComponent size={size} color={color} />
        },
        tabBarActiveTintColor: '#F59E0B',
        tabBarInactiveTintColor: '#6B7280',
        tabBarStyle: {
          backgroundColor: theme === 'dark' ? '#1F2937' : '#FFFFFF',
          borderTopColor: '#E5E7EB',
          height: 60,
          paddingBottom: 8,
          paddingTop: 8,
        },
        tabBarLabelStyle: {
          fontSize: 12,
          fontWeight: '500',
        },
        headerStyle: {
          backgroundColor: '#F59E0B',
        },
        headerTintColor: '#FFFFFF',
        headerTitleStyle: {
          fontWeight: 'bold',
        },
      })}
    >
      <Tab.Screen 
        name="Home" 
        component={HomeScreen}
        options={{ 
          title: language === 'yo' ? 'Ilé' : 'Home',
          headerShown: false
        }}
      />
      <Tab.Screen 
        name="OduInsight" 
        component={OduInsightNavigator}
        options={{ 
          title: language === 'yo' ? 'Odù Ìtàn' : 'Odù Insight',
          headerShown: false
        }}
      />
      <Tab.Screen 
        name="Culture" 
        component={CultureScreen}
        options={{ 
          title: language === 'yo' ? 'Àṣa' : 'Culture',
          headerShown: false
        }}
      />
      <Tab.Screen 
        name="Community" 
        component={CommunityScreen}
        options={{ 
          title: language === 'yo' ? 'Àjọṣepọ̀' : 'Community',
          headerShown: false
        }}
      />
      <Tab.Screen 
        name="Profile" 
        component={ProfileScreen}
        options={{ 
          title: language === 'yo' ? 'Àkójọpọ̀' : 'Profile',
          headerShown: false
        }}
      />
    </Tab.Navigator>
  )
}

// Root navigator
export function AppNavigator() {
  const { isAuthenticated, isLoading, setUser } = useAppStore()

  useEffect(() => {
    // Check authentication status on app start
    checkAuthStatus()
  }, [])

  const checkAuthStatus = async () => {
    try {
      const authenticated = await MobileAuthService.isAuthenticated()
      if (authenticated) {
        // Get user data from secure storage
        const userData = await MobileAuthService.getUserData()
        setUser(userData)
      }
    } catch (error) {
      console.error('Auth status check failed:', error)
    }
  }

  if (isLoading) {
    return <LoadingScreen />
  }

  return (
    <Stack.Navigator screenOptions={{ headerShown: false }}>
      {isAuthenticated ? (
        <Stack.Screen name="Main" component={MainTabNavigator} />
      ) : (
        <Stack.Screen name="Auth" component={AuthNavigator} />
      )}
    </Stack.Navigator>
  )
}
