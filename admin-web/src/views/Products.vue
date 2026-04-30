<template>
  <div>
    <div class="flex items-center justify-between mb-6">
      <h1 class="text-xl font-bold">商品管理</h1>
    </div>

    <!-- 批量上传区 -->
    <div class="bg-white rounded-xl shadow p-6 mb-6">
      <h3 class="font-semibold mb-4">批量上架（Excel + 图片文件夹）</h3>
      <div class="grid grid-cols-1 md:grid-cols-2 gap-4 mb-4">
        <div>
          <label class="text-sm text-gray-500 block mb-1">Excel 文件（列：SKU / 名称 / 价格 / 库存 / 描述 / 分类）</label>
          <input type="file" accept=".xlsx,.xls" @change="onExcelChange" class="block text-sm" />
        </div>
        <div>
          <label class="text-sm text-gray-500 block mb-1">图片文件夹（子文件夹名 = SKU）</label>
          <input type="file" webkitdirectory directory @change="onFolderChange" class="block text-sm" />
        </div>
      </div>
      <button @click="batchUpload" :disabled="uploading || !excelData.length" class="bg-indigo-600 text-white px-6 py-2 rounded-lg hover:bg-indigo-700 disabled:opacity-50">
        {{ uploading ? `上传中 ${uploadProgress}%...` : '开始上传' }}
      </button>
      <div v-if="uploadResult" class="mt-3 text-sm">
        <span class="text-green-600">新建 {{ uploadResult.created }} 个</span>，
        <span class="text-blue-600">更新 {{ uploadResult.updated }} 个</span>
      </div>
    </div>

    <!-- 搜索 -->
    <div class="flex gap-3 mb-4">
      <input v-model="keyword" @keyup.enter="fetchProducts" placeholder="搜索 SKU / 名称" class="border rounded-lg px-4 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-indigo-400 w-64" />
      <button @click="fetchProducts" class="bg-gray-100 px-4 py-2 rounded-lg text-sm hover:bg-gray-200">搜索</button>
    </div>

    <!-- 商品表格 -->
    <div class="bg-white rounded-xl shadow overflow-hidden">
      <table class="w-full text-sm">
        <thead class="bg-gray-50 text-left text-gray-500">
          <tr>
            <th class="px-4 py-3">SKU</th>
            <th class="px-4 py-3">名称</th>
            <th class="px-4 py-3">分类</th>
            <th class="px-4 py-3">价格</th>
            <th class="px-4 py-3">库存</th>
            <th class="px-4 py-3">橱窗</th>
            <th class="px-4 py-3">热卖</th>
            <th class="px-4 py-3">状态</th>
            <th class="px-4 py-3">操作</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="p in products" :key="p.id" class="border-t hover:bg-gray-50">
            <td class="px-4 py-3 font-mono text-xs">{{ p.sku }}</td>
            <td class="px-4 py-3">{{ p.name }}</td>
            <td class="px-4 py-3 text-gray-500">{{ p.category_name || '-' }}</td>
            <td class="px-4 py-3 text-red-500 font-bold">¥{{ p.price }}</td>
            <td class="px-4 py-3">{{ p.stock }}</td>
            <td class="px-4 py-3">
              <button @click="toggleField(p, 'is_banner')" :class="p.is_banner ? 'text-indigo-600' : 'text-gray-300'" class="text-lg">&#9733;</button>
            </td>
            <td class="px-4 py-3">
              <button @click="toggleField(p, 'is_hot')" :class="p.is_hot ? 'text-rose-500' : 'text-gray-300'" class="text-lg">&#9829;</button>
            </td>
            <td class="px-4 py-3">
              <span :class="p.is_active ? 'text-green-500' : 'text-gray-400'">{{ p.is_active ? '上架' : '下架' }}</span>
            </td>
            <td class="px-4 py-3 space-x-2">
              <button @click="toggleField(p, 'is_active')" class="text-blue-600 hover:underline text-xs">{{ p.is_active ? '下架' : '上架' }}</button>
              <button @click="deleteProduct(p.id)" class="text-red-500 hover:underline text-xs">删除</button>
            </td>
          </tr>
        </tbody>
      </table>
    </div>

    <!-- 分页 -->
    <div v-if="total > pageSize" class="flex justify-center mt-6 gap-2 text-sm">
      <button @click="goPage(page - 1)" :disabled="page <= 1" class="px-4 py-2 border rounded disabled:opacity-30">上一页</button>
      <span class="px-4 py-2 text-gray-500">{{ page }} / {{ Math.ceil(total / pageSize) }}</span>
      <button @click="goPage(page + 1)" :disabled="page >= Math.ceil(total / pageSize)" class="px-4 py-2 border rounded disabled:opacity-30">下一页</button>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import * as XLSX from 'xlsx'
