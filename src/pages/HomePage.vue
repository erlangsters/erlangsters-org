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
      <h1 id="home-title" class="home__title">Crafted for<br><em>the BEAM.</em></h1>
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
  grid-template-columns: minmax(0, 1fr) minmax(0, 1.04fr);
  align-items: center;
  gap: clamp(2rem, 4.7vw, 4.8rem);
  padding-block: clamp(3.5rem, 6.25vw, 6.25rem);
}

.home__content {
  position: relative;
  z-index: 1;
}

.home__eyebrow {
  display: flex;
  align-items: center;
  gap: .75rem;
  color: var(--soft);
  margin: 0 0 clamp(1.5rem, 2.4vw, 2.25rem);
}

.home__eyebrow::before {
  content: '';
  width: 1.35rem;
  height: 1px;
  flex: 0 0 auto;
  background: var(--home-accent);
}

.home__title {
  margin: 0;
  font-family: var(--serif);
  font-size: clamp(4.7rem, 8.05vw, 8.35rem);
  font-weight: 420;
  line-height: .86;
  letter-spacing: -.04em;
}

.home__title em {
  font-weight: 430;
}

.home__intro {
  color: var(--soft);
  max-width: 34ch;
  margin: clamp(1.55rem, 2.55vw, 2.3rem) 0 clamp(2.0rem, 3.5vw, 3rem);
  font-size: clamp(1.0625rem, 1.48vw, 1.25rem);
  line-height: 1.56;
}

.home__keep {
  white-space: nowrap;
}

.home__directory {
  max-width: 33.5rem;
  border-top: 1px solid var(--dark-line);
}

.home__link {
  display: grid;
  grid-template-columns: minmax(0, 1fr) auto;
  align-items: baseline;
  gap: .35rem 1rem;
  min-height: 3.7rem;
  padding-block: .93rem .76rem;
  border-bottom: 1px solid var(--dark-line);
  color: var(--home-paper);
  text-decoration: none;
}

.home__link-name {
  width: fit-content;
  font-family: var(--serif);
  font-size: clamp(1.65rem, 2.5vw, 2.16rem);
  font-weight: 450;
  line-height: 1;
  letter-spacing: -.022em;
  transition: color .2s ease;
}

.home__link-note {
  color: var(--soft);
  font-size: .875rem;
  line-height: 1.35;
  text-align: right;
}

.home__link:is(:hover, :focus-visible) .home__link-name {
  color: var(--home-accent);
  text-decoration: underline;
  text-decoration-thickness: 1px;
  text-underline-offset: .22em;
}

.home__art {
  display: grid;
  align-items: center;
  min-width: 0;
}

.home__art img {
  width: 100%;
  height: auto;
}

@media (min-width: 761px) and (max-width: 940px) {
  .home {
    gap: clamp(1.4rem, 3.6vw, 3rem);
  }

  .home__title {
    font-size: clamp(4rem, 8.6vw, 5.85rem);
  }

  .home__link {
    grid-template-columns: minmax(0, 1fr);
    min-height: 0;
    padding-block: .73rem .66rem;
  }

  .home__link-note {
    text-align: left;
  }
}

@media (max-width: 760px) {
  .home {
    grid-template-columns: minmax(0, 1fr);
    padding-block: clamp(3rem, 8vw, 4.5rem) 1.6rem;
    gap: 2.5rem;
  }

  .home__eyebrow {
    margin-bottom: 1.6rem;
  }

  .home__title {
    font-size: clamp(4.0rem, 15vw, 6.4rem);
  }

  .home__intro {
    margin: 1.45rem 0 1.9rem;
  }

  .home__link {
    min-height: 3.3rem;
    padding-block: .78rem .65rem;
  }

  .home__link-name {
    font-size: clamp(1.65rem, 6.3vw, 2.02rem);
  }

  .home__link-note {
    font-size: .8125rem;
  }

  .home__art {
    width: min(100%, 30rem);
    justify-self: center;
  }
}

@media (max-width: 365px) {
  .home__link {
    column-gap: .55rem;
  }

  .home__link-name {
    font-size: 1.47rem;
  }

  .home__link-note {
    max-width: 8rem;
  }
}
</style>
