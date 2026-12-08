#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula.

Writes the complete, studio-ready animation formula to /output/entry.txt
(falling back to ./output/entry.txt when /output is not writable).
"""
# SPDX-License-Identifier: MIT
from pathlib import Path

TITLE = "Scene-Locked: The Milo Animation Formula"
VERSION = "1.0.0"

ENTRY = r"""SCENE-LOCKED: THE MILO ANIMATION FORMULA
A repeatable prompt, workflow, toolchain and QC system for one short film:
"Milo, the Orange Cat and the Rain Lantern"
Rainy street -> lantern glow. Same cat, same lantern, same look, same sound
in every scene, every generation, every reroll.

====================================================================
0. THE ONE RULE
====================================================================
Never describe Milo from scratch in a scene prompt. Every generation is:

  [MASTER LOCK - pasted verbatim, never edited]
+ [SCENE DELTA - only what changes in this scene]
+ [CAMERA - one move only]
+ [LIGHT STATE - one of the three locked states below]
+ [NEGATIVE LOCK - pasted verbatim, never edited]

If a frame breaks a lock, it is not "close enough". It is rejected and
rerolled. Continuity is the product; novelty lives only in the delta.

Film spec (locked): 16:9, 1920x1080 delivery, 24 fps, 75 seconds,
8 scenes, no dialogue, one character, one prop, one street, one alley,
one emotional turn: cold rain -> warm light.

====================================================================
1. CHARACTER LOCK - MILO (paste verbatim in every prompt)
====================================================================
"Milo, a small round orange tabby cat, short plush fur in warm orange
#E8893B, cream muzzle, cream chest bib and four cream paws, exactly
three darker orange stripes across the forehead, faint tabby stripes
on the tail ending in a cream tail tip, large round amber-green eyes,
small pink nose, long white whiskers, one tiny nick in the left ear,
wearing a faded teal-blue collar #1F6F78 with one small round brass
bell, chubby cheeks, short legs, expressive ears, stylized 3D animated
film character, soft painterly fur texture, gentle subsurface glow on
the ears, no clothes, no hat, no other accessories"

Design invariants (QC fails the frame if any one is wrong):
- Orange #E8893B body, cream #F6E3C5 muzzle / bib / paws / tail tip
- Exactly 3 forehead stripes; nick in the LEFT ear, never the right
- Amber-green eyes, pink nose, white whiskers
- Teal-blue collar #1F6F78 + exactly ONE round brass bell
- Round/chubby proportions in every shot; Milo never becomes sleek,
  realistic, long-haired, grey, black, white, or a kitten with
  different markings

Reference pack to build before Scene 1 (do not skip):
1) Front / side / back turnaround on neutral grey, same collar and bell
2) Expression sheet: curious, wet-and-miserable, startled, joyful, sleepy
3) Scale sheet: Milo beside the lantern (lantern = Milo's head height)
4) One approved "hero frame" from Scene 8; every later scene is graded
   and prompted to match this frame, not the other way round
Feed 2-4 of these as character references on every generation, at the
tool's high reference-strength setting, and reuse the same seed family.

====================================================================
2. PROP LOCK - THE RAIN LANTERN (paste verbatim)
====================================================================
"one small round paper rain lantern, warm amber #FFB84D, ribbed paper
shade with a simple painted white crescent moon, dark wooden top and
bottom caps, short red tassel underneath, soft candle-like inner glow,
slightly wet paper sheen, no text, no letters, no other symbols"

Lantern invariants: round (never square/cylindrical), amber, white
crescent only, wooden caps, red tassel, glow always warm #FFD98A.
It is the only warm light source in the film until Scene 7.

====================================================================
3. LOOK LOCK - WORLD, PALETTE, LIGHT
====================================================================
World lock (paste verbatim):
"quiet old rainy street at dusk, wet cobblestones with mirror puddles,
shuttered shopfronts, canvas awnings dripping rain, soft mist, falling
rain streaks lit from behind, deep teal and slate-blue palette,
painterly stylized 3D animation, cinematic soft lighting, shallow
depth of field, gentle film grain, no people, no cars, no readable
signs or text"

Palette (locked hex, use in grade and in prompts):
  Deep teal night   #16323F    Rain blue-grey  #2E5A6B
  Wet stone         #3A4A52    Milo orange     #E8893B
  Cream             #F6E3C5    Lantern amber   #FFB84D
  Lantern glow      #FFD98A    Collar teal     #1F6F78

