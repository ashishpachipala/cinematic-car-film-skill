# F1: The Movie — Shot-to-Shot Continuity and Sequential Cinematography

**Companion document 10 | Research and practical virtual filmmaking workflow | November 2026**

## 1. The principle: one event, many recordings

A scene is a continuous dramatic event; a shot is one uninterrupted camera view. A take is one recording of a shot. The finished film may join takes filmed minutes or months apart. Continuity does not mean every frame is identical: it means the changes in light, position, performance, perspective and time have an understandable cause.

This is the reason a film can cut from a wide view to a cockpit close-up and then to a garage reaction without making the audience feel that the world has reset. The editor changes what the audience sees while preserving what is happening.

This document separates **documented F1 production facts** (numbered sources) from **recommended filmmaking methods** (original examples and templates). The latter are applicable to original virtual racing commercials and AI-generated films; they are not a recovered F1 shot list or an exact reconstruction of its proprietary workflow.

## 2. How F1 actually assembled its shots

### 2.1 The sequence was planned before the individual shots

Editor Stephen Mirrione describes building racing sequences from available footage before the lead actors' on-track performances were available. Storyboards, temporary position labels and preliminary cuts established the narrative order. The team could then assess whether a missing perspective or performance was necessary. [1, 2]

Aerial cinematographer Phil Arntz also describes a process in which the director and cinematographer compared live aerial images with previsualized views, especially for Silverstone. [3]

**Lesson:** Do not create a collection of impressive clips and hope they form a scene. First specify the event, its order, the viewpoint changes and its emotional destination. Each shot then has a reason to exist.

### 2.2 Separate recording order from story order

A camera crew does not necessarily shoot A, B and C in their final order. Material can be grouped by available location, camera position, lighting or performance opportunity. Editing then restores story chronology. F1 filmed alongside actual Grand Prix events, so many filming opportunities were constrained by the real event. [2, 4]

Mirrione reports that Abu Dhabi material was captured across two shoots separated by about six months; he assembled and assessed footage during the final shoot to identify remaining story needs. [1]

**Lesson:** Keep a record of the fictional event state independent of the production date. A clip generated tomorrow can belong immediately after a clip created today if both refer to the same event state.

### 2.3 Match the image sources, not merely the camera brand

F1 combined its main Sony VENICE 2 photography with compact custom Sony cameras designed for car-mounted imagery. Sony describes compatibility between the smaller cameras' color rendering and the main camera's finishing workflow. The production also coordinated certain broadcast camera choices with its own photography. [4, 5, 6]

**Lesson:** Multi-camera footage can differ in angle, focal length and perspective, but should retain a compatible tonal response, believable motion, and the same fictional environment. Matching camera metadata alone does not guarantee matching appearance.

### 2.4 Real environments were an anchor

The production captured real circuits and had access to existing broadcast material. Framestore describes merging sources through tracking, animation and digital integration rather than treating every shot as an independent visual. [7]

For Monza, the VFX team integrated material originating at Silverstone with the intended Monza setting. The work involved environment replacement and reconciliation of wet surfaces, camera perspective and reflections. [8]

**Lesson:** A change in viewpoint is legitimate; an unexplained change in track architecture or weather is not. Build a shared world before making alternate views of it.

### 2.5 Match the small visual evidence

A VFX supervisor describes differences between race-day signage and later production photography: a missing sponsor sign could also mean a missing reflection on the car. The team corrected relevant elements in post. Broadcast motion rendition also required adaptation for cinematic integration. [9]

**Lesson:** Match reflections, background landmarks and motion appearance as well as the obvious objects. Those small details make separate clips feel connected.

### 2.6 Finish the sequence as a whole

British Cinematographer reports that Miranda and Kosinski spent four weeks grading with Stefan Sonnenfeld. Company 3 independently credits Sonnenfeld for the film's color. [10, 11]

**Lesson:** Grade the sequence, not just individual hero frames. Compare a shot to both its neighbors and to the intended scene reference.

## 3. The continuity system: what stays fixed and what can change

