<template>
  <div class="min-h-screen flex">
    <!-- 侧边栏 -->
    <aside class="w-48 bg-gray-800 text-white flex-shrink-0">
      <div class="p-4 text-lg font-bold border-b border-gray-700">管理后台</div>
      <nav class="p-2 space-y-1">
        <router-link to="/admin" class="block px-3 py-2 rounded hover:bg-gray-700 text-sm">商品管理</router-link>
      </nav>
    </aside>

    <!-- 主内容 -->
    <div class="flex-1 bg-gray-50">
      <router-view />
    </div>
  </div>
</template>
