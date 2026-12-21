# Iterem fork of odoo-tools

`iterem/odoo-tools` is Iterem's fork of
[Transgenia/MCP-Odoo-Tools-CE-EE-and-online](https://github.com/Transgenia/MCP-Odoo-Tools-CE-EE-and-online)
(MIT). The `iterem` branch is the only branch to install from. `main` mirrors upstream
and is not audited.

## Audited base

- Upstream commit `737886bc` (v1.6.7, 2026-12-20).
- Static security review on 2026-12-21: no backdoor, no exfiltration, no dynamic code
  execution; the only default network destination is the configured `ODOO_URL`.
  0 critical, 0 high, 3 medium, 5 low findings, all addressed below or removed with
  the component they concerned.

## Changes on the `iterem` branch

Security hardening:

- `server/src/odoo_mcp/server.py`: an unexpected tool error returns the exception
  class only, never its message (it can echo Odoo or server detail). The full error
  stays in the local log.
- `server/src/odoo_mcp/session.py`: the server refuses an Odoo URL that is not
  `https`, except `http` on `localhost`, `127.0.0.1`, `::1` or `*.localhost`, so the
  API key never crosses a network unencrypted. `install_check.py` reports it as a
  problem instead of a warning.

Removed components (not used by Iterem, and each a supply-chain or policy-bypass risk):

- `cli/` and `skills/odoo-setup-cli/`: the Node CLI fallback ignored the permission
  policy and kept the API key in a plain-text `.env`.
- `scripts/deploy_local.py`, `docker/`, `commands/deploy-local.md`,
  `scripts/sandbox_smoke.py`: the local sandbox and container mode pulled unpinned
  images from `ghcr.io/transgenia`, and the container image received the Odoo
  credentials.
- `distribution/openai-desktop/`, `scripts/build_openai_desktop.py`,
  `scripts/smoke_openai_desktop.py`: the ChatGPT desktop edition.
- `.github/workflows/release.yml`, `mirror-images.yml`, `sandbox-matrix.yml`: they
  publish packages and images or need the removed sandbox.
- Tests that covered only the removed components.

Support and install pointers:

- Every Transgenia e-mail, WhatsApp number and "assisted setup" prompt that the plugin
  put into Claude's context (MCP instructions, SessionStart hook, skills, commands,
  agents, error texts) now points to the Iterem Odoo team (internal support).
- Install and update commands point to `iterem/odoo-tools` (marketplace
  `iterem-odoo-tools`), so Claude never reinstalls the unaudited upstream copy.
- Copyright headers, `LICENSE`, `NOTICE` and the upstream legal documents are kept
  as the MIT license requires.

## Recommended configuration for Iterem

- Permission profile `readonly` and Read-only mode on for the pilot; `standard` only
  after review, `builder` only on staging.
- One dedicated, least-privilege Odoo user per person (never an administrator), with
  an API key that expires.
- Leave `ODOO_METRICS` and `ODOO_OTEL_ENDPOINT` unset.

## Taking upstream updates

1. `git fetch upstream`
2. Review the full diff `git diff iterem upstream/main` with the same scope as the
   initial audit: network destinations, credential handling, dynamic code, the
   SessionStart hook, and every text that reaches Claude's context.
3. Merge into `iterem` only after that review, and keep the changes above.

## Tests

From `server/`: `PYTHONPATH=src python -m pytest -q -m "not live"`. On Windows,
about 20 upstream tests fail before and after the fork changes (file names, file
modes and POSIX-only calls); they are not related to these changes.
