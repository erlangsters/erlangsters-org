<template>
  <article class="beam-page">
    <div class="beam-page__inner">
      <header class="beam-intro">
        <div>
          <p class="beam-label">BEAM/Erlang</p>
          <h1>One VM.<br>Two distributions.</h1>
        </div>
        <p class="beam-intro__lead">
          The BEAM is the virtual machine behind Erlang and Elixir. BEAM/Erlang is our project to make that VM easier to embed and use apart from the full Erlang/OTP distribution.
        </p>
      </header>

      <div class="beam-map">
        <div class="beam-map__branches">
          <section class="beam-branch" aria-labelledby="beam-erlang-distribution">
            <p class="beam-label">Runtime and SDK</p>
            <h2 id="beam-erlang-distribution">BEAM/Erlang</h2>
            <p>
              Provides the shared VM, a public SDK for embedding it in native applications, and the <code>beam</code> command. The package workflow is part of this distribution.
            </p>
            <a class="beam-source" href="https://github.com/beam-erlang/beam-erlang">BEAM/Erlang on GitHub</a>
          </section>

          <section class="beam-branch" aria-labelledby="erlang-otp-distribution">
            <p class="beam-label">Applications and tools</p>
            <h2 id="erlang-otp-distribution">Erlang/OTP</h2>
            <p>
              An independent distribution built on the installed BEAM/Erlang SDK. It provides the OTP applications and familiar commands like <code>erl</code> and <code>erlc</code>. Work toward OTP 29.0 compatibility is ongoing.
            </p>
            <a class="beam-source" href="https://github.com/beam-erlang/erlang-otp">Erlang/OTP on GitHub</a>
          </section>
        </div>

        <div class="beam-map__foundation">
          <p class="beam-map__vm">The shared BEAM VM</p>
          <p>Derived from upstream Erlang/OTP.</p>
        </div>
      </div>

      <section id="packaging" class="beam-packaging" aria-labelledby="packaging-title">
        <div>
          <p class="beam-label">Part of BEAM/Erlang</p>
          <h2 id="packaging-title">Packaging</h2>
        </div>
        <p>
          The package workflow starts locally, with a project manifest and <code>beam</code> commands for building, installing, and running packages. This work is still in development. A hosted registry is planned and is not available yet.
        </p>
      </section>
    </div>
  </article>
</template>

<style scoped>
.beam-page {
  background: var(--paper, #f8f2e7);
  color: var(--ink, #20151a);
  font-family: var(--sans, system-ui, sans-serif);
}

.beam-page__inner {
  width: min(var(--site-max), calc(100% - 2 * var(--site-gutter)));
  padding-block: clamp(3.5rem, 8vw, 8rem) clamp(3.75rem, 8vw, 7rem);
  margin-inline: auto;
}

.beam-intro {
  display: grid;
  grid-template-columns: minmax(0, 1.8fr) minmax(0, 1fr);
  align-items: end;
  gap: clamp(1.5rem, 4vw, 4rem);
  margin-bottom: clamp(2.75rem, 6vw, 5.5rem);
}

.beam-label {
  margin: 0 0 0.9rem;
  color: var(--crimson, #a90533);
  font-size: 0.875rem;
  font-weight: 700;
  letter-spacing: 0.12em;
  line-height: 1.3;
  text-transform: uppercase;
}

.beam-intro h1,
.beam-page h2,
.beam-map__vm {
  margin: 0;
  font-family: var(--serif, Georgia, serif);
  font-weight: 400;
}

.beam-intro h1 {
  font-size: clamp(3rem, 6.45vw, 5.9rem);
  letter-spacing: -0.057em;
  line-height: 0.94;
}

.beam-intro__lead {
  max-width: 32ch;
  margin: 0 0 0.1em;
  font-size: clamp(1.1rem, 1.55vw, 1.35rem);
  line-height: 1.5;
}

.beam-map {
  border-top: 1px solid var(--line, #cec1b4);
}

.beam-map__branches {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
}

.beam-branch {
  display: flex;
  align-items: flex-start;
  flex-direction: column;
  padding: clamp(1.5rem, 3vw, 3rem);
}

.beam-branch + .beam-branch {
  border-left: 1px solid var(--line, #cec1b4);
}

.beam-page h2 {
  font-size: clamp(2rem, 4.25vw, 3.65rem);
  letter-spacing: -0.045em;
  line-height: 1;
}

.beam-branch p:not(.beam-label),
.beam-packaging > p {
  max-width: 49ch;
  margin: 0.9rem 0 1.5rem;
  font-size: clamp(1rem, 1.3vw, 1.15rem);
  line-height: 1.62;
}

.beam-source {
  margin-top: auto;
  color: var(--crimson, #a90533);
  font-weight: 650;
  text-decoration: underline;
  text-underline-offset: 0.25em;
  text-decoration-thickness: 1px;
}

.beam-source:hover {
  text-decoration-thickness: 2px;
}

.beam-source:focus-visible {
  outline: 2px solid currentColor;
  outline-offset: 0.35rem;
}

.beam-map__foundation {
  display: flex;
  align-items: baseline;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 0.4rem 1.5rem;
  padding: clamp(1rem, 2.25vw, 1.65rem) clamp(1.5rem, 3vw, 3rem);
  background: var(--crimson, #a90533);
  color: var(--paper, #f8f2e7);
}

.beam-map__foundation p {
  margin: 0;
}

.beam-map__vm {
  font-size: clamp(1.5rem, 2.4vw, 2.2rem);
  letter-spacing: -0.025em;
  line-height: 1.12;
}

.beam-packaging {
  display: grid;
  grid-template-columns: minmax(0, 1fr) minmax(0, 1.4fr);
  gap: 1.25rem 2rem;
  align-items: end;
  padding-top: clamp(3rem, 7vw, 6rem);
  scroll-margin-top: 5rem;
}

.beam-packaging > p {
  margin: 0;
}

.beam-page code {
  color: inherit;
  font-size: 0.9em;
}

@media (max-width: 760px) {
  .beam-intro,
  .beam-packaging {
    grid-template-columns: 1fr;
  }

  .beam-intro h1 {
    font-size: clamp(2.15rem, 9.1vw, 4.8rem);
  }

  .beam-intro__lead {
    max-width: 42ch;
  }
}

@media (max-width: 540px) {
  .beam-map__branches {
    grid-template-columns: 1fr;
  }

  .beam-branch,
  .beam-map__foundation {
    padding-inline: 1rem;
  }

  .beam-branch + .beam-branch {
    border-top: 1px solid var(--line, #cec1b4);
    border-left: 0;
  }
}
</style>
