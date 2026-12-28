# Rendering and sound

Use a fresh working directory for each version. Run scripts by their absolute paths from that directory. Install the packages listed in scripts/requirements.txt in a project environment. FFmpeg and FFprobe must be on PATH. The sample renderer needs a desktop OpenGL 3.3 context. Input recordings are supplied separately.

For local production, adapt the existing aquarium renderer to the selected story. Composite unlit character cels with correct depth. Keep the user’s selected story, duration and format.

## Aquarium example

Run python aquarium.py to inspect preview.jpg. Run python aquarium.py render for six ten-second MP4s, or python aquarium.py render 0 for only the first clip. Indices are zero based. This writes fixed filenames, so keep older versions elsewhere. The sample uses references/aquarium-narration.txt for the narrator script.

For other stories, copy aquarium.py and cels.py together into the new project. Replace the cast, action curves, camera cuts, scene functions and prop models. Update the frame count, clip ranges, projection, buffers, preview sampling and FFmpeg dimensions for the selected format. Keep a single continuous clock across clips. Each shot should advance the plot. Validate the most demanding contact before rendering the full film.

Keep material 5 unlit. The cel pass draws graphic poses into RGBA textures. Shadow and mirrored passes allow the set to react to them. Depth-test occlusion. Allocate additional portrait textures for more than two distinct simultaneous cels. For the 3D world use material 1 for wood, 2 for waves, 4 for glossy surfaces, 6 for glass, 8 for masonry and 9 for porous flakes. Adapt shader coordinates, time gates and the light frustum to the new scene.

## Assembly

Use python assemble.py silent.mp4 movie1.mp4 movie2.mp4 movie3.mp4 movie4.mp4 movie5.mp4 movie6.mp4 with local matching clips in story order. Add --audio narration.wav for a narrated copy with a new filename. For an audio revision, run python assemble.py scored.mp4 existing.mp4 --audio Mix.wav. The script verifies single-input picture stream identity and refuses overwrites.

## Optional cinematic soundtrack

Create or obtain authorized dry audio. Use one consistent narrator. Record approximately 20 to 25 words per ten seconds, align each reveal with picture and measure the actual recording before locking pauses. Keep the characters silent. For original scoring use the available Sound tool unless the project specifies a different method. Leave space in the speech band. Time emotional changes to discoveries and keep the last words audible.

Prepare 48 kHz signed 16-bit PCM WAVs in the fresh working directory. Use mono narration.wav matching picture duration and stereo music.wav at least as long. Copy references/cues.json and adapt it. Each event names a local stereo effect basename k without extension. The example uses waves, rod, splash and net. Use [] for no effects. Set start in seconds, level in peak 10 ms RMS dBFS, rate in percent, pan from -1 to 1, and optional source offset, output length, attack and fade in seconds. Measure source lead-in and align the audible transient to contact after rate changes. Validate all starts and offsets are in bounds. Trim music and fade it at the end before mixing.

Run python mix.py to create Score.wav, Effects.wav, Music-and-Effects.wav and Mix.wav with narration-driven ducking. Listen to the encoded output on headphones and a small speaker when available. Inspect true peak and integrated loudness. Lower gain if peaks approach clipping. Verify the first and last syllables, frame count, duration, contact poses, waterline reflections, facial readability and cut continuity. Keep media, private links, tokens and continuation files out of the skill.
