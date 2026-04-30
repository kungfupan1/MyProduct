<template>
  <div class="max-w-6xl mx-auto px-6 py-12">
    <div v-if="product" class="flex flex-col lg:flex-row gap-12 animate-fade-in">
      <!-- 左：图片 -->
      <div class="lg:w-1/2">
        <div class="glass rounded-3xl overflow-hidden glow">
          <img
            v-if="currentImage"
            :src="currentImage"
            :alt="product.name"
            class="w-full aspect-square object-contain p-4 transition-opacity duration-300"
          />
          <div v-else class="w-full aspect-square flex items-center justify-center text-gray-600">
            <svg class="w-20 h-20" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="1" d="M4 16l4.586-4.586a2 2 0 012.828 0L16 16m-2-2l1.586-1.586a2 2 0 012.828 0L20 14m-6-6h.01M6 20h12a2 2 0 002-2V6a2 2 0 00-2-2H6a2 2 0 00-2 2v12a2 2 0 002 2z"/></svg>
          </div>
        </div>
        <!-- 缩略图 -->
        <div v-if="product.images.length > 1" class="flex gap-3 mt-4 overflow-x-auto pb-2">
          <button
            v-for="img in product.images"
            :key="img.id"
            @click="currentImage = img.image_url"
            class="flex-shrink-0 w-20 h-20 rounded-xl overflow-hidden glass transition-all duration-300"
            :class="currentImage === img.image_url ? 'ring-2 ring-brand-400 glow' : 'opacity-60 hover:opacity-100'"
          >
            <img :src="img.image_url" class="w-full h-full object-cover" />
          </button>
        </div>
      </div>

      <!-- 右：信息 -->
      <div class="lg:w-1/2 animate-slide-up">
        <div class="flex items-center gap-3 mb-4">
          <span v-if="product.category_name" class="text-xs text-brand-400 bg-brand-500/10 px-3 py-1 rounded-full">{{ product.category_name }}</span>
          <span v-if="product.is_hot" class="tag-hot">热卖</span>
        </div>

        <h1 class="text-3xl font-bold text-white mb-2">{{ product.name }}</h1>
        <p class="text-gray-500 text-sm mb-6">SKU: {{ product.sku }}</p>

        <div class="glass rounded-2xl p-6 mb-6">
          <div class="flex items-end gap-3">
            <span class="text-4xl font-bold gradient-text">¥{{ product.price }}</span>
            <span class="text-gray-500 text-sm mb-1">库存: {{ product.stock }} 件</span>
          </div>
        </div>

        <div v-if="product.description" class="glass rounded-2xl p-6 mb-6">
          <h3 class="text-white font-semibold mb-3">商品描述</h3>
          <p class="text-gray-400 leading-relaxed whitespace-pre-line">{{ product.description }}</p>
        </div>

        <!-- 操作按钮 -->
        <div class="flex gap-4">
          <button
            v-if="isLoggedIn"
            @click="toggleFav"
            class="ripple flex items-center gap-2 px-8 py-3 rounded-full transition-all duration-300"
            :class="favorited ? 'bg-rose-500/20 text-rose-400 border border-rose-500/30' : 'glass text-gray-300 hover:text-white'"
          >
            <svg class="w-5 h-5" :fill="favorited ? 'currentColor' : 'none'" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4.318 6.318a4.5 4.5 0 000 6.364L12 20.364l7.682-7.682a4.5 4.5 0 00-6.364-6.364L12 7.636l-1.318-1.318a4.5 4.5 0 00-6.364 0z"/></svg>
            {{ favorited ? '已收藏' : '收藏' }}
          </button>
          <router-link v-else to="/login" class="glass text-gray-400 hover:text-white px-6 py-3 rounded-full transition-colors text-sm">
            登录后可收藏
          </router-link>
        </div>
      </div>
    </div>

    <!-- 加载 -->
    <div v-else-if="loading" class="flex justify-center py-32">
      <div class="w-8 h-8 border-2 border-brand-500 border-t-transparent rounded-full animate-spin"></div>
    </div>
    <!-- 不存在 -->
    <div v-else class="text-center py-32 text-gray-600">
      <p class="text-lg">商品不存在</p>
      <router-link to="/" class="text-brand-400 text-sm mt-2 inline-block hover:underline">返回首页</router-link>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import api from '../api'
import { useUserStore } from '../stores/user'

const route = useRoute()
const userStore = useUserStore()
const isLoggedIn = computed(() => userStore.isLoggedIn)

const product = ref(null)
const currentImage = ref(null)
const favorited = ref(false)
const loading = ref(true)

async function fetchProduct() {
  loading.value = true
  try {
    const { data } = await api.get(`/products/${route.params.sku}`)
    product.value = data
    if (data.images?.length) currentImage.value = data.images[0].image_url
  } catch {
    product.value = null
  } finally {
    loading.value = false
  }
}

async function toggleFav() {
  if (!product.value) return
  try {
    const { data } = await api.post('/favorites', { product_id: product.value.id })
    favorited.value = data.favorited
  } catch (e) {
    console.error(e)
  }
}

onMounted(fetchProduct)
</script>
