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
  --library-muted: #675252;
  background: var(--paper, #f8f2e7);
  color: var(--ink, #20151a);
  font-family: var(--sans, system-ui, sans-serif);
}

.library-wrap {
  width: min(var(--site-max), calc(100% - 2 * var(--site-gutter)));
  margin-inline: auto;
  padding-block: clamp(3.8rem, 8vw, 7.75rem) clamp(4rem, 8vw, 7.5rem);
}

.library-page :is(h1, h2, h3, p, figure, ul) { margin: 0; }

.library-page :is(h1, h2, h3) {
  font-family: var(--serif, Georgia, serif);
  font-weight: 400;
}

.library-page a {
  color: var(--crimson, #a90533);
  font-weight: 600;
  text-decoration: underline;
  text-decoration-thickness: 1px;
  text-underline-offset: 0.22em;
  text-decoration-color: #b27b83;
}

.library-page a:hover {
  text-decoration-color: currentColor;
  text-decoration-thickness: 2px;
}

.library-page a:focus-visible {
  outline: 2px solid var(--crimson, #a90533);
  outline-offset: 4px;
}

.eyebrow {
  color: var(--crimson, #a90533);
  font-size: 0.875rem;
  font-weight: 700;
  letter-spacing: 0.13em;
  line-height: 1.4;
  text-transform: uppercase;
}

.masthead-copy {
  display: grid;
  grid-template-columns: minmax(0, 1.6fr) minmax(15rem, 0.85fr);
  align-items: end;
  gap: clamp(1.35rem, 5vw, 5.25rem);
  margin-top: clamp(0.85rem, 2vw, 1.55rem);
  padding-bottom: clamp(2.15rem, 5vw, 4.35rem);
}

.library-page h1 {
  font-size: clamp(3.45rem, 8vw, 7.1rem);
  letter-spacing: -0.075em;
  line-height: 0.95;
}

.library-lead {
  color: var(--library-muted);
  font-size: clamp(1.04rem, 1.5vw, 1.25rem);
  line-height: 1.55;
  max-width: 31ch;
}

.graphics-feature {
  border-block-start: 1px solid var(--line, #cec1b4);
  padding-top: clamp(2rem, 5vw, 4.5rem);
  scroll-margin-top: 1.4rem;
}

.feature-upper {
  display: grid;
  grid-template-columns: minmax(0, 0.9fr) minmax(0, 1.12fr);
  gap: clamp(2rem, 7vw, 7rem);
  align-items: start;
}

.feature-copy h2 {
  margin-top: 0.85rem;
  font-size: clamp(2.75rem, 5.75vw, 5.15rem);
  letter-spacing: -0.06em;
  line-height: 0.94;
}

.feature-copy .feature-lead {
  margin-top: 1.35rem;
  color: var(--library-muted);
  font-size: clamp(1.05rem, 1.45vw, 1.18rem);
  line-height: 1.6;
  max-width: 40ch;
}

.feature-example {
  margin-top: clamp(1.65rem, 3vw, 2.6rem);
  max-width: 47ch;
}

.feature-example h3 {
  font-size: clamp(1.46rem, 2.2vw, 1.85rem);
  letter-spacing: -0.032em;
  line-height: 1.14;
}

.feature-example p {
  margin-top: 0.55rem;
  line-height: 1.58;
}

.feature-art img {
  display: block;
  width: 100%;
  height: auto;
  background: #541926;
}

.feature-art figcaption {
  display: flex;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 0.2rem 1rem;
  margin-top: 0.7rem;
  color: var(--library-muted);
  font-size: 0.875rem;
  line-height: 1.35;
}

.feature-art figcaption span:first-child {
  color: var(--ink, #20151a);
  font-weight: 700;
}

.feature-layers {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  margin-top: clamp(2.25rem, 5vw, 4.15rem);
  border-block: 1px solid var(--line, #cec1b4);
}

.feature-layer {
  padding: clamp(1.15rem, 2.55vw, 2.15rem) clamp(1.4rem, 4vw, 3.6rem) clamp(1.45rem, 3vw, 2.55rem) 0;
}

.feature-layer + .feature-layer {
  padding-inline: clamp(1.4rem, 4vw, 3.6rem) 0;
  border-inline-start: 1px solid var(--line, #cec1b4);
}

.feature-layer h3 {
  font-size: clamp(1.67rem, 2.8vw, 2.55rem);
  letter-spacing: -0.04em;
  line-height: 1.08;
}

.feature-layer p {
  max-width: 51ch;
  margin-top: 0.65rem;
  line-height: 1.58;
}

.library-page .feature-note {
  margin-top: 0.8rem;
  color: var(--library-muted);
  font-size: 0.875rem;
  line-height: 1.45;
}

.library-page .project-links {
  display: flex;
  flex-wrap: wrap;
  align-content: start;
  gap: 0.48rem 1.12rem;
  margin-top: 0.85rem;
  padding: 0;
  list-style: none;
  font-size: 0.94rem;
  line-height: 1.55;
}

.family-index {
  margin-top: clamp(3.7rem, 8vw, 7.25rem);
  border-block-end: 1px solid var(--line, #cec1b4);
}

.family-index-heading {
  display: flex;
  align-items: end;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 0.75rem 1.5rem;
  padding-bottom: 1.35rem;
}

.family-index-heading h2 {
  font-size: clamp(2.8rem, 5.8vw, 5rem);
  letter-spacing: -0.064em;
  line-height: 0.95;
}

.family-index-heading a { font-size: 0.95rem; }

.family-entry {
  display: grid;
  grid-template-columns: minmax(0, 1.08fr) minmax(0, 1.55fr) minmax(0, 1fr);
  align-items: baseline;
  gap: 0.7rem clamp(1.3rem, 3.6vw, 3.5rem);
  padding-block: 1.3rem;
  border-block-start: 1px solid var(--line, #cec1b4);
}

.family-entry h3 {
  font-size: clamp(1.5rem, 2.5vw, 2.1rem);
  letter-spacing: -0.04em;
  line-height: 1.12;
}

.family-entry p {
  color: var(--library-muted);
  line-height: 1.55;
}

.library-page .family-entry .project-links { margin-top: 0; }

@media (max-width: 900px) {
  .feature-upper { gap: 2.1rem; }
  .family-entry { grid-template-columns: minmax(0, 0.9fr) minmax(0, 1.4fr); }
  .family-entry .project-links { grid-column: 2; }
}

@media (max-width: 700px) {
  .masthead-copy,
  .feature-upper,
  .feature-layers { grid-template-columns: minmax(0, 1fr); }

  .library-page h1 { font-size: clamp(3.1rem, 11.5vw, 4.55rem); }
  .feature-upper { gap: 1.9rem; }
  .feature-copy h2 br { display: none; }

  .feature-layer,
  .feature-layer + .feature-layer { padding-inline: 0; }

  .feature-layer + .feature-layer {
    border-inline-start: 0;
    border-block-start: 1px solid var(--line, #cec1b4);
  }
}

@media (max-width: 510px) {
  .family-entry { grid-template-columns: minmax(0, 1fr); }
  .family-entry .project-links { grid-column: auto; }
}
</style>