| Layer | Preserve across adjacent shots | Allow to change when justified |
|---|---|---|
| Story | Event order, objectives, cause and effect | New information, emotion, outcome |
| Characters | Identity, wardrobe, helmet, props | Expression, gaze, posture as action progresses |
| Vehicles | Design, livery, number, material and proportions | Position, orientation and reflections appropriate to viewpoint |
| World | Track layout, garage design, signage, crowds' overall placement | Visible region, parallax, background occlusion |
| Lighting | Time of day, light sources, weather, underlying palette | Shading caused by camera/subject movement or passing lights |
| Camera | Shared visual language and screen geography | Angle, framing, camera movement and focal length |
| Action | Position, direction, gesture and state at the cut | Natural forward progression |
| Image finish | Color management, texture, scene contrast family | Small exposure changes justified by viewpoint |
| Sound | Acoustic environment, ongoing action and voice identity | Perspective, emphasis, score and volume |

The most important distinction is between the **world coordinate system** (where lights and objects actually are) and the **camera coordinate system** (where they appear within a particular frame). A light source fixed on one side of a virtual garage will appear in different screen positions from different angles. Do not instruct every image to have a shadow on the same screen side. Instruct every image to share the same physical light source.

## 4. Build a scene bible before filming or generating

The following is a recommended production method, not a claim that F1 used these exact forms.

### 4.1 Establish a master reference

Create one approved wide image of the setting. Annotate a simple overhead map, the light locations, fixed architectural landmarks, and character/object locations. Then create dedicated references for the characters, wardrobe, car and materials. For a virtual project, include front, rear and side views where relevant. Avoid independently redesigning a subject for every shot.

### 4.2 Lock the sequence settings

Example for an original fictional APX-style team commercial (all values illustrative):

```yaml
sequence_id: NIGHT_01
world: fictional professional racing circuit and garage
story_time: continuous evening
weather: dry, clear
world_lighting:
  track: fixed overhead cool-neutral floodlights
  garage: fixed neutral overhead panels, subtle warm practicals
  ambient: deep blue evening sky
visual_look: restrained cinematic contrast, realistic highlights
aspect_ratio: '2.39:1'
frame_rate: 24
camera_family: consistent cinematic rendering
car: original black-and-copper single-seater, number 27
wardrobe: black racing suit with copper detailing
character: same approved fictional adult driver reference
sound: consistent race ambience, one commentator voice
prohibited_visual_changes:
  - new rain or wet asphalt
  - changed car number, livery, body proportions or helmet
  - unexplained daylight or lighting relocation
  - changing circuit architecture
  - duplicated characters or warped sponsor marks
```

These are creative choices, not documented settings from F1. If the sequence transitions from dusk to night, change the story-time field at the appropriate point and design the transition rather than allowing random light drift.

### 4.3 Track the continuity state for each cut

Maintain a table with these columns:

`shot_id | story_time | entry_state | exit_state | camera_view | light_reference | character_reference | world_reference | sound_bridge | version | approved`

Save a reference still from each accepted shot, especially around the intended edit point. The approved preceding shot becomes a source of truth for the next shot's *entry state*, alongside the scene bible. When changing camera angles, translate the previous shot's action into a different view; do not automatically reproduce its exact composition.

## 5. Lighting continuity, in depth

### 5.1 Keep the source consistent

For a dialogue scene, a large window or overhead practical may be the motivated source. For virtual night racing, the fixed track lights and surrounding structures motivate highlights. A reverse angle should still reflect the same physical environment. Use a top-down diagram or virtual scene layout to define their positions.

### 5.2 Maintain the light quality

Match the softness of shadows, ambient fill, contrast and highlight roll-off. A face lit by a broad soft panel should not become harshly side-lit in a reverse close-up unless the subject has moved or the narrative motivates the change.

### 5.3 Allow movement through light

Night racing is especially effective because illumination changes as the car moves through the environment. Miranda discussed the distinctive intermittent lighting effect at Las Vegas, contrasting with more distant stadium-style illumination elsewhere. [4, 12] This is a natural change in a stable environment, not a continuity error.

In a virtual scene, define a consistent pattern of fixtures and make changes in illumination correspond to movement through that world. Avoid unrelated brightness pumping between otherwise static shots.

### 5.4 Establish an exposure and color reference

A general professional workflow is to capture neutral reference charts when appropriate, log white balance and exposure choices, retain a reference still, and review dailies using a common viewing transform. In a generated project use a consistent approved master frame, compare frames with scopes, and avoid incompatible baked-in looks. Exact settings depend on the camera and environment; there is no universal F1 LUT.