Three light states only - name one per scene, never invent a fourth:
  L1 COLD RAIN   : blue-teal ambient, no warm source, low contrast
  L2 FIRST GLOW  : L1 plus one small amber pool/reflection from lantern
  L3 LANTERN GLOW: warm amber key on Milo, teal shadows, rain backlit gold
The film is L1 -> L2 -> L3 and never goes backwards after Scene 6.

Camera lock: 35mm feel for wides, 50mm feel for Milo close-ups,
eye-level with Milo (camera height = cat height), slow moves only,
no whip pans, no drone shots, no Dutch angle, no handheld shake.

====================================================================
4. SOUND LOCK
====================================================================
- No dialogue, no narration, no lyrics. Story is told in picture + sound.
- Rain bed throughout: soft rooftop/street rain, stereo, constant level;
  it thins (never stops) in Scenes 7-8 as the glow takes over.
- Milo's bell: one tiny brass tick on head turns and steps; never a
  jingle-bell rhythm, never louder than the rain.
- Lantern motif: three soft music-box / felt-piano notes, E - G - A.
  Heard faintly (one note) in Scene 3, two notes in Scene 5, full
  motif in Scenes 6, 7 and 8. Same recording/sample every time.
- Milo vocalises once only: a small soft "mrrp" in Scene 6 when his
  nose touches the lantern. No meowing anywhere else.
- Mix target: -16 LUFS integrated, rain bed about -24 LUFS under the
  motif, bell peaks below the motif, 1.5 s of rain-only tail at the end.
- Forbidden: thunder cracks, traffic, voices, pop songs, cartoon boings.

====================================================================
5. NEGATIVE LOCK (paste verbatim in every prompt)
====================================================================
"no people, no humans, no other animals, no second cat, no dogs,
no cars, no text, no letters, no logos, no watermark, no realistic
photography, no horror, no deformed paws, no extra legs, no extra
tails, no collar colour change, no extra bells, no square lantern,
no daylight, no sunshine, no snow, no indoor room"

====================================================================
6. MASTER PROMPT TEMPLATE (copy, fill the brackets, change nothing else)
====================================================================
[CHARACTER LOCK] + ", " + [PROP LOCK if lantern is in frame] + ", " +
[WORLD LOCK] + ". Scene: [one sentence of action, present tense].
Camera: [one move: static / slow push-in / slow tracking left-to-right /
slow tilt down]. Light state: [L1 COLD RAIN / L2 FIRST GLOW /
L3 LANTERN GLOW]. Mood: [one word]. Stylized 3D animated short film,
16:9, 24 fps, painterly, cinematic. Negative: [NEGATIVE LOCK]."

Worked example (Scene 3, ready to paste as-is):
"Milo, a small round orange tabby cat, short plush fur in warm orange
#E8893B, cream muzzle, cream chest bib and four cream paws, exactly
three darker orange stripes across the forehead, faint tabby stripes
on the tail ending in a cream tail tip, large round amber-green eyes,
small pink nose, long white whiskers, one tiny nick in the left ear,
wearing a faded teal-blue collar #1F6F78 with one small round brass
bell, chubby cheeks, short legs, expressive ears, stylized 3D animated
film character, soft painterly fur texture, gentle subsurface glow on
the ears, no clothes, no hat, no other accessories, quiet old rainy
street at dusk, wet cobblestones with mirror puddles, shuttered
shopfronts, canvas awnings dripping rain, soft mist, falling rain
streaks lit from behind, deep teal and slate-blue palette, painterly
stylized 3D animation, cinematic soft lighting, shallow depth of
field, gentle film grain, no people, no cars, no readable signs or
text. Scene: Milo stops at a puddle and stares at a warm amber lantern
reflection rippling in the water, ears pricked, one cream paw raised.
Camera: slow push-in at cat height. Light state: L2 FIRST GLOW.
Mood: wonder. Stylized 3D animated short film, 16:9, 24 fps,
painterly, cinematic. Negative: no people, no humans, no other
animals, no second cat, no dogs, no cars, no text, no letters,
no logos, no watermark, no realistic photography, no horror, no
deformed paws, no extra legs, no extra tails, no collar colour
change, no extra bells, no square lantern, no daylight, no sunshine,
no snow, no indoor room."

====================================================================
7. SCENE-BY-SCENE FORMULA (75 seconds, 8 scenes)
====================================================================
Continuity rule: the last frame of each scene is the reference/start
frame of the next. Screen direction is locked: Milo travels
left -> right until Scene 6, then settles centre frame.

