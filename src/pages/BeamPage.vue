<template>
  <article class="beam-page">
    <div class="beam-page__inner">
      <header class="beam-intro">
        <div>
          <p class="beam-label">BEAM/Erlang</p>
          <h1>One VM.<br><span>Two distributions.</span></h1>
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

        <div class="beam-map__junction" aria-hidden="true"></div>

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
  --beam-trace: color-mix(in srgb, var(--crimson) 54%, var(--paper));
  --beam-gap: clamp(1.75rem, 6vw, 7rem);
}

.beam-page__inner {
  width: min(var(--site-max), calc(100% - 2 * var(--site-gutter)));
  padding-block: clamp(3.5rem, 7.5vw, 7rem) clamp(3.75rem, 7.5vw, 7rem);
  margin-inline: auto;
}

.beam-intro {
  display: grid;
  grid-template-columns: minmax(0, 1.68fr) minmax(0, 1fr);
  align-items: end;
  gap: clamp(1.5rem, 4vw, 4rem);
  margin-bottom: clamp(2.5rem, 5vw, 5rem);
}

.beam-label {
  margin: 0 0 0.88rem;
  color: var(--crimson);
  font-size: 0.875rem;
  font-weight: 620;
  letter-spacing: 0.105em;
  line-height: 1.3;
  text-transform: uppercase;
}

.beam-intro h1,
.beam-page h2,
.beam-map__vm {
  margin: 0;
  font-family: var(--serif);
  font-weight: 400;
}

.beam-intro .beam-label {
  margin-bottom: clamp(1.15rem, 2.5vw, 2.1rem);
}

.beam-intro h1 {
  font-size: clamp(3.1rem, 6.85vw, 6rem);
  font-weight: 435;
  letter-spacing: -0.047em;
  line-height: 0.91;
}

.beam-intro h1 span {
  font-style: italic;
  font-weight: 420;
}

.beam-intro__lead {
  max-width: 35ch;
  margin: 0 0 0.28em;
  color: var(--muted);
  font-size: clamp(1.09rem, 1.48vw, 1.34rem);
  line-height: 1.57;
}

.beam-map {
  padding-top: clamp(1.8rem, 4.25vw, 3.65rem);
  border-block-start: 1px solid var(--line);
}

.beam-map__branches {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: var(--beam-gap);
}

.beam-branch {
  display: flex;
  align-items: flex-start;
  flex-direction: column;
  min-width: 0;
  padding-bottom: clamp(1.45rem, 3.4vw, 2.65rem);
}

.beam-page h2 {
  font-size: clamp(2.2rem, 4.6vw, 4.1rem);
  letter-spacing: -0.04em;
  line-height: 1;
}

.beam-branch p:not(.beam-label),
.beam-packaging > p {
  max-width: 46ch;
  margin: 0.7rem 0 1.15rem;
  color: var(--muted);
  font-size: clamp(1rem, 1.32vw, 1.17rem);
  line-height: 1.6;
}

.beam-source {
  display: inline-block;
  margin-top: auto;
  padding-block: 0.2rem;
  color: var(--crimson);
  font-weight: 620;
  text-decoration: underline;
  text-decoration-color: var(--beam-trace);
  text-decoration-thickness: 1px;
}

.beam-source:hover {
  text-decoration-color: currentColor;
}

.beam-map__junction {
  --beam-split: calc(25% - var(--beam-gap) / 4);
  position: relative;
  height: clamp(2.5rem, 5vw, 4.5rem);
  background:
    linear-gradient(var(--beam-trace), var(--beam-trace)) var(--beam-split) top / 1px 50% no-repeat,
    linear-gradient(var(--beam-trace), var(--beam-trace)) calc(100% - var(--beam-split)) top / 1px 50% no-repeat,
    linear-gradient(var(--beam-trace), var(--beam-trace)) center / calc(100% - 2 * var(--beam-split)) 1px no-repeat,
    linear-gradient(var(--beam-trace), var(--beam-trace)) center bottom / 1px 51% no-repeat;
}

.beam-map__junction::before,
.beam-map__junction::after {
  content: '';
  position: absolute;
  top: 0;
  width: 0.36rem;
  aspect-ratio: 1;
  border-radius: 50%;
  background: var(--crimson);
  transform: translate(-50%, -50%);
}

.beam-map__junction::before {
  left: var(--beam-split);
}

.beam-map__junction::after {
  left: calc(100% - var(--beam-split));
}

.beam-map__foundation {
  width: min(100%, 30rem);
  margin-inline: auto;
  padding: clamp(1.05rem, 2.4vw, 1.8rem) 1.2rem;
  border-block-start: 1px solid var(--beam-trace);
  background: color-mix(in srgb, var(--crimson) 5%, var(--paper));
  text-align: center;
}

.beam-map__foundation p {
  margin: 0;
}

.beam-map__foundation p + p {
  margin-top: 0.2rem;
  color: var(--muted);
  font-size: 0.94rem;
}

.beam-map__vm {
  color: var(--crimson);
  font-size: clamp(1.8rem, 3.2vw, 2.65rem);
  letter-spacing: -0.03em;
  line-height: 1;
}

.beam-packaging {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 0.95rem var(--beam-gap);
  align-items: start;
  margin-top: clamp(3rem, 6vw, 5.5rem);
  padding-top: clamp(1.8rem, 4.25vw, 3.65rem);
  border-block-start: 1px solid var(--line);
  scroll-margin-top: 5rem;
}

.beam-packaging > p {
  margin: 0;
}

.beam-page code {
  color: var(--ink);
  font-size: 0.9em;
}

@media (max-width: 800px) {
  .beam-intro {
    grid-template-columns: minmax(0, 1fr);
  }

  .beam-intro h1 {
    font-size: clamp(2.25rem, 10.5vw, 5.6rem);
  }

  .beam-intro__lead {
    max-width: 42ch;
  }
}

@media (max-width: 610px) {
  .beam-map__branches {
    grid-template-columns: minmax(0, 1fr);
    gap: 1.55rem;
  }

  .beam-map__junction {
    display: none;
  }

  .beam-branch,
  .beam-map__foundation {
    position: relative;
    margin-left: 1.25rem;
  }

  .beam-branch {
    padding-bottom: 0.45rem;
  }

  .beam-branch::before,
  .beam-map__foundation::before {
    content: '';
    position: absolute;
    top: 0.52rem;
    left: -1rem;
    width: 0.36rem;
    aspect-ratio: 1;
    border-radius: 50%;
    background: var(--crimson);
    transform: translate(-50%, -50%);
  }

  .beam-map {
    position: relative;
  }

  .beam-map::before {
    content: '';
    position: absolute;
    top: 2.3rem;
    bottom: 2.35rem;
    left: 0.25rem;
    width: 1px;
    background: var(--beam-trace);
  }

  .beam-map__foundation {
    width: auto;
    margin-top: 1.5rem;
    padding: 1rem 0.8rem;
    text-align: left;
  }

  .beam-map__foundation::before {
    top: 50%;
    width: 1rem;
    height: 1px;
    border-radius: 0;
    background: var(--beam-trace);
    transform: none;
  }

  .beam-packaging {
    grid-template-columns: minmax(0, 1fr);
  }
}
</style>
