<template>
  <div class="max-w-7xl mx-auto px-4 py-6">
    <!-- 搜索栏 -->
    <div class="mb-6 flex gap-2">
      <input
        v-model="keyword"
        @keyup.enter="search"
        placeholder="搜索商品名称或 SKU..."
        class="flex-1 border rounded-lg px-4 py-2 focus:outline-none focus:ring-2 focus:ring-blue-400"
      />
      <button @click="search" class="bg-blue-600 text-white px-6 py-2 rounded-lg hover:bg-blue-700">搜索</button>
    </div>

    <!-- 商品网格 -->
    <div v-if="products.length" class="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-4 lg:grid-cols-5 gap-4">
      <router-link
        v-for="p in products"
        :key="p.id"
        :to="`/product/${p.sku}`"
        class="bg-white rounded-lg shadow hover:shadow-md transition overflow-hidden"
      >
        <div class="aspect-square bg-gray-100">
          <img v-if="p.cover_image" :src="p.cover_image" :alt="p.name" class="w-full h-full object-cover" loading="lazy" />
          <div v-else class="w-full h-full flex items-center justify-center text-gray-400 text-sm">暂无图片</div>
        </div>
        <div class="p-3">
          <div class="text-sm font-medium truncate">{{ p.name }}</div>
          <div class="text-xs text-gray-400 mt-1">SKU: {{ p.sku }}</div>
          <div class="text-red-500 font-bold mt-1">¥{{ p.price }}</div>
        </div>
      </router-link>
    </div>

    <!-- 空状态 -->
    <div v-else-if="!loading" class="text-center text-gray-400 py-20">暂无商品</div>

    <!-- 加载中 -->
    <div v-if="loading" class="text-center py-10 text-gray-400">加载中...</div>

    <!-- 分页 -->
    <div v-if="total > pageSize" class="flex justify-center mt-8 gap-2">
      <button @click="goPage(page - 1)" :disabled="page <= 1" class="px-4 py-2 border rounded disabled:opacity-30">上一页</button>
      <span class="px-4 py-2 text-gray-500">{{ page }} / {{ totalPages }}</span>
      <button @click="goPage(page + 1)" :disabled="page >= totalPages" class="px-4 py-2 border rounded disabled:opacity-30">下一页</button>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import api from '../api'

const products = ref([])
const keyword = ref('')
const page = ref(1)
const pageSize = ref(20)
const total = ref(0)
const loading = ref(false)

const totalPages = computed(() => Math.ceil(total.value / pageSize.value))

async function fetchProducts() {
  loading.value = true
  try {
    const params = { page: page.value, page_size: pageSize.value }
    if (keyword.value) params.keyword = keyword.value
    const { data } = await api.get('/products', { params })
    products.value = data.items
    total.value = data.total
  } finally {
    loading.value = false
  }
}

function search() {
  page.value = 1
  fetchProducts()
}

function goPage(p) {
  page.value = p
  fetchProducts()
  window.scrollTo(0, 0)
}

onMounted(fetchProducts)
</script>