SCENE 1 - RAINY STREET (0:00-0:08, wide, L1 COLD RAIN)
Delta: empty wet cobblestone street at dusk, awnings dripping, mist,
  one shuttered shopfront with a dark window; no Milo for 3 seconds,
  then tiny Milo enters frame-left under an awning, shakes rain off.
Camera: static wide, cat-height. Audio: rain bed fades in, one distant
  bell tick. Out: Milo looks right, toward darkness. Cut on the look.

SCENE 2 - WET AND MISERABLE (0:08-0:16, medium close-up, L1)
Delta: Milo sits under a dripping canvas awning, fur damp and slightly
  darker, ears low, a drip lands on his nose; he sneezes once, bell
  ticks, then his ears prick toward something off-screen right.
Camera: slow push-in. Audio: drips, sneeze, bell. Out: ears up, gaze
  locked right - the audience follows his eyeline into Scene 3.

SCENE 3 - THE REFLECTION (0:16-0:26, close, L2 FIRST GLOW)
Delta: Milo steps to a mirror puddle; a warm amber lantern reflection
  (white crescent visible, rippling) glows in the water though no
  lantern is in frame; one cream paw hovers over the reflection.
Camera: slow tilt down from Milo's face to the puddle, then hold.
Audio: rain, first single motif note (E), soft paw splash.
Out: reflection ripples outward; match-cut the ripple to Scene 4.

SCENE 4 - FOLLOW THE PAWPRINTS (0:26-0:36, tracking, L2)
Delta: Milo trots left-to-right along the wet street following a trail
  of faint glowing amber pawprints on the cobblestones, tail up,
  passing shuttered shopfronts and dripping awnings.
Camera: slow tracking left-to-right at cat height, Milo centre frame.
Audio: soft paw pads on wet stone, bell ticks in step, rain.
Out: pawprints turn into a narrow alley; Milo slows at its mouth.

SCENE 5 - THE ALLEY (0:36-0:46, medium wide, L2, darkest scene)
Delta: narrow teal alley, stacked crates, one hanging canvas flap;
  the amber glow pulses gently from behind the crates; Milo creeps
  forward, body low, whiskers forward, then freezes as the glow grows.
Camera: very slow push-in. Audio: rain muffled, two motif notes
  (E - G), Milo's breath. Out: glow spills across Milo's face.

SCENE 6 - NOSE TO LANTERN (0:46-0:56, close-up, L2 -> L3)
Delta: the round amber rain lantern sits on a crate, white crescent,
  red tassel swaying; Milo rises on hind legs, cream paws on the crate
  edge, and touches his pink nose to the warm paper; the glow blooms.
Camera: static close-up, shallow depth of field. Audio: full motif
  (E - G - A), Milo's single soft "mrrp", rain softens.
Out: hold on Milo's amber-lit face, eyes closing in contentment.

SCENE 7 - RAIN TURNS GOLD (0:56-1:06, medium wide, L3 LANTERN GLOW)
Delta: Milo sits beside the lantern, dry under its glow; falling rain
  around them is backlit gold while the street beyond stays teal;
  steam/mist curls gently; Milo curls his tail around his cream paws.
Camera: slow arc/pan right, revealing more of the glowing street.
Audio: full motif with soft felt-piano harmony, rain thinned.
Out: Milo looks up at the lantern, then settles, eyes half closed.

SCENE 8 - LANTERN GLOW (1:06-1:15, hero wide, L3, final frame)
Delta: wide shot echoing Scene 1's framing, but now Milo sleeps curled
  beside the glowing round lantern centre frame, warm amber pool on
  wet cobblestones, teal rainy street around them, gold rain streaks.
Camera: static wide, then imperceptibly slow push-in; fade to warm
  amber-black over the last 1.5 seconds. Audio: motif resolves on A,
  rain-only tail, end. This frame is the poster / hero frame.

====================================================================
8. WORKFLOW (hand this to any model or studio, in this order)
====================================================================
STEP 1  LOCK PACK: generate turnaround, expressions, scale sheet and
        hero frame (Section 1). Approve them once. Freeze the files.
STEP 2  STYLE FRAMES: one still per scene (8 stills) using the master
        template. Approve all 8 as stills before any motion exists.
STEP 3  ANIMATIC: cut the 8 stills to the timings in Section 7 with
        the rain bed + motif. If it does not read silently, fix the
        stills - never fix story problems in the video stage.
