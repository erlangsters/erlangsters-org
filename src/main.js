import './style.css'

import { createApp } from 'vue'
import { createRouter, createWebHistory } from 'vue-router'

import App from './App.vue'
import HomePage from './pages/HomePage.vue'
import LibrariesPage from './pages/LibrariesPage.vue'
import BeamPage from './pages/BeamPage.vue'
import CommunityPage from './pages/CommunityPage.vue'
import NotFoundPage from './pages/NotFoundPage.vue'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    { path: '/', name: 'home', component: HomePage, meta: { title: 'Tools for the BEAM' } },
    { path: '/libraries', name: 'libraries', component: LibrariesPage, meta: { title: 'Libraries & Tools' } },
    { path: '/beam-erlang', name: 'beam', component: BeamPage, meta: { title: 'BEAM/Erlang' } },
    { path: '/community', name: 'community', component: CommunityPage, meta: { title: 'Community' } },
    { path: '/packages-collection', redirect: { name: 'libraries' } },
    { path: '/otpless-erlang', redirect: { name: 'beam' } },
    { path: '/beam-packages', redirect: { name: 'beam', hash: '#packaging' } },
    { path: '/roadmap', redirect: { name: 'libraries' } },
    { path: '/members', redirect: { name: 'community', hash: '#members' } },
    { path: '/:pathMatch(.*)*', name: 'not-found', component: NotFoundPage, meta: { title: 'Page not found' } },
  ],
  scrollBehavior(to, _from, savedPosition) {
    if (savedPosition) return savedPosition
    if (to.hash) {
      const section = document.getElementById(to.hash.slice(1))
      if (section) return { el: section, top: 24 }
    }
    return { top: 0 }
  },
})

router.afterEach((to) => {
  document.title = to.name === 'home'
    ? 'Erlangsters — Tools for the BEAM'
    : `${to.meta.title} — Erlangsters`
})

createApp(App).use(router).mount('#app')
