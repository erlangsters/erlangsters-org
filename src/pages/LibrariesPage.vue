<script setup>
const github = (repo) => 'https://github.com/erlangsters/' + repo

const graphicsLayers = [
  {
    title: 'Native graphics bindings',
    description: 'Work directly with OpenGL or OpenGL ES for drawing, EGL for graphics contexts and surfaces, GLFW for windows and input, and GLM for vector and matrix math.',
    projects: [['OpenGL 4.6', 'opengl-4.6'], ['OpenGL ES 3.1', 'opengl-es-3.1'], ['EGL', 'egl-1.5'], ['GLFW', 'glfw'], ['GLM', 'glm']],
  },
  {
    title: 'Multimedia libraries',
    description: 'Use higher-level APIs for windows and input, drawing, and audio. The graphics library is built on EGL and OpenGL, with companions for images, shapes, and text.',
    projects: [['Window', 'beam-window'], ['Graphics', 'beam-graphics'], ['Audio', 'beam-audio']],
  },
]

const projectFamilies = [
  {
    title: 'Processes & time',
    description: 'Put a process to work, model its states, or supervise a group of children. Moment brings explicit dates, times, and durations to the same small-tool approach.',
    projects: [['Spawn Mode', 'spawn-mode'], ['Worker', 'worker'], ['Reactor', 'reactor'], ['Orchestrator', 'orchestrator'], ['Moment', 'moment']],
  },
  {
    title: 'Data & validation',
    description: 'Decode JSON into explicit values and validate Erlang terms against rules you can extend. Work on XML, YAML, and Markdown follows the same emphasis on clear data models.',
    projects: [['Codec JSON', 'codec-json'], ['Term Validator', 'term-validator']],
  },
  {
    title: 'Local observability',
    description: 'Keep queryable logs and metrics beside your application, in memory or on disk. Book Storage is the shared time-series layer underneath.',
    projects: [['Logs Book', 'logs-book'], ['Book Storage', 'book-storage'], ['Metrics Book', 'metrics-book']],
  },
  {
    title: 'SSH & terminal apps',
    description: 'Build SSH clients and servers from shared protocol code and selected libsodium primitives. A multiplayer Snake prototype explores what a terminal app can do over SSH.',
    projects: [['SSH Client', 'ssh-client'], ['SSH Server', 'ssh-server'], ['Sodium', 'sodium']],
  },
  {
    title: 'Developer tooling',
    description: 'Set up Erlang/OTP in GitHub Actions on Linux, macOS, or Windows. Papyrus is an early effort to compile source annotations into portable documentation.',
    projects: [['Setup Erlang/OTP', 'setup-erlang-otp'], ['Setup ANGLE', 'setup-angle']],
  },
]
</script>

<template>
  <div class="library-page">
    <div class="library-wrap">
      <header class="library-masthead">
        <p class="eyebrow">The project index</p>
        <div class="masthead-copy">
          <h1>Libraries &amp; tools</h1>
          <p class="library-lead">
            Open-source projects for Erlang and Elixir, from drawing a frame to running a build.
            Linux, macOS, and Windows are first-class platforms.
          </p>
        </div>
      </header>

      <section id="graphics" class="graphics-feature" aria-labelledby="graphics-title">
        <div class="feature-upper">
          <div class="feature-copy">
            <p class="eyebrow">Featured collection</p>
            <h2 id="graphics-title">Graphics &amp;<br /> multimedia</h2>
            <p class="feature-lead">
              Open a window, draw a scene, and add sound. The native bindings give you direct
              control. The multimedia projects build a higher-level path for applications that
              don't need to call OpenGL directly.
            </p>
            <div class="feature-example">
              <h3>Breakout puts the bindings together</h3>
              <p>
                The classic brick-and-paddle game has Erlang and Elixir prototypes. In the Erlang
                version, GLFW opens the window, EGL provides the context, GLM handles the math,
                and OpenGL ES 3.1 draws the game. On macOS and Windows, ANGLE supplies OpenGL ES.
              </p>
              <ul class="project-links" aria-label="Breakout prototypes">
                <li><a :href="github('breakout-erlang')">Erlang source</a></li>
                <li><a :href="github('breakout-elixir')">Elixir source</a></li>
              </ul>
            </div>
          </div>
          <figure class="feature-art">
            <img
              src="/graphics/breakout.svg"
              width="760"
              height="520"
              alt="Stylized Breakout playfield with five rows of colored bricks, a square ball, and a paddle."
            />
            <figcaption>
              <span>Breakout</span>
              <span>Illustration based on the prototype</span>
            </figcaption>
          </figure>
        </div>

        <div class="feature-layers">
          <article v-for="layer in graphicsLayers" :key="layer.title" class="feature-layer">
            <h3>{{ layer.title }}</h3>
            <p>{{ layer.description }}</p>
            <ul class="project-links" :aria-label="layer.title + ' repositories'">
              <li v-for="[label, repo] in layer.projects" :key="repo">
                <a :href="github(repo)">{{ label }}</a>
              </li>
            </ul>
          </article>
        </div>
        <p class="feature-note">
          The bindings and multimedia libraries are at different stages. Check each repository for
          release and platform details.
        </p>
      </section>

      <section class="family-index" aria-labelledby="family-index-title">
        <div class="family-index-heading">
          <h2 id="family-index-title">More projects</h2>
          <a href="https://github.com/orgs/erlangsters/repositories">All repositories on GitHub</a>
        </div>
        <article v-for="family in projectFamilies" :key="family.title" class="family-entry">
          <h3>{{ family.title }}</h3>
          <p>{{ family.description }}</p>
          <ul class="project-links" :aria-label="family.title + ' repositories'">
            <li v-for="[label, repo] in family.projects" :key="repo">
              <a :href="github(repo)">{{ label }}</a>
            </li>
          </ul>
        </article>
      </section>
    </div>
  </div>