STEP 4  IMAGE-TO-VIDEO: animate each approved still as a 5-10 s clip
        (first frame = approved still; last frame feeds the next scene).
        One camera move per clip, exactly as scripted. Reroll the clip,
        never the still, when motion breaks a lock.
STEP 5  EDIT: assemble in scene order, cut on looks/ripples/bell ticks
        as scripted, no extra transitions except the final fade.
STEP 6  SOUND: lay rain bed first, then motif, then bell, then the
        single "mrrp"; mix to the Section 4 targets.
STEP 7  GRADE: one LUT for the whole film built from the palette hexes;
        check L1/L2/L3 progression; Milo's orange must read #E8893B
        in all three states.
STEP 8  QC GATE: run Section 10. Any FAIL = reroll that scene only,
        using the same locks and a new seed. Ship only on 8/8 PASS.

====================================================================
9. TOOLCHAIN + SETTINGS (tool-agnostic, with a concrete example stack)
====================================================================
Any stack works if it supports character references + image-to-video.
Example: stills in an image model with character/reference images
(e.g. Flux / Midjourney character reference), motion in an
image-to-video model (e.g. Runway / Kling / Luma), edit + grade in
DaVinci Resolve or Premiere, sound in any DAW with a rain recording
and a music-box/felt-piano sample.

Locked settings (map to your tool's equivalents):
- Aspect ratio 16:9; stills at least 1920x1080; video 24 fps
- Character reference strength: high (top third of the slider)
- Style reference: the approved hero frame, medium-high strength
- Prompt adherence / CFG: medium-high; creativity/variation: low
- Motion strength: low-medium (rain and ears move, Milo stays solid)
- Camera control: only the scripted move, slowest speed setting
- Duration per clip: scene length + 2 s handles, trimmed in edit
- Seed strategy: one seed family for all scenes; change seed only to
  reroll a failed scene, and log scene / seed / verdict for every take
- Upscale only after QC PASS; never upscale a failed lock into a keeper
- Export: H.264 master 1920x1080 24 fps + the 8 approved stills +
  lock pack, archived together so the film can be extended later

Take log (keep one line per generation):
  scene | tool | seed | references used | light state | PASS/FAIL | note

====================================================================
10. QC CHECKLIST (all must pass, per scene)
====================================================================
[ ] Milo: orange #E8893B, cream muzzle/bib/paws/tail tip, 3 forehead
    stripes, nick in LEFT ear, amber-green eyes, pink nose
[ ] Collar teal #1F6F78 with exactly one round brass bell; no clothes
[ ] Lantern (if present): round, amber, white crescent only, wooden
    caps, red tassel, warm #FFD98A glow; no text or extra symbols
[ ] Light state matches the script (L1/L2/L3) and never goes backwards
[ ] Screen direction left -> right until Scene 6; eyelines match cuts
[ ] Rain falls downward, streaks backlit; puddles reflect the scene
[ ] No people, animals, cars, text, logos, watermarks, extra limbs
[ ] Camera: one slow scripted move, cat-height, no shake/whip/drone
[ ] Sound: rain bed constant, motif notes in order, bell subtle,
    "mrrp" only in Scene 6, no dialogue
[ ] First/last frames chain cleanly into neighbouring scenes

====================================================================
11. FAILURE MODES AND THE ONE-LINE FIX
====================================================================
Cat drifts (colour/stripes/collar) -> raise character-reference
  strength, re-paste the character lock, reroll; do not edit the lock.
Lantern changes shape/symbol -> re-paste prop lock, add "round paper
  lantern" first in the delta, reroll the still before any video.
Scene too bright/daylike -> restate "dusk, L1 COLD RAIN, deep teal
  #16323F" and remove any warm words from the delta.
Motion melts paws/face -> lower motion strength, shorten the clip,
  keep the approved still as first frame, reroll video only.
Rain looks like snow/sparks -> add "long vertical rain streaks,
  wet cobblestones, mirror puddles" to the delta.
Two cats / extra animals -> negative lock already forbids it; reroll
  with a new seed and log the failure - never paint it out and ship.

THE FORMULA IN ONE LINE:
Freeze Milo, freeze the lantern, freeze the palette and the motif;
paste the locks verbatim, change only the scene delta, animate the
approved stills, and let cold rain become lantern glow exactly once.
"""


def main() -> None:
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY, encoding="utf-8")
    except OSError:
        out = Path("output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {out} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
