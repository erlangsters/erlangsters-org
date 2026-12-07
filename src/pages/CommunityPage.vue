<script setup>
import { RouterLink } from 'vue-router'
</script>

<template>
  <div class="community site-width">
    <section class="community__intro" aria-labelledby="community-title">
      <p class="eyebrow">The people behind the projects</p>
      <h1 id="community-title">Community</h1>
      <div class="community__story">
        <p class="community__lead">Erlangsters is a community of developers building open-source libraries and workflow tools for the BEAM.</p>
        <p>We build with Erlang and Elixir developers in mind. A library written in Erlang can be called from Elixir, and we treat Linux, macOS, and Windows as first-class platforms.</p>
      </div>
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
        <p class="community__member">Jonathan De Wachter</p>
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
  --community-columns: minmax(0, 1.34fr) minmax(0, 1fr);
  --community-gap: clamp(2rem, 6.4vw, 7rem);
  padding-block: clamp(3.5rem, 7.5vw, 7rem) clamp(3.75rem, 7.5vw, 7rem);
}

.community__intro {
  display: grid;
  grid-template-columns: var(--community-columns);
  align-items: start;
  column-gap: var(--community-gap);
  row-gap: clamp(1.1rem, 2.5vw, 2.1rem);
}

.community__intro .eyebrow {
  grid-column: 1 / -1;
  margin: 0;
}

.community h1,
.community h2,
.community__member {
  margin: 0;
  font-family: var(--serif);
  font-weight: 400;
}

.community h1 {
  font-size: clamp(4rem, 9vw, 7.85rem);
  font-weight: 435;
  line-height: .87;
  letter-spacing: -.05em;
}

.community__story {
  max-width: 32rem;
}

.community__story p {
  margin: 0;
}

.community__story p + p {
  margin-top: clamp(.85rem, 2.1vw, 1.35rem);
}

.community__lead {
  max-width: 28ch;
  font-size: clamp(1.27rem, 2.1vw, 1.75rem);
  line-height: 1.35;
  letter-spacing: -.013em;
}

.community__story > p:last-child,
.community__sections section > p:not(.community__member) {
  max-width: 40ch;
  color: var(--muted);
  font-size: clamp(1rem, 1.28vw, 1.12rem);
  line-height: 1.62;
}

.community__sections {
  display: grid;
  grid-template-columns: var(--community-columns);
  gap: 2.65rem var(--community-gap);
  margin-top: clamp(2.75rem, 6.6vw, 6rem);
  padding-top: clamp(1.65rem, 3.4vw, 3.15rem);
  border-block-start: 1px solid var(--line);
}

.community h2 {
  font-size: clamp(2.3rem, 4.65vw, 4.1rem);
  line-height: 1;
  letter-spacing: -.04em;
}

.community__sections section > p {
  margin: 0.7rem 0 0;
}

.community__member {
  font-size: clamp(1.45rem, 2.45vw, 2.15rem);
  font-style: italic;
  letter-spacing: -.024em;
  line-height: 1.19;
}

.community ul {
  max-width: 29rem;
  padding: 0;
  margin: clamp(1.2rem, 2.4vw, 2rem) 0 0;
  border-block-start: 1px solid var(--line);
  list-style: none;
}

.community li {
  border-block-end: 1px solid var(--line);
}

.community li a {
  display: block;
  padding-block: .66rem .62rem;
  font-weight: 600;
  text-decoration: none;
}

.community li a:is(:hover, :focus-visible) {
  text-decoration: underline;
  text-decoration-thickness: 1px;
}

@media (max-width: 760px) {
  .community__intro,
  .community__sections {
    grid-template-columns: minmax(0, 1fr);
  }

  .community h1 {
    font-size: clamp(3.5rem, 12.1vw, 6.5rem);
  }
}

@media (max-width: 360px) {
  .community h1 {
    font-size: clamp(2.9rem, 13.4vw, 3.5rem);
  }
}
</style>
