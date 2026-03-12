/**
 * Community Screen for Mobile App
 * Social features and community engagement
 */

import React, { useState, useEffect } from 'react'
import {
  View,
  Text,
  ScrollView,
  TouchableOpacity,
  StyleSheet,
  Dimensions,
  FlatList,
  Image,
} from 'react-native'
import { useNavigation } from '@react-navigation/native'
import { NativeWindProvider } from 'nativewind'

const { width: screenWidth } = Dimensions.get('window')

// Mock community data
const communityFeatures = [
  {
    id: 'forums',
    title: 'Discussion Forums',
    description: 'Connect with practitioners and learners',
    icon: '💬',
    color: '#F59E0B',
    members: '2.5K members',
  },
  {
    id: 'mentorship',
    title: 'Mentorship Network',
    description: 'Learn from experienced Babaláwos',
    icon: '👨‍🏫',
    color: '#8B5CF6',
    members: '150+ mentors',
  },
  {
    id: 'events',
    title: 'Cultural Events',
    description: 'Join ceremonies and gatherings',
    icon: '📅',
    color: '#10B981',
    members: '50+ events monthly',
  },
  {
    id: 'showcase',
    title: 'Cultural Showcase',
    description: 'Share your cultural journey',
    icon: '🎭',
    color: '#F59E0B',
    members: '1K+ contributions',
  },
  {
    id: 'language',
    title: 'Language Exchange',
    description: 'Practice Yoruba with native speakers',
    icon: '🗣️',
    color: '#6366F1',
    members: '500+ learners',
  },
]

export function CommunityScreen() {
  const navigation = useNavigation()
  const [selectedFeature, setSelectedFeature] = useState(communityFeatures[0])

  const renderFeatureItem = ({ item }) => (
    <TouchableOpacity
      style={[
        styles.featureItem,
        selectedFeature.id === item.id && styles.selectedFeature
      ]}
      onPress={() => setSelectedFeature(item)}
    >
      <View style={styles.featureIcon}>
        <Text style={styles.iconText}>{item.icon}</Text>
      </View>
      <View style={styles.featureContent}>
        <Text style={styles.featureTitle}>{item.title}</Text>
        <Text style={styles.featureDescription}>{item.description}</Text>
        <Text style={styles.featureMembers}>{item.members}</Text>
      </View>
    </TouchableOpacity>
  )

  return (
    <NativeWindProvider>
      <View style={styles.container}>
        {/* Header */}
        <View style={styles.header}>
          <Text style={styles.title}>Community</Text>
          <Text style={styles.subtitle}>Connect with Yoruba enthusiasts worldwide</Text>
        </View>

        {/* Features Grid */}
        <View style={styles.featuresContainer}>
          <FlatList
            data={communityFeatures}
            renderItem={renderFeatureItem}
            keyExtractor={item => item.id}
            numColumns={2}
            columnWrapperStyle={styles.row}
            contentContainerStyle={styles.featuresList}
          />
        </View>

        {/* Selected Feature Content */}
        <View style={styles.contentContainer}>
          <View style={[styles.contentHeader, { backgroundColor: selectedFeature.color }]}>
            <Text style={styles.contentTitle}>{selectedFeature.title}</Text>
            <Text style={styles.contentIcon}>{selectedFeature.icon}</Text>
          </View>
          
          <ScrollView style={styles.contentScroll}>
            <View style={styles.contentBox}>
              <Text style={styles.contentDescription}>
                {selectedFeature.description}
              </Text>
              <Text style={styles.contentDetail}>
                Join our vibrant community to learn, share, and celebrate Yoruba culture together. 
                Connect with practitioners, learners, and cultural enthusiasts from around the world.
              </Text>
              
              <TouchableOpacity
                style={styles.joinButton}
                onPress={() => {
                  // Navigate to specific community feature
                  navigation.navigate(selectedFeature.id as any)
                }}
              >
                <Text style={styles.joinButtonText}>Join {selectedFeature.title}</Text>
              </TouchableOpacity>
            </View>
          </ScrollView>
        </View>
      </View>
    </View>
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
  featuresContainer: {
    flex: 1,
    padding: 20,
  },
  featuresList: {
    paddingBottom: 20,
  },
  row: {
    justifyContent: 'space-between',
  },
  featureItem: {
    backgroundColor: '#ffffff',
    borderRadius: 12,
    padding: 15,
    marginBottom: 15,
    borderWidth: 2,
    borderColor: '#E5E7EB',
    minHeight: 120,
    shadowColor: '#000',
    shadowOffset: { width: 0, height: 2 },
    shadowOpacity: 0.1,
    shadowRadius: 4,
    elevation: 3,
  },
  selectedFeature: {
    borderColor: '#F59E0B',
    backgroundColor: '#FEF3C7',
  },
  featureIcon: {
    width: 40,
    height: 40,
    borderRadius: 20,
    backgroundColor: '#F59E0B',
    justifyContent: 'center',
    alignItems: 'center',
    marginBottom: 10,
  },
  iconText: {
    fontSize: 20,
  },
  featureContent: {
    flex: 1,
  },
  featureTitle: {
    fontSize: 16,
    fontWeight: 'bold',
    color: '#1F2937',
    marginBottom: 5,
  },
  featureDescription: {
    fontSize: 14,
    color: '#6B7280',
    lineHeight: 18,
    marginBottom: 5,
  },
  featureMembers: {
    fontSize: 12,
    color: '#F59E0B',
    fontWeight: 'bold',
  },
  contentContainer: {
    flex: 1,
    backgroundColor: '#ffffff',
    borderTopLeftRadius: 20,
    borderTopRightRadius: 20,
    marginTop: 20,
  },
  contentHeader: {
    flexDirection: 'row',
    alignItems: 'center',
    justifyContent: 'space-between',
    padding: 20,
    borderTopLeftRadius: 20,
    borderTopRightRadius: 20,
  },
  contentTitle: {
    fontSize: 20,
    fontWeight: 'bold',
    color: '#ffffff',
    flex: 1,
  },
  contentIcon: {
    fontSize: 24,
    color: '#ffffff',
  },
  contentScroll: {
    flex: 1,
    padding: 20,
  },
  contentBox: {
    backgroundColor: '#F9FAFB',
    borderRadius: 12,
    padding: 20,
  },
  contentDescription: {
    fontSize: 16,
    color: '#374151',
    lineHeight: 24,
    marginBottom: 15,
  },
  contentDetail: {
    fontSize: 14,
    color: '#6B7280',
    lineHeight: 20,
    marginBottom: 20,
  },
  joinButton: {
    backgroundColor: '#F59E0B',
    borderRadius: 8,
    padding: 12,
    alignItems: 'center',
  },
  joinButtonText: {
    color: '#ffffff',
    fontSize: 16,
    fontWeight: 'bold',
  },
})
