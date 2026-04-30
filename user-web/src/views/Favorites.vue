<template>
  <div class="max-w-7xl mx-auto px-6 py-12">
    <h1 class="text-3xl font-bold text-white mb-8 animate-slide-up">我的收藏</h1>

    <div v-if="items.length" class="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-4 lg:grid-cols-5 gap-5">
      <div
        v-for="(fav, idx) in items"
        :key="fav.id"
        :style="{ animationDelay: `${idx * 50}ms` }"
        class="product-card glass rounded-2xl overflow-hidden relative group animate-slide-up"
      >
        <router-link :to="`/product/${fav.product.sku}`">
          <div class="aspect-square overflow-hidden">
            <img v-if="fav.product.cover_image" :src="fav.product.cover_image" :alt="fav.product.name" class="w-full h-full object-cover transition-transform duration-500 group-hover:scale-110" loading="lazy" />
            <div v-else class="w-full h-full bg-slate-800 flex items-center justify-center text-gray-600">
              <svg class="w-10 h-10" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" d="M4 16l4.586-4.586a2 2 0 012.828 0L16 16m-2-2l1.586-1.586a2 2 0 012.828 0L20 14m-6-6h.01M6 20h12a2 2 0 002-2V6a2 2 0 00-2-2H6a2 2 0 00-2 2v12a2 2 0 002 2z"/></svg>
            </div>
          </div>
          <div class="p-4">
            <h3 class="text-sm font-medium text-gray-200 truncate">{{ fav.product.name }}</h3>
            <span class="text-lg font-bold gradient-text mt-2 block">¥{{ fav.product.price }}</span>
          </div>
        </router-link>
        <button
          @click.prevent="removeFav(fav.product_id)"
          class="absolute top-3 right-3 w-8 h-8 rounded-full glass flex items-center justify-center text-gray-500 hover:text-rose-400 transition-colors opacity-0 group-hover:opacity-100"
        >
          <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/></svg>
        </button>
      </div>
    </div>

    <div v-else-if="!loading" class="text-center py-20 text-gray-600">
      <svg class="w-16 h-16 mx-auto mb-4 text-gray-700" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="1" d="M4.318 6.318a4.5 4.5 0 000 6.364L12 20.364l7.682-7.682a4.5 4.5 0 00-6.364-6.364L12 7.636l-1.318-1.318a4.5 4.5 0 00-6.364 0z"/></svg>
      <p>暂无收藏</p>
      <router-link to="/" class="text-brand-400 text-sm mt-2 inline-block hover:underline">去逛逛</router-link>
    </div>

    <div v-if="loading" class="flex justify-center py-20">
      <div class="w-8 h-8 border-2 border-brand-500 border-t-transparent rounded-full animate-spin"></div>
    </div>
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
