<template>
  <div>
    <!-- ── 轮播橱窗 ── -->
    <section v-if="homepage.banners.length" class="relative overflow-hidden">
      <div class="relative h-[500px]">
        <!-- 背景光效 -->
        <div class="absolute inset-0 bg-gradient-to-b from-brand-900/30 via-transparent to-slate-950"></div>

        <transition-group name="banner" tag="div" class="relative h-full">
          <div
            v-for="(item, idx) in homepage.banners"
            :key="item.id"
            v-show="idx === currentBanner"
            class="absolute inset-0 flex items-center justify-center"
          >
            <div class="max-w-7xl mx-auto px-6 w-full flex flex-col md:flex-row items-center gap-10">
              <!-- 文字区 -->
              <div class="flex-1 z-10 animate-slide-up">
                <div class="tag-hot inline-block mb-4">精选推荐</div>
                <h2 class="text-4xl md:text-5xl font-bold text-white mb-4 leading-tight">{{ item.name }}</h2>
                <p class="text-gray-400 mb-6 text-lg">SKU: {{ item.sku }}</p>
                <div class="flex items-end gap-2 mb-8">
                  <span class="text-4xl font-bold gradient-text">¥{{ item.price }}</span>
                </div>
                <router-link
                  :to="`/product/${item.sku}`"
                  class="ripple inline-flex items-center gap-2 bg-brand-600 hover:bg-brand-500 text-white px-8 py-3 rounded-full transition-all hover:shadow-lg hover:shadow-brand-500/25"
                >
                  查看详情
                  <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 8l4 4m0 0l-4 4m4-4H3"/></svg>
                </router-link>
              </div>
              <!-- 图片区 -->
              <div v-if="item.cover_image" class="flex-1 flex justify-center animate-fade-in">
                <div class="w-80 h-80 rounded-3xl overflow-hidden glass-strong glow product-card p-2">
                  <img :src="item.cover_image" :alt="item.name" class="w-full h-full object-cover rounded-2xl" />
                </div>
              </div>
            </div>
          </div>
        </transition-group>

        <!-- 指示器 -->
        <div class="absolute bottom-8 left-1/2 -translate-x-1/2 flex gap-2 z-20">
          <button
            v-for="(_, idx) in homepage.banners"
            :key="idx"
            @click="currentBanner = idx"
            class="h-2 rounded-full transition-all duration-300"
            :class="idx === currentBanner ? 'w-8 bg-brand-400' : 'w-2 bg-white/20 hover:bg-white/40'"
          />
        </div>
      </div>
    </section>

    <!-- ── 热卖推荐 ── -->
    <section v-if="homepage.hot_products.length" class="max-w-7xl mx-auto px-6 py-16">
      <div class="flex items-center gap-4 mb-8">
        <h2 class="text-2xl font-bold text-white">热卖推荐</h2>
        <div class="flex-1 h-px bg-gradient-to-r from-rose-500/50 to-transparent"></div>
        <span class="tag-hot">HOT</span>
      </div>

      <div class="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-4 lg:grid-cols-5 gap-5">
        <router-link
          v-for="(p, idx) in homepage.hot_products"
          :key="p.id"
          :to="`/product/${p.sku}`"
          :style="{ animationDelay: `${idx * 60}ms` }"
          class="product-card glass rounded-2xl overflow-hidden group animate-slide-up"
        >
          <div class="aspect-square overflow-hidden">
            <img
              v-if="p.cover_image"
              :src="p.cover_image"
              :alt="p.name"
              class="w-full h-full object-cover transition-transform duration-500 group-hover:scale-110"
              loading="lazy"
            />
            <div v-else class="w-full h-full bg-slate-800 flex items-center justify-center text-gray-600">
              <svg class="w-10 h-10" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" d="M4 16l4.586-4.586a2 2 0 012.828 0L16 16m-2-2l1.586-1.586a2 2 0 012.828 0L20 14m-6-6h.01M6 20h12a2 2 0 002-2V6a2 2 0 00-2-2H6a2 2 0 00-2 2v12a2 2 0 002 2z"/></svg>
            </div>
          </div>
          <div class="p-4">
            <h3 class="text-sm font-medium text-gray-200 truncate group-hover:text-white transition-colors">{{ p.name }}</h3>
            <p class="text-xs text-gray-500 mt-1">{{ p.category_name || '未分类' }}</p>
            <div class="flex items-end justify-between mt-3">
              <span class="text-lg font-bold gradient-text">¥{{ p.price }}</span>
              <span class="tag-hot">热卖</span>
            </div>
          </div>
        </router-link>
      </div>
    </section>

    <!-- ── 商品分类 ── -->
    <section v-if="homepage.categories.length" class="max-w-7xl mx-auto px-6 py-16">
      <div class="flex items-center gap-4 mb-8">
        <h2 class="text-2xl font-bold text-white">商品分类</h2>
        <div class="flex-1 h-px bg-gradient-to-r from-brand-500/50 to-transparent"></div>
      </div>

      <div class="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-4 lg:grid-cols-6 gap-4">
        <router-link
          v-for="(cat, idx) in homepage.categories"
          :key="cat.id"
          :to="`/category/${cat.id}`"
          :style="{ animationDelay: `${idx * 80}ms` }"
          class="product-card glass rounded-2xl p-6 text-center group animate-slide-up"
        >
          <div class="w-16 h-16 mx-auto mb-4 rounded-2xl bg-brand-500/10 flex items-center justify-center group-hover:bg-brand-500/20 transition-colors">
            <img v-if="cat.icon" :src="cat.icon" class="w-10 h-10 object-contain" />
            <svg v-else class="w-8 h-8 text-brand-400" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" d="M20 7l-8-4-8 4m16 0l-8 4m8-4v10l-8 4m0-10L4 7m8 4v10M4 7v10l8 4"/></svg>
          </div>
          <h3 class="text-sm font-medium text-gray-200 group-hover:text-white transition-colors">{{ cat.name }}</h3>
          <p class="text-xs text-gray-500 mt-1">{{ cat.product_count }} 件商品</p>
        </router-link>
      </div>
    </section>

    <!-- 空首页 -->
    <div v-if="!homepage.banners.length && !homepage.hot_products.length && !homepage.categories.length && !loading" class="text-center py-32">
      <div class="text-gray-600 text-lg">暂无内容</div>
      <p class="text-gray-700 text-sm mt-2">管理员可在后台添加商品和配置首页</p>
    </div>

    <!-- 加载 -->
    <div v-if="loading" class="flex justify-center py-32">
      <div class="w-8 h-8 border-2 border-brand-500 border-t-transparent rounded-full animate-spin"></div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted } from 'vue'
import api from '../api'

const homepage = ref({ banners: [], hot_products: [], categories: [] })
const loading = ref(true)
const currentBanner = ref(0)
let bannerTimer = null

async function fetchHomepage() {
  loading.value = true
  try {
    const { data } = await api.get('/homepage')
    homepage.value = data
  } finally {
    loading.value = false
  }
}

function startBannerAutoPlay() {
  if (homepage.value.banners.length > 1) {
    bannerTimer = setInterval(() => {
      currentBanner.value = (currentBanner.value + 1) % homepage.value.banners.length
    }, 4000)
  }
}

onMounted(async () => {
  await fetchHomepage()
  startBannerAutoPlay()
})

onUnmounted(() => {
  if (bannerTimer) clearInterval(bannerTimer)
})
</script>

<style scoped>
.banner-enter-active { transition: all 0.6s ease-out; }
.banner-leave-active { transition: all 0.4s ease-in; }
.banner-enter-from { opacity: 0; transform: translateX(30px); }
.banner-leave-to { opacity: 0; transform: translateX(-30px); }
</style>
