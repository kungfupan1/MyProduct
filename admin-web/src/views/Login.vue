<template>
  <div class="min-h-screen flex items-center justify-center bg-gray-100">
    <div class="bg-white rounded-xl shadow-lg p-8 w-full max-w-sm">
      <h2 class="text-xl font-bold text-center mb-6">管理后台登录</h2>
      <div v-if="error" class="bg-red-50 text-red-500 text-sm p-3 rounded mb-4">{{ error }}</div>
      <div class="space-y-4">
        <input v-model="form.username" placeholder="用户名" class="w-full border rounded-lg px-4 py-2 focus:outline-none focus:ring-2 focus:ring-indigo-400" />
        <input v-model="form.password" type="password" placeholder="密码" class="w-full border rounded-lg px-4 py-2 focus:outline-none focus:ring-2 focus:ring-indigo-400" @keyup.enter="submit" />
        <button @click="submit" :disabled="submitting" class="w-full bg-indigo-600 text-white py-2 rounded-lg hover:bg-indigo-700 disabled:opacity-50">{{ submitting ? '请稍候...' : '登录' }}</button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue'
import { useRouter } from 'vue-router'
import api from '../api'

const router = useRouter()
const error = ref('')
const submitting = ref(false)
const form = reactive({ username: '', password: '' })

async function submit() {
  error.value = ''
  submitting.value = true
  try {
    const { data } = await api.post('/auth/login', form)
    if (!data.is_admin) { error.value = '仅管理员可登录后台'; return }
    localStorage.setItem('admin_token', data.access_token)
    router.push('/')
  } catch (e) {
    error.value = e.response?.data?.detail || '登录失败'
  } finally {
    submitting.value = false
  }
}
</script>
