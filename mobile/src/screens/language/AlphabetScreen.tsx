/**
 * Alphabet Learning Screen - Mobile
 * Interactive Yoruba alphabet learning with special characters and tone marks
 */

import React, { useState, useEffect } from 'react'
import { 
  View, 
  Text, 
  ScrollView, 
  TouchableOpacity, 
  ActivityIndicator,
  Alert
} from 'react-native'
import { useNavigation } from '@react-navigation/native'
import { SafeAreaView } from 'react-native-safe-area-context'

interface AlphabetItem {
  letter: string
  yoruba: string
  pronunciation: string
  example: string
  audio: string
  tone?: 'high' | 'mid' | 'low'
}

interface ToneMark {
  mark: string
  yoruba: string
  symbol: string
  description: string
  yorubaDescription: string
}

export default function AlphabetScreen() {
  const navigation = useNavigation()
  const [loading, setLoading] = useState(true)
  const [currentLetter, setCurrentLetter] = useState(0)
  const [showToneMarks, setShowToneMarks] = useState(false)

  const alphabetData: AlphabetItem[] = [
    { letter: 'A', yoruba: 'A', pronunciation: 'ah', example: 'ara (body)', audio: 'a' },
    { letter: 'B', yoruba: 'B', pronunciation: 'bee', example: 'baba (father)', audio: 'b' },
    { letter: 'D', yoruba: 'D', pronunciation: 'dee', example: 'dúdú (peace)', audio: 'd' },
    { letter: 'E', yoruba: 'E', pronunciation: 'eh', example: 'ẹ̀kọ́ (friend)', audio: 'e' },
    { letter: 'Ẹ', yoruba: 'Ẹ', pronunciation: 'eh (open e)', example: 'ẹ̀rín (walk)', audio: 'e' },
    { letter: 'F', yoruba: 'F', pronunciation: 'f', example: 'fẹ́mi (love)', audio: 'f' },
    { letter: 'G', yoruba: 'G', pronunciation: 'g', example: 'gàárọ̀ (market)', audio: 'g' },
    { letter: 'GB', yoruba: 'GB', pronunciation: 'gb (hard g)', example: 'gbàgbá (break)', audio: 'gb' },
    { letter: 'H', yoruba: 'H', pronunciation: 'h', example: 'hà (hunger)', audio: 'h' },
    { letter: 'I', yoruba: 'I', pronunciation: 'ee', example: 'ìyá (eat)', audio: 'i' },
    { letter: 'J', yoruba: 'J', pronunciation: 'j', example: 'jẹ́jẹ́ (food)', audio: 'j' },
    { letter: 'K', yoruba: 'K', pronunciation: 'k', example: 'kòkò (don\'t)', audio: 'k' },
    { letter: 'L', yoruba: 'L', pronunciation: 'l', example: 'lọ́la (road)', audio: 'l' },
    { letter: 'M', yoruba: 'M', pronunciation: 'm', example: 'mí (drink)', audio: 'm' },
    { letter: 'N', yoruba: 'N', pronunciation: 'n', example: 'ní (have/has)', audio: 'n' },
    { letter: 'Ǹ', yoruba: 'Ǹ', pronunciation: 'en (open n)', example: 'Ǹ̀jì (see)', audio: 'n' },
    { letter: 'O', yoruba: 'O', pronunciation: 'oh', example: 'òkù (boat)', audio: 'o' },
    { letter: 'Ọ', yoruba: 'Ọ', pronunciation: 'oh (open o)', example: 'ọ̀ràn (work)', audio: 'o' },
    { letter: 'P', yoruba: 'P', pronunciation: 'p', example: 'púpọ̀ (beauty)', audio: 'p' },
    { letter: 'R', yoruba: 'R', pronunciation: 'r', example: 'rírò (think)', audio: 'r' },
    { letter: 'S', yoruba: 'S', pronunciation: 's', example: 'sùn (sleep)', audio: 's' },
    { letter: 'Ṣ', yoruba: 'Ṣ', pronunciation: 'sh (dot s)', example: 'ṣe (eat)', audio: 'sh' },
    { letter: 'T', yoruba: 'T', pronunciation: 't', example: 'tán (play)', audio: 't' },
    { letter: 'U', yoruba: 'U', pronunciation: 'oo', example: 'un (die)', audio: 'u' },
    { letter: 'W', yoruba: 'W', pronunciation: 'w (like yes)', example: 'wò (see)', audio: 'w' },
    { letter: 'Y', yoruba: 'Y', pronunciation: 'y (like yes)', example: 'yìí (this)', audio: 'y' }
  ]

  const toneMarks: ToneMark[] = [
    {
      mark: 'High (´)',
      yoruba: 'Àmì Gíga',
      symbol: 'á',
      description: 'Acute accent for high tone',
      yorubaDescription: 'Àmì àkọ́kọ́ fún gíga'
    },
    {
      mark: 'Mid (none)',
      yoruba: 'Àmì Aarin',
      symbol: 'a',
      description: 'No mark for mid tone',
      yorubaDescription: 'Kò sí àmì fún aarin'
    },
    {
      mark: 'Low (`)',
      yoruba: 'Àmì Ìsàlẹ̀',
      symbol: 'à',
      description: 'Grave accent for low tone',
      yorubaDescription: 'Àmì ìsàlẹ̀ fún ìsàlẹ̀'
    }
  ]

  useEffect(() => {
    setTimeout(() => setLoading(false), 500)
  }, [])

  const handleLetterPress = (letter: AlphabetItem) => {
    Alert.alert(
      'Letter Details',
      `${letter.letter} - ${letter.pronunciation}\n\nExample: ${letter.example}\n\nTap to hear pronunciation`,
      [
        {
          text: 'Play Audio',
          onPress: () => {
            // Audio playback implementation
            console.log(`Playing audio for ${letter.audio}`)
          }
        }
      ]
    )
  }

  const handleToneMarkPress = (tone: ToneMark) => {
    Alert.alert(
      'Tone Mark Information',
      `${tone.mark}\n\nSymbol: ${tone.symbol}\n\n${tone.description}`,
      [{ text: 'OK' }]
    )
  }

  if (loading) {
    return (
      <SafeAreaView className="flex-1 bg-blue-50 justify-center items-center">
        <ActivityIndicator size="large" color="#059669" />
        <Text className="mt-4 text-blue-600">Loading Alphabet...</Text>
      </SafeAreaView>
    )
  }

  return (
    <SafeAreaView className="flex-1 bg-blue-50">
      {/* Header */}
      <View className="bg-gradient-to-r from-blue-600 to-indigo-600 p-6">
        <Text className="text-2xl font-bold text-white mb-2">
          Yoruba Alphabet & Pronunciation
        </Text>
        <Text className="text-blue-100 text-base">
          Learn letters, special characters, and tone marks
        </Text>
      </View>

      <ScrollView className="flex-1">
        {/* Toggle Section */}
        <View className="bg-white m-4 p-4 rounded-lg shadow-sm">
          <View className="flex-row justify-between items-center mb-4">
            <Text className="text-lg font-semibold text-gray-900">
              {showToneMarks ? 'Tone Marks' : 'Alphabet Letters'}
            </Text>
            <TouchableOpacity
              onPress={() => setShowToneMarks(!showToneMarks)}
              className="bg-blue-500 px-4 py-2 rounded-lg"
            >
              <Text className="text-white font-medium">
                {showToneMarks ? 'Show Alphabet' : 'Show Tones'}
              </Text>
            </TouchableOpacity>
          </View>

          {!showToneMarks ? (
            <View className="space-y-3">
              {toneMarks.map((tone, index) => (
                <TouchableOpacity
                  key={index}
                  onPress={() => handleToneMarkPress(tone)}
                  className="bg-blue-50 p-4 rounded-lg border-2 border-blue-200"
                >
                  <View className="flex items-center">
                    <View className="w-16 h-16 bg-blue-100 rounded-lg flex items-center justify-center mr-4">
                      <Text className="text-2xl font-bold text-blue-600">{tone.symbol}</Text>
                    </View>
                    <View className="flex-1">
                      <Text className="text-lg font-semibold text-blue-900 mb-1">
                        {tone.mark}
                      </Text>
                      <Text className="text-sm text-blue-600">
                        {tone.description}
                      </Text>
                      <Text className="text-xs text-blue-500 mt-1">
                        {tone.yorubaDescription}
                      </Text>
                    </View>
                  </View>
                </TouchableOpacity>
              ))}
            </View>
          ) : (
            <View className="grid grid-cols-2 gap-3">
              {alphabetData.map((letter, index) => (
                <TouchableOpacity
                  key={index}
                  onPress={() => handleLetterPress(letter)}
                  className={`bg-white p-4 rounded-lg border-2 ${
                    currentLetter === index 
                      ? 'border-blue-500 bg-blue-50' 
                      : 'border-gray-200'
                  }`}
                >
                  <View className="items-center">
                    <Text className={`text-3xl font-bold mb-2 ${
                      currentLetter === index ? 'text-blue-600' : 'text-gray-900'
                    }`}>
                      {letter.yoruba}
                    </Text>
                    <Text className="text-sm text-gray-600 mb-1">
                      {letter.pronunciation}
                    </Text>
                    <Text className="text-xs text-gray-500">
                      {letter.example}
                    </Text>
                    <TouchableOpacity
                      className="mt-2 bg-blue-500 px-3 py-1 rounded-full"
                      onPress={() => {
                        // Audio playback implementation
                        console.log(`Playing audio for ${letter.audio}`)
                      }}
                    >
                      <Text className="text-white text-xs font-medium">🔊 Play</Text>
                    </TouchableOpacity>
                  </View>
                </TouchableOpacity>
              ))}
            </View>
          )}
        </View>

        {/* Progress Stats */}
        <View className="bg-gray-100 p-4">
          <Text className="text-lg font-bold text-gray-900 mb-4">Learning Progress</Text>
          <View className="grid grid-cols-3 gap-3">
            <View className="bg-white p-3 rounded-lg">
              <Text className="text-2xl font-bold text-blue-600 text-center">25</Text>
              <Text className="text-sm text-gray-600 text-center">Letters Learned</Text>
            </View>
            <View className="bg-white p-3 rounded-lg">
              <Text className="text-2xl font-bold text-green-600 text-center">3</Text>
              <Text className="text-sm text-gray-600 text-center">Tone Marks</Text>
            </View>
            <View className="bg-white p-3 rounded-lg">
              <Text className="text-2xl font-bold text-purple-600 text-center">89%</Text>
              <Text className="text-sm text-gray-600 text-center">Accuracy</Text>
            </View>
          </View>
        </View>

        {/* Practice Section */}
        <View className="bg-white m-4 p-4 rounded-lg shadow-sm">
          <Text className="text-lg font-semibold text-gray-900 mb-4">Practice Exercises</Text>
          <View className="space-y-3">
            <TouchableOpacity
              className="bg-green-50 p-4 rounded-lg border-2 border-green-200"
              onPress={() => navigation.navigate('AlphabetQuiz')}
            >
              <Text className="text-green-800 font-medium text-center">Letter Recognition Quiz</Text>
            </TouchableOpacity>
            <TouchableOpacity
              className="bg-purple-50 p-4 rounded-lg border-2 border-purple-200"
              onPress={() => navigation.navigate('TonePractice')}
            >
              <Text className="text-purple-800 font-medium text-center">Tone Practice</Text>
            </TouchableOpacity>
            <TouchableOpacity
              className="bg-blue-50 p-4 rounded-lg border-2 border-blue-200"
              onPress={() => navigation.navigate('WritingPractice')}
            >
              <Text className="text-blue-800 font-medium text-center">Writing Practice</Text>
            </TouchableOpacity>
          </View>
        </View>
      </ScrollView>
    </SafeAreaView>
  )
}
