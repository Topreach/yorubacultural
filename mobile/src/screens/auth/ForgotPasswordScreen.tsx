/**
 * Forgot Password Screen - Mobile Application
 * Secure password recovery with email verification and SMS options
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
import axios from 'axios'

const { width: screenWidth } = Dimensions.get('window')

interface ResetFormData {
  email: string
  phoneNumber: string
  newPassword: string
  confirmPassword: string
  verificationCode: string
}

interface FormErrors {
  email?: string
  phoneNumber?: string
  newPassword?: string
  confirmPassword?: string
  verificationCode?: string
  general?: string
}

type RecoveryStep = 'method' | 'email' | 'phone' | 'verify' | 'reset' | 'success'

export function ForgotPasswordScreen() {
  const navigation = useNavigation()
  const [step, setStep] = useState<RecoveryStep>('method')
  const [recoveryMethod, setRecoveryMethod] = useState<'email' | 'phone'>('email')
  const [formData, setFormData] = useState<ResetFormData>({
    email: '',
    phoneNumber: '',
    newPassword: '',
    confirmPassword: '',
    verificationCode: ''
  })
  const [errors, setErrors] = useState<FormErrors>({})
  const [isLoading, setIsLoading] = useState(false)
  const [timeRemaining, setTimeRemaining] = useState(0)
  const [showPassword, setShowPassword] = useState(false)
  const [showConfirmPassword, setShowConfirmPassword] = useState(false)

  // Timer for resend code
  useEffect(() => {
    if (timeRemaining > 0) {
      const timer = setTimeout(() => {
        setTimeRemaining(prev => prev - 1)
      }, 1000)
      return () => clearTimeout(timer)
    }
  }, [timeRemaining])

  const validateEmail = (email: string): boolean => {
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/
    return emailRegex.test(email)
  }

  const validatePhone = (phone: string): boolean => {
    const phoneRegex = /^\+?[\d\s-()]{10,15}$/
    return phoneRegex.test(phone)
  }

  const validatePassword = (password: string): string[] => {
    const feedback = []
    
    if (password.length < 8) {
      feedback.push('Password must be at least 8 characters')
    }
    if (!/[a-z]/.test(password)) {
      feedback.push('Include lowercase letters')
    }
    if (!/[A-Z]/.test(password)) {
      feedback.push('Include uppercase letters')
    }
    if (!/[0-9]/.test(password)) {
      feedback.push('Include numbers')
    }
    if (!/[!@#$%^&*(),.?":{}|<>]/.test(password)) {
      feedback.push('Include special characters')
    }
    
    return feedback
  }

  const handleSubmit = async () => {
    setIsLoading(true)
    setErrors({})

    try {
      if (step === 'method') {
        setStep(recoveryMethod)
      } else if (step === 'email') {
        // Validate email
        if (!formData.email.trim()) {
          setErrors({ email: 'Email is required' })
          setIsLoading(false)
          return
        }
        
        if (!validateEmail(formData.email)) {
          setErrors({ email: 'Invalid email address' })
          setIsLoading(false)
          return
        }

        // Request password reset via email
        const response = await axios.post(`${process.env.EXPO_PUBLIC_API_URL}/api/auth/forgot-password`, {
          email: formData.email,
          method: 'email'
        })

        if (response.data.success) {
          setStep('verify')
          setTimeRemaining(300) // 5 minutes
        } else {
          throw new Error(response.data.message || 'Failed to send reset code')
        }
      } else if (step === 'phone') {
        // Validate phone number
        if (!formData.phoneNumber.trim()) {
          setErrors({ phoneNumber: 'Phone number is required' })
          setIsLoading(false)
          return
        }
        
        if (!validatePhone(formData.phoneNumber)) {
          setErrors({ phoneNumber: 'Invalid phone number' })
          setIsLoading(false)
          return
        }

        // Request password reset via SMS
        const response = await axios.post(`${process.env.EXPO_PUBLIC_API_URL}/api/auth/forgot-password`, {
          phoneNumber: formData.phoneNumber,
          method: 'sms'
        })

        if (response.data.success) {
          setStep('verify')
          setTimeRemaining(300) // 5 minutes
        } else {
          throw new Error(response.data.message || 'Failed to send reset code')
        }
      } else if (step === 'verify') {
        // Validate verification code
        if (!formData.verificationCode.trim()) {
          setErrors({ verificationCode: 'Verification code is required' })
          setIsLoading(false)
          return
        }

        // Verify code
        const response = await axios.post(`${process.env.EXPO_PUBLIC_API_URL}/api/auth/verify-reset-code`, {
          [recoveryMethod]: recoveryMethod === 'email' ? formData.email : formData.phoneNumber,
          code: formData.verificationCode,
          method: recoveryMethod
        })

        if (response.data.success) {
          setStep('reset')
        } else {
          throw new Error(response.data.message || 'Invalid verification code')
        }
      } else if (step === 'reset') {
        // Validate new password
        const newErrors: FormErrors = {}
        
        if (!formData.newPassword) {
          newErrors.newPassword = 'New password is required'
        } else {
          const passwordFeedback = validatePassword(formData.newPassword)
          if (passwordFeedback.length > 0) {
            newErrors.newPassword = passwordFeedback.join(', ')
          }
        }

        if (!formData.confirmPassword) {
          newErrors.confirmPassword = 'Confirm password is required'
        } else if (formData.newPassword !== formData.confirmPassword) {
          newErrors.confirmPassword = 'Passwords do not match'
        }

        if (Object.keys(newErrors).length > 0) {
          setErrors(newErrors)
          setIsLoading(false)
          return
        }

        // Reset password
        const response = await axios.post(`${process.env.EXPO_PUBLIC_API_URL}/api/auth/reset-password`, {
          [recoveryMethod]: recoveryMethod === 'email' ? formData.email : formData.phoneNumber,
          newPassword: formData.newPassword,
          verificationCode: formData.verificationCode,
          method: recoveryMethod
        })

        if (response.data.success) {
          setStep('success')
        } else {
          throw new Error(response.data.message || 'Failed to reset password')
        }
      }
    } catch (error: any) {
      const errorMessage = error.response?.data?.message || 
                       error.message || 
                       'Operation failed'
      setErrors({ general: errorMessage })
      Alert.alert('Error', errorMessage)
    } finally {
      setIsLoading(false)
    }
  }

  const handleResendCode = async () => {
    setIsLoading(true)
    try {
      const response = await axios.post(`${process.env.EXPO_PUBLIC_API_URL}/api/auth/resend-reset-code`, {
        [recoveryMethod]: recoveryMethod === 'email' ? formData.email : formData.phoneNumber,
        method: recoveryMethod
      })

      if (response.data.success) {
        setTimeRemaining(300)
        Alert.alert('Success', 'Code resent successfully')
      } else {
        throw new Error(response.data.message || 'Failed to resend code')
      }
    } catch (error: any) {
      setErrors({ general: error.response?.data?.message || error.message })
      Alert.alert('Error', error.response?.data?.message || error.message)
    } finally {
      setIsLoading(false)
    }
  }

  const handleChange = (field: keyof ResetFormData, value: string) => {
    setFormData(prev => ({
      ...prev,
      [field]: value
    }))
    
    // Clear error when user starts typing
    const newErrors = { ...errors }
    if (field in newErrors) {
      delete newErrors[field as keyof FormErrors]
    }
    setErrors(newErrors)
  }

  const formatTime = (seconds: number): string => {
    const minutes = Math.floor(seconds / 60)
    const remainingSeconds = seconds % 60
    return `${minutes}:${remainingSeconds.toString().padStart(2, '0')}`
  }

  const renderStepContent = () => {
    switch (step) {
      case 'method':
        return (
          <View style={styles.methodContainer}>
            <Text style={styles.methodTitle}>Choose Recovery Method</Text>
            <Text style={styles.methodSubtitle}>How would you like to reset your password?</Text>
            
            <TouchableOpacity
              style={[styles.methodOption, recoveryMethod === 'email' && styles.selectedMethod]}
              onPress={() => setRecoveryMethod('email')}
            >
              <Text style={styles.methodIcon}>📧</Text>
              <Text style={styles.methodText}>Email Recovery</Text>
            </TouchableOpacity>
            
            <TouchableOpacity
              style={[styles.methodOption, recoveryMethod === 'phone' && styles.selectedMethod]}
              onPress={() => setRecoveryMethod('phone')}
            >
              <Text style={styles.methodIcon}>📱</Text>
              <Text style={styles.methodText}>SMS Recovery</Text>
            </TouchableOpacity>
          </View>
        )

      case 'email':
        return (
          <View>
            <Text style={styles.inputLabel}>Email Address</Text>
            <TextInput
              style={[styles.input, errors.email && styles.inputError]}
              value={formData.email}
              onChangeText={(value) => handleChange('email', value)}
              keyboardType="email-address"
              autoCapitalize="none"
              placeholder="Enter your email"
              editable={!isLoading}
            />
            {errors.email && (
              <Text style={styles.errorText}>{errors.email}</Text>
            )}
          </View>
        )

      case 'phone':
        return (
          <View>
            <Text style={styles.inputLabel}>Phone Number</Text>
            <TextInput
              style={[styles.input, errors.phoneNumber && styles.inputError]}
              value={formData.phoneNumber}
              onChangeText={(value) => handleChange('phoneNumber', value)}
              keyboardType="phone-pad"
              placeholder="+1234567890"
              editable={!isLoading}
            />
            {errors.phoneNumber && (
              <Text style={styles.errorText}>{errors.phoneNumber}</Text>
            )}
          </View>
        )

      case 'verify':
        return (
          <View>
            <Text style={styles.inputLabel}>Verification Code</Text>
            <TextInput
              style={[styles.input, errors.verificationCode && styles.inputError]}
              value={formData.verificationCode}
              onChangeText={(value) => handleChange('verificationCode', value)}
              placeholder="Enter 6-digit code"
              maxLength={6}
              keyboardType="numeric"
              editable={!isLoading}
            />
            {errors.verificationCode && (
              <Text style={styles.errorText}>{errors.verificationCode}</Text>
            )}
            
            <TouchableOpacity
              style={styles.resendButton}
              onPress={handleResendCode}
              disabled={isLoading || timeRemaining > 0}
            >
              <Text style={styles.resendButtonText}>
                {timeRemaining > 0 
                  ? `Resend in ${formatTime(timeRemaining)}`
                  : 'Resend Code'
                }
              </Text>
            </TouchableOpacity>
          </View>
        )

      case 'reset':
        return (
          <View>
            <View style={styles.inputContainer}>
              <Text style={styles.inputLabel}>New Password</Text>
              <View style={styles.passwordContainer}>
                <TextInput
                  style={[styles.input, styles.passwordInput, errors.newPassword && styles.inputError]}
                  value={formData.newPassword}
                  onChangeText={(value) => handleChange('newPassword', value)}
                  secureTextEntry={!showPassword}
                  placeholder="Enter new password"
                  editable={!isLoading}
                />
                <TouchableOpacity
                  style={styles.eyeIcon}
                  onPress={() => setShowPassword(!showPassword)}
                  disabled={isLoading}
                >
                  <Text>{showPassword ? '👁️‍🗨️' : '👁️'}</Text>
                </TouchableOpacity>
              </View>
              {errors.newPassword && (
                <Text style={styles.errorText}>{errors.newPassword}</Text>
              )}
            </View>

            <View style={styles.inputContainer}>
              <Text style={styles.inputLabel}>Confirm New Password</Text>
              <View style={styles.passwordContainer}>
                <TextInput
                  style={[styles.input, styles.passwordInput, errors.confirmPassword && styles.inputError]}
                  value={formData.confirmPassword}
                  onChangeText={(value) => handleChange('confirmPassword', value)}
                  secureTextEntry={!showConfirmPassword}
                  placeholder="Confirm new password"
                  editable={!isLoading}
                />
                <TouchableOpacity
                  style={styles.eyeIcon}
                  onPress={() => setShowConfirmPassword(!showConfirmPassword)}
                  disabled={isLoading}
                >
                  <Text>{showConfirmPassword ? '👁️‍🗨️' : '👁️'}</Text>
                </TouchableOpacity>
              </View>
              {errors.confirmPassword && (
                <Text style={styles.errorText}>{errors.confirmPassword}</Text>
              )}
            </View>
          </View>
        )

      case 'success':
        return (
          <View style={styles.successContainer}>
            <Text style={styles.successIcon}>✅</Text>
            <Text style={styles.successTitle}>Password Reset Successful!</Text>
            <Text style={styles.successMessage}>Your password has been updated. You can now login with your new password.</Text>
          </View>
        )

      default:
        return null
    }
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
            <Text style={styles.title}>Forgot Password</Text>
            <Text style={styles.subtitle}>
              {step === 'method' && 'Choose your recovery method'}
              {step === 'email' && 'Enter your email to receive reset instructions'}
              {step === 'phone' && 'Enter your phone number to receive reset code'}
              {step === 'verify' && 'Enter the verification code sent to you'}
              {step === 'reset' && 'Create a new password for your account'}
              {step === 'success' && 'Your password has been reset successfully'}
            </Text>
          </View>

          {/* Form Content */}
          <View style={styles.form}>
            {renderStepContent()}

            {/* General Error */}
            {errors.general && (
              <View style={styles.errorContainer}>
                <Text style={styles.errorText}>{errors.general}</Text>
              </View>
            )}

            {/* Submit Button */}
            {step !== 'success' && (
              <TouchableOpacity 
                style={[styles.loginButton, (loading || step === 'method') && styles.disabledButton]}
                onPress={handleSubmit}
                disabled={loading || step === 'method'}
              >
                {loading ? (
                  <ActivityIndicator color="#ffffff" />
                ) : (
                  <Text style={styles.loginButtonText}>
                    {step === 'method' && 'Continue'}
                    {step === 'email' && 'Send Code'}
                    {step === 'phone' && 'Send Code'}
                    {step === 'verify' && 'Verify Code'}
                    {step === 'reset' && 'Reset Password'}
                  </Text>
                )}
              </TouchableOpacity>
            )}

            {/* Back to Login */}
            {(step === 'email' || step === 'phone') && (
              <TouchableOpacity
                style={styles.backButton}
                onPress={() => setStep('method')}
                disabled={loading}
              >
                <Text style={styles.backButtonText}>← Back</Text>
              </TouchableOpacity>
            )}

            {/* Login Button for Success */}
            {step === 'success' && (
              <TouchableOpacity 
                style={styles.loginButton}
                onPress={() => navigation.navigate('Login')}
              >
                <Text style={styles.loginButtonText}>Back to Login</Text>
              </TouchableOpacity>
            )}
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
    fontSize: 24,
    fontWeight: 'bold',
    color: '#1F2937',
    marginBottom: 8,
  },
  subtitle: {
    fontSize: 14,
    color: '#6B7280',
    textAlign: 'center',
    lineHeight: 20,
  },
  methodContainer: {
    marginBottom: 30,
  },
  methodTitle: {
    fontSize: 18,
    fontWeight: 'bold',
    color: '#1F2937',
    marginBottom: 8,
    textAlign: 'center',
  },
  methodSubtitle: {
    fontSize: 14,
    color: '#6B7280',
    textAlign: 'center',
    marginBottom: 20,
  },
  methodOption: {
    flexDirection: 'row',
    alignItems: 'center',
    backgroundColor: '#ffffff',
    borderWidth: 1,
    borderColor: '#E5E7EB',
    borderRadius: 12,
    padding: 15,
    marginBottom: 15,
  },
  selectedMethod: {
    borderColor: '#F59E0B',
    backgroundColor: '#FEF3C7',
  },
  methodIcon: {
    fontSize: 24,
    marginRight: 15,
  },
  methodText: {
    fontSize: 16,
    fontWeight: '600',
    color: '#374151',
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
  resendButton: {
    alignSelf: 'center',
    marginTop: 15,
  },
  resendButtonText: {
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
  backButton: {
    alignSelf: 'center',
    marginBottom: 20,
  },
  backButtonText: {
    color: '#6B7280',
    fontSize: 14,
    fontWeight: '600',
  },
  successContainer: {
    alignItems: 'center',
    padding: 30,
  },
  successIcon: {
    fontSize: 48,
    marginBottom: 15,
  },
  successTitle: {
    fontSize: 18,
    fontWeight: 'bold',
    color: '#059669',
    marginBottom: 8,
    textAlign: 'center',
  },
  successMessage: {
    fontSize: 14,
    color: '#6B7280',
    textAlign: 'center',
    lineHeight: 20,
  },
})
