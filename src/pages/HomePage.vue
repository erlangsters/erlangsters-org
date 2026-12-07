<script setup>
import { RouterLink } from 'vue-router'

const destinations = [
  { to: 'libraries', name: 'Libraries & Tools', detail: 'Explore the projects' },
  { to: 'beam', name: 'BEAM/Erlang', detail: 'One VM, two distributions' },
  { to: 'community', name: 'Community', detail: 'Meet the people' },
]
</script>

<template>
  <section class="home site-width" aria-labelledby="home-title">
    <div class="home__content">
      <p class="eyebrow home__eyebrow">A developer community</p>
      <h1 id="home-title" class="home__title">Tools for<br><em>the BEAM.</em></h1>
      <p class="home__intro">
        We build open-source libraries and tools for <span class="home__keep">Erlang and Elixir.</span>
        Linux, macOS, and Windows are all <span class="home__keep">first-class</span> platforms.
      </p>

      <nav class="home__directory" aria-label="Explore Erlangsters">
        <RouterLink v-for="destination in destinations" :key="destination.to" :to="{ name: destination.to }" class="home__link">
          <span class="home__link-name">{{ destination.name }}</span>
          <span class="home__link-note">{{ destination.detail }}</span>
        </RouterLink>
      </nav>
    </div>

    <div class="home__art">
      <img src="/brand/troop.svg" alt="" fetchpriority="high">
    </div>
  </section>
</template>

<style scoped>
.home {
  display: grid;
  grid-template-columns: minmax(0, 1.14fr) minmax(0, 1fr);
  align-items: center;
  gap: clamp(2.75rem, 7vw, 6.5rem);
  padding-block: clamp(3rem, 5.1vw, 5.25rem);
}

.home__eyebrow {
  color: var(--soft);
  margin: 0 0 1.7rem;
}

.home__title {
  font-family: var(--serif);
  font-size: clamp(4.95rem, 8.65vw, 8.1rem);
  font-weight: 400;
  line-height: .89;
  letter-spacing: -.055em;
  margin: 0;
}

.home__title em {
  font-weight: 400;
}

.home__intro {
  font-size: clamp(1.02rem, 1.36vw, 1.2rem);
  color: var(--soft);
  line-height: 1.55;
  max-width: 33rem;
  margin: 1.8rem 0 2.45rem;
}

.home__keep {
  white-space: nowrap;
}

.home__directory {
  border-top: 1px solid var(--dark-line);
}

.home__link {
  display: flex;
  align-items: baseline;
  justify-content: space-between;
  gap: 1.25rem;
  padding: .69rem 0 .81rem;
  border-bottom: 1px solid var(--dark-line);
  color: var(--paper);
  text-decoration: none;
  transition: color .16s ease;
}

.home__link-name {
  font-family: var(--serif);
  font-size: clamp(1.7rem, 2.65vw, 2.52rem);
  line-height: 1.05;
  letter-spacing: -.04em;
}

.home__link-note {
  font-size: .84rem;
  line-height: 1.35;
  color: var(--soft);
  text-align: right;
}

.home__link:is(:hover, :focus-visible) .home__link-name {
  color: #ffb0c1;
  text-decoration: underline;
  text-decoration-thickness: .035em;
  text-underline-offset: .17em;
}

.home__art {
  align-self: stretch;
  min-height: 0;
  overflow: hidden;
  background: var(--crimson);
  position: relative;
}

.home__art img {
  position: absolute;
  width: 100%;
  height: 100%;
  object-fit: cover;
  inset: 0;
}

@media (max-width: 900px) {
  .home {
    gap: 2.5rem;
  }

  .home__title {
    font-size: clamp(3.65rem, 8.8vw, 5.8rem);
  }

  .home__link-note {
    display: none;
  }
}

@media (max-width: 760px) {
  .home {
    grid-template-columns: minmax(0, 1fr);
    padding-block: 3rem 1.75rem;
    gap: 2.4rem;
  }

  .home__title {
    font-size: clamp(3.45rem, 15vw, 6rem);
  }

  .home__eyebrow {
    margin-bottom: 1.25rem;
  }

  .home__intro {
    margin: 1.5rem 0 1.75rem;
  }

  .home__link {
    padding-block: .71rem .75rem;
  }

  .home__link-name {
    font-size: clamp(1.62rem, 6.3vw, 2.15rem);
  }

  .home__link-note {
    display: block;
    font-size: .76rem;
  }

  .home__art {
    aspect-ratio: 1;
  }
}

@media (max-width: 350px) {
  .home__link-note {
    display: none;
  }
}
</style>
