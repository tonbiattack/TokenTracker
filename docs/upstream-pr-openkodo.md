# Upstream PR draft — OpenKodo credit windows on the Limits page

Fork-only document. The PR below is **not** submitted; upstream submission waits for the
owner's approval. Branch prepared in this fork: `feat(limits): add OpenKodo credit windows
to the Limits page` (`53a349ff`, based on upstream `v1.5.58` / `c9e59b63`).

---

## Title

`feat(limits): add OpenKodo credit windows to the Limits page`

## Body

### Summary

Adds a usage-limits provider for [OpenKodo](https://openkodo.dev), so its rolling 5h, rolling
7-day and plan-month dollar allowances appear next to the other providers on the Limits page.

### Motivation

OpenKodo tracks subscription credit per window instead of a percentage quota. Today those
numbers are only visible in the OpenKodo web console, which makes it hard to tell whether a long
session is about to run into the 5h cap. Token Tracker already reads Command Code and OpenCode Go
limits; OpenKodo was the one CLI the fork's owner uses daily that had no row.

### Changes

- `src/lib/openkodo-limits.js` — reads `GET /api/plugin/usage` from the OpenKodo origin
  (default `https://api.openkodo.dev`, override with `OPENKODO_BASE_URL`), authenticated with the
  user's Bearer key. Key resolution order: `OPENKODO_API_KEY`, then the key saved from the
  dashboard (`~/.tokentracker/config.json`), then the CLI's own config file.
- Three windows: `5h`, `Weekly`, `Monthly`, each rendered with `used_percent`, the dollar amounts
  (`limit_usd` / `used_usd` / remaining) and the window boundary. Rolling windows report
  `timeKind: "expiry"` with no `windowSeconds`, so no pacing projection is attempted.
- `src/lib/usage-limits.js` — provider switch entry (`openkodo`, default on).
- `dashboard/src/ui/dashboard/components/usage-limits-provider-specs.js` — `PROVIDER_LIMIT_SPECS.openkodo`
  plus the account-connection copy (`OPENKODO_API_KEY` hint, save-key form, CLI-config hint).
- `dashboard/src/content/copy.csv`, `i18n/zh/core.json`, `i18n/zh-TW/core.json`, `CLAUDE.md`,
  `README.md`, `dashboard/src/lib/limits-providers.js`, `dashboard/src/lib/pet-quips.js`,
  `dashboard/src/lib/provider-display.js`, `dashboard/src/pages/LimitsPage.jsx`,
  `dashboard/src/ui/dashboard/components/ProviderIcon.jsx`,
  `dashboard/src/ui/dashboard/components/UsageLimitsPanel.jsx` — registration, icon, ordering,
  pet quips and the account-connection rows.
- `dashboard/src/lib/api.ts` — the `openkodo` provider union for the limits response;
  `TokenTrackerBar/Models/LimitsSettingsStore.swift` — the macOS settings switch, so settings
  round-trip between the two apps.
- `docs/openkodo-limits.md` — endpoint mapping, key resolution and error states.

### Deliberately out of scope

- **Cloud snapshots.** `/functions/tokentracker-device-limits` only forwards an allowlist of
  providers, and OpenKodo stays out of it: its key is local-only, so a device snapshot must not
  carry it. `test/cloud-device-limits.test.js` pins the exclusion.
- **Automatic key discovery from a running OpenKodo process.** The CLI config path is read when
  present, but the key never leaves the machine except to OpenKodo's own usage endpoint.

### Testing

- `node --test test/openkodo-limits.test.js` — 22 tests: key resolution order, env override,
  401/403/empty responses, snapshot-to-window mapping, dollar formatting, refresh failure and
  cache reuse, no request when the key is absent.
- `npm run validate:copy`, `npm run validate:ui-hardcode`, `npm run validate:locales`,
  `npm run validate:versions` pass; `test/usage-limits.test.js`,
  `test/cloud-device-limits.test.js`, `test/commandcode-limits.test.js`,
  `test/opencode-go-limits.test.js` pass, so the existing providers are unaffected.
- Manual: Windows build renders the three OpenKodo windows and the account-connection card;
  with an expired/absent key the row shows the provider's actionable guidance instead of a
  misleading 0 %.

### Compatibility

- No new dependencies, CommonJS, Node >= 20.
- Provider defaults to **on**; no request is made unless a key is available, and the switch turns
  it off entirely.
- macOS parity: `LimitsSettingsStore.swift` gains the same provider switch entry so settings
  round-trip between the two apps.

### License

MIT (repository license). The implementation is original; OpenKodo's own docs and the
`dsh-openkodo-usage` helper repository were used only to learn the response shape — no code was
copied.

---

## Upstream conflict check (2026-12-17)

- `upstream/main` is `c9e59b63` (`v1.5.58`); this branch is that commit plus one feature commit
  and one fork release commit.
- Grep of upstream for `openkodo` returns no hits: no existing provider, no copy entries, no
  docs. No overlap with in-flight branches is visible in `upstream`'s remote heads.
