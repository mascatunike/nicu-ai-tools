# Additional skills

| Skill | Scope |
|---|---|
| web-maintenance | Website maintenance, debugging, accessibility, SEO, performance, security and release checks |
| automotive-diagnostics | Vehicle fault diagnosis, OBD-II interpretation and safe electrical troubleshooting |
| electronics-engineering | Circuit design/review, PCB, power, sensors, microcontrollers and embedded systems |

These are original instructions, not copied third-party code. They do not replace OEM service data, component datasheets, qualified review or safety standards.

## Installation

The three skills are bundled in the local Claude Code plugin:

`plugins/nicu-core-skills/`

Install it from the marketplace with:

```text
/plugin install nicu-core-skills@nicu-ai-tools
```

The copies under this directory are the editable source of record. Keep the corresponding files under `plugins/nicu-core-skills/skills/` byte-for-byte synchronized. Run `python scripts/validate_marketplace.py` to check the marketplace and the packaged copies.
