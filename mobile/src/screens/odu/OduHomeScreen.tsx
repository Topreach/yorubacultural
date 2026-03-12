/**
 * Odù Insight Home Screen - Mobile
 * Mobile-optimized Odù casting and wisdom experience
 */

import React, { useState, useEffect } from 'react'
import { 
  View, 
  Text, 
  ScrollView, 
  TouchableOpacity, 
  Alert,
  ActivityIndicator
} from 'react-native'
import { useNavigation } from '@react-navigation/native'
import { SafeAreaView } from 'react-native-safe-area-context'

interface OduCategory {
  id: string
  name: string
  yorubaName: string
  count: number
  icon: string
  color: string
}

interface RecentInsight {
  id: string
  oduName: string
  date: string
  wisdom: string
}

export default function OduHomeScreen() {
  const navigation = useNavigation()
  const [loading, setLoading] = useState(true)
  const [selectedCategory, setSelectedCategory] = useState<string | null>(null)

  const oduCategories: OduCategory[] = [
    {
      id: 'principal',
      name: 'Principal Odù',
      yorubaName: 'Ojú Odù',
      count: 16,
      icon: '👑',
      color: 'amber'
    },
    {
      id: 'minor',
      name: 'Minor Odù',
      yorubaName: 'Amúlù Odù',
      count: 240,
      icon: '📜',
      color: 'blue'
    },
    {
      id: 'casting',
      name: 'Daily Casting',
      yorubaName: 'Ìdánwò Ojoojúmọ́',
      count: 0,
      icon: '🎯',
      color: 'purple'
    },
    {
      id: 'wisdom',
      name: 'Wisdom Library',
      yorubaName: 'Ìkọ́wé Ìmọ̀tán',
      count: 256,
      icon: '📚',
      color: 'green'
    }
  ]

  const recentInsights: RecentInsight[] = [
    {
      id: '1',
      oduName: 'Ìrètẹ̀',
      date: 'Today',
      wisdom: 'Patience and perseverance lead to success'
    },
    {
      id: '2',
      oduName: 'Òwọ́nrín',
      date: 'Yesterday',
      wisdom: 'Knowledge without action is meaningless'
    },
    {
      id: '3',
      oduName: 'Òbàrà',
      date: '2 days ago',
      wisdom: 'Unity and cooperation bring prosperity'
    }
  ]

  useEffect(() => {
    setTimeout(() => setLoading(false), 1000)
  }, [])

  const handleCategoryPress = (categoryId: string) => {
    switch (categoryId) {
      case 'principal':
        navigation.navigate('PrincipalOdu')
        break
      case 'minor':
        navigation.navigate('MinorOdu')
        break
      case 'casting':
        navigation.navigate('OduCasting')
        break
      case 'wisdom':
        navigation.navigate('WisdomLibrary')
        break
    }
  }

  const handleDailyCasting = () => {
    Alert.alert(
      'Daily Odù Casting',
      'Cast your daily Odù for wisdom and guidance',
      [
        {
          text: 'Start Casting',
          onPress: () => navigation.navigate('OduCasting')
        },
        {
          text: 'Cancel',
          style: 'cancel'
        }
      ]
    )
  }

  const handleRecentInsight = (insight: RecentInsight) => {
    Alert.alert(
      insight.oduName,
      `${insight.wisdom}\n\n${insight.date}`,
      [{ text: 'OK' }]
    )
  }

  if (loading) {
    return (
      <SafeAreaView className="flex-1 bg-amber-50 justify-center items-center">
        <ActivityIndicator size="large" color="#D97706" />
        <Text className="mt-4 text-amber-600">Loading Odù Insights...</Text>
      </SafeAreaView>
    )
  }

  return (
    <SafeAreaView className="flex-1 bg-amber-50">
      {/* Header */}
      <View className="bg-gradient-to-r from-amber-600 to-orange-600 p-6">
        <Text className="text-2xl font-bold text-white mb-2">
          Odù Insights
        </Text>
        <Text className="text-amber-100 text-base">
          Ancient wisdom for modern life
        </Text>
      </View>

      {/* Daily Casting CTA */}
      <View className="m-4">
        <TouchableOpacity
          onPress={handleDailyCasting}
          className="bg-gradient-to-r from-purple-600 to-pink-600 p-6 rounded-xl shadow-lg"
        >
          <View className="items-center">
            <Text className="text-4xl mb-3">🎯</Text>
            <Text className="text-xl font-bold text-white mb-2">
              Daily Casting
            </Text>
            <Text className="text-purple-100 text-center">
              Get your personalized Odù guidance for today
            </Text>
          </View>
        </TouchableOpacity>
      </View>

      {/* Categories Grid */}
      <View className="px-4 mb-6">
        <Text className="text-xl font-bold text-gray-900 mb-4">Explore Odù</Text>
        <View className="grid grid-cols-2 gap-4">
          {oduCategories.map((category) => (
            <TouchableOpacity
              key={category.id}
              onPress={() => handleCategoryPress(category.id)}
              className={`bg-${category.color}-50 p-4 rounded-lg border-2 border-${category.color}-200`}
            >
              <View className="items-center">
                <Text className="text-3xl mb-2">{category.icon}</Text>
                <Text className={`text-lg font-semibold text-${category.color}-900 text-center mb-1`}>
                  {category.name}
                </Text>
                <Text className={`text-sm text-${category.color}-600 text-center mb-2`}>
                  {category.yorubaName}
                </Text>
                {category.count > 0 && (
                  <Text className={`text-xs text-${category.color}-500 bg-${category.color}-100 px-2 py-1 rounded-full`}>
                    {category.count} Odù
                  </Text>
                )}
              </View>
            </TouchableOpacity>
          ))}
        </View>
      </View>

      {/* Recent Insights */}
      <View className="px-4 mb-6">
        <Text className="text-xl font-bold text-gray-900 mb-4">Recent Insights</Text>
        <View className="space-y-3">
          {recentInsights.map((insight) => (
            <TouchableOpacity
              key={insight.id}
              onPress={() => handleRecentInsight(insight)}
              className="bg-white p-4 rounded-lg shadow-sm border border-amber-200"
            >
              <View className="flex justify-between items-start">
                <View className="flex-1">
                  <Text className="text-lg font-semibold text-amber-900 mb-1">
                    {insight.oduName}
                  </Text>
                  <Text className="text-gray-700 mb-2">
                    {insight.wisdom}
                  </Text>
                  <Text className="text-sm text-gray-500">
                    {insight.date}
                  </Text>
                </View>
                <View className="w-8 h-8 bg-amber-100 rounded-full flex items-center justify-center ml-3">
                  <Text className="text-amber-600 text-sm">→</Text>
                </View>
              </View>
            </TouchableOpacity>
          ))}
        </View>
      </View>

      {/* Quick Stats */}
      <View className="bg-gray-100 p-4">
        <Text className="text-lg font-bold text-gray-900 mb-4">Your Journey</Text>
        <View className="grid grid-cols-3 gap-3">
          <View className="bg-white p-3 rounded-lg">
            <Text className="text-2xl font-bold text-amber-600 text-center">47</Text>
            <Text className="text-sm text-gray-600 text-center">Casts Made</Text>
          </View>
          <View className="bg-white p-3 rounded-lg">
            <Text className="text-2xl font-bold text-blue-600 text-center">23</Text>
            <Text className="text-sm text-gray-600 text-center">Odù Learned</Text>
          </View>
          <View className="bg-white p-3 rounded-lg">
            <Text className="text-2xl font-bold text-green-600 text-center">15</Text>
            <Text className="text-sm text-gray-600 text-center">Day Streak</Text>
          </View>
        </View>
      </View>
    </SafeAreaView>
  )
}
