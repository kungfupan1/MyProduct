<template>
  <div class="p-6">
    <h1 class="text-xl font-bold mb-4">商品管理</h1>

    <!-- 操作栏 -->
    <div class="flex flex-wrap gap-3 mb-6">
      <!-- 批量上传 -->
      <div class="bg-white rounded-lg shadow p-4 flex-1 min-w-[400px]">
        <h3 class="font-semibold mb-3">批量上架（Excel + 图片文件夹）</h3>
        <div class="space-y-3">
          <div>
            <label class="text-sm text-gray-500">选择 Excel 文件：</label>
            <input type="file" accept=".xlsx,.xls" @change="onExcelChange" class="block text-sm mt-1" />
          </div>
          <div>
            <label class="text-sm text-gray-500">选择图片文件夹（按 SKU 命名子文件夹）：</label>
            <input type="file" webkitdirectory directory @change="onFolderChange" class="block text-sm mt-1" />
          </div>
          <button
            @click="batchUpload"
            :disabled="uploading || !excelData.length"
            class="bg-blue-600 text-white px-6 py-2 rounded-lg hover:bg-blue-700 disabled:opacity-50"
          >
            {{ uploading ? `上传中 ${uploadProgress}%...` : '开始上传' }}
          </button>
          <div v-if="uploadResult" class="text-sm">
            <span class="text-green-600">新建 {{ uploadResult.created }} 个</span>，
            <span class="text-blue-600">更新 {{ uploadResult.updated }} 个</span>
            <div v-if="uploadResult.details.length" class="mt-2 text-gray-500">
              <div v-for="d in uploadResult.details" :key="d">{{ d }}</div>
            </div>
          </div>
        </div>
      </div>

      <!-- 搜索 -->
      <div class="bg-white rounded-lg shadow p-4 flex items-end gap-2">
        <input
          v-model="searchKeyword"
          @keyup.enter="fetchProducts"
          placeholder="搜索 SKU / 名称"
          class="border rounded px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-blue-400"
        />
        <button @click="fetchProducts" class="bg-gray-100 px-4 py-2 rounded text-sm hover:bg-gray-200">搜索</button>
      </div>
    </div>

    <!-- 商品表格 -->
    <div class="bg-white rounded-lg shadow overflow-hidden">
      <table class="w-full text-sm">
        <thead class="bg-gray-50 text-left">
          <tr>
            <th class="px-4 py-3">SKU</th>
            <th class="px-4 py-3">名称</th>
            <th class="px-4 py-3">价格</th>
            <th class="px-4 py-3">库存</th>
            <th class="px-4 py-3">状态</th>
            <th class="px-4 py-3">操作</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="p in products" :key="p.id" class="border-t hover:bg-gray-50">
            <td class="px-4 py-3 font-mono text-xs">{{ p.sku }}</td>
            <td class="px-4 py-3">{{ p.name }}</td>
            <td class="px-4 py-3 text-red-500 font-bold">¥{{ p.price }}</td>
            <td class="px-4 py-3">{{ p.stock }}</td>
            <td class="px-4 py-3">
              <span :class="p.is_active ? 'text-green-500' : 'text-gray-400'">
                {{ p.is_active ? '上架' : '下架' }}
              </span>
            </td>
            <td class="px-4 py-3 space-x-2">
              <button @click="toggleActive(p)" class="text-blue-600 hover:underline text-xs">
                {{ p.is_active ? '下架' : '上架' }}
              </button>
              <button @click="deleteProduct(p.id)" class="text-red-500 hover:underline text-xs">删除</button>
            </td>
          </tr>
        </tbody>
      </table>
    </div>

    <!-- 分页 -->
    <div v-if="total > pageSize" class="flex justify-center mt-6 gap-2 text-sm">
      <button @click="goPage(page - 1)" :disabled="page <= 1" class="px-4 py-2 border rounded disabled:opacity-30">上一页</button>
      <span class="px-4 py-2 text-gray-500">{{ page }} / {{ totalPages }}</span>
      <button @click="goPage(page + 1)" :disabled="page >= totalPages" class="px-4 py-2 border rounded disabled:opacity-30">下一页</button>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import * as XLSX from 'xlsx'
