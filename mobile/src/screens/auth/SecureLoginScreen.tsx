/**
 * Secure Login Screen - Mobile Application
 * Enhanced with security features, biometric auth, and password recovery
 */

import React, { useState, useEffect } from 'react'
import {
  View,
  Text,
  TextInput,
  TouchableOpacity,
  StyleSheet,
  Alert,
  ActivityIndicator,
  KeyboardAvoidingView,
  Platform,
  Dimensions,
  ScrollView
} from 'react-native'
import { useNavigation } from '@react-navigation/native'
import * as SecureStore from 'expo-secure-store'
import * as LocalAuthentication from 'expo-local-authentication'
import axios from 'axios'

const { width: screenWidth } = Dimensions.get('window')

interface LoginFormData {
  email: string
  password: string
  rememberMe: boolean
}

interface LoginErrors {
  email?: string
  password?: string
  general?: string
}

export function SecureLoginScreen() {
  const navigation = useNavigation()
  const [formData, setFormData] = useState<LoginFormData>({
    email: '',
    password: '',
    rememberMe: false
  })
  const [loading, setLoading] = useState(false)
  const [showPassword, setShowPassword] = useState(false)
  const [errors, setErrors] = useState<LoginErrors>({})
  const [attempts, setAttempts] = useState(0)
  const [isLocked, setIsLocked] = useState(false)
  const [lockTimeRemaining, setLockTimeRemaining] = useState(0)
  const [biometricSupported, setBiometricSupported] = useState(false)
  const [biometricType, setBiometricType] = useState<string | null>(null)

  // Rate limiting: 5 attempts, then lock for 15 minutes
  const MAX_ATTEMPTS = 5
  const LOCK_TIME = 15 * 60 * 1000 // 15 minutes

  useEffect(() => {
    checkBiometricSupport()
    checkLoginLock()
  }, [])

  useEffect(() => {
    // Update lock time remaining
    if (isLocked && lockTimeRemaining > 0) {
      const timer = setTimeout(() => {
        setLockTimeRemaining(prev => prev - 1)
      }, 1000)
      return () => clearTimeout(timer)
    } else if (isLocked && lockTimeRemaining === 0) {
      setIsLocked(false)
      setAttempts(0)
      SecureStore.deleteItemAsync('loginLock')
    }
  }, [isLocked, lockTimeRemaining])

  const checkBiometricSupport = async () => {
    try {
      const compatible = await LocalAuthentication.hasHardwareAsync()
      const enrolled = await LocalAuthentication.isEnrolledAsync()
      
      if (compatible && enrolled) {
        setBiometricSupported(true)
        const types = await LocalAuthentication.supportedAuthenticationTypesAsync()
        if (types.includes(LocalAuthentication.AuthenticationType.FINGERPRINT)) {
          setBiometricType('fingerprint')
        } else if (types.includes(LocalAuthentication.AuthenticationType.FACIAL_RECOGNITION)) {
          setBiometricType('facial')
        }
      }
    } catch (error) {
      console.log('Biometric not supported:', error)
    }
  }

  const checkLoginLock = async () => {
    try {
      const lockData = await SecureStore.getItemAsync('loginLock')
      if (lockData) {
        const { timestamp, attempts } = JSON.parse(lockData)
        const timePassed = Date.now() - timestamp
        
        if (timePassed < LOCK_TIME && attempts >= MAX_ATTEMPTS) {
          setIsLocked(true)
          setLockTimeRemaining(Math.ceil((LOCK_TIME - timePassed) / 1000))
        } else {
          await SecureStore.deleteItemAsync('loginLock')
          setAttempts(0)
        }
      }
    } catch (error) {
      console.log('Error checking lock:', error)
    }
  }

  const validateEmail = (email: string): boolean => {
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/
    return emailRegex.test(email)
  }

  const handleLogin = async () => {
    if (isLocked) {
      Alert.alert(
        'Account Locked',
        `Too many failed attempts. Please wait ${lockTimeRemaining} seconds`,
        [{ text: 'OK' }]
      )
      return
    }

    setLoading(true)
    setErrors({})

    // Validate form data
    const newErrors: LoginErrors = {}
    
    if (!formData.email.trim()) {
      newErrors.email = 'Email is required'
    } else if (!validateEmail(formData.email)) {
      newErrors.email = 'Invalid email address'
    }
    
    if (!formData.password) {
      newErrors.password = 'Password is required'
    } else if (formData.password.length < 8) {
      newErrors.password = 'Password must be at least 8 characters'
    }
    
    if (Object.keys(newErrors).length > 0) {
      setErrors(newErrors)
      setLoading(false)
      return
    }

    try {
      // Make secure API call
      const response = await axios.post(`${process.env.EXPO_PUBLIC_API_URL}/api/auth/login`, {
        email: formData.email,
        password: formData.password,
        rememberMe: formData.rememberMe
      }, {
        headers: {
          'Content-Type': 'application/json',
          'X-Platform': 'mobile'
        }
      })

      if (response.data.success) {
        // Store secure data
        await SecureStore.setItemAsync('userToken', response.data.token)
        await SecureStore.setItemAsync('user', JSON.stringify(response.data.user))
        
        if (formData.rememberMe) {
          await SecureStore.setItemAsync('rememberedEmail', formData.email)
        }

        // Clear login attempts
        setAttempts(0)
        await SecureStore.deleteItemAsync('loginLock')
        
        // Navigate to main app
        navigation.reset({
          index: 0,
          routes: [{ name: 'Main' }],
        })
      } else {
        throw new Error(response.data.message || 'Login failed')
      }
    } catch (error: any) {
      // Handle rate limiting
      const newAttempts = attempts + 1
      setAttempts(newAttempts)
      
      if (newAttempts >= MAX_ATTEMPTS) {
        await SecureStore.setItemAsync('loginLock', JSON.stringify({
          timestamp: Date.now(),
          attempts: newAttempts
        }))
        setIsLocked(true)
        setLockTimeRemaining(LOCK_TIME / 1000)
      }

      const errorMessage = error.response?.data?.message || 
                       error.message || 
                       'Login failed'
      
      setErrors({ general: errorMessage })
      Alert.alert('Login Failed', errorMessage)
    } finally {
      setLoading(false)
    }
  }

  const handleBiometricLogin = async () => {
    try {
      const result = await LocalAuthentication.authenticateAsync({
        promptMessage: 'Sign in with biometrics',
        fallbackLabel: 'Use password',
        disableDeviceFallback: false,
        cancelLabel: 'Cancel'
      })

      if (result.success) {
        // Try to get stored credentials for biometric login
        const rememberedEmail = await SecureStore.getItemAsync('rememberedEmail')
        if (rememberedEmail) {
          setFormData(prev => ({ ...prev, email: rememberedEmail }))
          // Auto-login with biometric success
          handleLogin()
        }
      }
    } catch (error: any) {
      if (error.code !== 'USER_CANCELLED') {
        Alert.alert('Biometric Error', 'Failed to authenticate with biometrics')
      }
    }
  }

  const handleRegister = () => {
    navigation.navigate('Register')
  }

  const handleForgotPassword = () => {
    navigation.navigate('ForgotPassword')
  }

  const handleChange = (field: keyof LoginFormData, value: string | boolean) => {
    setFormData(prev => ({
      ...prev,
      [field]: value
    }))
    
    // Clear error when user starts typing
    const newErrors = { ...errors }
    if (field in newErrors) {
      delete newErrors[field as keyof LoginErrors]
    }
    setErrors(newErrors)
  }

  const formatTime = (seconds: number): string => {
    const minutes = Math.floor(seconds / 60)
    const remainingSeconds = seconds % 60
    return `${minutes}:${remainingSeconds.toString().padStart(2, '0')}`
  }

  return (
    <KeyboardAvoidingView 
      behavior={Platform.OS === 'ios' ? 'padding' : 'height'}
      style={styles.container}
    >
      <ScrollView style={styles.scrollView} showsVerticalScrollIndicator={false}>
        <View style={styles.content}>
          {/* Header */}
          <View style={styles.header}>
            <Text style={styles.title}>Welcome Back</Text>
            <Text style={styles.subtitle}>Sign in to access Yoruba cultural wisdom</Text>
          </View>

          {/* Biometric Login */}
          {biometricSupported && (
            <TouchableOpacity style={styles.biometricButton} onPress={handleBiometricLogin}>
              <View style={styles.biometricContent}>
                <Text style={styles.biometricIcon}>
                  {biometricType === 'fingerprint' ? '👆' : '👤'}
                </Text>
                <Text style={styles.biometricText}>
                  {biometricType === 'fingerprint' ? 'Sign in with Fingerprint' : 'Sign in with Face ID'}
                </Text>
              </View>
            </TouchableOpacity>
          )}

          {/* Lock Alert */}
          {isLocked && (
            <View style={styles.lockAlert}>
              <View style={styles.lockContent}>
                <Text style={styles.lockIcon}>🔒</Text>
                <View style={styles.lockText}>
                  <Text style={styles.lockTitle}>Account Locked</Text>
                  <Text style={styles.lockMessage}>
                    Too many failed attempts. Please wait {formatTime(lockTimeRemaining)}
                  </Text>
                </View>
              </View>
            </View>
          )}

          {/* Form */}
          <View style={styles.form}>
            <View style={styles.inputContainer}>
              <Text style={styles.inputLabel}>Email</Text>
              <TextInput
                style={[styles.input, errors.email && styles.inputError]}
                value={formData.email}
                onChangeText={(value) => handleChange('email', value)}
                keyboardType="email-address"
                autoCapitalize="none"
                autoComplete="email"
                placeholder="Enter your email"
                editable={!loading && !isLocked}
              />
              {errors.email && (
                <Text style={styles.errorText}>{errors.email}</Text>
              )}
            </View>

            <View style={styles.inputContainer}>
              <Text style={styles.inputLabel}>Password</Text>
              <View style={styles.passwordContainer}>
                <TextInput
                  style={[styles.input, styles.passwordInput, errors.password && styles.inputError]}
                  value={formData.password}
                  onChangeText={(value) => handleChange('password', value)}
                  secureTextEntry={!showPassword}
                  autoComplete="password"
                  placeholder="Enter your password"
                  editable={!loading && !isLocked}
                />
                <TouchableOpacity
                  style={styles.eyeIcon}
                  onPress={() => setShowPassword(!showPassword)}
                  disabled={loading || isLocked}
                >
                  <Text>{showPassword ? '👁️‍🗨️' : '👁️'}</Text>
                </TouchableOpacity>
              </View>
              {errors.password && (
                <Text style={styles.errorText}>{errors.password}</Text>
              )}
            </View>

            {/* Remember Me & Forgot Password */}
            <View style={styles.optionsContainer}>
              <View style={styles.rememberMeContainer}>
                <TouchableOpacity
                  style={styles.checkbox}
                  onPress={() => handleChange('rememberMe', !formData.rememberMe)}
                  disabled={loading || isLocked}
                >
                  <Text style={styles.checkboxText}>
                    {formData.rememberMe ? '☑️' : '⬜'} Remember me
                  </Text>
                </TouchableOpacity>
              </View>
              <TouchableOpacity
                style={styles.forgotButton}
                onPress={handleForgotPassword}
                disabled={loading || isLocked}
              >
                <Text style={styles.forgotText}>Forgot Password?</Text>
              </TouchableOpacity>
            </View>

            {/* General Error */}
            {errors.general && (
              <View style={styles.errorContainer}>
                <Text style={styles.errorText}>{errors.general}</Text>
              </View>
            )}

            {/* Login Button */}
            <TouchableOpacity 
              style={[styles.loginButton, (loading || isLocked) && styles.disabledButton]}
              onPress={handleLogin}
              disabled={loading || isLocked}
            >
              {loading ? (
                <ActivityIndicator color="#ffffff" />
              ) : (
                <Text style={styles.loginButtonText}>Sign In</Text>
              )}
            </TouchableOpacity>
          </View>

          {/* Social Login */}
          <View style={styles.divider}>
            <View style={styles.dividerLine} />
            <Text style={styles.dividerText}>OR</Text>
            <View style={styles.dividerLine} />
          </View>

          <View style={styles.socialButtons}>
            <TouchableOpacity style={styles.socialButton} disabled={loading || isLocked}>
              <Text style={styles.socialButtonText}>Google</Text>
            </TouchableOpacity>
            <TouchableOpacity style={styles.socialButton} disabled={loading || isLocked}>
              <Text style={styles.socialButtonText}>Facebook</Text>
            </TouchableOpacity>
          </View>

          {/* Security Notice */}
          <View style={styles.securityNotice}>
            <Text style={styles.securityTitle}>🔒 Security Notice</Text>
            <Text style={styles.securityText}>• Account locks after 5 failed attempts</Text>
            <Text style={styles.securityText}>• Password requires 8+ characters</Text>
            <Text style={styles.securityText}>• Encrypted connection</Text>
            <Text style={styles.securityText}>• Biometric authentication available</Text>
          </View>

          {/* Register Link */}
          <View style={styles.registerContainer}>
            <Text style={styles.registerText}>Don't have an account? </Text>
            <TouchableOpacity onPress={handleRegister} disabled={loading || isLocked}>
              <Text style={styles.registerLink}>Sign Up</Text>
            </TouchableOpacity>
          </View>
        </View>
      </ScrollView>
    </KeyboardAvoidingView>
  )
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#FEF3C7',
  },
  scrollView: {
    flex: 1,
  },
  content: {
    flex: 1,
    padding: 20,
    justifyContent: 'center',
    maxWidth: 400,
    width: '100%',
    alignSelf: 'center',
  },
  header: {
    alignItems: 'center',
    marginBottom: 30,
  },
  title: {
    fontSize: 28,
    fontWeight: 'bold',
    color: '#1F2937',
    marginBottom: 8,
  },
  subtitle: {
    fontSize: 16,
    color: '#6B7280',
    textAlign: 'center',
    lineHeight: 22,
  },
  biometricButton: {
    backgroundColor: '#F59E0B',
    padding: 15,
    borderRadius: 12,
    alignItems: 'center',
    marginBottom: 20,
  },
  biometricContent: {
    flexDirection: 'row',
    alignItems: 'center',
  },
  biometricIcon: {
    fontSize: 24,
    marginRight: 10,
  },
  biometricText: {
    color: '#ffffff',
    fontSize: 16,
    fontWeight: '600',
  },
  lockAlert: {
    backgroundColor: '#FEE2E2',
    padding: 15,
    borderRadius: 8,
    marginBottom: 20,
    borderWidth: 1,
    borderColor: '#FCA5A5',
  },
  lockContent: {
    flexDirection: 'row',
    alignItems: 'center',
  },
  lockIcon: {
    fontSize: 20,
    marginRight: 10,
  },
  lockText: {
    flex: 1,
  },
  lockTitle: {
    fontSize: 16,
    fontWeight: 'bold',
    color: '#DC2626',
    marginBottom: 4,
  },
  lockMessage: {
    fontSize: 14,
    color: '#B91C1C',
  },
  form: {
    width: '100%',
    marginBottom: 30,
  },
  inputContainer: {
    marginBottom: 20,
  },
  inputLabel: {
    fontSize: 14,
    fontWeight: '600',
    color: '#374151',
    marginBottom: 8,
  },
  input: {
    borderWidth: 1,
    borderColor: '#E5E7EB',
    borderRadius: 8,
    padding: 15,
    fontSize: 16,
    backgroundColor: '#ffffff',
    width: '100%',
  },
  inputError: {
    borderColor: '#EF4444',
  },
  passwordContainer: {
    position: 'relative',
  },
  passwordInput: {
    paddingRight: 50,
  },
  eyeIcon: {
    position: 'absolute',
    right: 15,
    top: 15,
  },
  errorText: {
    color: '#EF4444',
    fontSize: 12,
    marginTop: 4,
  },
  errorContainer: {
    backgroundColor: '#FEE2E2',
    padding: 10,
    borderRadius: 6,
    marginBottom: 15,
  },
  optionsContainer: {
    flexDirection: 'row',
    justifyContent: 'space-between',
    alignItems: 'center',
    marginBottom: 20,
  },
  rememberMeContainer: {
    flex: 1,
  },
  checkbox: {
    flexDirection: 'row',
    alignItems: 'center',
  },
  checkboxText: {
    fontSize: 14,
    color: '#374151',
  },
  forgotButton: {
    alignSelf: 'flex-end',
  },
  forgotText: {
    color: '#F59E0B',
    fontSize: 14,
    fontWeight: '600',
  },
  loginButton: {
    backgroundColor: '#F59E0B',
    borderRadius: 8,
    padding: 15,
    alignItems: 'center',
    marginBottom: 20,
  },
  disabledButton: {
    backgroundColor: '#FCD34D',
  },
  loginButtonText: {
    color: '#ffffff',
    fontSize: 16,
    fontWeight: 'bold',
  },
  divider: {
    flexDirection: 'row',
    alignItems: 'center',
    marginBottom: 20,
  },
  dividerLine: {
    flex: 1,
    height: 1,
    backgroundColor: '#E5E7EB',
  },
  dividerText: {
    paddingHorizontal: 15,
    color: '#6B7280',
    fontSize: 14,
  },
  socialButtons: {
    flexDirection: 'row',
    justifyContent: 'space-between',
    marginBottom: 20,
  },
  socialButton: {
    flex: 1,
    backgroundColor: '#ffffff',
    borderWidth: 1,
    borderColor: '#E5E7EB',
    borderRadius: 8,
    padding: 12,
    alignItems: 'center',
    marginHorizontal: 5,
  },
  socialButtonText: {
    color: '#374151',
    fontSize: 14,
    fontWeight: '500',
  },
  securityNotice: {
    backgroundColor: '#DBEAFE',
    padding: 15,
    borderRadius: 8,
    marginBottom: 20,
    borderWidth: 1,
    borderColor: '#93C5FD',
  },
  securityTitle: {
    fontSize: 14,
    fontWeight: 'bold',
    color: '#1E40AF',
    marginBottom: 8,
  },
  securityText: {
    fontSize: 12,
    color: '#1E40AF',
    marginBottom: 2,
  },
  registerContainer: {
    flexDirection: 'row',
    justifyContent: 'center',
    alignItems: 'center',
  },
  registerText: {
    color: '#6B7280',
    fontSize: 14,
  },
  registerLink: {
    color: '#F59E0B',
    fontSize: 14,
    fontWeight: 'bold',
  },
})
