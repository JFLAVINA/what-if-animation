---
name: what-if-render-qa
description: Render, assemble and review local What-If animation using the bundled Aquarium renderer and audio tools.
---

# What-If rendering and review

Read the parent skill's references/production.md. Adapt scripts/aquarium.py and scripts/cels.py to the selected story in a fresh project folder. The bundled example implements the Aquarium story and requires scene and action changes for other stories.

Preview demanding contacts first. Render with the selected aspect ratio, duration and frame rate. Mix authorized music, effects and clear narration using scripts/mix.py and assemble with scripts/assemble.py as documented.

Inspect moving shots and frames around contacts and cuts. Verify encoded duration, dimensions, frame rate and audio with FFprobe. Fix visible problems where practical. Save narrated and silent exports and editable sources. Preserve previous outputs and never publish without explicit authorization.
