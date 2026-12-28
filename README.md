# What-If Animation

Create a narrated What-If video with flat 2D characters in stylized 3D environments. Start in Codex with “Start a new What-If story.” The workflow asks for duration and idea one question at a time, then plans and produces the selected story locally.

## Install the skills

Download or clone this repository. From its root, run

```sh
python scripts/install-skills.py
```

Use `python3` if your system uses that command. The installer copies skills into `$CODEX_HOME/skills`, or `~/.codex/skills` when CODEX_HOME is unset. Use `--skills-dir PATH` to choose another destination. Existing skill folders are skipped to preserve local changes. Restart Codex after installation. To update an existing installation, back up its folders first and move them aside before running the installer again.

The download includes

| Skill | Purpose |
| --- | --- |
| `what-if-animation` | Guided story selection and production workflow |
| `what-if-storyboard` | Shot planning, opening flash-forward and narration timing |
| `what-if-assets` | Flat character designs and detailed 3D sets and props |
| `what-if-render-qa` | Rendering, audio assembly and quality checks |

The three companion skills are lightweight local instructions. The main skill contains the renderer and production references. These companions are optional for running the scripts directly.

## Rendering requirements

Install Python, FFmpeg and FFprobe, and use a machine with desktop OpenGL 3.3 support. From the repository root, install Python packages in a virtual environment with

```sh
python -m pip install -r scripts/requirements.txt
```

The included renderer implements the Aquarium example. New stories require adapting the scene geometry, actions and camera timing. See [production guidance](references/production.md) for rendering and mixing.

## Optional Codex tools

The Sound plugin can generate original music and effects when available. Access depends on the user's Codex environment. The bundled workflow also works with authorized local audio. Other installed storyboard, character, scene and prop design skills can help with complex projects. They are optional and are not copied from third-party installations into this repository.

Keep exports local unless you explicitly request publishing. Type NEXT after delivery for a thumbnail prompt, titles and description.
