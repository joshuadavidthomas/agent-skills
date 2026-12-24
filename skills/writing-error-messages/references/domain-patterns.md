# Domain-Specific Error Patterns

Load this reference when handling form validation, UI accessibility/empty states, CLI/API developer errors, or requests for "a generic error".

## Form Validation

- Place the message beside the field; summarize errors at the top of long forms and move focus to the summary or first invalid field per the app's accessibility pattern.
- Mirror the field label so the reader maps the message directly to the control.
- State how to satisfy the rule ("Enter a date in the past", "Password must be at least 12 characters", "Choose a file smaller than 10 MB") rather than only flagging invalidity.
- Preserve the user's input so they can edit it, and wait until submit or blur rather than firing errors mid-keystroke.

## Placement, Accessibility & Empty States

- Place the message where attention already is (near the field, button, or failed item).
- Pair color with visible text, icon/label, and accessible semantics (`aria-invalid`, `aria-describedby`, live regions as appropriate).
- Treat zero results as an **empty state**, not an error: name what is empty and give the next useful action ("No invoices found. Try broadening your filters.").

## CLI & Developer-Facing API Errors

Include structured technical detail when the reader can act on it:

```text
Could not read config file
Expected TOML at ./app.config.toml, but found invalid syntax on line 12: missing closing quote.
Fix the syntax and run `app deploy` again.
```

Include:
- Failed command, file, field, or resource.
- Expected vs. received value or syntax.
- Smallest fix or next diagnostic command.
- Error code, request ID, or log path when support or debugging needs it.

Keep raw stack traces and internal service names out of responses unless the reader owns the service.

## Pushing Back on "Just Write a Generic Error"

Before settling for a generic message, check whether the product can tell the user more:

- What action failed, and what triggered it in code?
- Is the cause known, intermittent, or security-sensitive?
- Was anything saved, sent, charged, or deleted?
- Can the user fix it, retry safely (watch for duplicate charges/writes), or use another path?

When the cause is genuinely unknown, use a generic-but-actionable fallback:

```text
Something went wrong
Refresh the page and try again. If this keeps happening, contact support with request ID {request_id}.
```
