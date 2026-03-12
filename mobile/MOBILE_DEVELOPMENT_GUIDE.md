# 📱 **MOBILE APP DEVELOPMENT GUIDE**

## 🚀 **GETTING STARTED**

### **Prerequisites**
- Node.js 18+ 
- Expo CLI
- Android Studio (for Android development)
- Xcode (for iOS development)
- Physical device or emulator/simulator

### **Installation Steps**

```bash
# 1. Install Expo CLI
npm install -g @expo/cli

# 2. Navigate to mobile directory
cd mobile

# 3. Install dependencies
npm install

# 4. Start development server
npx expo start
```

---

## 🔧 **DEVELOPMENT SETUP**

### **Environment Variables**
Create `.env` file in mobile directory:

```env
# API Configuration
EXPO_PUBLIC_API_URL=http://localhost:8000
EXPO_PUBLIC_ENVIRONMENT=development

# Optional: For production builds
EXPO_PUBLIC_SENTRY_DSN=your-sentry-dsn
EXPO_PUBLIC_ANALYTICS_KEY=your-analytics-key
```

### **Development Commands**

```bash
# Start development server
npx expo start

# Run on specific platform
npx expo start --android
npx expo start --ios
npx expo start --web

# Build for development
npx eas build --profile development

# Build for preview
npx eas build --profile preview
```

---

## 📱 **PLATFORM-SPECIFIC SETUP**

### **Android Setup**
1. **Install Android Studio**
2. **Create Android Virtual Device (AVD)**
3. **Enable USB Debugging** (for physical device)
4. **Run on Android:**
   ```bash
   npx expo start --android
   ```

### **iOS Setup**
1. **Install Xcode** from Mac App Store
2. **Install Xcode Command Line Tools**
3. **Configure iOS Simulator**
4. **Run on iOS:**
   ```bash
   npx expo start --ios
   ```

---

## 🏗 **PROJECT STRUCTURE**

```
mobile/
├── src/
│   ├── components/          # Reusable UI components
│   │   ├── common/         # Shared components
│   │   ├── auth/           # Authentication components
│   │   ├── odu-insight/    # Odù Insight components
│   │   └── cultural/       # Cultural content components
│   ├── screens/            # App screens
│   │   ├── auth/           # Login, Register
│   │   ├── home/           # Home screen
│   │   ├── odu-insight/    # Odù Insight screens
│   │   ├── culture/        # Cultural content screens
│   │   └── profile/        # User profile
│   ├── navigation/         # Navigation configuration
│   ├── services/           # API services
│   ├── store/              # State management
│   ├── utils/              # Utility functions
│   ├── hooks/              # Custom hooks
│   ├── types/              # TypeScript definitions
│   └── constants/          # App constants
├── assets/                 # Images, fonts, sounds
├── __tests__/              # Test files
└── configuration files
```

---

## 🎨 **UI COMPONENTS**

### **Cultural Design System**
- **Colors**: Yoruba-inspired palette (amber, orange, earth tones)
- **Typography**: Noto Sans with Yoruba diacritic support
- **Icons**: Custom Yoruba cultural icons
- **Patterns**: Traditional Adire-inspired backgrounds

### **Component Examples**

#### **Cultural Card**
```typescript
import { View, Text, StyleSheet } from 'react-native'

export function CulturalCard({ title, description, image }) {
  return (
    <View style={styles.card}>
      <Text style={styles.title}>{title}</Text>
      <Text style={styles.description}>{description}</Text>
    </View>
  )
}
```

#### **Odù Insight Card**
```typescript
import { View, Text, TouchableOpacity } from 'react-native'

export function OduInsightCard({ odu, onPress }) {
  return (
    <TouchableOpacity style={styles.container} onPress={onPress}>
      <Text style={styles.oduName}>{odu.name_yoruba}</Text>
      <Text style={styles.oduEnglish}>{odu.name_english}</Text>
    </TouchableOpacity>
  )
}
```

---

## 🔄 **STATE MANAGEMENT**

### **Zustand Store Usage**
```typescript
import { useAppStore } from '../store/appStore'

export function MyComponent() {
  const { user, language, setLanguage } = useAppStore()
  
  return (
    <View>
      <Text>Welcome, {user?.username}</Text>
      <Button 
        title="Toggle Language" 
        onPress={() => setLanguage(language === 'en' ? 'yo' : 'en')} 
      />
    </View>
  )
}
```

### **Authentication Flow**
```typescript
import { MobileAuthService } from '../services/MobileAuthService'

export function LoginScreen() {
  const handleLogin = async (username, password) => {
    try {
      const authData = await MobileAuthService.login({ username, password })
      // Navigation and state handled by auth navigator
    } catch (error) {
      // Handle error
    }
  }
}
```

---

## 📡 **API INTEGRATION**

### **Mobile API Client**
```typescript
// Services are automatically configured with authentication
import { oduInsightAPI } from '../services/api'

export function OduInsightScreen() {
  const beginGuidance = async (category, emotionalState) => {
    try {
      const response = await oduInsightAPI.beginGuidance({
        category,
        emotional_state: emotionalState
      })
      // Handle response
    } catch (error) {
      // Handle error
    }
  }
}
```

### **Offline Support**
```typescript
import { OfflineStorage } from '../services/OfflineStorage'

export function OduLibraryScreen() {
  const loadOduContent = async (oduId) => {
    // Try cache first
    let odu = await OfflineStorage.getCachedOduInsight(oduId)
    
    if (!odu) {
      // Fetch from API
      odu = await oduInsightAPI.getReflection(oduId)
      // Cache for offline use
      await OfflineStorage.cacheOduInsight(oduId, odu)
    }
    
    return odu
  }
}
```

---

