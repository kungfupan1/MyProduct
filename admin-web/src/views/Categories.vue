<template>
  <div>
    <div class="flex items-center justify-between mb-6">
      <h1 class="text-xl font-bold">分类管理</h1>
      <button @click="openAdd" class="bg-indigo-600 text-white px-4 py-2 rounded-lg text-sm hover:bg-indigo-700">新增分类</button>
    </div>

    <!-- 新增/编辑 -->
    <div v-if="editing" class="bg-white rounded-xl shadow p-6 mb-6">
      <div class="flex gap-4 items-end">
        <div class="flex-1">
          <label class="text-sm text-gray-500 block mb-1">分类名称</label>
          <input v-model="form.name" class="w-full border rounded-lg px-4 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-indigo-400" />
        </div>
        <div class="w-24">
          <label class="text-sm text-gray-500 block mb-1">排序</label>
          <input v-model.number="form.sort_order" type="number" class="w-full border rounded-lg px-4 py-2 text-sm" />
        </div>
        <button @click="saveCategory" class="bg-indigo-600 text-white px-6 py-2 rounded-lg text-sm hover:bg-indigo-700">保存</button>
        <button @click="editing = false" class="bg-gray-100 px-4 py-2 rounded-lg text-sm hover:bg-gray-200">取消</button>
      </div>
    </div>

    <!-- 列表 -->
    <div class="bg-white rounded-xl shadow overflow-hidden">
      <table class="w-full text-sm">
        <thead class="bg-gray-50 text-left text-gray-500">
          <tr>
            <th class="px-4 py-3">ID</th>
            <th class="px-4 py-3">分类名称</th>
            <th class="px-4 py-3">排序</th>
            <th class="px-4 py-3">商品数</th>
            <th class="px-4 py-3">状态</th>
            <th class="px-4 py-3">操作</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="c in categories" :key="c.id" class="border-t hover:bg-gray-50">
            <td class="px-4 py-3">{{ c.id }}</td>
            <td class="px-4 py-3 font-medium">{{ c.name }}</td>
            <td class="px-4 py-3">{{ c.sort_order }}</td>
            <td class="px-4 py-3 text-gray-500">{{ c.product_count }}</td>
            <td class="px-4 py-3">
              <span :class="c.is_active ? 'text-green-500' : 'text-gray-400'">{{ c.is_active ? '启用' : '禁用' }}</span>
            </td>
            <td class="px-4 py-3 space-x-2">
              <button @click="editCategory(c)" class="text-blue-600 hover:underline text-xs">编辑</button>
              <button @click="deleteCategory(c.id)" class="text-red-500 hover:underline text-xs">删除</button>
            </td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import api from '../api'

const categories = ref([])
const editing = ref(false)
const editId = ref(null)
const form = reactive({ name: '', sort_order: 0 })

async function fetchCategories() {
  const { data } = await api.get('/categories')
  categories.value = data
}

function openAdd() {
  editId.value = null
  form.name = ''
  form.sort_order = 0
  editing.value = true
}

function editCategory(c) {
  editId.value = c.id
  form.name = c.name
  form.sort_order = c.sort_order
  editing.value = true
}

async function saveCategory() {
  if (!form.name) return alert('请输入分类名称')
  if (editId.value) {
    await api.put(`/categories/${editId.value}`, form)
  } else {
    await api.post('/categories', form)
  }
  editing.value = false
  fetchCategories()
}

async function deleteCategory(id) {
  if (!confirm('删除分类后，该分类下的商品将变为未分类，确认删除？')) return
  await api.delete(`/categories/${id}`)
  fetchCategories()
}

onMounted(fetchCategories)
</script>