## 6. Camera continuity: changing angle without changing the event

### 6.1 Establish the geography

Use a wide shot to explain the space when the viewer needs it. A medium shot can then identify the important subject, and a close-up can reveal the emotional response. In a virtual race, use recurring track landmarks and relative vehicle positions to help the audience orient itself.

### 6.2 Preserve screen direction where useful

The 180-degree rule is a conventional editing aid: choose an action axis and keep related views on a coherent side of it when screen direction matters. If the viewpoint crosses the axis, a neutral view, visible camera move or new establishing shot can reorient the audience. It is not an absolute rule, nor a claim about every cut in F1.

### 6.3 Match on action

If a character begins looking up in a medium shot, a close-up can continue that same movement. The cut should land at an appropriate phase of the action rather than replaying its beginning. Use overlapping action in recorded coverage, or explicit entry/exit pose descriptions in generated coverage.

### 6.4 Change the information at each cut

A new angle should reveal something: spatial context, performance, a detail, an observer's reaction or a consequence. Avoid sequences of near-identical compositions that make the subject jump slightly. A substantially different perspective, meaningful cutaway or deliberate camera move can help.

### 6.5 Match the motion texture

A different focal length changes the apparent motion of the surroundings. Keep motion blur and camera vibration believable for the viewpoint, and avoid digital interpolation that bends objects or causes identity drift. F1's VFX team specifically discussed adapting motion rendition across material from different sources. [9]

## 7. How to cut one scene into another

A cut inside one event should generally preserve time and action; a cut between scenes may deliberately change time or place. The new scene should still have internal consistency and the transition should explain the relationship.

- **Straight cut:** reveal the next event directly when its relation is clear.
- **Match cut:** connect similar shape, movement or composition across different scenes. This can be thematic rather than literal continuity.
- **J-cut:** begin the next scene's sound before its picture appears.
- **L-cut:** let the previous scene's sound continue into the next image.
- **Reaction cut:** show another character's response to the same event without resetting the event itself.
- **Establishing cut:** orient viewers to a new place or story time.

Example: inside a garage, the driver's eyes settle on a monitor; cut to what the driver sees, then to a reaction close-up. The monitor content, gaze direction, character costume and garage lighting must correspond. Later, a transition to an outdoor track can use the sound of the broadcast before the image changes. The outdoor lighting may legitimately differ from the indoor lighting.

## 8. Original 24-second virtual racing commercial: connected shot plan

The example is for a generated or animated commercial, not a real driving or stunt plan. Times are creative recommendations, not measured shots from F1.

| Time | Shot | Entry → exit state | Continuity into the next shot |
|---|---|---|---|
| 00–04 | S01: wide garage | Driver stands beside original number 27 car; turns toward monitor | Preserve wardrobe, monitor location and garage light map |
| 04–07 | S02: medium driver | Continues head turn; looks at monitor | Same gaze, body orientation and overhead highlights |
| 07–10 | S03: monitor detail | Broadcast graphic indicates the start of a fictional race | Screen content corresponds to driver eyeline; audio begins bridging |
| 10–13 | S04: race establishing view | Clear fictional circuit, number 27 visible | New location established; fixed night light map and livery |
| 13–16 | S05: virtual cockpit close-up | Same driver focused, natural environmental reflections | Consistent fictional event and light progression |
| 16–19 | S06: exterior tracking view | Same number 27 car and circuit architecture | Preserve vehicle identity and event order; don't replay earlier movement |
| 19–22 | S07: garage reaction | Team watches same broadcast event and responds | Same garage, monitor state and commentator audio |
| 22–24 | S08: brand end frame | Original team emblem emerges on dark field | Copper/black brand palette; race ambience resolves |

The shots are intentionally not all the same length. A wide view establishes information, a detail directs attention and a reaction provides emotion. Every cut has a narrative job. The sequence can use one original commentator voice, with no need for multiple speaking characters.

## 9. Applying the workflow to AI video generation

This is model-agnostic guidance for virtual filmmaking. Reference-image, first-frame and last-frame controls vary by product and model; use them only if the selected model actually supports them. A seed, prompt or reference frame cannot guarantee continuity.

### 9.1 Generate assets before generating clips

