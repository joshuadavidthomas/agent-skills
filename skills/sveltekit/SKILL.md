---
name: sveltekit
description: >
  SvelteKit app-boundary mental model for writing or reviewing routes (+page,
  +layout, +server), load functions, form actions, hooks.server.ts, auth,
  fail()/redirect()/error(), SSR/hydration, remote functions, Better Auth, and
  Cloudflare D1 deployments. Use svelte5 for component internals.
---

# Think in SvelteKit

SvelteKit is not just Svelte with folders. It is an application boundary system: route files define ownership of data, server code stays on the server, form submissions progressively enhance, and redirects/errors are part of control flow.

The core failure mode: writing SvelteKit like a client-side SPA with incidental server helpers. Fetching server-owned data from components. Hiding auth in hooks and assuming layouts protect endpoints. Returning class instances from `load`. Calling `redirect()` without throwing. Building JavaScript-only forms when native forms plus actions would work. These work until SSR, progressive enhancement, caching, or security boundaries matter.

Use this skill for app-level SvelteKit decisions. Use **svelte5** for component internals: runes, snippets, component props, DOM events, accessibility, transitions, and component state.

## How SvelteKit Thinks

### Routes own application boundaries

**1. File names are behavior.** `+page.svelte`, `+layout.server.ts`, `+page.server.ts`, and `+server.ts` are not organization trivia; they decide where code runs and who can call it. See [references/file-naming.md](references/file-naming.md).

**2. Route groups organize policy, not URLs.** `(app)` and `(auth)` are for layout/auth/data boundaries without changing paths. Put protected routes under a protected layout; keep login/signup outside that group. See [references/layout-patterns.md](references/layout-patterns.md).

**3. Layouts protect pages, not endpoints.** A protected `+layout.server.ts` gates child pages. It does not protect sibling or child `+server.ts` endpoints; every endpoint must enforce auth itself. See [references/auth.md](references/auth.md).

### Data flow should reveal ownership

**4. Server-owned data loads on the server.** Database queries, secrets, private APIs, and session-derived data belong in `+page.server.ts` / `+layout.server.ts`, not in component `onMount` or browser fetches. See [references/load-functions.md](references/load-functions.md).

```ts
// ❌ component fetches server-owned data after mount
onMount(async () => { user = await (await fetch('/api/me')).json(); });

// ✅ +page.server.ts — server owns it, page receives data
export const load = async ({ locals }) => ({ user: await locals.getUser() });
```

**5. Universal load is for universal work.** Use `+page.ts` only when the code can safely run in both browser and server. If it needs secrets or trusted auth, it is not universal.

**6. Load returns data, not behavior.** Return serializable data from server load. Do not return class instances, functions, database handles, or rich objects that depend on identity. See [references/serialization.md](references/serialization.md).

**7. Redirects and errors are thrown control flow.** In SvelteKit 2, `redirect()` and `error()` return objects; throw them. Bare calls are bugs. See [references/errors-and-redirects.md](references/errors-and-redirects.md).

```ts
// ❌ bare call — execution continues, the redirect never happens
if (!locals.user) redirect(303, '/login');

// ✅ throw it
if (!locals.user) throw redirect(303, '/login');
```

### Forms are server-first

**8. Form actions are the default mutation boundary.** If a user submits form-shaped data, prefer a native form plus `+page.server.ts` action before inventing a client-only mutation path. See [references/form-actions.md](references/form-actions.md).

**9. Progressive enhancement is enhancement.** The form should work without JavaScript; `use:enhance` improves pending states, focus, invalidation, and UX. It should not be the only way the mutation works.

**10. Validation lives at the boundary.** Validate on the server, return field-shaped errors with `fail`, and let the component display them. If the project uses shadcn-svelte or bits-ui, render those errors through `Field.*` components rather than ad hoc wrappers. See [references/forms-validation.md](references/forms-validation.md).

```ts
// +page.server.ts action — validate server-side, return field-shaped errors
if (!email) return fail(400, { errors: { email: 'Email is required' } });
```

### Auth is explicit and boring

**11. Hooks populate context; routes enforce policy.** `hooks.server.ts` should parse sessions and populate `locals`. Layout/server loads and endpoints decide what is allowed. Do not silently skip auth if infrastructure is missing. See [references/auth.md](references/auth.md).

**12. Cookies and locals are request state.** Treat them as per-request server data. Do not mirror them into global module state or trust client copies for authorization.

**13. API endpoints are their own security boundary.** Check method, auth, authorization, input validation, and response shape inside each `+server.ts`. A page layout is irrelevant to direct HTTP calls.

### Remote functions are still server boundaries

