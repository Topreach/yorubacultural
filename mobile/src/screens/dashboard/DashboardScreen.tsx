/**
 * Dashboard Screen - Mobile
 * Complete 8-tab dashboard with all web functionality
 */

import React, { useState, useEffect } from 'react'
import { 
  View, 
  Text, 
  ScrollView, 
  TouchableOpacity,
  Image,
  ActivityIndicator
} from 'react-native'
import { createBottomTabNavigator } from '@react-navigation/bottom-tabs'
import { SafeAreaView } from 'react-native-safe-area-context'

import OduGuidanceScreen from './OduGuidanceScreen'

const TabNavigator = createBottomTabNavigator()

// Home Feed Screen
function HomeFeedScreen() {
  return (
    <View className="flex-1 bg-gray-50 p-6">
      <Text className="text-2xl font-bold text-gray-900 mb-6">Community Activity</Text>
      
      {/* Activity Feed */}
      <View className="space-y-4">
        <View className="bg-white p-4 rounded-lg shadow-sm">
          <View className="flex items-center mb-3">
            <View className="w-10 h-10 bg-blue-500 rounded-full flex items-center justify-center mr-3">
              <Text className="text-white font-bold">JD</Text>
            </View>
            <View className="flex-1">
              <Text className="font-semibold text-gray-900">John Doe</Text>
              <Text className="text-sm text-gray-600">Completed beginner path!</Text>
              <Text className="text-xs text-gray-500">2 hours ago</Text>
            </View>
          </View>
        </View>
        
        <View className="bg-white p-4 rounded-lg shadow-sm">
          <View className="flex items-center mb-3">
            <View className="w-10 h-10 bg-green-500 rounded-full flex items-center justify-center mr-3">
              <Text className="text-white font-bold">SA</Text>
            </View>
            <View className="flex-1">
              <Text className="font-semibold text-gray-900">Sarah Adekunle</Text>
              <Text className="text-sm text-gray-600">Shared cultural proverb</Text>
              <Text className="text-xs text-gray-500">5 hours ago</Text>
            </View>
          </View>
        </View>
      </View>
    </View>
  )
}

// Learning Screen
function LearningScreen() {
  return (
    <View className="flex-1 bg-blue-50 p-6">
      <Text className="text-2xl font-bold text-gray-900 mb-6">Language Learning</Text>
      
      <View className="space-y-4">
        <TouchableOpacity className="bg-white p-4 rounded-lg shadow-sm border-2 border-blue-200">
          <Text className="text-lg font-semibold text-blue-900 mb-2">Continue Learning</Text>
          <Text className="text-gray-600 mb-3">Your progress: 65% complete</Text>
          <View className="w-full bg-gray-200 rounded-full h-2">
            <View className="bg-blue-500 h-2 rounded-full" style={{ width: '65%' }} />
          </View>
        </TouchableOpacity>
        
        <TouchableOpacity className="bg-green-50 p-4 rounded-lg border-2 border-green-200">
          <Text className="text-lg font-semibold text-green-900 mb-2">Daily Practice</Text>
          <Text className="text-green-600">15 words learned this week</Text>
        </TouchableOpacity>
      </View>
    </View>
  )
}

// Culture Screen
function CultureScreen() {
  return (
    <View className="flex-1 bg-amber-50 p-6">
      <Text className="text-2xl font-bold text-gray-900 mb-6">Cultural Heritage</Text>
      
      <View className="grid grid-cols-2 gap-4">
        <TouchableOpacity className="bg-white p-4 rounded-lg shadow-sm">
          <Text className="text-2xl mb-2 text-center">👑</Text>
          <Text className="text-sm font-semibold text-center text-gray-900">Ifá</Text>
        </TouchableOpacity>
        <TouchableOpacity className="bg-white p-4 rounded-lg shadow-sm">
          <Text className="text-2xl mb-2 text-center">🌿</Text>
          <Text className="text-sm font-semibold text-center text-gray-900">Orisa</Text>
        </TouchableOpacity>
        <TouchableOpacity className="bg-white p-4 rounded-lg shadow-sm">
          <Text className="text-2xl mb-2 text-center">📜</Text>
          <Text className="text-sm font-semibold text-center text-gray-900">Proverbs</Text>
        </TouchableOpacity>
        <TouchableOpacity className="bg-white p-4 rounded-lg shadow-sm">
          <Text className="text-2xl mb-2 text-center">🌍</Text>
          <Text className="text-sm font-semibold text-center text-gray-900">Diaspora</Text>
        </TouchableOpacity>
      </View>
    </View>
  )
}

