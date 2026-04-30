<template>
  <div>
    <h1 class="text-xl font-bold mb-2">热卖管理</h1>
    <p class="text-gray-500 text-sm mb-6">标记为"热卖"的商品将出现在首页热卖推荐栏中</p>

    <div class="bg-white rounded-xl shadow overflow-hidden">
      <table class="w-full text-sm">
        <thead class="bg-gray-50 text-left text-gray-500">
          <tr>
            <th class="px-4 py-3">SKU</th>
            <th class="px-4 py-3">名称</th>
            <th class="px-4 py-3">封面</th>
            <th class="px-4 py-3">热卖排序</th>
            <th class="px-4 py-3">热卖状态</th>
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
                :value="p.hot_sort"
                @change="updateSort(p, 'hot_sort', $event)"
                class="w-16 border rounded px-2 py-1 text-sm"
              />
            </td>
            <td class="px-4 py-3">
              <button @click="toggleHot(p)" :class="p.is_hot ? 'text-rose-500 font-medium' : 'text-gray-400'">
                {{ p.is_hot ? '已热卖' : '未启用' }}
              </button>
            </td>
            <td class="px-4 py-3">
              <button @click="toggleHot(p)" class="text-blue-600 hover:underline text-xs">
                {{ p.is_hot ? '取消热卖' : '设为热卖' }}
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
  const { data } = await api.get('/admin/products', { params: { page_size: 200 } })
  products.value = data.items
}

async function toggleHot(p) {
  await api.put(`/admin/products/${p.id}`, { is_hot: !p.is_hot })
  p.is_hot = !p.is_hot
}

async function updateSort(p, field, event) {
  const val = parseInt(event.target.value) || 0
  await api.put(`/admin/products/${p.id}`, { [field]: val })
  p[field] = val
}

onMounted(fetchProducts)
</script>
