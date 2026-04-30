<template>
  <div class="max-w-7xl mx-auto px-4 py-6">
    <h1 class="text-2xl font-bold mb-6">我的收藏</h1>

    <div v-if="items.length" class="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-4 lg:grid-cols-5 gap-4">
      <div
        v-for="fav in items"
        :key="fav.id"
        class="bg-white rounded-lg shadow overflow-hidden relative"
      >
        <router-link :to="`/product/${fav.product.sku}`">
          <div class="aspect-square bg-gray-100">
            <img v-if="fav.product.cover_image" :src="fav.product.cover_image" :alt="fav.product.name" class="w-full h-full object-cover" loading="lazy" />
            <div v-else class="w-full h-full flex items-center justify-center text-gray-400 text-sm">暂无图片</div>
          </div>
          <div class="p-3">
            <div class="text-sm font-medium truncate">{{ fav.product.name }}</div>
            <div class="text-red-500 font-bold mt-1">¥{{ fav.product.price }}</div>
          </div>
        </router-link>
        <button @click="removeFav(fav.product_id)" class="absolute top-2 right-2 bg-white/80 rounded-full w-7 h-7 flex items-center justify-center text-gray-400 hover:text-red-500">
          ✕
        </button>
      </div>
    </div>

    <div v-else-if="!loading" class="text-center text-gray-400 py-20">暂无收藏</div>
    <div v-if="loading" class="text-center py-10 text-gray-400">加载中...</div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import api from '../api'

const items = ref([])
const loading = ref(false)

async function fetchFavorites() {
  loading.value = true
  try {
    const { data } = await api.get('/favorites')
    items.value = data.items
  } finally {
    loading.value = false
  }
}

async function removeFav(productId) {
  try {
    await api.post('/favorites', { product_id: productId })
    items.value = items.value.filter((i) => i.product_id !== productId)
  } catch (e) {
    console.error(e)
  }
}

onMounted(fetchFavorites)
</script>
