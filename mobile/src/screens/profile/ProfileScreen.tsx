/**
 * Profile Screen for Mobile App
 * User profile management and settings
 */

import React, { useState, useEffect } from 'react'
import {
  View,
  Text,
  ScrollView,
  TouchableOpacity,
  StyleSheet,
  Dimensions,
  Image,
  Switch,
} from 'react-native'
import { useNavigation } from '@react-navigation/native'
import { NativeWindProvider } from 'nativewind'

const { width: screenWidth } = Dimensions.get('window')

// Mock user data
const mockUser = {
  name: 'Adeola Johnson',
  username: 'adeola_j',
  email: 'adeola@yorubacultural.com',
  bio: 'Passionate about preserving Yoruba cultural heritage through technology and education.',
  level: 'Advanced',
  joinedDate: 'January 2024',
  culturalLevel: 'Babaláwo in Training',
  achievements: [
    { id: 1, title: 'Cultural Explorer', icon: '🌍' },
    { id: 2, title: 'Odù Master', icon: '🔮' },
    { id: 3, title: 'Community Leader', icon: '👑' },
  ],
}

export function ProfileScreen() {
  const navigation = useNavigation()
  const [activeTab, setActiveTab] = useState('profile')
  const [notifications, setNotifications] = useState(true)
  const [darkMode, setDarkMode] = useState(false)

  const renderProfileInfo = () => (
    <View style={styles.profileInfo}>
      <View style={styles.avatarContainer}>
        <View style={styles.avatar}>
          <Text style={styles.avatarText}>AJ</Text>
        </View>
      </View>
      
      <View style={styles.userInfo}>
        <Text style={styles.userName}>{mockUser.name}</Text>
        <Text style={styles.userHandle}>@{mockUser.username}</Text>
        <Text style={styles.userEmail}>{mockUser.email}</Text>
        <Text style={styles.bio}>{mockUser.bio}</Text>
      </View>
    </View>
  )

  const renderStats = () => (
    <View style={styles.statsContainer}>
      <View style={styles.statItem}>
        <Text style={styles.statNumber}>256</Text>
        <Text style={styles.statLabel}>Odù Learned</Text>
      </View>
      <View style={styles.statItem}>
        <Text style={styles.statNumber}>42</Text>
        <Text style={styles.statLabel}>Days Streak</Text>
      </View>
      <View style={styles.statItem}>
        <Text style={styles.statNumber}>89%</Text>
        <Text style={styles.statLabel}>Accuracy</Text>
      </View>
    </View>
  )

  const renderAchievements = () => (
    <View style={styles.achievementsContainer}>
      <Text style={styles.sectionTitle}>Achievements</Text>
      <View style={styles.achievementsGrid}>
        {mockUser.achievements.map((achievement) => (
          <View key={achievement.id} style={styles.achievementItem}>
            <Text style={styles.achievementIcon}>{achievement.icon}</Text>
            <Text style={styles.achievementTitle}>{achievement.title}</Text>
          </View>
        ))}
      </View>
    </View>
  )

  const renderSettings = () => (
    <View style={styles.settingsContainer}>
      <Text style={styles.sectionTitle}>Settings</Text>
      
      <View style={styles.settingItem}>
        <View style={styles.settingInfo}>
          <Text style={styles.settingLabel}>Push Notifications</Text>
          <Text style={styles.settingDescription}>Get updates on cultural events</Text>
        </View>
        <Switch
          value={notifications}
          onValueChange={setNotifications}
          trackColor={{ true: '#F59E0B', false: '#E5E7EB' }}
        />
      </View>
      
      <View style={styles.settingItem}>
        <View style={styles.settingInfo}>
          <Text style={styles.settingLabel}>Dark Mode</Text>
          <Text style={styles.settingDescription}>Easier on the eyes</Text>
        </View>
        <Switch
          value={darkMode}
          onValueChange={setDarkMode}
          trackColor={{ true: '#F59E0B', false: '#E5E7EB' }}
        />
      </View>
      
      <TouchableOpacity style={styles.settingButton}>
        <Text style={styles.settingButtonText}>Edit Profile</Text>
      </TouchableOpacity>
    </View>
  )

  const renderTabContent = () => {
    switch (activeTab) {
      case 'profile':
        return renderProfileInfo()
      case 'stats':
        return renderStats()
      case 'achievements':
        return renderAchievements()
      case 'settings':
        return renderSettings()
      default:
        return renderProfileInfo()
    }
  }

  return (
    <NativeWindProvider>
      <View style={styles.container}>
        {/* Header */}
        <View style={styles.header}>
          <Text style={styles.title}>Profile</Text>
          <Text style={styles.subtitle}>{mockUser.name}</Text>
        </View>

        {/* Tabs */}
        <View style={styles.tabContainer}>
          {['profile', 'stats', 'achievements', 'settings'].map((tab) => (
            <TouchableOpacity
              key={tab}
              style={[
                styles.tab,
                activeTab === tab && styles.activeTab
              ]}
              onPress={() => setActiveTab(tab)}
            >
              <Text style={[
                styles.tabText,
                activeTab === tab && styles.activeTabText
              ]}>
                {tab.charAt(0).toUpperCase() + tab.slice(1)}
              </Text>
            </TouchableOpacity>
          ))}
        </View>

        {/* Content */}
        <ScrollView style={styles.contentContainer}>
          {renderTabContent()}
        </ScrollView>
      </View>
    </NativeWindProvider>
  )
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#FEF3C7',
  },
  header: {
    padding: 20,
    alignItems: 'center',
    backgroundColor: '#F59E0B',
  },
  title: {
    fontSize: 24,
    fontWeight: 'bold',
    color: '#ffffff',
    marginBottom: 8,
  },
  subtitle: {
    fontSize: 16,
    color: '#ffffff',
    textAlign: 'center',
  },
  tabContainer: {
    flexDirection: 'row',
    backgroundColor: '#ffffff',
    borderBottomWidth: 1,
    borderBottomColor: '#E5E7EB',
  },
  tab: {
    flex: 1,
    paddingVertical: 15,
    alignItems: 'center',
  },
  activeTab: {
    borderBottomWidth: 2,
    borderBottomColor: '#F59E0B',
  },
  tabText: {
    fontSize: 14,
    color: '#6B7280',
    fontWeight: '500',
  },
  activeTabText: {
    color: '#F59E0B',
    fontWeight: 'bold',
  },
  contentContainer: {
    flex: 1,
    padding: 20,
  },
  profileInfo: {
    alignItems: 'center',
    marginBottom: 30,
  },
  avatarContainer: {
    marginBottom: 20,
  },
  avatar: {
    width: 80,
    height: 80,
    borderRadius: 40,
    backgroundColor: '#F59E0B',
    justifyContent: 'center',
    alignItems: 'center',
    marginBottom: 10,
  },
  avatarText: {
    fontSize: 24,
    fontWeight: 'bold',
    color: '#ffffff',
  },
  userInfo: {
    alignItems: 'center',
  },
  userName: {
    fontSize: 20,
    fontWeight: 'bold',
    color: '#1F2937',
    marginBottom: 5,
  },
  userHandle: {
    fontSize: 16,
    color: '#6B7280',
    marginBottom: 5,
  },
  userEmail: {
    fontSize: 14,
    color: '#6B7280',
    marginBottom: 15,
  },
  bio: {
    fontSize: 14,
    color: '#374151',
    textAlign: 'center',
    lineHeight: 20,
    paddingHorizontal: 20,
  },
  statsContainer: {
    flexDirection: 'row',
    justifyContent: 'space-around',
    marginBottom: 30,
  },
  statItem: {
    alignItems: 'center',
  },
  statNumber: {
    fontSize: 24,
    fontWeight: 'bold',
    color: '#F59E0B',
    marginBottom: 5,
  },
  statLabel: {
    fontSize: 14,
    color: '#6B7280',
    textAlign: 'center',
  },
  achievementsContainer: {
    marginBottom: 30,
  },
  sectionTitle: {
    fontSize: 18,
    fontWeight: 'bold',
    color: '#1F2937',
    marginBottom: 15,
  },
  achievementsGrid: {
    flexDirection: 'row',
    flexWrap: 'wrap',
    justifyContent: 'space-around',
  },
  achievementItem: {
    alignItems: 'center',
    width: screenWidth * 0.3,
    marginBottom: 15,
    padding: 15,
    backgroundColor: '#F9FAFB',
    borderRadius: 12,
  },
  achievementIcon: {
    fontSize: 24,
    marginBottom: 5,
  },
  achievementTitle: {
    fontSize: 14,
    color: '#374151',
    textAlign: 'center',
    fontWeight: '500',
  },
  settingsContainer: {
    marginBottom: 30,
  },
  settingItem: {
    flexDirection: 'row',
    justifyContent: 'space-between',
    alignItems: 'center',
    paddingVertical: 15,
    borderBottomWidth: 1,
    borderBottomColor: '#F3F4F6',
  },
  settingInfo: {
    flex: 1,
  },
  settingLabel: {
    fontSize: 16,
    color: '#1F2937',
    marginBottom: 5,
  },
  settingDescription: {
    fontSize: 14,
    color: '#6B7280',
  },
  settingButton: {
    backgroundColor: '#F59E0B',
    borderRadius: 8,
    padding: 15,
    alignItems: 'center',
    marginTop: 20,
  },
  settingButtonText: {
    color: '#ffffff',
    fontSize: 16,
    fontWeight: 'bold',
  },
})
