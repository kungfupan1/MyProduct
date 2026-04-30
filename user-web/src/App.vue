<template>
  <div class="min-h-screen bg-slate-950 bg-mesh">
    <!-- 顶部导航 -->
    <nav class="fixed top-0 left-0 right-0 z-50 glass-strong">
      <div class="max-w-7xl mx-auto px-6 h-16 flex items-center justify-between">
        <router-link to="/" class="text-xl font-bold gradient-text tracking-wide">货盘网站</router-link>
        <div class="flex items-center gap-6">
          <router-link to="/" class="text-gray-300 hover:text-white transition-colors text-sm">首页</router-link>
          <template v-if="userStore.isLoggedIn">
            <router-link to="/favorites" class="text-gray-300 hover:text-white transition-colors text-sm">收藏</router-link>
            <button @click="userStore.logout()" class="text-gray-500 hover:text-rose-400 text-sm transition-colors">退出</button>
          </template>
          <template v-else>
            <router-link to="/login" class="text-gray-300 hover:text-white transition-colors text-sm">登录</router-link>
          </template>
        </div>
      </div>
    </nav>

    <main class="pt-16">
      <router-view v-slot="{ Component }">
        <transition name="page" mode="out-in">
          <component :is="Component" />
        </transition>
      </router-view>
    </main>

    <!-- 页脚 -->
    <footer class="glass mt-20 py-12">
      <div class="max-w-7xl mx-auto px-6">
        <div class="grid grid-cols-1 md:grid-cols-3 gap-8 mb-8">
          <div>
            <h3 class="gradient-text font-bold text-lg mb-4">{{ siteConfig.site_name || '货盘网站' }}</h3>
            <p class="text-gray-500 text-sm leading-relaxed">精选好货，品质保证</p>
          </div>
          <div>
            <h4 class="text-white font-semibold mb-4">联系方式</h4>
            <div class="space-y-2 text-gray-400 text-sm">
              <p v-if="siteConfig.contact_phone">电话：{{ siteConfig.contact_phone }}</p>
              <p v-if="siteConfig.contact_wechat">微信：{{ siteConfig.contact_wechat }}</p>
              <p v-if="siteConfig.contact_email">邮箱：{{ siteConfig.contact_email }}</p>
            </div>
          </div>
          <div>
            <h4 class="text-white font-semibold mb-4">地址</h4>
            <p class="text-gray-400 text-sm">{{ siteConfig.contact_address }}</p>
          </div>
        </div>
        <div class="border-t border-white/5 pt-6 text-center text-gray-600 text-xs">
          {{ siteConfig.footer_copyright }}
          <span v-if="siteConfig.footer_icp" class="ml-2">{{ siteConfig.footer_icp }}</span>
        </div>
      </div>
    </footer>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useUserStore } from './stores/user'
import api from './api'

const userStore = useUserStore()
userStore.loadFromStorage()

const siteConfig = ref({})

onMounted(async () => {
  try {
    const { data } = await api.get('/homepage/site-config')
    siteConfig.value = data
  } catch {}
})
</script>

<style scoped>
.page-enter-active {
  animation: fadeIn 0.3s ease-out;
}
.page-leave-active {
  animation: fadeIn 0.2s ease-in reverse;
}
@keyframes fadeIn {
  from { opacity: 0; transform: translateY(10px); }
  to { opacity: 1; transform: translateY(0); }
}
</style>
