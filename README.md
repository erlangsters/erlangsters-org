# Erlangsters

Source of the Erlangsters community website at [erlangsters.org](https://erlangsters.org).

The site introduces the community, its libraries and tools, and the BEAM/Erlang and Erlang/OTP distributions. The BEAM/Erlang site is [beam.erlangsters.org](https://beam.erlangsters.org) (`beam-erlang/beam-erlangsters-org`). Packaging is part of BEAM/Erlang.

- Developed and tested with Node.js 26. Requires Node.js 22.12 or newer.
- Uses the [Vue.js 3.x](https://v3.vuejs.org/) UI framework.
- Uses the [Bootstrap 5.x](https://getbootstrap.com/) UI library.
- Designed for all screen sizes.
- Publish target is Cloudflare Workers & Pages. `wrangler.jsonc` configures the static production build. Connect this Git repository in Cloudflare so a push to `master` deploys. That connection is still to be set up.
- No versioning is used, updated as needed.

It's open-source software developed by the community.

## Useful commands

Set up a Node.js environment.

```
nvm use 26
```

Install the dependencies.

```
npm ci
```

Run the development server.

```
npm run dev
```

Build the project for production.

```
npm run build
```

Preview the production build.

```
npm run preview
```
