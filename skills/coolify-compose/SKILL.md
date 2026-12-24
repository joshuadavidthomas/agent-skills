---
name: coolify-compose
description: 'Convert Docker Compose files for Coolify (raw paste, Git repository, or official service templates). Use when configuring Coolify SERVICE_URL_* / SERVICE_PASSWORD_* magic variables, inline content: volumes, health checks, or troubleshooting Coolify compose deployments.'
---

# Coolify Docker Compose

Convert standard Docker Compose files for Coolify with automatic credential generation, dynamic proxy URLs, and health-checked startup.

## Step 1: Check Official Templates & Choose Mode

1. **Check for an official Coolify template first:** browse [coollabsio/coolify/templates/compose](https://github.com/coollabsio/coolify/tree/main/templates/compose). If one exists, use it as the reference.
2. **Pick deployment mode** based on what the compose file uses:

| Capability | Raw Compose (paste in UI) | Repository Mode (Git URL) |
| --- | --- | --- |
| Pre-built `image:` | Supported | Supported |
| `build:` (Dockerfile) | Unsupported — replace with pre-built `image:` | Supported |
| External mounted config files | Unsupported — embed inline via `content:` | Supported (relative paths) |
| YAML anchors (`&`, `*`), magic vars, `content:` | Supported | Supported |

## Step 2: Convert the Compose File

1. **Catalog header metadata (official Coolify service-catalog templates only — omit for personal Raw/Repo deploys):**
   Add `# documentation:`, `# slogan:`, `# category:` (see [references/categories.md](references/categories.md)), `# tags:`, `# logo: svgs/<name>.svg`, and `# port:`.
2. **Replace hardcoded credentials** with Coolify magic variables (`$SERVICE_USER_<NAME>`, `$SERVICE_PASSWORD_<NAME>`, `$SERVICE_BASE64_64_<NAME>`, etc.). Identical identifiers share the same generated value across services. See [references/magic-variables.md](references/magic-variables.md) for all variable types (`BASE64` = alphanumeric vs. `REALBASE64` = actual base64, `HEX_32`, `PASSWORD_64`, etc.).
3. **Configure proxy routing with `SERVICE_URL_*` and remove `ports:`** on HTTP-proxied services (Traefik routes traffic automatically; keep `ports:` only for SSH, UDP, or explicit proxy bypass):
   - **Declare WITH port suffix** (`- SERVICE_URL_MYAPP_3000`, or with path `- SERVICE_URL_API_8080=/api`).
   - **Reference WITHOUT port suffix** (`- APP_URL=$SERVICE_URL_MYAPP`, `- HOSTNAME=${SERVICE_FQDN_MYAPP}` — `SERVICE_FQDN_*` is derived automatically).
   - **Use hyphens, never underscores, before the port number:** `SERVICE_URL_MY-SERVICE_3000` works; `SERVICE_URL_MY_SERVICE_3000` breaks parsing.
4. **Control Coolify UI visibility for env vars:**
   - `NODE_ENV=production` — hardcoded, hidden from Coolify UI.
   - `API_KEY=${API_KEY}` / `LOG_LEVEL=${LOG_LEVEL:-info}` / `SECRET=${SECRET:?}` — editable in Coolify UI (`:?` blocks deploy if empty).
5. **Apply Coolify-specific volume & healthcheck extensions:**
   - **Inline file (Raw mode):** bind mount with `content: |` (supports `${SERVICE_*}` substitution).
   - **Auto-created host dir:** bind mount with `is_directory: true`.
   - **Escaped env vars in `CMD-SHELL` healthchecks:** double the dollar sign (`pg_isready -U $${POSTGRES_USER} -d $${POSTGRES_DB}`) so Compose does not interpolate at parse time.
   - **Init / migration containers that exit:** set `exclude_from_hc: true` so Coolify does not mark the deployment unhealthy.
   - **Dependency ordering:** pair `healthcheck:` with `depends_on: { db: { condition: service_healthy } }`.

## Step 3: Verification Gate (Completion Check)

Before finishing, confirm every item:

- [ ] Zero hardcoded passwords/secrets remain (replaced with `SERVICE_*` magic vars or `${VAR:?}`).
- [ ] Every Traefik-proxied service declares `SERVICE_URL_<NAME>_<PORT>` (with hyphens, zero underscores before port), references `$SERVICE_URL_<NAME>` without the port suffix, and removes `ports:`.
- [ ] Every UI-editable variable uses `${VAR}` / `${VAR:-default}` / `${VAR:?}` syntax.
- [ ] Every service has a working `healthcheck:` (with `$${VAR}` escaping in `CMD-SHELL`) or `exclude_from_hc: true` for one-shot containers.
- [ ] Raw-mode compose files contain zero `build:` directives and use inline `content:` for any mounted config files.
- [ ] Official catalog header comments are included only if targeting the Coolify service catalog.

## Troubleshooting

| Symptom | Cause & Fix |
| --- | --- |
| Traefik `"No Available Server"` | Container failing healthcheck (`docker ps`) or conflicting `ports:` left on proxied service |
| Env vars missing from Coolify UI | Hardcoded `VAR=value` used instead of `${VAR}` |
| Magic vars not generating | Check `SERVICE_` prefix spelling and Coolify `v4.0.0-beta.411+` |
| Port routing broken | Underscore before port in `SERVICE_URL_*` or leftover `ports:` |

## Examples & References

| Case | Files |
| --- | --- |
| Single service, no DB | [examples/simple/before.yml](examples/simple/before.yml) → [examples/simple/after.yml](examples/simple/after.yml) ([notes](examples/simple/notes.md)) |
| App + single DB | [examples/with-database/before.yml](examples/with-database/before.yml) → [examples/with-database/after.yml](examples/with-database/after.yml) ([notes](examples/with-database/notes.md)) |
| Multi-service / mounted configs | [examples/multi-service/before.yml](examples/multi-service/before.yml) → [examples/multi-service/after.yml](examples/multi-service/after.yml) ([notes](examples/multi-service/notes.md)) |
| Full magic-variable catalog | [references/magic-variables.md](references/magic-variables.md) |
| Valid official-catalog categories | [references/categories.md](references/categories.md) |
| Official docs summary | [references/official-docs.md](references/official-docs.md) |