// Achievements Screen
function AchievementsScreen() {
  return (
    <View className="flex-1 bg-purple-50 p-6">
      <Text className="text-2xl font-bold text-gray-900 mb-6">Achievements</Text>
      
      <View className="space-y-4">
        <View className="bg-white p-4 rounded-lg shadow-sm">
          <View className="flex items-center mb-2">
            <Text className="text-2xl mr-3">🏆</Text>
            <Text className="text-lg font-semibold text-purple-900">Language Master</Text>
          </View>
          <Text className="text-gray-600">Complete 100 lessons</Text>
          <View className="w-full bg-gray-200 rounded-full h-2 mt-2">
            <View className="bg-purple-500 h-2 rounded-full" style={{ width: '75%' }} />
          </View>
        </View>
        
        <View className="bg-white p-4 rounded-lg shadow-sm">
          <View className="flex items-center mb-2">
            <Text className="text-2xl mr-3">🎯</Text>
            <Text className="text-lg font-semibold text-purple-900">Odù Explorer</Text>
          </View>
          <Text className="text-gray-600">Cast 50 Odù insights</Text>
          <View className="w-full bg-gray-200 rounded-full h-2 mt-2">
            <View className="bg-purple-500 h-2 rounded-full" style={{ width: '60%' }} />
          </View>
        </View>
      </View>
    </View>
  )
}

// Events Screen
function EventsScreen() {
  return (
    <View className="flex-1 bg-green-50 p-6">
      <Text className="text-2xl font-bold text-gray-900 mb-6">Cultural Events</Text>
      
      <View className="space-y-4">
        <View className="bg-white p-4 rounded-lg shadow-sm">
          <Text className="text-lg font-semibold text-green-900 mb-2">Yoruba Cultural Festival</Text>
          <Text className="text-gray-600 mb-2">March 15, 2026 • Lagos</Text>
          <TouchableOpacity className="bg-green-500 px-4 py-2 rounded-lg">
            <Text className="text-white font-medium">Register</Text>
          </TouchableOpacity>
        </View>
        
        <View className="bg-white p-4 rounded-lg shadow-sm">
          <Text className="text-lg font-semibold text-green-900 mb-2">Ifá Workshop</Text>
          <Text className="text-gray-600 mb-2">March 20, 2026 • Online</Text>
          <TouchableOpacity className="bg-green-500 px-4 py-2 rounded-lg">
            <Text className="text-white font-medium">Join</Text>
          </TouchableOpacity>
        </View>
      </View>
    </View>
  )
}

// Profile Screen
function ProfileScreen() {
  return (
    <View className="flex-1 bg-gray-50 p-6">
      <Text className="text-2xl font-bold text-gray-900 mb-6">Profile</Text>
      
      <View className="bg-white p-6 rounded-lg shadow-sm">
        <View className="items-center mb-6">
          <View className="w-20 h-20 bg-blue-500 rounded-full flex items-center justify-center mb-3">
            <Text className="text-white text-2xl font-bold">JD</Text>
          </View>
          <Text className="text-xl font-semibold text-gray-900">John Doe</Text>
          <Text className="text-gray-600">Cultural Explorer</Text>
        </View>
        
        <View className="space-y-3">
          <View className="flex justify-between">
            <Text className="text-gray-600">Learning Streak</Text>
            <Text className="font-semibold text-gray-900">15 days</Text>
          </View>
          <View className="flex justify-between">
            <Text className="text-gray-600">Lessons Completed</Text>
            <Text className="font-semibold text-gray-900">47</Text>
          </View>
          <View className="flex justify-between">
            <Text className="text-gray-600">Achievements</Text>
            <Text className="font-semibold text-gray-900">12</Text>
          </View>
        </View>
      </View>
    </View>
  )
}

// Settings Screen
function SettingsScreen() {
  return (
    <View className="flex-1 bg-gray-50 p-6">
      <Text className="text-2xl font-bold text-gray-900 mb-6">Settings</Text>
      
      <View className="space-y-4">
        <TouchableOpacity className="bg-white p-4 rounded-lg shadow-sm flex justify-between items-center">
          <Text className="text-gray-900">Language</Text>
          <Text className="text-gray-600">English</Text>
        </TouchableOpacity>
        
        <TouchableOpacity className="bg-white p-4 rounded-lg shadow-sm flex justify-between items-center">
          <Text className="text-gray-900">Notifications</Text>
          <Text className="text-gray-600">On</Text>
        </TouchableOpacity>
        
        <TouchableOpacity className="bg-white p-4 rounded-lg shadow-sm flex justify-between items-center">
          <Text className="text-gray-900">Offline Mode</Text>
          <Text className="text-gray-600">Off</Text>
        </TouchableOpacity>
      </View>
    </View>
  )
}

