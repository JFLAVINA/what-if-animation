# Interactive production defaults

Open each new What-If story with the spoken episode question over a brief visual glimpse of its ending or climax. Cut back to the earliest relevant moment with a clear transition, then tell the story in order until it pays off the opening. Keep the final twist partly hidden when practical. Count the teaser within the selected runtime and preserve continuity. Follow explicit requests for a different opening.

When the user starts a new What-If story, ask one question at a time for duration and idea. Offer 10 original ideas when requested, then wait for selection. Skip questions already answered. Once the user selects a story in this workflow, proceed automatically to local planning, rendering, sound mixing and assembly. A prompts-only request stops before rendering. Never publish or schedule without explicit authorization.

Keep planning and updates concise. Reuse the Aquarium renderer and suitable assets, adapting the scene geometry, acting and camera work to the new story. Keep long prompts, logs and reviews in local files unless requested. Use deeper reasoning when needed. Deliver narrated and silent exports and editable sources, verify the encoded result, and disclose limitations. Wait for NEXT to prepare the thumbnail prompt, titles and description.

# Animation Quality Standard (Aquarium Baseline)

All video renders must match the physical acting, contact, and camera direction standard of **Aquarium**—not just resolution, runtime, and frame rate.

## Mandatory Pre-Render Gates
Do NOT mark any video "finished" unless it passes all four gates across full continuous moving shots (not just isolated keyframes):

1. **Physical Contact & Weight (No Floating Props)**
   - Every character interaction must show visible cause-and-effect: bending, recoil, shifting center of gravity, compression, or drag.
   - Heavy pushes/lifts (e.g., mats, props) require torso lean, planted/sliding feet, and synchronized object movement—never gliding independently.
   - Reflections, shadows, and surface reactions (ripples, dust, sway) must stay physically tied to the character's movement.

2. **Dynamic Acting Over UI/Text Crutches**
   - Body motion carries emotion and momentum—never rely on countdown timers or text overlays to carry tension.
   - During flight or action, vary posture, bank angles, squash/stretch, and limb drag dynamically; no stiff upright gliding.

3. **Camera Progression & Scale Reveals**
   - Never repeat the same frontal angle across consecutive beats.
   - Every cut or camera move must change scale, shift angle, or reveal new environmental detail (e.g., rod -> castle surface -> outside tank).
   - No lazily repeating background loops where depth or parallax should shift.

4. **Continuous Motion Self-Audit**
   - Audit full moving clips before delivery—never rely on still poses, runtime, or FPS checks alone.
   - Flag and fix any shot that feels stiff, weightless, or repetitive before delivering the final render.

## Context compaction

For a multi-stage episode, keep one short `HANDOFF.md` in that episode's working folder. Update it when a stage finishes, the user changes direction, or the user requests `/compact`. Replace superseded details. Aim for 150–250 words and use paths to existing artifacts for longer material.

Record the approved premise, power rule, ending, duration and explicit overrides. Include the current stage and clip, continuity needed for the next shot, paths to the latest source and export, and the next concrete action. Record reviewed shot ranges, any failed quality gate, and what still needs review. Mark unreviewed footage as pending.

On resume, read the episode handoff and open only the files needed for the next action. The latest user instructions take precedence. Keep prompts, scripts, render logs and frame sheets in their own files and reference them by path. For brief brainstorming, keep the selected idea when production starts.

When asked to compact, save the checkpoint and reply with the current stage and next action. Use the host's native conversation compaction when available. The checkpoint also supports resuming in a fresh chat.
