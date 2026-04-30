<template>
  <div class="max-w-sm mx-auto mt-20 px-4">
    <div class="bg-white rounded-lg shadow p-6">
      <h2 class="text-xl font-bold text-center mb-6">{{ isRegister ? '注册' : '登录' }}</h2>

      <div v-if="error" class="bg-red-50 text-red-500 text-sm p-3 rounded mb-4">{{ error }}</div>

      <div class="space-y-4">
        <input
          v-model="form.username"
          placeholder="用户名"
          class="w-full border rounded-lg px-4 py-2 focus:outline-none focus:ring-2 focus:ring-blue-400"
        />
        <input
          v-model="form.password"
          type="password"
          placeholder="密码"
          class="w-full border rounded-lg px-4 py-2 focus:outline-none focus:ring-2 focus:ring-blue-400"
          @keyup.enter="submit"
        />
        <button @click="submit" :disabled="submitting" class="w-full bg-blue-600 text-white py-2 rounded-lg hover:bg-blue-700 disabled:opacity-50">
          {{ submitting ? '请稍候...' : (isRegister ? '注册' : '登录') }}
        </button>
      </div>

      <div class="text-center mt-4 text-sm">
        <span class="text-gray-400">{{ isRegister ? '已有账号？' : '没有账号？' }}</span>
        <button @click="isRegister = !isRegister" class="text-blue-600 ml-1">
          {{ isRegister ? '去登录' : '去注册' }}
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue'
import { useRouter } from 'vue-router'
import api from '../api'
import { useUserStore } from '../stores/user'

const router = useRouter()
const userStore = useUserStore()

const isRegister = ref(false)
const error = ref('')
const submitting = ref(false)
const form = reactive({ username: '', password: '' })

async function submit() {
  error.value = ''
  if (!form.username || !form.password) {
    error.value = '请填写用户名和密码'
    return
  }
  submitting.value = true
  try {
    const url = isRegister.value ? '/auth/register' : '/auth/login'
    const { data } = await api.post(url, form)
    userStore.setLogin({ ...data, username: form.username })
    router.push('/')
  } catch (e) {
    error.value = e.response?.data?.detail || '操作失败'
  } finally {
    submitting.value = false
  }
}
</script>
