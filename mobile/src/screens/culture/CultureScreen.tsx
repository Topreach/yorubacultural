/**
 * Culture Screen for Mobile App
 * Cultural content and traditions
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
  FlatList,
} from 'react-native'
import { useNavigation } from '@react-navigation/native'
import { NativeWindProvider } from 'nativewind'

const { width: screenWidth } = Dimensions.get('window')

// Mock cultural data
const culturalCategories = [
  {
    id: 'ifa',
    title: 'Ifá Divination',
    description: 'Sacred Yoruba divination system',
    icon: '🔮',
    color: '#F59E0B',
  },
  {
    id: 'orisa',
    title: 'Òrìṣà',
    description: 'Yoruba deities and spirits',
    icon: '⚡',
    color: '#8B5CF6',
  },
  {
    id: 'proverbs',
    title: 'Òwe',
    description: 'Traditional Yoruba wisdom',
    icon: '📚',
    color: '#10B981',
  },
  {
    id: 'traditions',
    title: 'Àṣà',
    description: 'Cultural practices and ceremonies',
    icon: '🎭',
    color: '#F59E0B',
  },
  {
    id: 'diaspora',
    title: 'Àgbègbè',
    description: 'Global Yoruba community',
    icon: '🌍',
    color: '#6366F1',
  },
]

export function CultureScreen() {
  const navigation = useNavigation()
  const [selectedCategory, setSelectedCategory] = useState(culturalCategories[0])

  const renderCategoryItem = ({ item }) => (
    <TouchableOpacity
      style={[
        styles.categoryItem,
        selectedCategory.id === item.id && styles.selectedCategory
      ]}
      onPress={() => setSelectedCategory(item)}
    >
      <View style={styles.categoryIcon}>
        <Text style={styles.iconText}>{item.icon}</Text>
      </View>
      <View style={styles.categoryContent}>
        <Text style={styles.categoryTitle}>{item.title}</Text>
        <Text style={styles.categoryDescription}>{item.description}</Text>
      </View>
    </TouchableOpacity>
  )

  return (
    <NativeWindProvider>
      <View style={styles.container}>
        {/* Header */}
        <View style={styles.header}>
          <Text style={styles.title}>Yoruba Culture</Text>
          <Text style={styles.subtitle}>Explore our rich cultural heritage</Text>
        </View>

        {/* Categories */}
        <View style={styles.categoriesContainer}>
          <FlatList
            data={culturalCategories}
            renderItem={renderCategoryItem}
            keyExtractor={item => item.id}
            numColumns={2}
            columnWrapperStyle={styles.row}
            contentContainerStyle={styles.categoriesList}
          />
        </View>

        {/* Selected Category Content */}
        <View style={styles.contentContainer}>
          <View style={[styles.contentHeader, { backgroundColor: selectedCategory.color }]}>
            <Text style={styles.contentTitle}>{selectedCategory.title}</Text>
            <Text style={styles.contentIcon}>{selectedCategory.icon}</Text>
          </View>
          
          <ScrollView style={styles.contentScroll}>
            <View style={styles.contentBox}>
              <Text style={styles.contentDescription}>
                {selectedCategory.description}
              </Text>
              <Text style={styles.contentDetail}>
                This is where you can explore {selectedCategory.title.toLowerCase()} in depth. 
                Learn about traditions, practices, and the wisdom passed down through generations.
              </Text>
              
              <TouchableOpacity
                style={styles.exploreButton}
                onPress={() => {
                  // Navigate to specific cultural section
                  navigation.navigate(selectedCategory.id as any)
                }}
              >
                <Text style={styles.exploreButtonText}>Explore {selectedCategory.title}</Text>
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
  categoriesContainer: {
    flex: 1,
    padding: 20,
  },
  categoriesList: {
    paddingBottom: 20,
  },
  row: {
    justifyContent: 'space-between',
  },
  categoryItem: {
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
  selectedCategory: {
    borderColor: '#F59E0B',
    backgroundColor: '#FEF3C7',
  },
  categoryIcon: {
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
  categoryContent: {
    flex: 1,
  },
  categoryTitle: {
    fontSize: 16,
    fontWeight: 'bold',
    color: '#1F2937',
    marginBottom: 5,
  },
  categoryDescription: {
    fontSize: 14,
    color: '#6B7280',
    lineHeight: 18,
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
  exploreButton: {
    backgroundColor: '#F59E0B',
    borderRadius: 8,
    padding: 12,
    alignItems: 'center',
  },
  exploreButtonText: {
    color: '#ffffff',
    fontSize: 16,
    fontWeight: 'bold',
  },
})
