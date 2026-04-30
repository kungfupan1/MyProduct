import { defineStore } from 'pinia'
import { ref, computed } from 'vue'

export const useUserStore = defineStore('user', () => {
  const token = ref(null)
  const isAdmin = ref(false)
  const username = ref('')

  const isLoggedIn = computed(() => !!token.value)

  function setLogin(data) {
    token.value = data.access_token
    isAdmin.value = data.is_admin
    username.value = data.username || ''
    localStorage.setItem('token', data.access_token)
    localStorage.setItem('isAdmin', String(data.is_admin))
    localStorage.setItem('username', data.username || '')
  }

  function logout() {
    token.value = null
    isAdmin.value = false
    username.value = ''
    localStorage.removeItem('token')
    localStorage.removeItem('isAdmin')
    localStorage.removeItem('username')
  }

  function loadFromStorage() {
    const t = localStorage.getItem('token')
    if (t) {
      token.value = t
      isAdmin.value = localStorage.getItem('isAdmin') === 'true'
      username.value = localStorage.getItem('username') || ''
    }
  }

  return { token, isAdmin, username, isLoggedIn, setLogin, logout, loadFromStorage }
})
