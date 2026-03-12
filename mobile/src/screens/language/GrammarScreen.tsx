/**
 * Grammar Learning Screen - Mobile
 * Complete grammar lessons and exercises for Yoruba language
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

interface GrammarLesson {
  id: string
  title: string
  yorubaTitle: string
  description: string
  yorubaDescription: string
  level: 'beginner' | 'intermediate' | 'advanced'
  duration: string
  exercises: number
  icon: string
  color: string
}

interface Exercise {
  id: string
  question: string
  yorubaQuestion: string
  options: string[]
  correctAnswer: number
  explanation: string
  yorubaExplanation: string
}

export default function GrammarScreen() {
  const navigation = useNavigation()
  const [loading, setLoading] = useState(true)
  const [selectedLevel, setSelectedLevel] = useState('all')
  const [currentLesson, setCurrentLesson] = useState<GrammarLesson | null>(null)

  const grammarLessons: GrammarLesson[] = [
    {
      id: 'sentence-structure',
      title: 'Sentence Structure',
      yorubaTitle: 'Àsẹ̀yọde Gbólóhùn',
      description: 'Learn basic Yoruba sentence patterns',
      yorubaDescription: 'Kọ́ àwọn àpẹẹrẹ gbólóhùn Yoruba',
      level: 'beginner',
      duration: '15 min',
      exercises: 8,
      icon: '📝',
      color: 'blue'
    },
    {
      id: 'noun-classes',
      title: 'Noun Classes',
      yorubaTitle: 'Ẹ̀ka Orúkọ',
      description: 'Understanding Yoruba noun classifications',
      yorubaDescription: 'Mọ̀ ẹ̀kọ́ orúkọ Yoruba',
      level: 'intermediate',
      duration: '20 min',
      exercises: 12,
      icon: '📚',
      color: 'green'
    },
    {
      id: 'verb-conjugation',
      title: 'Verb Conjugation',
      yorubaTitle: 'Ìyọ̀sẹ̀nú Ẹ̀rí',
      description: 'Master Yoruba verb tenses and forms',
      yorubaDescription: 'Ṣe akọ́ni ọ̀rọ̀ ìgbà Yoruba',
      level: 'intermediate',
      duration: '25 min',
      exercises: 15,
      icon: '🔄',
      color: 'purple'
    },
    {
      id: 'tone-marking',
      title: 'Tone Marking',
      yorubaTitle: 'Àmì-ọ̀rọ̀',
      description: 'Advanced tone marking and pronunciation',
      yorubaDescription: 'Àmì-ọ̀rọ̀ àgbà àti àgbọ́nọ́rọ̀',
      level: 'advanced',
      duration: '30 min',
      exercises: 20,
      icon: '🎵',
      color: 'orange'
    }
  ]

  const sampleExercises: Exercise[] = [
    {
      id: '1',
      question: 'Choose the correct sentence structure',
      yorubaQuestion: 'Yan àpẹẹrẹ tó tọ́',
      options: [
        'Mo jẹun ounje',
        'Mo je ounje',
        'Mo ounje je',
        'Ounje mo je'
      ],
      correctAnswer: 1,
      explanation: 'Subject + Verb + Object is the basic Yoruba sentence structure',
      yorubaExplanation: 'Àjọ́ + Ẹ̀rí + Ohun-ẹ̀rọ̀ ni àsẹ̀yọde gbólóhùn Yoruba'
    }
  ]

  useEffect(() => {
    setTimeout(() => setLoading(false), 1000)
  }, [])

  const handleLessonPress = (lesson: GrammarLesson) => {
    setCurrentLesson(lesson)
    Alert.alert(
      lesson.title,
      `${lesson.description}\n\nDuration: ${lesson.duration}\nExercises: ${lesson.exercises}`,
      [
        {
          text: 'Start Lesson',
          onPress: () => navigation.navigate('GrammarLesson', { lessonId: lesson.id })
        },
        {
          text: 'Cancel',
          style: 'cancel'
        }
      ]
    )
  }

  const handleLevelFilter = (level: string) => {
    setSelectedLevel(level)
  }

  const filteredLessons = selectedLevel === 'all' 
    ? grammarLessons 
    : grammarLessons.filter(lesson => lesson.level === selectedLevel)

  if (loading) {
    return (
      <SafeAreaView className="flex-1 bg-green-50 justify-center items-center">
        <ActivityIndicator size="large" color="#059669" />
        <Text className="mt-4 text-green-600">Loading Grammar Lessons...</Text>
      </SafeAreaView>
    )
  }

  return (
    <SafeAreaView className="flex-1 bg-green-50">
      {/* Header */}
      <View className="bg-gradient-to-r from-green-600 to-emerald-600 p-6">
        <Text className="text-2xl font-bold text-white mb-2">
          Grammar Lessons
        </Text>
        <Text className="text-green-100 text-base">
          Master Yoruba sentence structure and patterns
        </Text>
      </View>

      {/* Level Filter */}
      <View className="px-4 py-3">
        <ScrollView horizontal showsHorizontalScrollIndicator={false}>
          <View className="flex-row space-x-2">
            {[
              { id: 'all', name: 'All Levels', yoruba: 'Gbogbo ìpele' },
              { id: 'beginner', name: 'Beginner', yoruba: 'Àkọ́bẹ̀rẹ̀' },
              { id: 'intermediate', name: 'Intermediate', yoruba: 'Arákúnrin' },
              { id: 'advanced', name: 'Advanced', yoruba: 'Àgbára' }
            ].map((level) => (
              <TouchableOpacity
                key={level.id}
                onPress={() => handleLevelFilter(level.id)}
                className={`px-4 py-2 rounded-full ${
                  selectedLevel === level.id
                    ? 'bg-green-600'
                    : 'bg-white border border-green-200'
                }`}
              >
                <Text className={`${
                  selectedLevel === level.id ? 'text-white' : 'text-green-600'
                } font-medium text-sm`}>
                  {level.name}
                </Text>
              </TouchableOpacity>
            ))}
          </View>
        </ScrollView>
      </View>

      {/* Grammar Lessons */}
      <View className="px-4 mb-6">
        <Text className="text-xl font-bold text-gray-900 mb-4">
          Grammar Lessons ({filteredLessons.length})
        </Text>
        <View className="space-y-4">
          {filteredLessons.map((lesson) => (
            <TouchableOpacity
              key={lesson.id}
              onPress={() => handleLessonPress(lesson)}
              className={`bg-${lesson.color}-50 p-4 rounded-lg border-2 border-${lesson.color}-200`}
            >
              <View className="flex items-center">
                <View className={`w-12 h-12 bg-${lesson.color}-100 rounded-lg flex items-center justify-center mr-4`}>
                  <Text className="text-2xl">{lesson.icon}</Text>
                </View>
                <View className="flex-1">
                  <Text className={`text-lg font-semibold text-${lesson.color}-900 mb-1`}>
                    {lesson.title}
                  </Text>
                  <Text className={`text-sm text-${lesson.color}-600 mb-1`}>
                    {lesson.yorubaTitle}
                  </Text>
                  <Text className="text-gray-700 mb-2">
                    {lesson.description}
                  </Text>
                  <View className="flex items-center justify-between">
                    <View className="flex items-center space-x-3">
                      <Text className={`text-xs text-${lesson.color}-600 bg-${lesson.color}-100 px-2 py-1 rounded-full`}>
                        {lesson.level}
                      </Text>
                      <Text className="text-xs text-gray-500">
                        {lesson.duration}
                      </Text>
                    </View>
                    <Text className="text-xs text-gray-500">
                      {lesson.exercises} exercises
                    </Text>
                  </View>
                </View>
                <View className="w-8 h-8 bg-gray-200 rounded-full flex items-center justify-center ml-3">
                  <Text className="text-gray-600 text-sm">→</Text>
                </View>
              </View>
            </TouchableOpacity>
          ))}
        </View>
      </View>

      {/* Sample Exercise */}
      <View className="bg-white m-4 p-4 rounded-lg shadow-sm border border-green-200">
        <Text className="text-lg font-semibold text-green-900 mb-3">
          Try a Sample Exercise
        </Text>
        <View className="bg-gray-50 p-3 rounded-lg mb-3">
          <Text className="text-gray-800 mb-3">
            {sampleExercises[0].yorubaQuestion}
          </Text>
          <View className="space-y-2">
            {sampleExercises[0].options.map((option, index) => (
              <TouchableOpacity
                key={index}
                className={`p-3 rounded-lg border ${
                  index === sampleExercises[0].correctAnswer
                    ? 'bg-green-100 border-green-500'
                    : 'bg-white border-gray-200'
                }`}
              >
                <Text className="text-gray-800">{option}</Text>
              </TouchableOpacity>
            ))}
          </View>
        </View>
        <Text className="text-sm text-gray-600">
          {sampleExercises[0].yorubaExplanation}
        </Text>
      </View>

      {/* Progress Stats */}
      <View className="bg-gray-100 p-4">
        <Text className="text-lg font-bold text-gray-900 mb-4">Your Grammar Progress</Text>
        <View className="grid grid-cols-3 gap-3">
          <View className="bg-white p-3 rounded-lg">
            <Text className="text-2xl font-bold text-green-600 text-center">12</Text>
            <Text className="text-sm text-gray-600 text-center">Lessons Completed</Text>
          </View>
          <View className="bg-white p-3 rounded-lg">
            <Text className="text-2xl font-bold text-blue-600 text-center">85%</Text>
            <Text className="text-sm text-gray-600 text-center">Accuracy Rate</Text>
          </View>
          <View className="bg-white p-3 rounded-lg">
            <Text className="text-2xl font-bold text-purple-600 text-center">7</Text>
            <Text className="text-sm text-gray-600 text-center">Day Streak</Text>
          </View>
        </View>
      </View>
    </SafeAreaView>
  )
}
