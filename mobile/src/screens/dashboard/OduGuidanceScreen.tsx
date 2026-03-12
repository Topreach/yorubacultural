/**
 * Odù Guidance Screen - Mobile
 * Symbolic reflection and Odù wisdom guidance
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

interface OduGuidance {
  id: string
  name: string
  yorubaName: string
  type: 'daily' | 'reflection' | 'wisdom'
  description: string
  icon: string
  color: string
}

interface RecentGuidance {
  id: string
  oduName: string
  date: string
  wisdom: string
  reflection: string
}

export default function OduGuidanceScreen() {
  const navigation = useNavigation()
  const [loading, setLoading] = useState(true)
  const [selectedGuidance, setSelectedGuidance] = useState<string | null>(null)

  const guidanceOptions: OduGuidance[] = [
    {
      id: 'daily-casting',
      name: 'Daily Casting',
      yorubaName: 'Ìdánwò Ojoojúmọ́',
      type: 'daily',
      description: 'Receive your personalized Odù guidance for today',
      icon: '🎯',
      color: 'purple'
    },
    {
      id: 'symbolic-reflection',
      name: 'Symbolic Reflection',
      yorubaName: 'Ìwòye Àmì',
      type: 'reflection',
      description: 'Deep dive into Odù meanings and interpretations',
      icon: '🔮',
      color: 'indigo'
    },
    {
      id: 'wisdom-library',
      name: 'Wisdom Library',
      yorubaName: 'Ìkọ́wé Ìmọ̀tán',
      type: 'wisdom',
      description: 'Explore the complete collection of Odù wisdom',
      icon: '📚',
      color: 'blue'
    },
    {
      id: 'personal-journey',
      name: 'Personal Journey',
      yorubaName: 'Ìrìn-àjò Ọ̀kàn',
      type: 'reflection',
      description: 'Track your spiritual and cultural growth path',
      icon: '🛤️',
      color: 'teal'
    }
  ]

  const recentGuidance: RecentGuidance[] = [
    {
      id: '1',
      oduName: 'Ìrètẹ̀',
      date: 'Today',
      wisdom: 'Patience and perseverance lead to success',
      reflection: 'Today is a day for steady progress. Your efforts will bear fruit through persistence.'
    },
    {
      id: '2',
      oduName: 'Òwọ́nrín',
      date: 'Yesterday',
      wisdom: 'Knowledge without action is meaningless',
      reflection: 'You have learned valuable lessons. Now is the time to apply them in your daily life.'
    },
    {
      id: '3',
      oduName: 'Òbàrà',
      date: '2 days ago',
      wisdom: 'Unity and cooperation bring prosperity',
      reflection: 'Collaborate with others. Your combined strength will achieve greater results.'
    }
  ]

  useEffect(() => {
    setTimeout(() => setLoading(false), 1000)
  }, [])

  const handleGuidancePress = (guidanceId: string) => {
    switch (guidanceId) {
      case 'daily-casting':
        navigation.navigate('OduCasting')
        break
      case 'symbolic-reflection':
        navigation.navigate('SymbolicReflection')
        break
      case 'wisdom-library':
        navigation.navigate('WisdomLibrary')
        break
      case 'personal-journey':
        navigation.navigate('PersonalJourney')
        break
    }
  }

  const handleRecentGuidance = (guidance: RecentGuidance) => {
    Alert.alert(
      guidance.oduName,
      `${guidance.wisdom}\n\n${guidance.reflection}\n\n${guidance.date}`,
      [{ text: 'OK' }]
    )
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

  if (loading) {
    return (
      <SafeAreaView className="flex-1 bg-purple-50 justify-center items-center">
        <ActivityIndicator size="large" color="#7C3AED" />
        <Text className="mt-4 text-purple-600">Loading Odù Guidance...</Text>
      </SafeAreaView>
    )
  }

  return (
    <SafeAreaView className="flex-1 bg-purple-50">
      {/* Header */}
      <View className="bg-gradient-to-r from-purple-600 to-indigo-600 p-6">
        <Text className="text-2xl font-bold text-white mb-2">
          Odù Guidance
        </Text>
        <Text className="text-purple-100 text-base">
          Symbolic reflection and ancient wisdom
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

      {/* Guidance Options */}
      <View className="px-4 mb-6">
        <Text className="text-xl font-bold text-gray-900 mb-4">Guidance Options</Text>
        <View className="space-y-4">
          {guidanceOptions.map((guidance) => (
            <TouchableOpacity
              key={guidance.id}
              onPress={() => handleGuidancePress(guidance.id)}
              className={`bg-${guidance.color}-50 p-4 rounded-lg border-2 border-${guidance.color}-200`}
            >
              <View className="flex items-center">
                <View className={`w-12 h-12 bg-${guidance.color}-100 rounded-lg flex items-center justify-center mr-4`}>
                  <Text className="text-2xl">{guidance.icon}</Text>
                </View>
                <View className="flex-1">
                  <Text className={`text-lg font-semibold text-${guidance.color}-900 mb-1`}>
                    {guidance.name}
                  </Text>
                  <Text className={`text-sm text-${guidance.color}-600 mb-1`}>
                    {guidance.yorubaName}
                  </Text>
                  <Text className="text-gray-700">
                    {guidance.description}
                  </Text>
                </View>
                <View className="w-8 h-8 bg-gray-200 rounded-full flex items-center justify-center">
                  <Text className="text-gray-600 text-sm">→</Text>
                </View>
              </View>
            </TouchableOpacity>
          ))}
        </View>
      </View>

      {/* Recent Guidance */}
      <View className="px-4 mb-6">
        <Text className="text-xl font-bold text-gray-900 mb-4">Recent Guidance</Text>
        <View className="space-y-3">
          {recentGuidance.map((guidance) => (
            <TouchableOpacity
              key={guidance.id}
              onPress={() => handleRecentGuidance(guidance)}
              className="bg-white p-4 rounded-lg shadow-sm border border-purple-200"
            >
              <View className="flex justify-between items-start">
                <View className="flex-1">
                  <View className="flex items-center mb-2">
                    <View className="w-8 h-8 bg-purple-100 rounded-full flex items-center justify-center mr-3">
                      <Text className="text-purple-600 text-sm font-bold">🎯</Text>
                    </View>
                    <Text className="text-lg font-semibold text-purple-900">
                      {guidance.oduName}
                    </Text>
                  </View>
                  <Text className="text-gray-800 font-medium mb-2">
                    {guidance.wisdom}
                  </Text>
                  <Text className="text-gray-600 text-sm mb-2">
                    {guidance.reflection}
                  </Text>
                  <Text className="text-gray-500 text-xs">
                    {guidance.date}
                  </Text>
                </View>
              </View>
            </TouchableOpacity>
          ))}
        </View>
      </View>

      {/* Journey Stats */}
      <View className="bg-gray-100 p-4">
        <Text className="text-lg font-bold text-gray-900 mb-4">Your Spiritual Journey</Text>
        <View className="grid grid-cols-3 gap-3">
          <View className="bg-white p-3 rounded-lg">
            <Text className="text-2xl font-bold text-purple-600 text-center">47</Text>
            <Text className="text-sm text-gray-600 text-center">Castings</Text>
          </View>
          <View className="bg-white p-3 rounded-lg">
            <Text className="text-2xl font-bold text-indigo-600 text-center">23</Text>
            <Text className="text-sm text-gray-600 text-center">Odù Learned</Text>
          </View>
          <View className="bg-white p-3 rounded-lg">
            <Text className="text-2xl font-bold text-blue-600 text-center">15</Text>
            <Text className="text-sm text-gray-600 text-center">Day Streak</Text>
          </View>
        </View>
      </View>
    </SafeAreaView>
  )
}
