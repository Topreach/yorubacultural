/**
 * Home Screen for Mobile App
 * Main dashboard with cultural content and quick access to features
 */

import React, { useEffect, useState } from 'react'
import {
  View,
  Text,
  ScrollView,
  TouchableOpacity,
  StyleSheet,
  Dimensions,
  RefreshControl,
} from 'react-native'
import { useNavigation } from '@react-navigation/native'
import { StackNavigationProp } from '@react-navigation/stack'

import { useAppStore } from '../../store/appStore'
import { MobileAuthService } from '../../services/MobileAuthService'
import { NotificationService } from '../../services/NotificationService'

// Components (to be created)
import { CulturalCard } from '../../components/cultural/CulturalCard'
import { DailyWisdom } from '../../components/odu-insight/DailyWisdom'
import { QuickActions } from '../../components/common/QuickActions'
import { LoadingSpinner } from '../../components/common/LoadingSpinner'

type RootStackParamList = {
  OduInsight: undefined
  Culture: undefined
  Profile: undefined
}

type HomeScreenNavigationProp = StackNavigationProp<RootStackParamList, 'Home'>

const { width: screenWidth } = Dimensions.get('window')

export function HomeScreen() {
  const navigation = useNavigation<HomeScreenNavigationProp>()
  const { user, language, theme, addNotification } = useAppStore()
  const [refreshing, setRefreshing] = useState(false)
  const [dailyWisdom, setDailyWisdom] = useState<any>(null)
  const [featuredContent, setFeaturedContent] = useState<any[]>([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    loadHomeContent()
  }, [])

  const loadHomeContent = async () => {
    try {
      setLoading(true)
      
      // Load daily wisdom
      await loadDailyWisdom()
      
      // Load featured content
      await loadFeaturedContent()
      
    } catch (error) {
      console.error('Failed to load home content:', error)
      addNotification({
        type: 'error',
        title: 'Loading Error',
        message: 'Failed to load home content. Please try again.',
      })
    } finally {
      setLoading(false)
    }
  }

  const loadDailyWisdom = async () => {
    try {
      // This would fetch from API
      const wisdom = {
        id: '1',
        title: language === 'yo' ? 'Ìbàṣepọ̀ Àṣà' : 'Character Connection',
        proverb: language === 'yo' 
          ? 'Ìwà lẹ̀ṣiń, ẹ̀ṣiń lẹ̀ṣiwà' 
          : 'Character is the essence of being, being is the essence of character',
        oduName: 'Ògúndá',
        category: 'character',
      }
      setDailyWisdom(wisdom)
    } catch (error) {
      console.error('Failed to load daily wisdom:', error)
    }
  }

  const loadFeaturedContent = async () => {
    try {
      // This would fetch from API
      const content = [
        {
          id: '1',
          title: language === 'yo' ? 'Ìtàn Orisa' : 'Orisa Stories',
          description: language === 'yo' 
            ? 'Kọ́kàńrín àwọn ìtàn àwọn Orisa' 
            : 'Explore the stories of the Orisa',
          type: 'stories',
          image: 'orisa-stories',
        },
        {
          id: '2',
          title: language === 'yo' 
            ? 'Àkójọpọ̀ Odù' 
            : 'Odù Collection',
          description: language === 'yo' 
            ? 'Ẹ kọ́kàńrín àwọn Odù 256' 
            : 'Explore all 256 Odù',
          type: 'odu',
          image: 'odu-collection',
        },
        {
          id: '3',
          title: language === 'yo' 
            ? 'Èdè Yorùbá' 
            : 'Yoruba Language',
          description: language === 'yo' 
            ? 'Kọ́ ẹ̀kọ́ Yorùbá' 
            : 'Learn the Yoruba language',
          type: 'language',
          image: 'yoruba-language',
        },
      ]
      setFeaturedContent(content)
    } catch (error) {
      console.error('Failed to load featured content:', error)
    }
  }

  const onRefresh = async () => {
    setRefreshing(true)
    await loadHomeContent()
    setRefreshing(false)
  }

  const handleCardPress = (item: any) => {
    switch (item.type) {
      case 'odu':
        navigation.navigate('OduInsight')
        break
      case 'stories':
        navigation.navigate('Culture')
        break
      case 'language':
        navigation.navigate('Culture')
        break
      default:
        console.log('Unknown content type:', item.type)
    }
  }

  const handleQuickAction = (action: string) => {
    switch (action) {
      case 'odu_insight':
        navigation.navigate('OduInsight')
        break
      case 'daily_wisdom':
        navigation.navigate('OduInsight')
        break
      case 'cultural_events':
        navigation.navigate('Culture')
        break
      case 'community':
        navigation.navigate('Community')
        break
      default:
        console.log('Unknown action:', action)
    }
  }

  if (loading) {
    return <LoadingSpinner />
  }

  return (
    <ScrollView
      style={[
        styles.container,
        { backgroundColor: theme === 'dark' ? '#1F2937' : '#FEF3C7' }
      ]}
      refreshControl={
        <RefreshControl refreshing={refreshing} onRefresh={onRefresh} />
      }
    >
      {/* Header */}
      <View style={styles.header}>
        <View>
          <Text style={[
            styles.greeting,
            { color: theme === 'dark' ? '#F9FAFB' : '#1F2937' }
          ]}>
            {language === 'yo' ? 'Báwo ni' : 'Welcome'}, {user?.username}
          </Text>
          <Text style={[
            styles.subtitle,
            { color: theme === 'dark' ? '#9CA3AF' : '#6B7280' }
          ]}>
            {language === 'yo' 
              ? 'Àṣeyọrí irin ajo ẹkọ́ àṣa' 
              : 'Journey of cultural learning'}
          </Text>
        </View>
        
        <TouchableOpacity
          style={styles.profileButton}
          onPress={() => navigation.navigate('Profile')}
        >
          <View style={styles.profileAvatar}>
            <Text style={styles.profileInitial}>
              {user?.username?.charAt(0)?.toUpperCase()}
            </Text>
          </View>
        </TouchableOpacity>
      </View>

      {/* Daily Wisdom */}
      {dailyWisdom && (
        <DailyWisdom
          wisdom={dailyWisdom}
          onPress={() => navigation.navigate('OduInsight')}
        />
      )}

      {/* Quick Actions */}
      <QuickActions
        actions={[
          {
            id: 'odu_insight',
            title: language === 'yo' ? 'Odù Ìtàn' : 'Odù Insight',
            icon: 'sparkles',
            color: '#F59E0B',
          },
          {
            id: 'daily_wisdom',
            title: language === 'yo' ? 'Ọ̀gbọ́n Ọ̀rọ̀' : 'Daily Wisdom',
            icon: 'sun',
            color: '#10B981',
          },
          {
            id: 'cultural_events',
            title: language === 'yo' ? 'Ayẹyẹ Àṣa' : 'Cultural Events',
            icon: 'calendar',
            color: '#3B82F6',
          },
          {
            id: 'community',
            title: language === 'yo' ? 'Àjọṣepọ̀' : 'Community',
            icon: 'users',
            color: '#8B5CF6',
          },
        ]}
        onActionPress={handleQuickAction}
      />

      {/* Featured Content */}
      <View style={styles.section}>
        <Text style={[
          styles.sectionTitle,
          { color: theme === 'dark' ? '#F9FAFB' : '#1F2937' }
        ]}>
          {language === 'yo' ? 'Àwọn Akọ́nínú' : 'Featured Content'}
        </Text>
        
        <View style={styles.contentGrid}>
          {featuredContent.map((item) => (
            <TouchableOpacity
              key={item.id}
              style={[
                styles.contentCard,
                { 
                  backgroundColor: theme === 'dark' ? '#374151' : '#FFFFFF',
                  borderColor: theme === 'dark' ? '#4B5563' : '#E5E7EB'
                }
              ]}
              onPress={() => handleCardPress(item)}
            >
              <View style={[styles.cardIcon, { backgroundColor: '#F59E0B' }]}>
                <Text style={styles.cardIconText}>
                  {item.title.charAt(0).toUpperCase()}
                </Text>
              </View>
              <Text style={[
                styles.cardTitle,
                { color: theme === 'dark' ? '#F9FAFB' : '#1F2937' }
              ]}>
                {item.title}
              </Text>
              <Text style={[
                styles.cardDescription,
                { color: theme === 'dark' ? '#9CA3AF' : '#6B7280' }
              ]}>
                {item.description}
              </Text>
            </TouchableOpacity>
          ))}
        </View>
      </View>

      {/* Cultural Progress */}
      <View style={styles.section}>
        <Text style={[
          styles.sectionTitle,
          { color: theme === 'dark' ? '#F9FAFB' : '#1F2937' }
        ]}>
          {language === 'yo' ? 'Ìgbésẹ̀ Ọ̀nà' : 'Your Progress'}
        </Text>
        
        <View style={[
          styles.progressCard,
          { 
            backgroundColor: theme === 'dark' ? '#374151' : '#FFFFFF',
            borderColor: theme === 'dark' ? '#4B5563' : '#E5E7EB'
          }
        ]}>
          <View style={styles.progressItem}>
            <Text style={[
              styles.progressLabel,
              { color: theme === 'dark' ? '#9CA3AF' : '#6B7280' }
            ]}>
              {language === 'yo' ? 'Ìpele Ẹkọ́' : 'Cultural Level'}
            </Text>
            <Text style={[
              styles.progressValue,
              { color: theme === 'dark' ? '#F9FAFB' : '#1F2937' }
            ]}>
              {user?.cultural_level || 'Beginner'}
            </Text>
          </View>
          
          <View style={styles.progressItem}>
            <Text style={[
              styles.progressLabel,
              { color: theme === 'dark' ? '#9CA3AF' : '#6B7280' }
            ]}>
              {language === 'yo' ? 'Odù Ti Kọ́' : 'Odù Explored'}
            </Text>
            <Text style={[
              styles.progressValue,
              { color: theme === 'dark' ? '#F9FAFB' : '#1F2937' }
            ]}>
              12 / 256
            </Text>
          </View>
        </View>
      </View>
    </ScrollView>
  )
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
  },
  header: {
    flexDirection: 'row',
    justifyContent: 'space-between',
    alignItems: 'center',
    paddingHorizontal: 20,
    paddingTop: 20,
    paddingBottom: 16,
  },
  greeting: {
    fontSize: 24,
    fontWeight: 'bold',
    marginBottom: 4,
  },
  subtitle: {
    fontSize: 14,
    fontWeight: '500',
  },
  profileButton: {
    width: 40,
    height: 40,
    borderRadius: 20,
    overflow: 'hidden',
  },
  profileAvatar: {
    width: '100%',
    height: '100%',
    backgroundColor: '#F59E0B',
    justifyContent: 'center',
    alignItems: 'center',
  },
  profileInitial: {
    color: '#FFFFFF',
    fontSize: 18,
    fontWeight: 'bold',
  },
  section: {
    paddingHorizontal: 20,
    marginBottom: 24,
  },
  sectionTitle: {
    fontSize: 18,
    fontWeight: 'bold',
    marginBottom: 16,
  },
  contentGrid: {
    flexDirection: 'row',
    flexWrap: 'wrap',
    justifyContent: 'space-between',
  },
  contentCard: {
    width: (screenWidth - 48) / 2,
    padding: 16,
    borderRadius: 12,
    borderWidth: 1,
    marginBottom: 12,
    alignItems: 'center',
  },
  cardIcon: {
    width: 48,
    height: 48,
    borderRadius: 24,
    justifyContent: 'center',
    alignItems: 'center',
    marginBottom: 12,
  },
  cardIconText: {
    color: '#FFFFFF',
    fontSize: 20,
    fontWeight: 'bold',
  },
  cardTitle: {
    fontSize: 16,
    fontWeight: '600',
    textAlign: 'center',
    marginBottom: 8,
  },
  cardDescription: {
    fontSize: 12,
    textAlign: 'center',
    lineHeight: 16,
  },
  progressCard: {
    padding: 16,
    borderRadius: 12,
    borderWidth: 1,
  },
  progressItem: {
    flexDirection: 'row',
    justifyContent: 'space-between',
    alignItems: 'center',
    marginBottom: 12,
  },
  progressLabel: {
    fontSize: 14,
    fontWeight: '500',
  },
  progressValue: {
    fontSize: 16,
    fontWeight: 'bold',
  },
})