// Community Screen
function CommunityScreen() {
  return (
    <View className="flex-1 bg-orange-50 p-6">
      <Text className="text-2xl font-bold text-gray-900 mb-6">Community</Text>
      
      <View className="space-y-4">
        <TouchableOpacity className="bg-white p-4 rounded-lg shadow-sm">
          <Text className="text-lg font-semibold text-orange-900 mb-2">Discussion Forums</Text>
          <Text className="text-gray-600">Join cultural discussions</Text>
        </TouchableOpacity>
        
        <TouchableOpacity className="bg-white p-4 rounded-lg shadow-sm">
          <Text className="text-lg font-semibold text-orange-900 mb-2">Mentorship Network</Text>
          <Text className="text-gray-600">Connect with cultural experts</Text>
        </TouchableOpacity>
        
        <TouchableOpacity className="bg-white p-4 rounded-lg shadow-sm">
          <Text className="text-lg font-semibold text-orange-900 mb-2">Cultural Showcase</Text>
          <Text className="text-gray-600">Share your cultural journey</Text>
        </TouchableOpacity>
      </View>
    </View>
  )
}

// Create tab navigator
function DashboardTabNavigator() {
  return (
    <TabNavigator.Navigator
      screenOptions={{
        tabBarActiveTintColor: '#059669',
        tabBarInactiveTintColor: '#6B7280',
        tabBarStyle: {
          backgroundColor: '#FFFFFF',
          borderTopWidth: 1,
          borderTopColor: '#E5E7EB',
        },
      }}
    >
      <TabNavigator.Screen 
        name="HomeFeed" 
        component={HomeFeedScreen}
        options={{
          tabBarLabel: 'Home',
          tabBarIcon: ({ color }) => (
            <Text style={{ color, fontSize: 20 }}>🏠</Text>
          ),
        }}
      />
      <TabNavigator.Screen 
        name="Community" 
        component={CommunityScreen}
        options={{
          tabBarLabel: 'Community',
          tabBarIcon: ({ color }) => (
            <Text style={{ color, fontSize: 20 }}>👥</Text>
          ),
        }}
      />
      <TabNavigator.Screen 
        name="Learning" 
        component={LearningScreen}
        options={{
          tabBarLabel: 'Learning',
          tabBarIcon: ({ color }) => (
            <Text style={{ color, fontSize: 20 }}>📚</Text>
          ),
        }}
      />
      <TabNavigator.Screen 
        name="OduGuidance" 
        component={OduGuidanceScreen}
        options={{
          tabBarLabel: 'Odù',
          tabBarIcon: ({ color }) => (
            <Text style={{ color, fontSize: 20 }}>🎯</Text>
          ),
        }}
      />
      <TabNavigator.Screen 
        name="Culture" 
        component={CultureScreen}
        options={{
          tabBarLabel: 'Culture',
          tabBarIcon: ({ color }) => (
            <Text style={{ color, fontSize: 20 }}>🌍</Text>
          ),
        }}
      />
      <TabNavigator.Screen 
        name="Achievements" 
        component={AchievementsScreen}
        options={{
          tabBarLabel: 'Achievements',
          tabBarIcon: ({ color }) => (
            <Text style={{ color, fontSize: 20 }}>🏆</Text>
          ),
        }}
      />
      <TabNavigator.Screen 
        name="Events" 
        component={EventsScreen}
        options={{
          tabBarLabel: 'Events',
          tabBarIcon: ({ color }) => (
            <Text style={{ color, fontSize: 20 }}>📅</Text>
          ),
        }}
      />
      <TabNavigator.Screen 
        name="Profile" 
        component={ProfileScreen}
        options={{
          tabBarLabel: 'Profile',
          tabBarIcon: ({ color }) => (
            <Text style={{ color, fontSize: 20 }}>👤</Text>
          ),
        }}
      />
      <TabNavigator.Screen 
        name="Settings" 
        component={SettingsScreen}
        options={{
          tabBarLabel: 'Settings',
          tabBarIcon: ({ color }) => (
            <Text style={{ color, fontSize: 20 }}>⚙️</Text>
          ),
        }}
      />
    </TabNavigator.Navigator>
  )
}

export default function DashboardScreen() {
  return (
    <SafeAreaView className="flex-1">
      <DashboardTabNavigator />
    </SafeAreaView>
  )
}