1. Approve one visual identity for every recurring subject and location.
2. Create reference boards with consistent geometry and materials.
3. Generate an animatic (still images plus temporary timings and sound).
4. Approve the sequence before spending effort on final clips.
5. Generate the most informative master shot first, then coverage and reactions.
6. Compare adjacent shots in the actual editing timeline.
7. Regenerate only the failing shot or repair a small local inconsistency where feasible.

### 9.2 Separate global instructions from shot-specific instructions

Use the same global specification in each prompt. Only change the shot-specific camera framing, action phase and local performance. Keep prompts precise rather than simply repeating adjectives such as 'cinematic' and '8K'.

**Global reference block (original example):**

```text
Original fictional racing film. Use the approved driver, helmet, car and circuit references. Preserve the number 27 black-and-copper livery, physical proportions, dry evening environment, fixed track floodlights and cinematic tonal response. Maintain believable reflections and object permanence. No weather changes, redesigns, morphing, duplicated subjects or unrelated camera movements.
```

**Shot 01 — approved master:**

```text
Wide garage view. The adult driver stands beside the approved number 27 car and turns their head toward the monitor. Use the approved garage layout and fixed overhead lighting. End with the driver looking toward the monitor, body still oriented beside the car.
```

**Shot 02 — new angle, same moment:**

```text
Medium close-up from the approved reverse-compatible camera position. Continue the head movement from the end of Shot 01. Match the driver's identity, suit, head angle, gaze destination and environment. Preserve the overhead light source in world space; highlights and background perspective must change naturally with the new viewpoint. Finish on a settled expression.
```

**Shot 03 — eyeline detail:**

```text
Insert of the monitor that the driver is looking at. Same garage and story moment. Display the approved fictional race graphic, consistent with the preceding gaze. Maintain the monitor's location, housing and surrounding practical lighting. No redesign, additional screens or unrelated graphics.
```

### 9.3 When to use the preceding clip's last frame

Use a last-frame reference when continuing the **same camera view** or extending a continuous move, if the model supports it. For a **new angle**, use an approved alternate-view reference showing the same world and state. Feeding the previous frame as a mandatory starting composition may prevent a clean camera change or introduce a morph. An ordinary hard cut between two stable views is often the better editorial choice.

### 9.4 Do not propagate defects

If a generated clip changes a car logo or face, do not use its faulty last frame to anchor every later clip. Return to the approved scene and subject references. Maintain a versioned ledger and mark only inspected clips as approved. Use the immediately preceding and following shots for comparison where available.

## 10. Post-production matching workflow

This is a recommended workflow for editors using software such as DaVinci Resolve, not a reproduction of F1's private grading node tree.

1. Conform the edit and keep the highest-quality original sources.
2. Verify source color-space metadata and normalize compatible sources correctly; do not blindly apply a log transform to display-referred AI footage.
3. Choose a scene anchor image and balance nearby shots against it.
4. Compare exposure and contrast using waveform scopes. Use RGB parade and vectorscope as supporting tools for neutral balance and hue; retain intentional colored illumination.
5. Match the car's recognizable colors, wardrobe and skin-tone appearance under equivalent lighting. Avoid flattening all variation.
6. Apply a shared creative look, while preserving motivated lighting changes.
7. Review motion, edges, reflections, text and object stability. Use appropriate local corrections only where necessary; major geometry errors normally require replacement.
8. Place continuous environmental audio across cuts, then add appropriate perspective changes and deliberate music cues. Avoid restarting ambience with every clip.
9. Review the full scene at normal speed, then inspect the cuts frame by frame. Check the final output again after encoding.

## 11. Acceptance checklist and regeneration loop

Compare the last usable frames of A with the first usable frames of B, plus the wider story context. For a different camera angle, evaluate the same underlying physical state, not pixel-for-pixel similarity.

| Test | Pass condition |
|---|---|
| Identity | The same characters, costume and car are recognizable |
| Geometry | Body proportions, architecture, vehicle shape and props remain stable |
| Geography | The relative positions and screen directions make sense |
| Lighting | Changes are explained by physical sources, time or viewpoint |
| Action | A's exit and B's entry form a plausible progression |
| Color | Contrast, palette and material appearance belong to one sequence |
| Motion | No unexplained freeze, restart, warped movement or jitter |
| Sound | Ambience, commentator and relevant action remain connected |
| Story | Every cut contributes information or emotion |

