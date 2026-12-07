<script setup>
import { RouterLink } from 'vue-router'
</script>

<template>
  <div class="community site-width">
    <section class="community__intro" aria-labelledby="community-title">
      <p class="eyebrow">The people behind the projects</p>
      <h1 id="community-title">Community</h1>
      <p class="community__lead">Erlangsters is a community of developers building open-source libraries and workflow tools for the BEAM.</p>
      <p>We build with Erlang and Elixir developers in mind. A library written in Erlang can be called from Elixir, and we treat Linux, macOS, and Windows as first-class platforms.</p>
    </section>

    <div class="community__sections">
      <section aria-labelledby="contribute">
        <h2 id="contribute">Work with us</h2>
        <p>Try a library, work through an example, or open an issue with what you found. If you want to help shape a project, start with its repository or get in touch.</p>
        <ul>
          <li><RouterLink to="/libraries">Browse Libraries & Tools</RouterLink></li>
          <li><a href="https://github.com/erlangsters">Find us on GitHub</a></li>
          <li><a href="mailto:contact@erlangsters.org">Email the community</a></li>
        </ul>
      </section>
      <section aria-labelledby="members">
        <h2 id="members">Members</h2>
        <p>Jonathan De Wachter</p>
        <ul>
          <li><a href="https://github.com/intjelic">GitHub profile</a></li>
          <li><a href="https://www.intjelic.me/">Personal website</a></li>
        </ul>
      </section>
    </div>
  </div>
</template>

<style scoped>
.community {
  padding-block: clamp(3.25rem, 7vw, 6.5rem);
}

.community__intro {
  max-width: 43rem;
}

.community h1 {
  font-family: var(--serif);
  font-size: clamp(3.5rem, 10vw, 8rem);
  font-weight: 400;
  line-height: .94;
  letter-spacing: -.065em;
  margin: 1.18rem 0 1.5rem;
}

.community__lead {
  font-size: clamp(1.25rem, 2.4vw, 1.75rem);
  line-height: 1.35;
  margin: 0 0 1rem;
}

.community__intro > p:last-child,
.community__sections p {
  max-width: 38rem;
  color: var(--muted);
}

.community__sections {
  display: grid;
  grid-template-columns: 1.15fr 1fr;
  gap: 2.5rem clamp(2rem, 7vw, 6rem);
  margin-top: clamp(2.75rem, 6vw, 5.75rem);
  padding-top: 1.5rem;
  border-top: 1px solid var(--line);
}

.community h2 {
  font-family: var(--serif);
  font-size: clamp(1.8rem, 4vw, 3rem);
  line-height: 1.06;
  letter-spacing: -.035em;
  font-weight: 400;
  margin: 0 0 .8rem;
}

.community ul {
  padding: 0;
  margin: 1rem 0 0;
  list-style: none;
}

.community li + li {
  margin-top: .35rem;
}

@media (max-width: 680px) {
  .community__sections {
    grid-template-columns: 1fr;
  }
}
</style>
