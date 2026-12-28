---
name: what-if-animation
description: Develop animated what-if stories, generate matched ten-second prompts and narration, render strictly flat 2D characters in shaded 3D worlds, or score and refine existing hybrid animation. Use for this visual style, its guided story engine, and the aquarium example.
---

# What-If Animation

The repository includes optional companion instructions in `skills/what-if-storyboard`, `skills/what-if-assets` and `skills/what-if-render-qa`. Use them when relevant. Installation is documented in README.md. The main skill and bundled scripts remain usable on their own.

For ongoing episodes, follow the [context compaction workflow](AGENTS.md#context-compaction) and resume from the episode handoff.

Start at the requested stage. Keep choices already supplied, including the story ending. For a new guided story follow [the interview and delivery sequence](references/manual.md), using the automatic local production default in AGENTS.md. Ask one question at a time. For the new-story workflow, story selection authorizes local video production automatically. Proceed from planning to rendering and assembly without another routine approval. Prompts-only requests stop before rendering. Never upload or schedule without explicit authorization.

Every episode explores a distinct hypothetical premise. Begin the spoken narration with a natural question starting "What if..." that names the episode premise. Pair that question with a brief visual glimpse of the ending or climax, then cut back to the beginning with a clear visual or narration cue. Build toward the opening moment and protect the final twist where possible. Include the teaser within the runtime. Honor explicit requests for linear storytelling. Keep subsequent narration varied and tied to the action.

When suggesting ideas, give exactly 10 distinct questions that each begin “What if”. Follow each question with a short story introduction of 2–3 sentences establishing the character or setting, the first unusual event and a reason to keep watching. Keep the ending a surprise. Follow Stage 2 in [the manual](references/manual.md).

## Visual contract

Every human is a flat illustration with a white circular face, heavy dark outline, oval black eyes, independent eyebrows and a graphic mouth. Give each a clear hair silhouette, solid colors, narrow torso, very thin black articulated limbs, small rounded hands and minimal feet. Redraw turns. Exclude modeled anatomy, thickness, highlights, gradients and material shading on the figures. Composite unlit cels with depth testing. They may cast shadows and appear in reflections.

Build actual 3D sets and props. Use perspective, surface grain at object scale, beveled or layered edges, motivated highlights, contact and cast shadows, glass and moving reflections where appropriate. Separate silhouettes from the background. Change the world and palette for each story. Repeat this contract concretely in each generation prompt.

## Production

- Default to vertical 9:16, 1080 by 1920 at 48 fps, ten seconds per clip. Establish cast, geography, light direction and the rule behind the consequences. Track prop state, gaze, movement and camera at every cut.
- Stage anticipation, action and settling. Lead with the eyes, follow with head and shoulders. Vary blinks, brows, mouth and head tilt according to what each person knows. Plant feet, transfer weight, bend knees and keep the hands attached during lifts and releases. Match support surfaces and occlusion.
- For rendering, sound or revisions read [production and scripts](references/production.md). The bundled renderer implements the aquarium example only. Adapt geometry, timeline and acting to the chosen story in a fresh project. Deliver a playable movie after story selection in the new-story workflow. Keep planning summaries concise and save detailed prompts and logs locally unless requested.
- For optional textures, visual references, and real-world sound recordings or other non-musical effects, use [Openverse sourcing and attribution](references/openverse.md). Use Sound for original music.
- For optional procedural effects and foley, read [Earshot sound effects](references/earshot.md). Audition and synchronize rendered effects. Use Sound for original music.
- Keep raw clips silent and text free. Deliver English narration separately or in a second export as requested. For cinematic audio use original instrumental music and sync effects to visible contacts. Keep dialogue intelligible. For audio-only edits copy the video stream unchanged.
- Check encoded timing, contact frames and cuts. Correct visible issues and preserve previous versions. Report actual outputs, checks and remaining limitations.

## Visual reference sheet

Use [the saved animation reference sheet](references/style-reference.jpeg) as the visual guide for character proportions, turnarounds, expressions, wardrobe, cinematic framing and 2D characters in 3D environments.

## Character direction from the reference sheet

- Keep the head round and white with a bold consistent outline. Use clear oval eyes, separate brows and a small graphic mouth. Keep clothing flat with simple collars, buttons, suspenders or hats appropriate to the role.
- Establish front, three-quarter, profile and rear views for every recurring character. Redraw the face and clothing for each view. In profile show the near eye and a side-facing mouth. From behind hide facial features.
- Express curiosity, confusion, determination, surprise, anger and cleverness through coordinated brow, eye and mouth changes. Reserve exaggerated expressions for story beats. Maintain the same proportions and wardrobe across shots.
- Use thin flexible black arms and legs, small rounded hands and simple black feet. For walking, turn the head and torso toward the route before moving. Alternate planted feet and opposite arm swings. Bend the swing knee, transfer weight over the supporting foot and settle at stops. Keep feet fixed to the ground during stance.
- Stage cameras on the clear side of railings and foreground props. Check the entire movement path for obstruction. Use wide shots to establish geography, medium shots for gestures and close-ups for reactions or important objects. Preserve screen direction across cuts.
- Build detailed environments with perspective, layered architecture, motivated lighting and contact shadows. Keep the characters flat and unshaded. Use reflections only where the surface supports them.
- Review beginning, middle and end poses of each movement and the frames around cuts. Correct sliding feet, disconnected hands, sudden turns, overlapping faces, blocked silhouettes and drifting props before export. Check the encoded result and align narration and effects with visible actions.
- Carry these rules into each generation prompt with concrete character descriptions, camera placement and timed actions. Preserve the user's story, duration and chosen style.
