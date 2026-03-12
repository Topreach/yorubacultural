/**
 * Push Notification Service
 * Handles push notifications for mobile app
 */

import * as Notifications from 'expo-notifications'
import { Platform } from 'react-native'
import { useAppStore } from '../store/appStore'

export class NotificationService {
  /**
   * Initialize notification service
   */
  static async initializeNotifications(): Promise<void> {
    try {
      // Request permissions
      const { status } = await Notifications.requestPermissionsAsync()
      
      if (status !== 'granted') {
        console.log('Notification permissions not granted')
        return
      }

      // Get push token
      const token = await Notifications.getExpoPushTokenAsync()
      console.log('Push token:', token.data)
      
      // Register token with backend
      await this.registerPushToken(token.data)
      
      // Set up notification handlers
      this.setupNotificationHandlers()
      
    } catch (error) {
      console.error('Notification initialization failed:', error)
    }
  }

  /**
   * Set up notification handlers
   */
  static setupNotificationHandlers(): void {
    // Handle notification when app is foregrounded
    Notifications.setNotificationHandler({
      handleNotification: async () => ({
        shouldShowAlert: true,
        shouldPlaySound: true,
        shouldSetBadge: true,
      }),
    })

    // Handle notification received when app is in background
    Notifications.addNotificationResponseReceivedListener((response) => {
      console.log('Notification response received:', response)
      this.handleNotificationResponse(response)
    })

    // Handle notification tapped
    Notifications.addNotificationReceivedListener((notification) => {
      console.log('Notification received:', notification)
      this.handleNotificationReceived(notification)
    })
  }

  /**
   * Register push token with backend
   */
  static async registerPushToken(token: string): Promise<void> {
    try {
      // This would be implemented with actual API call
      console.log('Registering push token:', token)
      
      // Example API call:
      // await fetch(`${API_BASE_URL}/api/notifications/register`, {
      //   method: 'POST',
      //   headers: { 'Content-Type': 'application/json' },
      //   body: JSON.stringify({ push_token: token, platform: Platform.OS })
      // })
    } catch (error) {
      console.error('Failed to register push token:', error)
    }
  }

  /**
   * Schedule daily cultural reminder
   */
  static async scheduleCulturalReminder(): Promise<void> {
    try {
      await Notifications.scheduleNotificationAsync({
        content: {
          title: 'Daily Cultural Wisdom',
          body: 'Discover today\'s Odù insight and Yoruba wisdom',
          data: { screen: 'OduInsight', type: 'daily_wisdom' },
          sound: 'default',
        },
        trigger: {
          hour: 9,
          minute: 0,
          repeats: true,
        },
      })
      
      console.log('Daily cultural reminder scheduled')
    } catch (error) {
      console.error('Failed to schedule cultural reminder:', error)
    }
  }

  /**
   * Send local notification
   */
  static async sendLocalNotification(
    title: string,
    body: string,
    data?: Record<string, any>
  ): Promise<void> {
    try {
      await Notifications.scheduleNotificationAsync({
        content: {
          title,
          body,
          data: data || {},
          sound: 'default',
        },
        trigger: null, // Show immediately
      })
    } catch (error) {
      console.error('Failed to send local notification:', error)
    }
  }

  /**
   * Schedule Odu Insight reminder
   */
  static async scheduleOduInsightReminder(
    oduId: string,
    oduName: string,
    hoursFromNow: number = 24
  ): Promise<void> {
    try {
      const triggerDate = new Date()
      triggerDate.setHours(triggerDate.getHours() + hoursFromNow)

      await Notifications.scheduleNotificationAsync({
        content: {
          title: 'Odù Insight Reminder',
          body: `Reflect on ${oduName} - Your scheduled wisdom reminder`,
          data: { 
            screen: 'OduInsight', 
            type: 'odu_reminder',
            oduId 
          },
          sound: 'default',
        },
        trigger: triggerDate,
      })
      
      console.log(`Odu reminder scheduled for ${oduName}`)
    } catch (error) {
      console.error('Failed to schedule Odu reminder:', error)
    }
  }

  /**
   * Cancel notification
   */
  static async cancelNotification(notificationId: string): Promise<void> {
    try {
      await Notifications.cancelScheduledNotificationAsync(notificationId)
      console.log('Notification cancelled:', notificationId)
    } catch (error) {
      console.error('Failed to cancel notification:', error)
    }
  }

  /**
   * Get all scheduled notifications
   */
  static async getScheduledNotifications(): Promise<Notifications.NotificationRequest[]> {
    try {
      return await Notifications.getAllScheduledNotificationsAsync()
    } catch (error) {
      console.error('Failed to get scheduled notifications:', error)
      return []
    }
  }

  /**
   * Cancel all scheduled notifications
   */
  static async cancelAllNotifications(): Promise<void> {
    try {
      await Notifications.cancelAllScheduledNotificationsAsync()
      console.log('All notifications cancelled')
    } catch (error) {
      console.error('Failed to cancel all notifications:', error)
    }
  }

  /**
   * Get notification badge count
   */
  static async getBadgeCount(): Promise<number> {
    try {
      return await Notifications.getBadgeCountAsync()
    } catch (error) {
      console.error('Failed to get badge count:', error)
      return 0
    }
  }

  /**
   * Set notification badge count
   */
  static async setBadgeCount(count: number): Promise<void> {
    try {
      await Notifications.setBadgeCountAsync(count)
    } catch (error) {
      console.error('Failed to set badge count:', error)
    }
  }

  /**
   * Clear notification badge
   */
  static async clearBadge(): Promise<void> {
    try {
      await Notifications.setBadgeCountAsync(0)
    } catch (error) {
      console.error('Failed to clear badge:', error)
    }
  }

  /**
   * Handle notification response
   */
  private static handleNotificationResponse(response: Notifications.NotificationResponse): void {
    const { notification, actionIdentifier } = response
    
    if (notification?.request?.content?.data) {
      const data = notification.request.content.data
      
      // Handle different notification types
      switch (data.type) {
        case 'daily_wisdom':
          // Navigate to Odu Insight
          console.log('Navigate to Odu Insight')
          break
        case 'odu_reminder':
          // Navigate to specific Odu
          console.log('Navigate to specific Odu:', data.oduId)
          break
        case 'cultural_event':
          // Navigate to cultural events
          console.log('Navigate to cultural events')
          break
        default:
          console.log('Unknown notification type:', data.type)
      }
    }
  }

  /**
   * Handle notification received
   */
  private static handleNotificationReceived(notification: Notifications.Notification): void {
    const data = notification.request.content.data
    
    // Add to app notifications
    if (data) {
      const { addNotification } = useAppStore.getState()
      
      addNotification({
        type: 'info',
        title: notification.request.content.title || 'New Notification',
        message: notification.request.content.body || '',
      })
    }
  }

  /**
   * Check notification permissions
   */
  static async checkPermissions(): Promise<boolean> {
    try {
      const { status } = await Notifications.getPermissionsAsync()
      return status === 'granted'
    } catch (error) {
      console.error('Failed to check notification permissions:', error)
      return false
    }
  }

  /**
   * Request notification permissions
   */
  static async requestPermissions(): Promise<boolean> {
    try {
      const { status } = await Notifications.requestPermissionsAsync()
      return status === 'granted'
    } catch (error) {
      console.error('Failed to request notification permissions:', error)
      return false
    }
  }
}