## 🔔 **PUSH NOTIFICATIONS**

### **Notification Setup**
```typescript
import { NotificationService } from '../services/NotificationService'

// In App.tsx
useEffect(() => {
  NotificationService.initializeNotifications()
  NotificationService.scheduleCulturalReminder()
}, [])
```

### **Custom Notifications**
```typescript
// Send local notification
await NotificationService.sendLocalNotification(
  'Cultural Reminder',
  'Time for your daily wisdom reflection',
  { screen: 'OduInsight' }
)

// Schedule Odu reminder
await NotificationService.scheduleOduInsightReminder(
  'odu-123',
  'Ògúndá',
  24 // hours from now
)
```

---

## 📱 **PLATFORM-SPECIFIC FEATURES**

### **Android Features**
```typescript
import { Platform } from 'react-native'

// Android-specific code
if (Platform.OS === 'android') {
  // Android widgets
  // Share target integration
  // Material Design 3 components
}
```

### **iOS Features**
```typescript
// iOS-specific code
if (Platform.OS === 'ios') {
  // iOS widgets
  // Apple Pay integration
  // iOS design guidelines
}
```

---

## 🧪 **TESTING**

### **Unit Tests**
```bash
# Run tests
npm test

# Run tests in watch mode
npm run test:watch

# Generate coverage report
npm run test:coverage
```

### **Test Example**
```typescript
import { render, fireEvent } from '@testing-library/react-native'
import { HomeScreen } from '../screens/home/HomeScreen'

describe('HomeScreen', () => {
  it('should display welcome message', () => {
    const { getByText } = render(<HomeScreen />)
    expect(getByText('Welcome')).toBeTruthy()
  })
})
```

---

## 🚀 **BUILDING FOR PRODUCTION**

### **Development Build**
```bash
# Build for development testing
npx eas build --profile development

# Install on device
npx eas install
```

### **Preview Build**
```bash
# Build for internal testing
npx eas build --profile preview
```

### **Production Build**
```bash
# Build for app stores
npx eas build --profile production

# Build for specific platform
npx eas build --platform android --profile production
npx eas build --platform ios --profile production
```

---

## 📤 **APP STORE SUBMISSION**

### **Google Play Store**
1. **Create Google Play Console account**
2. **Create new application**
3. **Prepare assets:**
   - App icon (512x512)
   - Feature graphic (1024x500)
   - Screenshots for all devices
4. **Fill store listing**
5. **Upload APK/AAB**
6. **Complete content rating**
7. **Submit for review**

### **Apple App Store**
1. **Apple Developer account**
2. **Create app in App Store Connect**
3. **Prepare assets:**
   - App icon (1024x1024)
   - Screenshots for all devices
4. **Fill app metadata**
5. **Upload IPA**
6. **Complete App Review information**
7. **Submit for review**

---

## 🔧 **TROUBLESHOOTING**

### **Common Issues**

#### **Metro Bundler Issues**
```bash
# Clear cache
npx expo start --clear

# Reset cache
npx expo start -c
```

#### **Android Build Issues**
```bash
# Clean Android build
cd android
./gradlew clean

# Rebuild
cd ..
npx expo start --android
```

#### **iOS Build Issues**
```bash
# Clean iOS build
cd ios
xcodebuild clean

# Reinstall pods
pod install

# Rebuild
cd ..
npx expo start --ios
```

#### **Dependency Issues**
```bash
# Clear node modules
rm -rf node_modules
rm package-lock.json

# Reinstall
npm install

# Clear Expo cache
npx expo r -c
```

---

## 📊 **PERFORMANCE OPTIMIZATION**

### **Bundle Size Optimization**
```javascript
// metro.config.js
module.exports = {
  resolver: {
    alias: {
      // Bundle size optimizations
    },
  },
  transformer: {
    babelTransformerPath: require.resolve('react-native-svg-transformer'),
  },
}
```

### **Image Optimization**
- Use WebP format for images
- Implement lazy loading
- Cache images locally

### **Animation Performance**
- Use `useNativeDriver` for animations
- Optimize re-renders with `React.memo`
- Use `FlatList` for long lists

---

## 🔒 **SECURITY BEST PRACTICES**

### **API Security**
- Use HTTPS for all API calls
- Implement proper token storage with SecureStore
- Validate and sanitize all inputs
- Implement rate limiting

### **Data Protection**
- Encrypt sensitive data at rest
- Use certificate pinning
- Implement proper logout functionality
- Clear sensitive data on logout

---

## 📈 **MONITORING & ANALYTICS**

### **Error Tracking**
```typescript
// In app.json
"plugins": [
  ["sentry-expo", {
    "org": "your-org",
    "project": "your-project"
  }]
]
```

### **Analytics**
```typescript
import Analytics from 'expo-analytics'

Analytics.track('odu_insight_viewed', {
  odu_id: '123',
  category: 'relationships'
})
```

---

## 🎯 **NEXT STEPS**

1. **Complete component development**
2. **Implement remaining screens**
3. **Add comprehensive testing**
4. **Optimize performance**
5. **Prepare app store assets**
6. **Submit to app stores**

---

## 📞 **SUPPORT**

### **Documentation**
- [Expo Documentation](https://docs.expo.dev/)
- [React Native Documentation](https://reactnative.dev/)
- [React Navigation](https://reactnavigation.org/)

### **Community**
- [Expo Forums](https://forums.expo.dev/)
- [React Native Community](https://github.com/react-native-community)

### **Troubleshooting**
- Check Expo CLI version compatibility
- Verify native dependencies
- Test on physical devices
- Review error logs carefully

---

**📱 The Yoruba Cultural Platform mobile app will bring authentic cultural education and revolutionary Odù Insight experience to millions of users worldwide!**
