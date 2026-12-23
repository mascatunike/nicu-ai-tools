# nicu-ai-tools

Personal Claude Code plugins and skills maintained by **mascatunike**.

This repository contains local plugins, upstream Claude Code plugins, and skill-only bundles. The marketplace lists only entries that have a usable plugin source; reference projects that are libraries or catalogs are documented separately in [CATALOG.md](CATALOG.md).

## Install with Claude Code

Add the marketplace:

```text
/plugin marketplace add mascatunike/nicu-ai-tools
```

Install any plugin by name:

```text
/plugin install teach-me@nicu-ai-tools
/plugin install interview@nicu-ai-tools
/plugin install android-reverse-engineering@nicu-ai-tools
/plugin install superpowers@nicu-ai-tools
/plugin install mattpocock-skills@nicu-ai-tools
/plugin install ecc@nicu-ai-tools
/plugin install ui-ux-pro-max@nicu-ai-tools
/plugin install backend-development@nicu-ai-tools
/plugin install frontend-mobile-development@nicu-ai-tools
/plugin install security-scanning@nicu-ai-tools
/plugin install anthropic-engineering@nicu-ai-tools
/plugin install esp32-arduino-dev@nicu-ai-tools
/plugin install esp32-arduino-cli@nicu-ai-tools
/plugin install esp-expert@nicu-ai-tools
/plugin install arduino-cli@nicu-ai-tools
/plugin install wokwi@nicu-ai-tools
/plugin install home-lab-developer-tools@nicu-ai-tools
/plugin install kicad-happy@nicu-ai-tools
/plugin install aurora-smart-home@nicu-ai-tools
/plugin install reverse-engineering@nicu-ai-tools
/plugin install decompile@nicu-ai-tools
/plugin install academic-research-skills@nicu-ai-tools
/plugin install claude-red@nicu-ai-tools
/plugin install nicu-core-skills@nicu-ai-tools
```

## Additional upstream plugins

The marketplace also includes:

- `claude-mem` — persistent memory across sessions. It runs hooks and a local worker; review its telemetry, auto-update and data-retention settings before enabling.
- `playwright` — Microsoft browser automation through the official Anthropic Playwright MCP plugin. Requires Node.js and browser setup.
- `frontend-design` — Anthropic's frontend design skill for distinctive UI implementation.
- `humanizer` — writing-editing skill that reduces common AI-style patterns; it does not guarantee human authorship or detector evasion.

Install them with:

```text
/plugin install claude-mem@nicu-ai-tools
/plugin install playwright@nicu-ai-tools
/plugin install frontend-design@nicu-ai-tools
/plugin install humanizer@nicu-ai-tools
```

Image understanding is not a separate plugin: it depends on the selected model supporting image input (vision). Attach an image in a conversation and ask Claude to inspect it; a text-only model cannot gain vision capability from a skill.

## Local core skills

The `nicu-core-skills` plugin bundles three original skills:

- `web-maintenance` — website maintenance, debugging, accessibility, SEO, performance and release checks.
- `automotive-diagnostics` — structured vehicle fault diagnosis and safe electrical troubleshooting.
- `electronics-engineering` — circuit, PCB, power, sensor and embedded-system design/review.

The original source copies remain under `skills/`; the installable plugin copies are under `plugins/nicu-core-skills/skills/`.

## Skill-only upstream bundles

- `home-lab-developer-tools` installs the 22 upstream skills from the `skills/` directory. It does **not** install the upstream MCP server or its 55 MCP tools. Its upstream license is CC-BY-NC-ND-4.0.
- `aurora-smart-home` installs six upstream skill directories and the upstream `commands/` directory from the repository root.
- `claude-red` installs 79 skills from the upstream `Skills/` directory. Use only for systems and environments you are authorized to assess. Review individual skills and their tool requirements before use.

Other upstream entries are complete plugin repositories with their own plugin metadata. Upstream code remains controlled by its maintainers and retains its own license.

## Claude Desktop

Claude Desktop plugin and marketplace support depends on the installed Desktop version and platform. If marketplace installation is not available in your build, install the plugins through Claude Code or use the skill installation mechanism supported by your Desktop version.

## Separate marketplaces

Anthropic's `anthropics/skills` repository is a separate marketplace, not one plugin in this repository. Add it separately:

```text
/plugin marketplace add anthropics/skills
/plugin install document-skills@anthropic-agent-skills
/plugin install example-skills@anthropic-agent-skills
/plugin install claude-api@anthropic-agent-skills
/plugin install academy-guide@anthropic-agent-skills
/plugin install discernment-nudge@anthropic-agent-skills
```

## Attribution

- Android reverse-engineering is based on Simone Avogadro's upstream project; see `plugins/android-reverse-engineering/UPSTREAM.md` and the repository license.
- `esp32-arduino-cli` is adapted from [doeslater/esp32-arduino](https://github.com/doeslater/esp32-arduino).
- `backend-development`, `frontend-mobile-development`, and `security-scanning` are curated adaptations inspired by [wshobson/agents](https://github.com/wshobson/agents).
- `anthropic-engineering` is a curated adaptation inspired by [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins).
- `ecc` is a curated subset inspired by [affaan-m/ECC](https://github.com/affaan-m/ECC).

## Safety and scope

- These are community-maintained plugins, not official Anthropic products.
- Review plugin contents, permissions, dependencies and hooks before installing.
- Never commit API keys, access tokens, private keys, personal records or session logs.
- Do not run installer scripts, upload firmware, modify infrastructure or perform destructive operations without explicit approval.
- Automotive guidance does not replace OEM service information or qualified technicians. Electronics guidance does not replace datasheets, applicable standards or qualified safety review.
- Offensive-security skills are for authorized testing only.
- `academic-research-skills` is CC-BY-NC-4.0 (non-commercial use only).
- `home-lab-developer-tools` is CC-BY-NC-ND-4.0 (non-commercial, no derivatives).
