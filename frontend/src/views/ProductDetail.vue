<template>
  <div class="max-w-5xl mx-auto px-4 py-6">
    <div v-if="product" class="flex flex-col md:flex-row gap-8">
      <!-- 图片区 -->
      <div class="md:w-1/2">
        <div class="bg-white rounded-lg shadow overflow-hidden">
          <img
            v-if="currentImage"
            :src="currentImage"
            :alt="product.name"
            class="w-full aspect-square object-contain"
          />
          <div v-else class="w-full aspect-square flex items-center justify-center text-gray-400">暂无图片</div>
        </div>
        <!-- 缩略图 -->
        <div v-if="product.images.length > 1" class="flex gap-2 mt-3 overflow-x-auto">
          <img
            v-for="img in product.images"
            :key="img.id"
            :src="img.image_url"
            @click="currentImage = img.image_url"
            class="w-16 h-16 object-cover rounded border cursor-pointer hover:border-blue-500"
            :class="{ 'border-blue-500': currentImage === img.image_url }"
          />
        </div>
      </div>

      <!-- 信息区 -->
      <div class="md:w-1/2">
        <h1 class="text-2xl font-bold">{{ product.name }}</h1>
        <p class="text-gray-400 mt-1">SKU: {{ product.sku }}</p>
        <p class="text-3xl text-red-500 font-bold mt-4">¥{{ product.price }}</p>
        <p class="mt-2 text-gray-600">库存: {{ product.stock }}</p>
        <div v-if="product.description" class="mt-4 text-gray-700 leading-relaxed whitespace-pre-line">{{ product.description }}</div>

        <!-- 收藏按钮 -->
        <div class="mt-6">
          <button
            v-if="isLoggedIn"
            @click="toggleFav"
            class="px-6 py-2 rounded-lg border"
            :class="favorited ? 'bg-red-50 text-red-500 border-red-300' : 'bg-white text-gray-600'"
          >
            {{ favorited ? '已收藏' : '收藏' }}
          </button>
          <router-link v-else to="/login" class="text-blue-600 text-sm">登录后可收藏</router-link>
        </div>
      </div>
    </div>

    <div v-else-if="loading" class="text-center py-20 text-gray-400">加载中...</div>
    <div v-else class="text-center py-20 text-gray-400">商品不存在</div>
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
    if (data.images?.length) {
      currentImage.value = data.images[0].image_url
    }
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
