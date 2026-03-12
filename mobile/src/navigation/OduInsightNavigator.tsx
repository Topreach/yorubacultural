/**
 * Odu Insight Navigator for Mobile App
 * Navigation stack for Odù Insight features
 */

import React from 'react'
import { createStackNavigator } from '@react-navigation/stack'
import { createNativeStackNavigator } from '@react-navigation/native-stack'

// Mock Odu Insight screens
const OduInsightHome = () => null // Placeholder
const OduDailyGuidance = () => null // Placeholder
const OduSymbolicInterpretation = () => null // Placeholder
const OduPersonalReflection = () => null // Placeholder

// Types for navigation
type OduStackParamList = {
  OduHome: undefined
  DailyGuidance: undefined
  SymbolicInterpretation: undefined
  PersonalReflection: undefined
}

const Stack = createNativeStackNavigator<OduStackParamList>()

export function OduInsightNavigator() {
  return (
    <Stack.Navigator 
      screenOptions={{ 
        headerShown: false,
        cardStyle: { backgroundColor: '#FEF3C7' }
      }}
    >
      <Stack.Screen 
        name="OduHome" 
        component={OduInsightHome}
        options={{ title: 'Odù Insight' }}
      />
      <Stack.Screen 
        name="DailyGuidance" 
        component={OduDailyGuidance}
        options={{ title: 'Daily Guidance' }}
      />
      <Stack.Screen 
        name="SymbolicInterpretation" 
        component={OduSymbolicInterpretation}
        options={{ title: 'Symbolic Interpretation' }}
      />
      <Stack.Screen 
        name="PersonalReflection" 
        component={OduPersonalReflection}
        options={{ title: 'Personal Reflection' }}
      />
    </Stack.Navigator>
  )
}
