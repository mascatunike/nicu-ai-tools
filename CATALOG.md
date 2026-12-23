# Upstream catalog and reference projects

This file separates **installable Claude Code plugins** from useful repositories that are not themselves valid plugin sources. Only entries in `.claude-plugin/marketplace.json` should be installed with `/plugin install`.

## Registered upstream plugins and skill bundles

| Project | Marketplace entry | What is actually installed |
|---|---|---|
| [obra/superpowers](https://github.com/obra/superpowers) | `superpowers` | Upstream development methodology plugin |
| [mattpocock/skills](https://github.com/mattpocock/skills) | `mattpocock-skills` | Upstream engineering skills plugin |
| [affaan-m/ECC](https://github.com/affaan-m/ECC) | `ecc` | Local curated subset; not the complete upstream project |
| [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | `ui-ux-pro-max` | Upstream UI/UX skill plugin |
| [f2daz/esp-expert-mcp](https://github.com/f2daz/esp-expert-mcp) | `esp-expert` | Upstream ESP32/ESP8266 plugin and MCP integration |
| [lookfwd/arduino-cli-claude-plugin](https://github.com/lookfwd/arduino-cli-claude-plugin) | `arduino-cli` | Upstream Arduino CLI plugin |
| [wokwi/skills](https://github.com/wokwi/skills) | `wokwi` | Upstream Wokwi simulation skills |
| [TMHSDigital/Home-Lab-Developer-Tools](https://github.com/TMHSDigital/Home-Lab-Developer-Tools) | `home-lab-developer-tools` | 22 skills from `skills/` only; MCP server/tools are not included |
| [aklofas/kicad-happy](https://github.com/aklofas/kicad-happy) | `kicad-happy` | Upstream KiCad plugin |
| [tonylofgren/aurora-smart-home](https://github.com/tonylofgren/aurora-smart-home) | `aurora-smart-home` | Upstream smart-home plugin |
| [EncidXVII/claude-reverse-engineering-skill](https://github.com/EncidXVII/claude-reverse-engineering-skill) | `reverse-engineering` | Upstream reverse-engineering plugin |
| [1llu50ry/Decompile](https://github.com/1llu50ry/Decompile) | `decompile` | Upstream reverse-engineering plugin/MCP tooling |
| [Imbad0202/academic-research-skills](https://github.com/Imbad0202/academic-research-skills) | `academic-research-skills` | Upstream research skills plugin; CC-BY-NC-4.0 |
| [SnailSploit/Claude-Red](https://github.com/SnailSploit/Claude-Red) | `claude-red` | 79 skill directories from upstream `Skills/`; authorized security testing only |

## Recently added upstream plugins

| Project | Marketplace entry | What is actually installed |
|---|---|---|
| [thedotmack/claude-mem](https://github.com/thedotmack/claude-mem) | `claude-mem` | Upstream plugin with hooks and a local background worker; review telemetry and auto-update settings |
| [Microsoft Playwright](https://github.com/microsoft/playwright) via [Anthropic's official plugin source](https://github.com/anthropics/claude-plugins-official/tree/main/external_plugins/playwright) | `playwright` | Official Anthropic marketplace wrapper for Microsoft Playwright MCP browser automation |
| [Anthropic frontend-design](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/frontend-design) | `frontend-design` | Official Anthropic frontend design plugin |
| [blader/humanizer](https://github.com/blader/humanizer) | `humanizer` | Upstream writing-editing skill; not a guarantee of human authorship or detector evasion |

Image reading is a model capability, not a plugin. The selected model must accept image input (vision); a skill cannot add vision support to a text-only model.

## Reference repositories (not installable marketplace plugins)

These are useful source projects, catalogs or libraries. They remain listed here so their value is not lost, but they are intentionally **not** exposed as install commands.

- [commaai/opendbc](https://github.com/commaai/opendbc) — automotive CAN database and Python library. It is a software library/project, not a Claude Code plugin.
- [ComposioHQ/awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills) — curated discovery catalog. A catalog of skill directories is not one installable plugin.
- [tradermonty/claude-trading-skills](https://github.com/tradermonty/claude-trading-skills) — large trading skill repository with examples and shared project assets. Not registered as a plugin until its complete dependency layout is packaged and tested.
- [budenga/firmware-skills](https://github.com/budenga/firmware-skills) — previously listed as a firmware source, but the repository endpoint returned GitHub 404 during this review. Do not rely on it until the upstream URL is confirmed.

Other useful skill sources for future review:

- [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) — React best practices and web design.
- [WordPress/agent-skills](https://github.com/WordPress/agent-skills) — WordPress development and maintenance.
- [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) — SEO, CRO, analytics and growth.
- [trailofbits/skills](https://github.com/trailofbits/skills) — application security and secure development; check each skill's license.
- [anthropics/skills](https://github.com/anthropics/skills) — official Anthropic skill examples and a separate marketplace.
- [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills) — broad Claude skill collection.
- [Jeffallan/claude-skills](https://github.com/Jeffallan/claude-skills) — full-stack development skills.

## Local original skills

The original local skills are maintained in `skills/` and bundled for installation by `plugins/nicu-core-skills/`:

- `web-maintenance`
- `automotive-diagnostics`
- `electronics-engineering`

The duplicate source and packaged copies are intentional: `skills/` remains the editable source of record, while the plugin directory contains the files Claude Code loads. Keep both copies synchronized when editing a skill.

## Quality and licensing

Stars indicate popularity, not correctness, safety or maintenance quality. Before enabling an upstream project, review its current commits, issues, license, dependencies, hooks, MCP configuration and requested permissions. Do not redistribute upstream content unless its license permits it and attribution requirements are met.
