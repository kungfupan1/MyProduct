<template>
  <div class="max-w-7xl mx-auto px-6 py-12">
    <!-- 面包屑 -->
    <div class="flex items-center gap-2 text-sm text-gray-500 mb-8">
      <router-link to="/" class="hover:text-white transition-colors">首页</router-link>
      <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"/></svg>
      <span class="text-white">{{ categoryName }}</span>
    </div>

    <h1 class="text-3xl font-bold text-white mb-8 animate-slide-up">{{ categoryName }}</h1>

    <!-- 商品网格 -->
    <div v-if="products.length" class="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-4 lg:grid-cols-5 gap-5">
      <router-link
        v-for="(p, idx) in products"
        :key="p.id"
        :to="`/product/${p.sku}`"
        :style="{ animationDelay: `${idx * 50}ms` }"
        class="product-card glass rounded-2xl overflow-hidden group animate-slide-up"
      >
        <div class="aspect-square overflow-hidden">
          <img v-if="p.cover_image" :src="p.cover_image" :alt="p.name" class="w-full h-full object-cover transition-transform duration-500 group-hover:scale-110" loading="lazy" />
          <div v-else class="w-full h-full bg-slate-800 flex items-center justify-center text-gray-600">
            <svg class="w-10 h-10" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" d="M4 16l4.586-4.586a2 2 0 012.828 0L16 16m-2-2l1.586-1.586a2 2 0 012.828 0L20 14m-6-6h.01M6 20h12a2 2 0 002-2V6a2 2 0 00-2-2H6a2 2 0 00-2 2v12a2 2 0 002 2z"/></svg>
          </div>
        </div>
        <div class="p-4">
          <h3 class="text-sm font-medium text-gray-200 truncate group-hover:text-white transition-colors">{{ p.name }}</h3>
          <span class="text-lg font-bold gradient-text mt-2 block">¥{{ p.price }}</span>
        </div>
      </router-link>
    </div>

    <!-- 空 -->
    <div v-else-if="!loading" class="text-center py-20 text-gray-600">
      <p>该分类下暂无商品</p>
      <router-link to="/" class="text-brand-400 text-sm mt-2 inline-block hover:underline">返回首页</router-link>
    </div>

    <!-- 分页 -->
    <div v-if="total > pageSize" class="flex justify-center mt-10 gap-3">
      <button @click="goPage(page - 1)" :disabled="page <= 1" class="glass px-5 py-2 rounded-full text-sm text-gray-400 hover:text-white disabled:opacity-30 transition-all">上一页</button>
      <span class="text-gray-500 text-sm flex items-center">{{ page }} / {{ totalPages }}</span>
      <button @click="goPage(page + 1)" :disabled="page >= totalPages" class="glass px-5 py-2 rounded-full text-sm text-gray-400 hover:text-white disabled:opacity-30 transition-all">下一页</button>
    </div>

    <!-- 加载 -->
    <div v-if="loading" class="flex justify-center py-20">
      <div class="w-8 h-8 border-2 border-brand-500 border-t-transparent rounded-full animate-spin"></div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, watch } from 'vue'
import { useRoute } from 'vue-router'
import api from '../api'

const route = useRoute()
const products = ref([])
const categoryName = ref('')
const page = ref(1)
const pageSize = ref(20)
const total = ref(0)
const loading = ref(true)

const totalPages = computed(() => Math.ceil(total.value / pageSize.value))

async function fetchProducts() {
  loading.value = true
  try {
    const { data } = await api.get('/products', {
      params: { page: page.value, page_size: pageSize.value, category_id: route.params.id },
    })
    products.value = data.items
    total.value = data.total
    if (data.items.length) categoryName.value = data.items[0].category_name || '未分类'
  } finally {
    loading.value = false
  }
}

function goPage(p) {
  page.value = p
  fetchProducts()
}

onMounted(fetchProducts)
watch(() => route.params.id, () => { page.value = 1; fetchProducts() })
</script>
