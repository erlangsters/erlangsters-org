<script setup>
import { RouterLink } from 'vue-router'
</script>

<template>
  <section class="missing site-width">
    <h1>Page not found</h1>
    <p>The address doesn’t match a page on this site.</p>
    <RouterLink to="/">Back to Erlangsters</RouterLink>
  </section>
</template>

<style scoped>
.missing { padding-block: clamp(3rem, 8vw, 7rem); }
.missing h1 {
  font: 400 clamp(3rem, 8vw, 6rem)/.98 var(--serif);
  letter-spacing: -.055em;
  margin: 0 0 1rem;
}
</style>
