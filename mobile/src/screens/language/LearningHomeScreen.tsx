/**
 * Language Learning Home Screen - Mobile
 * Main hub for Yoruba language learning with all learning paths and modules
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
import { useNavigation } from '@react-navigation/native'
import { SafeAreaView } from 'react-native-safe-area-context'

interface LearningPath {
  id: string
  name: string
  yorubaName: string
  description: string
  yorubaDescription: string
  duration: string
  color: string
  icon: string
  progress: number
}

interface QuickAccess {
  id: string
  name: string
  yorubaName: string
  description: string
  icon: string
  color: string
}

export default function LearningHomeScreen() {
  const navigation = useNavigation()
  const [loading, setLoading] = useState(true)
  const [userProgress, setUserProgress] = useState(0)

  const learningPaths: LearningPath[] = [
    {
      id: 'beginner',
      name: 'Beginner Path',
      yorubaName: 'Àkọ́bẹ̀rẹ̀',
      description: 'Start with fundamentals of Yoruba language',
      yorubaDescription: 'Bẹ̀rẹ̀ pẹ̀lú àkọ́kọ́',
      duration: '3 weeks',
      color: 'green',
      icon: '🌱',
      progress: 65
    },
    {
      id: 'intermediate',
      name: 'Intermediate Path',
      yorubaName: 'Arákúnrin-arákú',
      description: 'Build proficiency in grammar and vocabulary',
      yorubaDescription: 'Kó ìmọ̀ràn nípa àsẹ̀yọ́de àti àgbékọ̀rọ̀ ọ̀rọ̀',
      duration: '6 weeks',
      color: 'blue',
      icon: '🌿',
      progress: 40
    },
    {
      id: 'advanced',
      name: 'Advanced Path',
      yorubaName: 'Àgbára',
      description: 'Achieve fluency with cultural expressions',
      yorubaDescription: 'Ṣe àgbà pẹ̀lú àwọn ìbáni ẹ̀yà',
      duration: '8 weeks',
      color: 'purple',
      icon: '🌺',
      progress: 25
    }
  ]

  const quickAccess: QuickAccess[] = [
    {
      id: 'alphabet',
      name: 'Alphabet',
      yorubaName: 'Alfabẹ́ẹ̀tì',
      description: 'Learn Yoruba alphabet with special characters',
      icon: '📝',
      color: 'blue'
    },
    {
      id: 'pronunciation',
      name: 'Pronunciation',
      yorubaName: 'Àgbọ́nọ́rọ̀',
      description: 'Master tones and pronunciation',
      icon: '🎤',
      color: 'purple'
    },
    {
      id: 'grammar',
      name: 'Grammar',
      yorubaName: 'Àsẹ̀yọ́de',
      description: 'Learn sentence structure and parts of speech',
      icon: '📖',
      color: 'green'
    },
    {
      id: 'vocabulary',
      name: 'Vocabulary',
      yorubaName: 'Àgbékọ̀rọ̀ Ọ̀rọ̀',
      description: 'Build comprehensive word knowledge',
      icon: '📚',
      color: 'orange'
    },
    {
      id: 'culture',
      name: 'Culture',
      yorubaName: 'Àjọ̀dún',
      description: 'Explore cultural expressions and traditions',
      icon: '🌍',
      color: 'amber'
    },
    {
      id: 'conversation',
      name: 'Conversation',
      yorubaName: 'Ìbáṣepọ̀',
      description: 'Practice real-world conversations',
      icon: '💬',
      color: 'teal'
    }
  ]

  useEffect(() => {
    // Simulate loading user data
    setTimeout(() => {
      setLoading(false)
      setUserProgress(45) // Overall progress percentage
    }, 1000)
  }, [])

  const handlePathPress = (pathId: string) => {
    switch (pathId) {
      case 'beginner':
        navigation.navigate('Alphabet')
        break
      case 'intermediate':
        navigation.navigate('Grammar')
        break
      case 'advanced':
        navigation.navigate('Culture')
        break
    }
  }

  const handleQuickAccess = (moduleId: string) => {
    navigation.navigate(moduleId)
  }

  if (loading) {
    return (
      <SafeAreaView className="flex-1 bg-gray-50 justify-center items-center">
        <ActivityIndicator size="large" color="#059669" />
        <Text className="mt-4 text-gray-600">Loading Language Learning...</Text>
      </SafeAreaView>
    )
  }

  return (
    <SafeAreaView className="flex-1 bg-gray-50">
      <ScrollView className="flex-1">
        {/* Header */}
        <View className="bg-gradient-to-r from-teal-600 to-cyan-600 p-6">
          <Text className="text-2xl font-bold text-white mb-2">
            Learn Yoruba Language
          </Text>
          <Text className="text-teal-100 text-base">
            Comprehensive mobile learning experience
          </Text>
        </View>

        {/* Progress Overview */}
        <View className="bg-white m-4 p-4 rounded-lg shadow-sm">
          <View className="flex justify-between items-center mb-2">
            <Text className="text-lg font-semibold text-gray-900">Overall Progress</Text>
            <Text className="text-2xl font-bold text-teal-600">{userProgress}%</Text>
          </View>
          <View className="w-full bg-gray-200 rounded-full h-3">
            <View 
              className="bg-gradient-to-r from-teal-500 to-cyan-500 h-3 rounded-full"
              style={{ width: `${userProgress}%` }}
            />
          </View>
        </View>

        {/* Learning Paths */}
        <View className="px-4 mb-6">
          <Text className="text-xl font-bold text-gray-900 mb-4">Learning Paths</Text>
          <View className="space-y-4">
            {learningPaths.map((path) => (
              <TouchableOpacity
                key={path.id}
                onPress={() => handlePathPress(path.id)}
                className="bg-white p-4 rounded-lg shadow-sm border-2 border-gray-100"
              >
                <View className="flex items-center">
                  <View className={`w-12 h-12 bg-${path.color}-100 rounded-lg flex items-center justify-center mr-4`}>
                    <Text className="text-2xl">{path.icon}</Text>
                  </View>
                  <View className="flex-1">
                    <Text className="text-lg font-semibold text-gray-900 mb-1">
                      {path.name}
                    </Text>
                    <Text className="text-sm text-gray-600 mb-2">
                      {path.description}
                    </Text>
                    <View className="flex items-center justify-between">
                      <Text className={`text-sm font-medium text-${path.color}-600`}>
                        {path.duration}
                      </Text>
                      <Text className="text-sm text-gray-500">
                        {path.progress}% complete
                      </Text>
                    </View>
                  </View>
                </View>
              </TouchableOpacity>
            ))}
          </View>
        </View>

        {/* Quick Access */}
        <View className="px-4 mb-6">
          <Text className="text-xl font-bold text-gray-900 mb-4">Quick Access</Text>
          <View className="grid grid-cols-2 gap-4">
            {quickAccess.map((item) => (
              <TouchableOpacity
                key={item.id}
                onPress={() => handleQuickAccess(item.id)}
                className={`bg-${item.color}-50 p-4 rounded-lg border-2 border-${item.color}-200`}
              >
                <View className="items-center">
                  <Text className="text-2xl mb-2">{item.icon}</Text>
                  <Text className={`text-base font-semibold text-${item.color}-900 text-center`}>
                    {item.name}
                  </Text>
                  <Text className={`text-sm text-${item.color}-600 text-center mt-1`}>
                    {item.description}
                  </Text>
                </View>
              </TouchableOpacity>
            ))}
          </View>
        </View>

        {/* Stats Overview */}
        <View className="bg-gray-100 p-4">
          <Text className="text-lg font-bold text-gray-900 mb-4">Your Learning Stats</Text>
          <View className="grid grid-cols-2 gap-4">
            <View className="bg-white p-3 rounded-lg">
              <Text className="text-2xl font-bold text-blue-600 text-center">47</Text>
              <Text className="text-sm text-gray-600 text-center">Lessons Completed</Text>
            </View>
            <View className="bg-white p-3 rounded-lg">
              <Text className="text-2xl font-bold text-green-600 text-center">12</Text>
              <Text className="text-sm text-gray-600 text-center">Day Streak</Text>
            </View>
            <View className="bg-white p-3 rounded-lg">
              <Text className="text-2xl font-bold text-purple-600 text-center">234</Text>
              <Text className="text-sm text-gray-600 text-center">Words Learned</Text>
            </View>
            <View className="bg-white p-3 rounded-lg">
              <Text className="text-2xl font-bold text-orange-600 text-center">89%</Text>
              <Text className="text-sm text-gray-600 text-center">Accuracy Rate</Text>
            </View>
          </View>
        </View>
      </ScrollView>
    </SafeAreaView>
  )
}
