# Serialization: What Can/Can't Cross the Server → Client Boundary

## The Rule

Server `load` functions (`+page.server.ts`, `+layout.server.ts`) and form actions serialize data from server → client with **`devalue`**, not `JSON.stringify`.

- **`devalue` supports:** primitives (`string`, `number`, `boolean`, `null`, `undefined`, `BigInt`, `NaN`, `Infinity`, `-0`), plain objects and arrays (including cyclical/repeated references), `Date`, `RegExp`, `Map`, `Set`, `URL`, `URLSearchParams`, and typed arrays.
- **`+server.ts` endpoints returning `json(...)` use standard `JSON.stringify`:** only JSON primitives, arrays, and plain objects survive (`Date` becomes an ISO string, `undefined` keys drop, `BigInt` throws, `Map`/`Set`/`RegExp` become `{}`).
- **Never serializable across `load` / actions / endpoints:** class instances with methods or custom prototypes (unless registered with a SvelteKit `transport` hook), functions, closures, symbols, DB handles, and ORM model proxies.

Remote functions (`command()`, `query()`, `form()`) also serialize via `devalue` (plus custom `transport` hooks where configured). See [remote-functions.md](remote-functions.md).

## What Works vs. What Breaks (`load` & Form Actions)

| Type | `load` / Actions (`devalue`) | `+server.ts` `json()` | Fix when unsupported |
| --- | --- | --- | --- |
| String, number, boolean, `null`, arrays, plain objects | Supported | Supported | — |
| `Date`, `Map`, `Set`, `RegExp`, `BigInt`, `undefined`, `URL` | Supported | Breaks / converts | For `json()` endpoints: `.toISOString()`, `Object.fromEntries()`, `Array.from()`, `String()`, `null` |
| Class instance (custom prototype / methods) | Breaks | Breaks | Convert to plain object, or register a `transport` hook in `src/hooks.ts` |
| Function / closure | Breaks | Breaks | Remove or pass plain data |
| Symbol | Breaks | Dropped | Use string keys |
| DB client / ORM proxy / request handle | Breaks | Breaks | Extract plain DTO fields on the server |
| `Error` instance | Loses custom fields / unsafe to leak | Becomes `{}` | Return structured error code + message via `fail()` or `error()` |

## Examples

### Class Instances & ORM Proxies

```typescript
// +page.server.ts — WRONG: class methods and custom prototypes fail devalue
class User {
	constructor(public id: number, public name: string) {}
	getDisplayName() {
		return `User: ${this.name}`;
	}
}

export const load = async () => ({ user: new User(1, 'Alice') });
```

```typescript
// +page.server.ts — RIGHT: return plain objects (Date fields work directly under devalue)
export const load = async () => {
	const row = await db.query.users.findFirst();
	return {
		user: row
			? { id: row.id, name: row.name, createdAt: row.createdAt }
			: null,
	};
};
```

### Custom Types via `transport` Hook

If you genuinely need a custom class (e.g., a domain value object) to cross `load` / actions intact, register an encoder/decoder in `src/hooks.ts`:

```typescript
// src/hooks.ts
import type { Transport } from '@sveltejs/kit';
import { Money } from '$lib/money';

export const transport: Transport = {
	Money: {
		encode: (value) => value instanceof Money && [value.cents, value.currency],
		decode: ([cents, currency]) => new Money(cents, currency),
	},
};
```

### `+server.ts` `json()` Endpoints

Unlike `load` and form actions, `json()` calls `JSON.stringify`:

```typescript
// +server.ts
import { json } from '@sveltejs/kit';

export const GET = async () => {
	const row = await db.query.users.findFirst();
	return json({
		id: String(row.bigIntId),
		createdAt: row.createdAt.toISOString(),
		tags: Array.from(row.tagSet),
	});
};
```

## Detecting Serialization Issues

SvelteKit throws when `load` or an action returns a non-serializable value:

```
Error: Data returned from `load` while rendering / is not serializable:
  - Cannot stringify arbitrary non-POJOs
```

## Official References

- [SvelteKit docs: Loading data](https://svelte.dev/docs/kit/load)
- [SvelteKit docs: Form actions](https://svelte.dev/docs/kit/form-actions)
- [SvelteKit docs: Hooks (`transport`)](https://svelte.dev/docs/kit/hooks#Universal-hooks-transport)
