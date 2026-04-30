<template>
  <div>
    <h1 class="text-xl font-bold mb-6">网站配置</h1>

    <div class="bg-white rounded-xl shadow p-6 max-w-2xl">
      <div class="space-y-5">
        <div v-for="item in configs" :key="item.key">
          <label class="text-sm text-gray-500 block mb-1">{{ labels[item.key] || item.key }}</label>
          <input
            v-model="item.value"
            class="w-full border rounded-lg px-4 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-indigo-400"
          />
        </div>
      </div>
      <button @click="save" :disabled="saving" class="mt-6 bg-indigo-600 text-white px-6 py-2 rounded-lg hover:bg-indigo-700 disabled:opacity-50">
        {{ saving ? '保存中...' : '保存配置' }}
      </button>
      <span v-if="saved" class="ml-3 text-green-500 text-sm">已保存</span>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import api from '../api'

const configs = ref([])
const saving = ref(false)
const saved = ref(false)

const labels = {
  site_name: '网站名称',
  contact_phone: '联系电话',
  contact_wechat: '微信号',
  contact_email: '邮箱',
  contact_address: '地址',
  footer_copyright: '版权信息',
  footer_icp: 'ICP 备案号',
}

async function fetchConfig() {
  const { data } = await api.get('/admin/site-config')
  configs.value = data
}

async function save() {
  saving.value = true
  saved.value = false
  try {
    await api.put('/admin/site-config', { items: configs.value })
    saved.value = true
    setTimeout(() => { saved.value = false }, 2000)
  } finally {
    saving.value = false
  }
}

onMounted(fetchConfig)
</script>
