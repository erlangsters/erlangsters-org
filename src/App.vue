<script setup>
import { computed, nextTick, watch } from 'vue'
import { RouterLink, RouterView, useRoute } from 'vue-router'

const route = useRoute()
const isHome = computed(() => route.name === 'home')
const destinations = [
  { name: 'libraries', label: 'Libraries & Tools' },
  { name: 'beam', label: 'BEAM/Erlang' },
  { name: 'community', label: 'Community' },
]

watch(() => route.path, async (path, oldPath) => {
  if (!oldPath || path === oldPath || route.hash) return
  await nextTick()
  document.getElementById('main-content')?.focus({ preventScroll: true })
})
</script>

<template>
  <div class="site" :class="{ 'site--home': isHome }">
    <a class="skip-link" href="#main-content">Skip to content</a>
    <header class="site-header">
      <div class="site-header__inner site-width">
        <RouterLink to="/" class="brand" aria-label="Erlangsters home">
          <img src="/brand/mark.svg" alt="" width="29" height="29">
          <span>Erlangsters</span>
        </RouterLink>
        <RouterLink v-if="isHome" class="site-header__github" :to="{ name: 'community', hash: '#contribute' }">Join us</RouterLink>
        <nav v-else class="site-nav" aria-label="Main navigation">
          <RouterLink v-for="destination in destinations" :key="destination.name" :to="{ name: destination.name }">
            {{ destination.label }}
          </RouterLink>
        </nav>
      </div>
    </header>

    <main id="main-content" tabindex="-1">
      <RouterView />
    </main>

    <footer class="site-footer">
      <div class="site-footer__inner site-width">
        <p>© 2026 Erlangsters</p>
        <p class="site-footer__sponsor">Built in the open.</p>
        <nav aria-label="Footer">
          <a href="https://github.com/erlangsters">GitHub</a>
          <a href="mailto:contact@erlangsters.org">Email</a>
        </nav>
      </div>
    </footer>
  </div>
</template>
