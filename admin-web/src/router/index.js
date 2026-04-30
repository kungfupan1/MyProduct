import { createRouter, createWebHistory } from 'vue-router'

const routes = [
  { path: '/login', name: 'Login', component: () => import('../views/Login.vue') },
  {
    path: '/',
    component: () => import('../views/Layout.vue'),
    children: [
      { path: '', name: 'Products', component: () => import('../views/Products.vue') },
      { path: 'categories', name: 'Categories', component: () => import('../views/Categories.vue') },
      { path: 'banners', name: 'Banners', component: () => import('../views/Banners.vue') },
      { path: 'hot', name: 'HotProducts', component: () => import('../views/HotProducts.vue') },
      { path: 'site-config', name: 'SiteConfig', component: () => import('../views/SiteConfig.vue') },
    ],
  },
]

const router = createRouter({ history: createWebHistory(), routes })

router.beforeEach((to) => {
  if (to.path !== '/login' && !localStorage.getItem('admin_token')) return '/login'
})

export default router