import api from '../../api'

const products = ref([])
const searchKeyword = ref('')
const page = ref(1)
const pageSize = ref(20)
const total = ref(0)

const uploading = ref(false)
const uploadProgress = ref(0)
const uploadResult = ref(null)

const excelFile = ref(null)
const folderFiles = ref([])
const excelData = ref([])

const totalPages = computed(() => Math.ceil(total.value / pageSize.value))

// ── 商品列表 ──
async function fetchProducts() {
  const params = { page: page.value, page_size: pageSize.value }
  if (searchKeyword.value) params.keyword = searchKeyword.value
  const { data } = await api.get('/admin/products', { params })
  products.value = data.items
  total.value = data.total
}

function goPage(p) {
  page.value = p
  fetchProducts()
}

async function toggleActive(p) {
  await api.put(`/admin/products/${p.id}`, { is_active: !p.is_active })
  p.is_active = !p.is_active
}

async function deleteProduct(id) {
  if (!confirm('确认删除？')) return
  await api.delete(`/admin/products/${id}`)
  fetchProducts()
}

// ── Excel 解析 ──
function onExcelChange(e) {
  excelFile.value = e.target.files[0]
  parseExcel()
}

async function parseExcel() {
  if (!excelFile.value) return
  const buffer = await excelFile.value.arrayBuffer()
  const wb = XLSX.read(buffer)
  const ws = wb.Sheets[wb.SheetNames[0]]
  const rows = XLSX.utils.sheet_to_json(ws)

  excelData.value = rows.map((row) => ({
    sku: String(row['SKU'] || row['sku'] || row['编码'] || '').trim(),
    name: String(row['名称'] || row['name'] || row['商品名称'] || '').trim(),
    price: parseFloat(row['价格'] || row['price'] || 0),
    stock: parseInt(row['库存'] || row['stock'] || 0),
    description: String(row['描述'] || row['description'] || row['备注'] || '').trim(),
  })).filter((r) => r.sku)
}

// ── 文件夹读取 ──
function onFolderChange(e) {
  folderFiles.value = Array.from(e.target.files).filter((f) =>
    /\.(jpe?g|png|gif|webp|bmp)$/i.test(f.name)
  )
}

// ── 批量上传 ──
async function batchUpload() {
  if (!excelData.value.length) return alert('请先选择 Excel 文件')
  uploading.value = true
  uploadProgress.value = 0
  uploadResult.value = null

  try {
    // 按子文件夹名（SKU）分组图片
    const skuImages = {}
    for (const file of folderFiles.value) {
      // 路径格式: 根目录/SKU子文件夹/图片文件
      const parts = file.webkitRelativePath.split('/')
      const sku = parts.length >= 2 ? parts[parts.length - 2] : null
      if (!sku) continue
      if (!skuImages[sku]) skuImages[sku] = []
      skuImages[sku].push(file)
    }

    // 为每个 SKU 上传图片并构建数据
    const allProducts = []
    const totalSteps = excelData.value.length
    let completed = 0

    for (const item of excelData.value) {
      const images = []
      const files = (skuImages[item.sku] || []).sort((a, b) =>
        a.name.localeCompare(b.name, undefined, { numeric: true })
      )

      for (let i = 0; i < files.length; i++) {
        const formData = new FormData()
        formData.append('file', files[i])
        try {
          const { data } = await api.post('/upload', formData, {
            headers: { 'Content-Type': 'multipart/form-data' },
          })
          images.push({ url: data.url, sort_order: i + 1 })
        } catch (e) {
          console.error(`上传图片失败: ${files[i].name}`, e)
        }
      }

      allProducts.push({ ...item, images })
      completed++
      uploadProgress.value = Math.round((completed / totalSteps) * 100)
    }

    // 提交到后端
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