**14. Remote functions do not remove validation.** `command`, `query`, and `form` still cross a client/server boundary. Validate arguments, check auth, and return serializable data. Remote functions are version/feature-flag dependent; confirm the project has opted in before recommending them. See [references/remote-functions.md](references/remote-functions.md).

**15. Choose the remote primitive by intent.** Use `query` for repeated reads, `command` for imperative mutations, and `form` for form-shaped submissions. Do not use remote functions to bypass SvelteKit's normal page/form model without a reason.

### SSR is the default environment

**16. Browser APIs are conditional.** `window`, `document`, `localStorage`, media APIs, and DOM measurement do not exist during SSR. Use component effects, `browser`, or client-only boundaries deliberately. See [references/ssr-hydration.md](references/ssr-hydration.md).

**17. Hydration mismatches are design feedback.** If server and client render different initial markup, fix the data boundary or defer browser-only rendering intentionally. Do not paper over mismatches with random client checks.

## Working Through a Change

Work outside-in — settle each boundary before the next:

1. **Runtime & route boundary.** Identify which `+` files exist and where each runs (server / universal / endpoint). → Confirm secrets and DB access never reach `+page.ts` or components.
2. **Data ownership.** Server-owned data in `+*.server.ts`; `load` returns serializable data. → Confirm no class instances or functions cross `load`.
3. **Mutations.** Form-shaped data goes through a native form + `+page.server.ts` action. → Confirm it works with JavaScript disabled before `use:enhance` is added.
4. **Auth.** Hooks populate `locals`; every page load *and* every `+server.ts` enforces policy and fails closed. → Test a direct HTTP call to each endpoint, not just the page.
5. **SSR.** Browser APIs gated; initial markup matches. → Render with JS off and confirm no hydration mismatch.
6. **Order findings:** security/correctness first (auth, serialization, thrown control flow), then progressive-enhancement gaps, then ergonomics.

### Form action flow

1. Native `<form method="POST">` with real inputs and labels.
2. `+page.server.ts` `actions` validates server-side; `return fail(400, { errors })` on bad input, `throw redirect(...)` on success.
3. Component renders `form?.errors` (through `Field.*` if the project uses shadcn-svelte / bits-ui).
4. Add `use:enhance` last — for pending state, focus, and invalidation only.
5. **Check:** submit with JavaScript disabled; the mutation still works.

### Protecting routes

1. Protected routes under a group with a protected `+layout.server.ts`; login/signup stay outside it.
2. `hooks.server.ts` parses the session into `locals`.
3. The protected `+layout.server.ts` does `throw redirect(...)` for unauthenticated users.
4. Each `+server.ts` under protection re-checks auth itself.
5. **Check:** a direct request to a protected endpoint with no session is rejected.

## Quick Reference & Disclosed Guides

| Concern / Smell | SvelteKit move | Reference |
| --- | --- | --- |
| Route file choice (`+page`, `+layout`, `+server`) | Pick by runtime and boundary | [file-naming.md](references/file-naming.md) |
| Route groups, shared layouts, layout resets | Group policy, not URLs | [layout-patterns.md](references/layout-patterns.md) |
| Server vs. universal `load`, URL/query state | Server `load`; update URL in event/form handlers (never `$effect`) | [load-functions.md](references/load-functions.md) |
| Protected page groups, hooks, `+server.ts` endpoints | Hooks populate `locals`; fail closed in every layout and endpoint | [auth.md](references/auth.md) |
| Better Auth setup, sessions, login/logout | Server session hooks + Svelte 5 auth client | [better-auth.md](references/better-auth.md) |
| Cloudflare Workers / D1 bindings & Drizzle | Fail closed when `platform.env.DB` is missing | [cloudflare.md](references/cloudflare.md) |
| Form-shaped mutations & `use:enhance` | Native `<form>` + `+page.server.ts` action first | [form-actions.md](references/form-actions.md) |
| Field validation errors & `FormErrors` | Server validation + `fail(400, { errors })` + `Field.*` | [forms-validation.md](references/forms-validation.md) |
| `redirect()` / `error()` control flow | Always `throw redirect(...)` / `throw error(...)` | [errors-and-redirects.md](references/errors-and-redirects.md) |
| Crossing server → client (`devalue` vs `json()`) | Return plain data or register a `transport` hook | [serialization.md](references/serialization.md) |
| Browser APIs during SSR / hydration mismatches | Gate in effects or `browser`; fix data boundary | [ssr-hydration.md](references/ssr-hydration.md) |
| `query()`, `command()`, `form()` remote functions | Confirm opt-in; validate input and check auth on server | [remote-functions.md](references/remote-functions.md) |
| Component runes, snippets, a11y, transitions | Delegate to component skill | **svelte5** |