**Approval rule:** any major identity, geometry, lighting or event-state error requires a fix before a clip becomes the reference for downstream shots. A visually attractive shot that contradicts the sequence is not an approved shot.

```text
Approved scene bible + storyboard
          ↓
Create and approve reference frames
          ↓
Generate or edit shot A and shot B
          ↓
Compare the cut against world state and story continuity
          ↓
If failed: identify cause → repair or regenerate affected shot
          ↓
If passed: lock approved version → continue
          ↓
Assemble full sequence → color match → sound bridge → final QC
```

Keep the approved master reference fixed unless a deliberate design change is authorized. There is no guarantee that a particular model can resolve all inconsistencies; an unfixable clip should be replaced or omitted rather than hidden behind a continuity claim.

## 12. What makes the cuts feel cinematic?

The strongest version of the sequence is not necessarily the one with the most camera angles. It is the one in which each viewpoint carries new dramatic information while the viewer retains a coherent sense of the world. Preserve the environment, match the action, allow motivated changes in perspective, then shape the rhythm around the story. F1's combination of early editorial planning, compatible capture systems and extensive VFX integration shows why continuity is a production-wide responsibility, not a final filter.

## 13. Research sources

The following sources are published interviews, production accounts or specialist case studies. Accessed November 2026. No extended quotations are reproduced.

1. MovieMaker, Amber Dowling, *How Stephen Mirrione Built F1's Racing Scenes Before the Acting Performances Existed* (March 2, 2026): https://www.moviemaker.com/f1-editor-stephen-mirrione/ — editor interview; preliminary cutting and Abu Dhabi production.
2. Post Magazine, *F1 The Movie: Editor Stephen Mirrione, ACE*: https://www.postmagazine.com/press-center/cameras/2025/f1-the-movie-editor-stephen-mirrione-ace/ — editorial and mixed-source production workflow.
3. Motion Picture Association, The Credits, interview with aerial cinematographer Phil Arntz (July 2025): https://www.motionpictures.org/2025/07/eye-in-the-sky-how-f1-aerial-cinematographer-phil-arntz-delivered-cinemas-most-heart-pounding-racing-sequences/ — previs and on-set comparison.
4. American Society of Cinematographers, *On the Fast Track for F1: The Movie*: https://theasc.com/article/f1-the-movie-cinematography/ — camera coordination, available light and remote image control. Accessible search extracts were used; a direct opening of an alternate article URL was blocked.
5. Sony Cine, *Go Behind the Scenes of F1 the Movie*: https://sony-cinematography.com/go-behind-the-scenes-of-f1-the-movie/ — camera system and color compatibility.
6. Formula 1, *How the F1 movie filmed its thrilling car sequences*: https://www.formula1.com/en/latest/article/how-the-apple-original-films-f1-movie-filmed-car-sequences.2le7vDxZDbdeZdGyhfGLHZ — production context and on-set monitoring.
7. Framestore, *F1*: https://framestore.com/work/f1 — primary VFX case study on integrating visual sources and camera motion.
8. befores & afters, *Breaking down a scene from F1: Monza* (February 10, 2026): https://beforesandafters.com/2026/02/10/breaking-down-a-scene-from-f1-monza/ — environment replacement, wet-track effects and shot matching.
9. VFX Voice, Trevor Hogg, *Framestore Climbs Behind the Wheel for F1: The Movie*: https://vfxvoice.com/framestore-climbs-behind-the-wheel-for-f1-the-movie/ — signage, reflections, tracking and motion treatment.
10. British Cinematographer, *Claudio Miranda ASC ACC / F1: The Movie*: https://britishcinematographer.co.uk/claudio-miranda-asc-acc-f1-the-movie/ — lighting and grading collaboration.
11. Company 3, *F1*: https://www.company3.com/videos/f1/ — official colorist credit.
12. Film and Digital Times, interview with Claudio Miranda, Dan Ming and Sony (July 2025): https://www.fdtimes.com/2025/07/07/f1/ — camera and lighting discussion.

**Limitations:** The research is based on published accounts and accessible search extracts, not a direct frame-by-frame audit of the entire movie, its original editing project, script supervisor logs, lighting plots, camera reports or grading files. Exact private settings, exact shot order, and undocumented procedures have not been invented. The original scene bible, virtual sequence, prompts, grading workflow and acceptance checklist are recommendations, not official F1 production documents.