import api from '../api'

const products = ref([])
const keyword = ref('')
const page = ref(1)
const pageSize = ref(20)
const total = ref(0)

const uploading = ref(false)
const uploadProgress = ref(0)
const uploadResult = ref(null)
const excelFile = ref(null)
const folderFiles = ref([])
const excelData = ref([])

async function fetchProducts() {
  const params = { page: page.value, page_size: pageSize.value }
  if (keyword.value) params.keyword = keyword.value
  const { data } = await api.get('/admin/products', { params })
  products.value = data.items
  total.value = data.total
}

function goPage(p) { page.value = p; fetchProducts() }

async function toggleField(p, field) {
  await api.put(`/admin/products/${p.id}`, { [field]: !p[field] })
  p[field] = !p[field]
}

async function deleteProduct(id) {
  if (!confirm('确认删除？')) return
  await api.delete(`/admin/products/${id}`)
  fetchProducts()
}

// Excel
function onExcelChange(e) {
  excelFile.value = e.target.files[0]
  parseExcel()
}

async function parseExcel() {
  if (!excelFile.value) return
  const buffer = await excelFile.value.arrayBuffer()
  const wb = XLSX.read(buffer)
  const rows = XLSX.utils.sheet_to_json(wb.Sheets[wb.SheetNames[0]])
  excelData.value = rows.map((r) => ({
    sku: String(r['SKU'] || r['sku'] || r['编码'] || '').trim(),
    name: String(r['名称'] || r['name'] || '').trim(),
    price: parseFloat(r['价格'] || r['price'] || 0),
    stock: parseInt(r['库存'] || r['stock'] || 0),
    description: String(r['描述'] || r['description'] || '').trim(),
    category: String(r['分类'] || r['category'] || '').trim(),
  })).filter((r) => r.sku)
}

function onFolderChange(e) {
  folderFiles.value = Array.from(e.target.files).filter((f) => /\.(jpe?g|png|gif|webp|bmp)$/i.test(f.name))
}

async function batchUpload() {
  if (!excelData.value.length) return alert('请先选择 Excel 文件')
  uploading.value = true
  uploadProgress.value = 0
  uploadResult.value = null
  try {
    const skuImages = {}
    for (const file of folderFiles.value) {
      const parts = file.webkitRelativePath.split('/')
      const sku = parts.length >= 2 ? parts[parts.length - 2] : null
      if (sku && !skuImages[sku]) skuImages[sku] = []
      if (sku) skuImages[sku].push(file)
    }

    const allProducts = []
    for (const item of excelData.value) {
      const images = []
      const files = (skuImages[item.sku] || []).sort((a, b) => a.name.localeCompare(b.name, undefined, { numeric: true }))
      for (let i = 0; i < files.length; i++) {
        const fd = new FormData()
        fd.append('file', files[i])
        try {
          const { data } = await api.post('/upload', fd, { headers: { 'Content-Type': 'multipart/form-data' } })
          images.push({ url: data.url, sort_order: i + 1 })
        } catch (e) { console.error('上传图片失败:', files[i].name, e) }
      }
      allProducts.push({ ...item, images })
      uploadProgress.value = Math.round((allProducts.length / excelData.value.length) * 100)
    }

    const { data } = await api.post('/admin/products/batch', { products: allProducts })
    uploadResult.value = data
    fetchProducts()
  } catch (e) {
    alert('上传失败: ' + (e.response?.data?.detail || e.message))
  } finally {
    uploading.value = false
  }
}

onMounted(fetchProducts)
</script>