</template>

<style scoped>
.library-page {
  --feature-surface: #eee5d8;
  --section-rule: #a6998d;
  background: var(--paper);
  color: var(--ink);
  font-family: var(--sans);
}

.library-wrap {
  width: min(var(--site-max), calc(100% - 2 * var(--site-gutter)));
  margin-inline: auto;
  padding-block: clamp(2.65rem, 5.15vw, 5.1rem) clamp(3.5rem, 6.2vw, 6.2rem);
}

.library-page :is(h1, h2, h3, p, figure, ul) {
  margin: 0;
}

.library-page :is(h1, h2, h3) {
  font-family: var(--serif);
  font-optical-sizing: auto;
  font-weight: 420;
}

.library-page a {
  color: var(--crimson);
  font-weight: 610;
  text-decoration-color: #b37a85;
  text-decoration-thickness: 1px;
  text-underline-offset: .22em;
}

.library-page a:hover {
  text-decoration-color: currentColor;
  text-decoration-thickness: 2px;
}

.library-page .eyebrow {
  font-size: .875rem;
  letter-spacing: .105em;
}

.masthead-copy {
  display: grid;
  grid-template-columns: minmax(0, 1fr) minmax(15rem, 31%);
  align-items: center;
  gap: clamp(1.5rem, 4.1vw, 4.65rem);
  margin-top: clamp(.9rem, 1.85vw, 1.75rem);
  padding-bottom: clamp(1.9rem, 3.15vw, 3.15rem);
}

.library-page h1 {
  font-size: clamp(3.8rem, 7.55vw, 7rem);
  letter-spacing: -.045em;
  line-height: .94;
  text-wrap: balance;
}

.library-lead {
  color: var(--muted);
  font-size: clamp(1.05rem, 1.47vw, 1.28rem);
  line-height: 1.53;
  max-width: 34ch;
  text-wrap: pretty;
}

.graphics-feature {
  border-block-start: 1px solid var(--section-rule);
  padding-top: clamp(1.85rem, 3.4vw, 3.35rem);
  scroll-margin-top: 1.5rem;
}

.feature-upper {
  display: grid;
  grid-template-columns: minmax(0, .91fr) minmax(0, 1.24fr);
  gap: clamp(2rem, 4.15vw, 4.6rem);
  align-items: start;
}

.feature-copy h2 {
  margin-top: .8rem;
  font-size: clamp(3.2rem, 5.25vw, 5.25rem);
  letter-spacing: -.039em;
  line-height: .94;
}

.feature-copy .feature-lead {
  margin-top: .95rem;
  color: var(--muted);
  font-size: clamp(1.05rem, 1.33vw, 1.16rem);
  line-height: 1.58;
  max-width: 46ch;
  text-wrap: pretty;
}

.feature-example {
  margin-top: clamp(1.15rem, 2.2vw, 2.1rem);
  max-width: 50ch;
  padding-top: clamp(.85rem, 1.35vw, 1.25rem);
  border-top: 1px solid var(--line);
}

