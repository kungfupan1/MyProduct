<template>
  <div class="min-h-[80vh] flex items-center justify-center px-4">
    <div class="glass-strong rounded-3xl p-10 w-full max-w-md glow animate-slide-up">
      <h2 class="text-2xl font-bold gradient-text text-center mb-8">{{ isRegister ? '注册账号' : '欢迎回来' }}</h2>

      <div v-if="error" class="bg-rose-500/10 border border-rose-500/20 text-rose-400 text-sm p-3 rounded-xl mb-5">{{ error }}</div>

      <div class="space-y-5">
        <div>
          <label class="text-gray-400 text-sm mb-1 block">用户名</label>
          <input
            v-model="form.username"
            placeholder="请输入用户名"
            class="w-full bg-white/5 border border-white/10 rounded-xl px-4 py-3 text-white placeholder-gray-600 focus:outline-none focus:ring-2 focus:ring-brand-500/50 transition-all"
          />
        </div>
        <div>
          <label class="text-gray-400 text-sm mb-1 block">密码</label>
          <input
            v-model="form.password"
            type="password"
            placeholder="请输入密码"
            class="w-full bg-white/5 border border-white/10 rounded-xl px-4 py-3 text-white placeholder-gray-600 focus:outline-none focus:ring-2 focus:ring-brand-500/50 transition-all"
            @keyup.enter="submit"
          />
        </div>
        <button
          @click="submit"
          :disabled="submitting"
          class="ripple w-full bg-brand-600 hover:bg-brand-500 text-white py-3 rounded-xl font-medium transition-all hover:shadow-lg hover:shadow-brand-500/25 disabled:opacity-50"
        >
          {{ submitting ? '请稍候...' : (isRegister ? '注册' : '登录') }}
        </button>
      </div>

      <div class="text-center mt-6">
        <span class="text-gray-500 text-sm">{{ isRegister ? '已有账号？' : '没有账号？' }}</span>
        <button @click="isRegister = !isRegister" class="text-brand-400 text-sm ml-1 hover:underline">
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
  if (!form.username || !form.password) { error.value = '请填写用户名和密码'; return }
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
