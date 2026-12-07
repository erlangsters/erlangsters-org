# Erlangsters

Source for the [Erlangsters community website](https://erlangsters.org). The site introduces the community, its libraries and workflow tools, and the BEAM/Erlang and Erlang/OTP distributions.

The site uses Vue 3, Vue Router, and Vite. It is developed with Node.js 26 and requires Node.js 22.12 or newer.

```sh
npm ci
npm run dev
```

Build and preview the production output locally with `npm run build` and `npm run preview`.

Cloudflare Workers & Pages serves `dist/` using the configuration in `wrangler.jsonc`. A push to `master` deploys the site. Keep legacy URLs working when reorganizing pages, and check them by loading them directly in the production preview.
