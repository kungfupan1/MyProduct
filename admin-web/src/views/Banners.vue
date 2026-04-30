<template>
  <div>
    <h1 class="text-xl font-bold mb-2">橱窗管理</h1>
    <p class="text-gray-500 text-sm mb-6">标记为"橱窗"的商品将出现在首页轮播中，可拖动排序</p>

    <div class="bg-white rounded-xl shadow overflow-hidden">
      <table class="w-full text-sm">
        <thead class="bg-gray-50 text-left text-gray-500">
          <tr>
            <th class="px-4 py-3">SKU</th>
            <th class="px-4 py-3">名称</th>
            <th class="px-4 py-3">封面</th>
            <th class="px-4 py-3">橱窗排序</th>
            <th class="px-4 py-3">橱窗状态</th>
            <th class="px-4 py-3">操作</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="p in products" :key="p.id" class="border-t hover:bg-gray-50">
            <td class="px-4 py-3 font-mono text-xs">{{ p.sku }}</td>
            <td class="px-4 py-3">{{ p.name }}</td>
            <td class="px-4 py-3">
              <img v-if="p.cover_image" :src="p.cover_image" class="w-12 h-12 object-cover rounded" />
              <span v-else class="text-gray-400">-</span>
            </td>
            <td class="px-4 py-3">
              <input
                type="number"
                :value="p.banner_sort"
                @change="updateSort(p, 'banner_sort', $event)"
                class="w-16 border rounded px-2 py-1 text-sm"
              />
            </td>
            <td class="px-4 py-3">
              <button @click="toggleBanner(p)" :class="p.is_banner ? 'text-indigo-600 font-medium' : 'text-gray-400'">
                {{ p.is_banner ? '已启用' : '未启用' }}
              </button>
            </td>
            <td class="px-4 py-3">
              <button @click="toggleBanner(p)" class="text-blue-600 hover:underline text-xs">
                {{ p.is_banner ? '移除橱窗' : '加入橱窗' }}
              </button>
            </td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import api from '../api'

const products = ref([])

async function fetchProducts() {
  // 获取所有商品，方便管理橱窗
  const { data } = await api.get('/admin/products', { params: { page_size: 200 } })
  products.value = data.items
}

async function toggleBanner(p) {
  await api.put(`/admin/products/${p.id}`, { is_banner: !p.is_banner })
  p.is_banner = !p.is_banner
}

async function updateSort(p, field, event) {
  const val = parseInt(event.target.value) || 0
  await api.put(`/admin/products/${p.id}`, { [field]: val })
  p[field] = val
}

onMounted(fetchProducts)
</script>