.feature-example h3 {
  font-size: clamp(1.48rem, 2.15vw, 1.9rem);
  letter-spacing: -.024em;
  line-height: 1.11;
  text-wrap: pretty;
}

.feature-example p {
  margin-top: .5rem;
  line-height: 1.56;
  text-wrap: pretty;
}

.feature-art {
  min-width: 0;
}

.feature-art img {
  display: block;
  width: 100%;
  height: auto;
  background: #4b2229;
}

.feature-art figcaption {
  display: flex;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: .2rem 1rem;
  margin-top: .65rem;
  color: var(--muted);
  font-size: .875rem;
  line-height: 1.35;
}

.feature-art figcaption span:first-child {
  color: var(--ink);
  font-weight: 650;
}

.feature-layers {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  margin-top: clamp(2.15rem, 4.3vw, 4.1rem);
  background: var(--feature-surface);
}

.feature-layer {
  padding: clamp(1.2rem, 2.6vw, 2.4rem) clamp(1.3rem, 3vw, 3rem);
}

.feature-layer + .feature-layer {
  border-inline-start: 1px solid var(--line);
}

.feature-layer h3 {
  font-size: clamp(1.65rem, 2.55vw, 2.45rem);
  letter-spacing: -.03em;
  line-height: 1.08;
}

.feature-layer p {
  max-width: 52ch;
  margin-top: .54rem;
  line-height: 1.56;
  text-wrap: pretty;
}

.library-page .feature-note {
  margin-top: .7rem;
  color: var(--muted);
  font-size: .875rem;
  line-height: 1.5;
}

.library-page .project-links {
  display: flex;
  flex-wrap: wrap;
  align-content: start;
  column-gap: 1rem;
  margin-top: .72rem;
  padding: 0;
  list-style: none;
  font-size: .94rem;
  line-height: 1.45;
}

.project-links a {
  display: inline-block;
  padding-block: .16rem;
}

.family-index {
  margin-top: clamp(3.1rem, 6.2vw, 6.2rem);
  border-block-end: 1px solid var(--section-rule);
}

.family-index-heading {
  display: flex;
  align-items: baseline;
  justify-content: space-between;
  flex-wrap: wrap;
  column-gap: 1.5rem;
  row-gap: .65rem;
  padding-bottom: 1.05rem;
  border-block-end: 1px solid var(--section-rule);
}

.family-index-heading h2 {
  font-size: clamp(2.9rem, 5.1vw, 4.7rem);
  letter-spacing: -.041em;
  line-height: 1;
}

.family-index-heading a {
  font-size: .94rem;
}

.family-entry {
  display: grid;
  grid-template-columns: minmax(0, 1fr) minmax(0, 1.58fr) minmax(0, 1.04fr);
  align-items: baseline;
  gap: .35rem clamp(1.3rem, 3.65vw, 3.7rem);
  padding-block: clamp(1.15rem, 1.8vw, 1.55rem);
}

.family-entry + .family-entry {
  border-block-start: 1px solid var(--line);
}

.family-entry h3 {
  font-size: clamp(1.5rem, 2.35vw, 2.1rem);
  letter-spacing: -.03em;
  line-height: 1.12;
}

.family-entry p {
  color: var(--muted);
  line-height: 1.53;
  text-wrap: pretty;
}

.library-page .family-entry .project-links {
  margin-top: 0;
}

@media (max-width: 59rem) {
  .family-entry {
    grid-template-columns: minmax(0, .9fr) minmax(0, 1.45fr);
  }

  .family-entry .project-links {
    grid-column: 2;
  }
}

@media (max-width: 48rem) {
  .masthead-copy {
    grid-template-columns: minmax(0, 1fr);
    gap: .7rem;
  }

  .library-page h1 {
    font-size: clamp(3.25rem, 11vw, 5.2rem);
    text-wrap: wrap;
  }

  .feature-upper {
    display: flex;
    flex-direction: column;
    align-items: stretch;
    gap: 0;
  }

  .feature-copy {
    display: contents;
  }

  .feature-copy h2 br {
    display: none;
  }

  .library-page .feature-art {
    margin-top: 1.3rem;
  }

  .feature-example {
    order: 1;
    margin-top: 1.45rem;
    padding-top: .95rem;
  }

}

@media (max-width: 36rem) {
  .feature-layers,
  .family-entry {
    grid-template-columns: minmax(0, 1fr);
  }

  .feature-layer + .feature-layer {
    border-inline-start: 0;
    border-block-start: 1px solid var(--line);
  }

  .family-entry .project-links {
    grid-column: auto;
  }
}
</style>
