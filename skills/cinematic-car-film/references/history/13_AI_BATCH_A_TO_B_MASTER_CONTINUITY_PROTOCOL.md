# AI FILMMAKING: BATCH A → B → C MASTER CONTINUITY PROTOCOL

**Purpose:** Continue an already approved, beautiful AI-generated video without losing its environment, lighting, camera movement, identity or visual quality. This is an execution specification for a filmmaking agent, not a request to regenerate Batch A.

**Research date:** 29 November 2026. **Status:** research-backed workflow proposal, not an experimentally validated guarantee. The example is fictional and no video generation has been performed. The sources at the end distinguish published methods, vendor features and proposed production controls.

## 1. Executive rule: inherit the actual result, not the idea

Batch A is the authoritative visual evidence for the shot. Its prompt is only a record of intentions. If the prompt said “warm studio lighting” but the actual accepted output has cool overhead light and a warm rear rim, B must inherit the accepted visual arrangement, not reinterpret the original words. If a discrepancy is unacceptable, fix A only with explicit permission; otherwise reconcile the description to its observed output.

A fresh text-to-video request with identical text is an independent synthesis. It is not equivalent to a continuation. A single last frame supplies appearance and pose at one instant, but not their rate of change, the hidden geometry, earlier events or persistent environment identity. A two-second visual tail supplies more evidence about motion, yet still cannot encode every previously visible feature. Use the immutable master references AND the most recent approved temporal context, to the extent supported by the actual model interface. Never confuse an agent remembering a conversation with the video model receiving visual conditioning.

**Required relationship:** B = continuation of A's accepted state + next planned action, with persistent anchors and constrained generation settings. C = continuation of accepted B + A's original anchors + next action. Do not create A again merely because B failed. Do not ask the model to repeat A. Do not overwrite A. Do not advance to C until B passes validation.

## 2. Deep research: why A is brilliant but B breaks

### 2.1 Independent sampling and ambiguous conditioning

A prompt describes a distribution of possible videos, not a scene file. Two generations can follow the same text while choosing different geometry, materials, shadows or timing. Identical seeds, when available, may aid reproducibility with the same configuration but do not make different prompts or inputs continuations; reproducibility can also depend on provider implementation and version. Video encoders and image conditioning may not preserve every pixel of supplied assets. A model can create a beautiful B that is wrong for A.

### 2.2 Exposure bias and cumulative errors

Self Forcing (NeurIPS 2025) studies the mismatch between conditioning on clean training history and imperfect self-generated history at inference. Training on its own rollouts addresses this mismatch [1]. The authors' project page still reports degradation when extrapolating beyond the training duration [2]. For production, the implication is to avoid treating every generated frame as trustworthy and validate before feeding it back. This is an inference for an external production workflow, not a claim that a hosted video service exposes Self Forcing controls.

### 2.3 Local context versus persistent memory

StreamingT2V uses short-term conditioning and longer-term appearance preservation to support video continuation [3]. FreeNoise studies noise rescheduling and temporal attention to maintain content consistency beyond the normal generation duration [4]. These are model-level techniques; do not pretend a text prompt implements their architecture. Relax Forcing and LongLive-RAG are preprints exploring structured context and retrieval of nonlocal history [5,6]. They support the design intuition of keeping both a recent motion tail and stable original references, but do not prove that this exact production workflow achieves their results on commercial services.

### 2.4 A looks good locally but is difficult to continue

A may end with an occluded subject, severe motion blur, an abrupt freeze, a fade to black, or an accidental last-frame artifact. Its middle may be excellent, but its endpoint is a weak anchor. A can also contain a subtle persistent error that B exaggerates. The proper response is a handover audit, not blindly accepting the last frame. If the visible ending of A is approved but cannot be extended reliably, try the complete source video or preceding valid context; if none works, ask before trimming or replacing any approved frame.

### 2.5 The temporal boundary is not just an image boundary

A single image has position, but not explicit velocity or acceleration. A continuation must infer how the camera and subjects were moving. Example: the camera was smoothly sliding left-to-right when A ended. B starts from a visually similar image but remains stationary for half a second. The still frame matches, yet the audience sees a restart. Use video conditioning where possible, infer the motion from recent frames, and validate the boundary in real time, not just in a contact sheet.

### 2.6 Post-production can create a failure independent of the model

Different frame rates, transfer functions, HDR/SDR tags, range, sharpening, crop, stabilization or encoding can create a seam even when generated content matches. Concatenation can duplicate a boundary frame, skip frames or introduce a sound gap. Diagnose content problems separately from assembly problems.

## 3. Failure-mode matrix — diagnose before retrying

| Symptom in B | Likely cause / possible cause | First corrective action | Hard reject? |
|---|---|---|---|
| Entire location changes | Fresh prompt, missing location anchor | Reattach A and same master environment assets | Yes |
| Wall/door moves or new object appears | Spatial layout is underconstrained | Use wider reference and landmark map | Yes if unexplained |
| Object disappears when occluded then reappears differently | Lost long-term identity | Provide clear original asset and recent video | Yes |
| Face or outfit changes | Identity re-sampled or conflicting reference | Use approved identity reference, simplify prompt | Yes |
| Logo changes or spelling mutates | Weak text/texture persistence | Lock product plate; composite tracked logo in post if appropriate | Yes |
| Product changes size or shape | Geometry drift, ambiguous perspective | Compare invariant proportions and depth reference | Yes |
| Color temperature jumps | Fresh lighting interpretation or color-space mismatch | Match actual A; inspect tags and grade | Yes if visible |
| Shadow points elsewhere | New source direction or invented light | Reattach lighting reference; reject if geometrically wrong | Yes |
| Reflections jump | Geometry/lighting/viewpoint mismatch | Check reference layout and camera path | Yes if visible |
| Camera pauses at seam | Last-frame-only motion ambiguity | Use source video/tail; preserve velocity | Yes |
| Sudden zoom or focal-length shift | Conflicting camera description | Preserve movement and lens appearance; reject cut | Yes |
| Parallax reverses | Inconsistent camera path or scene reconstruction | Check landmark tracks at different depths | Yes |
| Background slides like a flat card | Poor spatial inference | Use scene plate or controlled 3D render if available | Yes |
| Pose snaps | Inconsistent animation phase | Use a motion-bearing reference; continue actual pose | Yes |
| An already completed action repeats | Prompt restarts the scene | Mark completed actions; prompt only the next delta | Yes |
| Action skips an intermediate step | Overspecified beat or short duration | Reduce requested action; validate order | Yes |
| Texture gets progressively waxy/noisy | Repeated generation or compression drift | Re-anchor to original reference and original-quality exports | Depends on visibility |
| Frame flicker or exposure pumping | Temporal instability | Reject affected segment; simpler motion/shorter extension | Yes if visible |
| First frame matches but next frame warps | First-frame constraint without temporal consistency | Inspect first second and condition with video | Yes |
| Film ends/fades before continuation | Prompt closure bias | Request no fade/ending, leave motion ongoing | Yes if it interrupts shot |
| Seam briefly freezes | Duplicate anchor frame or repeated context | Inspect timestamp alignment; remove true duplicate only | Yes until repaired |
| Audio resets | Independently generated sound bed | Assemble continuous ambience in master audio timeline | Yes until repaired |
| Framing shifts after export | Aspect ratio/crop/stabilization changed | Use a single approved delivery raster | Yes until repaired |
| B looks good, C gets worse | Chaining imperfect outputs only | Return to last approved checkpoint and retain A anchors | Yes if drift visible |
| Nothing improves despite prompt edits | Model limitation or unsupported conditioning | Change supported mode, shorten extension, or use controlled workflow | Block release |

These are diagnostic hypotheses, not guaranteed diagnoses. Test the simplest likely cause first. Do not regenerate multiple times with unexplained identical requests. Log actual evidence for every rejection.

## 4. What the AI must do AFTER A already exists

### Gate A0 — preserve the original

1. Copy or retain the approved A asset losslessly (the exact original file, not a screen recording or re-encoded download). Store its asset identifier, filename, source model, actual duration, frame timestamps, resolution, aspect ratio, audio properties and hash if files are accessible.
2. Mark A `APPROVED_LOCKED`; do not replace, upscale, stabilize or grade it without authorization. Keep the generation prompt, reference assets and settings if recoverable; mark unknown fields as unknown rather than inventing them.
3. Inspect the entire video and its ending. The user has approved the clip; the continuation audit is a separate assessment of how extendable the boundary is.
4. Select the latest clean visible anchor and document whether it is the true last displayed frame. If it is earlier, the agent must not silently discard the intervening approved footage. First attempt a native extension of the full source. If cutting is needed, propose an exact edit and obtain permission.

### Gate A1 — create a canonical reference bundle

Store immutable anchors independent of B or C. Prefer original approved production assets, with stills extracted from A confirming the actual look. If original references are missing, select unobstructed representative frames from A. Do not generate new look references that contradict A.

```
shot_S001/
  master/
    A_APPROVED_ORIGINAL.mp4
    source_settings.json
    original_prompt.txt
    environment_wide.png
    environment_landmarks.json
    subject_identity.png
    product_detail.png
    lighting_reference.png
    look_reference.png
    locked_scene.json
  batches/
    A/
      handover.json
      recent_tail.mp4
      last_frame.png
      contact_sheet.png
    B/
      request.json
      candidates/
      qc_reports/
      approved/             # only after gate passes
      handover.json
    C/
  edit/
    timeline.json
    continuous_ambience.wav
    final_master.mp4
```

Choose references that serve distinct roles; a dozen nearly identical reference images can crowd out the most useful ones or exceed model limits. Respect the provider's allowed input types and maximum references. Retain all master assets locally even if a given generation can accept only a few. Use reference images in their original aspect and color representation whenever supported. If background details are not visible in A, label them unknown; do not assume that the AI has recovered a 3D environment from one frame.

### Gate A2 — extract temporal evidence

For a 24 fps master, an initial 1–3 second tail is a practical candidate (24–72 frames). This is a proposed test range, not a universal requirement. Use a longer tail or the full approved source if the supported model accepts it. Use multiple sampled frames in a contact sheet for human/agent inspection; only send them as model inputs if supported, and label roles and ordering. Never present a contact sheet as though it were the first cinematic frame.

Record:

- Last displayed frame and exact presentation time. Avoid using a screenshot from the player UI.
- Camera direction, speed trend, roll/horizon, framing, perspective, focal-length appearance and focus target. Distinguish measured quantities from estimates.
- Subject movement direction, velocity trend, pose/action phase, position and occlusion.
- Fixed landmarks: wall seams, doorway, furniture, fixtures, signage, object count and depth ordering.
- Illumination: source locations where observable, shadow direction/softness, relative luminance, color balance, reflections and any *intentional* movement-dependent variation.
- State of each action: completed, ongoing, next, prohibited repetition.
- Audio: last ambient character, phase/timing where meaningful, dialogue/music status.

For a video with variable frame rate, use decoded presentation timestamps, not an assumed frame number. For a fixed-rate example below, use a 24 fps integer timeline. Do not forcibly normalize a source until its technical metadata has been inspected.

## 5. Separate invariants, dynamic state, and planned changes

A scene should remain consistent, not pixel-identical forever. A camera sliding across a showroom changes perspective and reflections naturally. Freezing the entire background would itself be a defect. Categorize every property:

| Invariant (never reinterpret) | Dynamic carry-forward (continue smoothly) | Authorized next change |
|---|---|---|
| Room geometry, number of doors | Camera position and velocity | Camera reveals the next part of the same set |
| Product geometry, color and logo | Screen position and visible face of product | Reveal a detail through existing camera movement |
| Light fixture positions | Reflection movement due to viewpoint | Only a planned lighting cue |
| Wardrobe and identity | Body pose and action phase | Next scripted gesture |
| Lens character and look | Focus distance, if already evolving | Approved focus pull only |
| World time and weather | Atmosphere moving naturally | Story-authorized change only |

Do not command “keep every pixel the same” while also asking the camera to move. Preserve world-space identity and visual style; let physically appropriate image-space changes occur.

## 6. Handover contract: structured data passed from A to B

The production agent must maintain a versioned manifest. The following YAML is a fictional filled example, not a measured report of the user's footage. Asset names are placeholders for real files to be uploaded. Fields like `seed` must remain null when not exposed. `observed` describes the approved footage; `planned` is a request, never a claim about what happened.

```yaml
schema_version: 1.0
shot_id: SHOWROOM_S001
parent_batch: A
parent_status: APPROVED_LOCKED
next_batch: B
continuation_mode: uninterrupted_single_shot
master:
  original_asset: A_APPROVED_ORIGINAL.mp4
  sha256: null # compute from actual accessible file
  fps: 24 # example delivery timeline
  raster: [1920, 1080]
  aspect_ratio: '16:9'
  color_primaries: bt709 # example only; verify source tags
  transfer: bt709
  model_id: null
  model_version: null
  seed: null
  allowed_paid_spend: 0 # example budget; enforce actual authorization
references:
  source_video: A_APPROVED_ORIGINAL.mp4
  recent_motion: A_tail_27_to_30.mp4
  last_frame: A_frame_0719.png
  canonical_environment: environment_wide.png
  canonical_product: product_detail.png
  canonical_lighting: lighting_reference.png
observed:
  master_interval: '[0, 30) seconds'
  final_frame_index: 719
  final_pts_seconds: 29.9583333333
  environment: dark indoor motorsport showroom; dry floor
  landmarks: [left_wall_vertical_seam, rear_closed_door, overhead_softbox]
  object_count: {stationary_display_car: 1, shoe_on_plinth: 1}
  camera_motion: smooth rightward lateral slide
  camera_motion_measurement: estimated_from_tail
  framing: medium product view, car softly in background
  lens_mm: null
  lighting: cool overhead soft source; warm rear rim
  light_changes: none scripted
  product: charcoal shoe with fixed stitching and approved emblem
  completed: [establish_showroom, reveal_plinth]
  ongoing: camera_slide
  next: reveal_shoe_side_detail_by_continuing_slide
  prohibited: [restart_slide, new_room, extra_car, new_shoe, fade]
planned:
  target_new_master_interval: '[30, 60) seconds'
  preserve_all_approved_A_frames: true
  next_action_only: keep sliding; reveal same shoe from gradually changing viewpoint
  no_cut: true
  no_motion_reset: true
  audio: continuous_master_ambience
  preferred_conditioning: native_forward_video_extension
  fallback: image_to_video_using_actual_last_frame
  retry_limit_per_segment: 2 # proposed default, budget permitting
  allow_earlier_anchor_trim: false
quality_gate:
  parent_identity_match: required
  background_geometry_match: required
  lighting_continuity: required
  movement_continuity: required
  final_duration_verified: required
  review_status: PENDING
```

Each approved B receives its own manifest with its *observed* ending, plus pointers to the original A anchors. Never simply copy the planned B action into observed metadata without looking at the resulting video. Keep an audit log of candidate IDs and rejection reasons; file hashes when accessible help prevent attaching the wrong generation.

## 7. Select the strongest actually available continuation mode

Use the following ordered preference as a starting policy, not a proven universal ranking across different models. A short pilot on the real scene should decide.

| Mode | Inputs | Advantage | Limitation |
|---|---|---|---|
| Native forward video extension | Approved video + next-action prompt; anchors if allowed | Preserves direct temporal evidence | Can still drift; model/account limits apply |
| Video-conditioned generation | Recent tail + master references + next action | More controllable roles if interface supports them | Reference video may guide style rather than impose exact continuity |
| First-frame + compatible identity/environment refs | Actual endpoint + original anchors | Strong appearance starting condition | Missing velocity unless model also takes motion context |
| First/last keyframes | Actual endpoint + genuinely compatible future keyframe | Constrains beginning/end | Can force implausible intermediate motion; future frame must not be independent redesign |
| Last-frame image-to-video only | Actual last frame + concise motion prompt | Widely available fallback | High risk of motion restart and lost off-screen features |
| Text-only | Original prompt | Useful for new shots | Not an acceptable primary method for seamless continuation |

Google Flow documentation describes video extension with up to three image references and saving frames for future inputs [7]. The current help pages identify eligible model/account restrictions, including Omni Flash 1.2 for extension [8]. Do not assume a specific Veo or trial account has this feature. Runway documents both last-frame chaining with removal of a shared frame [9] and forward extension in its Seedance 2.5 implementation [10]. That implementation returns new footage separately. Provider wrappers differ; these are examples of available features, not proof that Higgsfield exposes them or that they are included in any trial. Check the actual interface before generating. Do not buy credits or change plans without authorization.

If a model accepts only a still, writing “use previous two seconds of video” in a text prompt does not supply those frames. Attach real assets in actual input fields. If the feature is missing, report it and use the compatible fallback. If none meets quality requirements, stop instead of silently creating an independent clip.

## 8. The exact prompt assembly method for B

The original A prompt is archived, not blindly resubmitted. Build a small, role-labeled continuation prompt in this order:

1. **Mode and source:** continue forward immediately after the attached approved A clip, no new establishing shot.
2. **Invariants:** retain environment, subject, product, light and camera identity based on actual references.
3. **State:** describe only observable ending motion and position; identify what is already complete.
4. **Delta:** request the one next action for this segment, without replaying the previous story.
5. **Boundary behavior:** preserve movement through the seam; no cut, freeze, reset or fade; keep stable landmarks and natural perspective.
6. **Output:** use supported duration, aspect and resolution settings outside the prompt where possible; request an ongoing end if a further batch is planned.

### Copy-ready B prompt (fictional stationary showroom example)

Attach A_APPROVED_ORIGINAL.mp4 in the source-video field. If the mode supports additional reference assets, attach the actual approved environment, product and lighting stills. Replace role labels below with the application's real asset identifiers. If it cannot accept a source video, use the last-frame field and adapt the first sentence accordingly.

```text
CONTINUATION ONLY. Extend the supplied approved video forward from its
actual final instant. This is the same uninterrupted camera take, not a
new scene or a re-creation of the original clip.

Preserve the existing dark indoor showroom, exact wall seams, closed
rear door, overhead light fixture, stationary display car, dry floor,
plinth and the same charcoal shoe. The approved product reference
establishes its stitching, shape and emblem. The approved environment
and lighting references establish the set and its look. Preserve the
cool overhead soft light and warm rear rim; shadows and reflections
must evolve naturally with viewpoint, without a lighting reset.

At the boundary, the camera is already sliding smoothly rightward.
Continue that existing motion immediately at the same apparent pace.
Do not stop, start over, change lens appearance or jump to another
angle. Maintain the same horizon and focus behavior.

The showroom and plinth have already been revealed. Do not reveal them
from the beginning again. The next action is solely to reveal more of
the same shoe's side detail as the camera continues its existing path.
Keep the shoe, plinth and display car stationary throughout. Maintain
natural parallax, consistent geometry and realistic reflections.

One uninterrupted take; no cut, dissolve, fade, time jump, camera reset,
new props, redesign, extra people or sudden exposure change. End in
clean, ongoing motion so the next segment can continue. Do not add
an end card or final blackout.
```

Do not overstuff this with unrelated cinematic references, new camera angles, competing light instructions or marketing adjectives. The user wants the exact same scene, not an independent “better-looking” interpretation. For a more advanced interface, put the same concise instructions in role-specific fields rather than a wall of text. A prompt cannot guarantee compliance; inspect outputs.

### What not to submit

`Make another amazing F1-style cinematic scene in the same room, now show the shoes, dramatic new lighting, epic camera shots.`

Problems: no attached parent video, vague same-room reference, new scene language, conflicting lighting, plural camera shots, no motion phase or completed-action state. B might look excellent alone but fail the seam.

## 9. Worked timeline: A already 30 seconds; B adds 30; C adds 30

This is a proposed original motorsport-themed product commercial in a controlled indoor showroom with a stationary car. No actual clip was supplied or generated. The 24 fps timeline is chosen solely for illustration; preserve the real source's format if different. The desired 30-second batch is an editorial unit, not a requirement that a model generate 30 seconds per call.

| Batch | Global interval (half-open) | Frame indices at 24 fps | Visual beat |
|---|---|---|---|
| A (existing, locked) | [0,30) | 0–719 | Existing reveal of showroom/plinth; smooth ongoing camera slide |
| B (new) | [30,60) | 720–1439 | Continue exact slide; reveal side of same shoe without redesign |
| C (new) | [60,90) | 1440–2159 | Continue from accepted B; reveal sole detail by viewpoint, then settle only if planned |

A's final displayed frame is 719 at approximately 29.9583 s. B's first **new** frame is 720 at 30.0000 s. There is one frame interval between them, not a missing frame. The output should contain 2,160 displayed frames for an exact 90-second constant-24 fps master. No actual source frame count has been measured.

### If the model supports only short segments

Build B as approved subsegments B1, B2, B3, etc. Each subsegment has its own handover, passes the same seam gate, and uses both the immutable A anchors and recent accepted footage. The agent decides exact lengths using the available model durations and the remaining editorial time. For example, three 10-second supported extensions can form B if there are no duplicates or overlaps in the *new* output. If the last-frame mode repeats the anchor, measure and trim that duplicated frame and adjust duration planning. Do not assume three nominal ten-second files always add exactly thirty seconds. A shorter extension can simplify action complexity but also increases seam count; compare a pilot, rather than treating shorter as always superior.

### Native extension returning only new frames

If the provider returns exactly 720 new frames at 24 fps with no repeated context, append after A without dropping a frame. If the provider returns an extended combined asset instead, extract only the new portion after confirming that A was not altered. Keep the original A in the master timeline. Do not append A twice.

### Last-frame-conditioned output returning a duplicate anchor

Illustrative case: B candidate has 721 frames. Its first frame duplicates A's frame 719, followed by 720 new frames. Remove only the duplicated anchor. A + B becomes 1,440 frames at 24 fps, exactly 60 seconds. If the candidate has only 720 frames including the anchor, it contributes 719 new frames; do not call the result exactly 60 seconds. Request extra usable footage or explicitly adjust the editorial target. Verify whether the first frame truly duplicates A; do not blindly trim every file by one frame.

### Overlap mode (only when the generator really supports it)

If B is generated with a two-second context overlap, its conceptual interval is [28,60), or 768 frames at 24 fps including 48 overlap frames. A stays locked through frame 719. Compare B's reconstructed overlap against A frames 672–719, align the motion and choose the correct new segment starting at frame 720. Remove context, not new action. A mismatch within overlap is evidence of drift, not an invitation to hide it with a dissolve. Providers may return context or only new output; inspect the actual result. Do not fabricate an overlap by playing A backwards or stretching a frozen final frame.

### B → C exact handover

Inspect actual accepted B ending. Suppose the slide is still rightward and the shoe's side is now clearly visible. B's observed `completed` list now includes `reveal_shoe_side`. C references B's actual tail and endpoint, plus A's original room/product/light anchors. The C delta is to continue the slide and reveal more of the sole, not repeat B's side reveal. If B ends with an unexpected camera stop, that is not permission to pretend the camera was still moving. Reject B for this brief or revise the next action only with an authorized creative change.

## 10. Mandatory quality gates: evaluate the join, not just B

Use VBench's separation of subject consistency, motion smoothness, flicker and related dimensions as inspiration for independent checks [11]. VBench is a general research benchmark, not a certification tool for these particular joins. The thresholds below are proposed triage heuristics, not experimentally calibrated values or official VBench thresholds.

### Three review windows

- **Boundary:** last 1–2 seconds of A plus first 1–2 seconds of new B footage. Watch at intended speed, then half speed and frame-by-frame around the seam. Compare motion on both sides.
- **Entire B:** inspect for mutations, temporary artifacts and action-order errors that might not be visible at the join.
- **Long-range:** compare representative B frames with canonical A references and verify all visible stable features. Repeat for C/D, not just adjacent pairs.

| Check | How to test | Decision |
|---|---|---|
| Geometry | Track static scene landmarks; check relative arrangement and parallax; distinguish occlusion from disappearance | Any unexplained relocation or mutation fails |
| Product / identity | Compare distinctive features under corresponding angles; manually inspect text and stitching | Any visible change fails |
| Movement | Track camera/background and moving subject separately; inspect velocity and direction across the join | Visible pause, jerk or reversal fails unless scripted |
| Illumination | Compare stable diffuse patches after exposure/color normalization; inspect shadow and reflection geometry | Unplanned light change or shadow jump fails |
| Temporal stability | Inspect frames and playback for flicker and deformation | Visible transient artifact fails |
| Story continuity | Compare event log against actual generated action | Repeated or missing beat fails |
| Audio | Listen across the join, check loudness and ambience continuity | Audible reset or gap must be repaired |
| Technical delivery | Check timestamps, frame count, raster, pixel format, color tags and audio format | Mismatches must be resolved and rechecked |

### Optional automated measurement

If actual files and suitable vision tools are available, compute the following. A text-only agent must not claim to have measured values. Flag ambiguous or low-confidence estimates for human review.

1. **Exact or near-duplicate frames:** compare A's last frame and B's first frame. A hash can identify identical decoded frames; perceptual difference can help locate visually duplicated frames after recompression. A naturally static composition can also yield similar frames, so review temporal behavior before trimming.
2. **Landmark alignment:** track stable visible features, compensate for camera movement using an appropriate geometric model, and inspect residuals by depth. A single planar homography is not reliable for a complex 3D scene with parallax. Normalize errors by image dimensions. An initial warning at a residual greater than 1% of the image diagonal is only a heuristic; tune it to shot motion and baseline tracker noise.
3. **Motion trend:** estimate optical flow across multiple adjacent frame pairs on both sides of the join. Separate global camera-induced motion from local subject motion if possible. For smoothly moving regions with adequate signal, an abrupt 20% change in median speed or a 15-degree direction difference can trigger review. Do not apply angular thresholds to nearly static regions, intentional turns or unreliable flow. Use the within-A motion variation as a baseline.
4. **Exposure:** track the median luminance of corresponding stable patches. Work in a known color space. An unexplained 5% relative change can be a review flag if the patches are not near black and no reflection or exposure cue was planned. Do not use global histograms alone: the camera revealing a brighter surface changes the histogram legitimately.
5. **Appearance:** use side-by-side comparisons, tracked object crops or perceptual embeddings where applicable. SSIM/LPIPS on unaligned different viewpoints can give misleading scores. OCR can catch logo changes, but oblique perspective and blur can cause false negatives. Review actual appearance manually.
6. **Temporal outliers:** compare seam differences against ordinary within-A frame transitions at similar motion. If a compensated seam residual is much larger than the local distribution, flag it; low residual alone does not prove correctness.

### Acceptance scorecard (proposed operational policy)

| Dimension | Maximum points |
|---|---:|
| Environment geometry and persistence | 25 |
| Camera and motion continuity | 25 |
| Subject/product identity | 20 |
| Lighting, color and reflection continuity | 15 |
| Temporal quality and action order | 10 |
| Technical and audio continuity | 5 |
| Total | 100 |

Use full, half or zero points for pass, minor reviewable defect, or failure in each dimension. Suggested initial release target: at least 95/100 **and** no hard-fail defect. This is a production rubric, not a probability of success or a research benchmark. An unknown or unreviewed hard gate blocks approval rather than receiving automatic points. Any visible mutation, unscripted cut or action discontinuity blocks the seam regardless of score. An easily repairable audio or timing defect remains pending until repaired and checked. No automatic score can replace watching the resulting sequence.

### Example report (illustrative, not actual measurements)

```
B_candidate_01: REJECTED
Evidence: apparent shoe shape changes at the boundary; camera briefly stops.
Action: do not append; do not feed candidate_01 into C.
Next attempt: original A video in forward-extension mode; shorten action;
              include canonical shoe reference if supported.

B_candidate_02: REVIEW_REQUIRED
Evidence: visual join appears continuous, but a duplicate boundary frame
          was detected; final duration not yet validated.
Action: align, remove only the verified repeated frame; recheck timing.

B_candidate_03: hypothetical PASS after all gates were reviewed.
Action: append exactly the approved new frames and register its actual
        ending as C's parent. Keep canonical A references unchanged.
```

Do not fabricate a PASS or score when the video is inaccessible. If no visual inspection capability is available, deliver a pending review state instead of claiming continuity is verified.

## 11. Recovery: change only the failing variable

### When the environment changes

Reattach the original approved wide reference and remove vague requests for a new visual style. Check whether the model actually received the source video or treated the uploaded clip merely as inspiration. Compare visible landmarks. If the desired angle reveals an unseen area, use approved additional environment plates or a controlled 3D scene if available. Do not ask the model to hallucinate hidden geometry and then claim it was preserved.

### When the motion resets

Try direct extension from the approved source, then a motion-conditioned mode if supported. In a still-only workflow, use a clean endpoint with natural implied motion and describe the motion already underway. Reduce complex actions in the first part of B. If the beginning remains stationary or changes camera direction, reject. A freeze, crossfade or speed ramp is not an authentic continuous take unless the user explicitly authorizes a stylistic edit.

### When the look degrades

Check the uncompressed or highest-quality available originals, resolution, color tags and preview-versus-export quality before blaming the model. Correct small grade mismatches in post only when geometry and lighting direction already match. Color correction does not repair physically inconsistent shadows, reflections, changing texture or melted geometry. Avoid repeatedly re-encoding a chain of prior exports. Maintain the original approved source and assemble accepted clips once in a master edit.

### When identity changes

Re-anchor to approved subject/product references, not the newly mutated B. If appropriate for a product advertisement, preserve the true logo using a separately approved tracked graphic in post, provided it aligns and occludes correctly. If the whole product shape changed, reject the shot instead of merely covering its logo.

### When the last frame is an unsuitable anchor

Try the whole A clip or earlier context as conditioning while preserving A's full duration. If the selected model cannot continue from the true ending, report the specific problem. Only with approval can the editor choose a clean earlier boundary, remove a defective tail, or insert an intentional cut. Do not silently change A or hide failures by stretching time.

### Retry budget and escalation

Set an explicit per-segment retry limit and spending authorization before generation. The suggested starting limit is two corrective attempts after the first candidate, subject to the actual available credits. Do not spend more than authorized. Use the same accepted parent for every retry. Test one relevant change at a time, recording actual results. If no candidate passes, try a different supported continuation mode within budget or stop and report the blocker. If a truly continuous long take is mandatory and repeated generative extensions fail, a controlled 3D/virtual production scene with stable geometry, lights and a continuous camera animation may be more suitable. That is an alternate production method, not a guarantee or a completed deliverable.

## 12. Assembly: no accidental edits to approved frames

1. Keep A's original source intact. Place it on a master timeline using the intended frame rate and color management.
2. Inspect B's actual duration and presentation timestamps. Identify whether it includes A, an overlapping context, a shared frame or entirely new content.
3. Append only the approved new frames, with accurate global timeline positions. No automatic dissolve, morph, interpolation, stabilization or optical-flow retiming at the join unless separately tested and authorized.
4. Check all clips for consistent interpretation of primaries, transfer and range; convert using a color-managed workflow when needed rather than simply relabeling metadata. Match exposure/white balance on genuinely comparable surfaces. Do not alter A's approved look unless authorized.
5. Maintain a single ambience/music timeline across batches with legally usable original or licensed audio. Edit dialogue/sound events against global time. Crossfades on audio can help avoid a seam when appropriate, but do not treat audio continuity as evidence of visual continuity.
6. Export once from approved sources at the requested output settings; preserve platform-required provenance/watermarks. Reinspect the export at all seams, check duration, and confirm that no intended visual content is lost.

### Useful local inspection example (optional; not a complete editor)

If FFmpeg is installed and the exact original files are available, this reads actual stream metadata without modifying any video:

```sh
ffprobe -v error -show_format -show_streams -of json A_APPROVED_ORIGINAL.mp4
ffprobe -v error -show_format -show_streams -of json B_CANDIDATE.mp4
```

For exact decoded frame counting (when needed), inspect the `nb_read_frames` result:

```sh
ffprobe -v error -select_streams v:0 -count_frames \
  -show_entries stream=nb_read_frames,avg_frame_rate,time_base \
  -of json A_APPROVED_ORIGINAL.mp4
```

See FFprobe documentation [12]. These commands do not detect identity drift or certify a smooth join. Use the actual timestamps and visually inspect the extracted frames. A generic concat command is intentionally not prescribed: mixed codecs, timebases, tracks or color metadata require a compatible assembly plan. Frame count alone does not establish timing for variable-frame-rate sources.

## 13. Agent controller pseudocode

This is illustrative control logic, not an executable connection to a video model. Implement its adapters with actual documented tools; do not invent API parameters, model capabilities, internal latent access or successful output.

```python
A = load_user_approved_original()
lock(A)
anchors = build_canonical_reference_bundle(A)
parent = A
master = new_timeline(A)

for editorial_batch in remaining_batches:
    while editorial_batch.remaining_duration > 0:
        state = inspect_actual_ending(parent, anchors)
        if not state.has_required_evidence:
            stop_with_report('Missing handover evidence')
        mode = choose_supported_continuation_mode(parent, anchors)
        request = assemble_next_delta_request(
            parent=parent, state=state, anchors=anchors, mode=mode,
            duration=choose_supported_duration(editorial_batch)
        )
        accepted = None
        for attempt in authorized_attempts(request):
            # A real provider call happens only if inputs and budget are verified.
            candidate = generate(attempt)
            new_frames = align_and_identify_new_content(parent, candidate)
            report = inspect_seam_and_full_clip(parent, new_frames, anchors)
            save_report(report)
            if report.passed_all_hard_gates and report.score >= 95:
                accepted = register_approved(new_frames)
                break
            # Never change the parent to a rejected candidate.
            request = revise_only_failed_variables(request, report)
        if accepted is None:
            stop_with_report('No approved continuation within constraints')
        master.append(accepted)
        parent = accepted
        save_observed_handover(parent, anchors)
        editorial_batch.subtract_verified_new_duration(accepted)

verify_global_timing_color_audio_and_every_join(master)
export_and_review(master)
```

In an implementation, `authorized_attempts` must use the revised request on each retry, enforce the real remaining budget, and stop on unresolvable input or capability errors. Keep the full accepted timeline available when a provider can use it as temporal context; do not send only the most recent subclip if longer context is supported and demonstrably helps. The canonical anchors are never overwritten by generated descendants.

## 14. Controlled A/B experiment: validate instead of assuming the best method

The original approved A remains fixed for every condition. Use the same next action and intended duration. Subject to permitted credits and model availability, compare:

- T0: text-only baseline (optional research control, not a production candidate).
- T1: A's actual final frame + concise continuation prompt.
- T2: actual recent video context or native extension + same prompt.
- T3: T2 + compatible immutable environment/product/lighting references.

Keep model, version, output settings and allowed generation count as constant as possible. If a seed is exposed, record it; even with the same seed, modes are not strictly comparable. If different providers are required, record that confound rather than attributing all differences to context. For each available condition, use the same boundary/full-clip/long-range evaluation. If budget permits, evaluate multiple independent candidates rather than selecting a single unusually successful result. Blind the reviewer to method when practical. Compare acceptance rate, seam defects, duration of accepted material and credits consumed per approved second. Report the actual sample size and failures. A tiny pilot is useful for project choice but does not establish a general scientific success rate.

Example results template (all values intentionally unmeasured):

| Condition | Attempts | Passed | Main defect | Cost per approved second |
|---|---|---|---|---|
| T1 | Pending | Pending | Pending | Pending |
| T2 | Pending | Pending | Pending | Pending |
| T3 | Pending | Pending | Pending | Pending |

Do not claim 100% success, perfect results, or a measured improvement without running the experiment. If the budget permits only a single attempt, use the best supported video-conditioned method and disclose that alternatives were not tested.

## 15. Copy-ready master instruction for the filmmaking agent

> Your task starts AFTER Batch A has already been generated and approved. Never regenerate, replace, or redesign it. Preserve its exact original footage. Inspect A's actual pixels and temporal behavior; retrieve the original production references and generation settings if available. Store a canonical environment, identity, lighting and camera reference bundle. Save the true last frame, recent motion context and actual observed ending state. Treat the entire production as a single master timeline, not unrelated generation jobs. For B, use the strongest supported continuation mode, attach actual source footage/frames and original anchors where permitted, and request only the next story action. Keep fixed world properties unchanged while allowing natural perspective and motion. Match the real A, not a generic recreation of A's prompt. Check the B seam at normal speed, half speed and frame-by-frame; examine its full duration and compare it to original anchors. Reject geometry, identity, illumination, camera and action discontinuities. Never feed rejected output into C. Retry from the last accepted parent only, within the authorized budget. Track exact new frame ranges and remove only verified duplicate/overlap context. Preserve the continuous audio timeline. When B passes, store its actual final state and pass B's recent context plus A's immutable anchors to C. Repeat until the master timeline is complete. If the model cannot accept the required reference inputs, say so and use a documented fallback; if no fallback passes, stop and report the specific failure. Never claim a perfect continuation or completed verification unless the actual footage was inspected.

## 16. Evidence index and research limitations

The references below are linked to the original papers, authors' sites or vendor documentation. Summaries are paraphrased. Published model architectures explain technical failure mechanisms; vendor documentation establishes exposed features; the handover schema, retry policy, thresholds, scorecard and fictional example are original production recommendations. Research results do not establish the effectiveness of this exact workflow on Higgsfield, Veo, Seedance or any other particular service.

1. **Self Forcing: Bridging the Train-Test Gap in Autoregressive Video Diffusion**, NeurIPS 2025. Exposure bias and training on self-generated rollout. https://proceedings.neurips.cc/paper_files/paper/2025/hash/f4823f831af67a3ef15e41a85434422a-Abstract-Conference.html
2. **Self Forcing — authors' project page.** Discusses limits beyond training horizon; useful qualification. https://self-forcing.github.io/
3. **StreamingT2V: Consistent, Dynamic, and Extendable Long Video Generation from Text**, CVPR 2025; original preprint and authors' project. Short/long temporal context and extension. https://arxiv.org/abs/2403.14773 and https://streamingt2v.github.io/ . The CVF HTML page returned a fetch restriction; the accessible abstract/project page supported this summary.
4. **FreeNoise: Tuning-Free Longer Video Diffusion via Noise Rescheduling**, ICLR 2024. Long-video diffusion and consistency. https://proceedings.iclr.cc/paper_files/paper/2024/hash/15ce8e7afe5ee95bad56e3b9be28d3d1-Abstract-Conference.html
5. **Relax Forcing: Relaxed KV-Memory for Consistent Long Video Generation**, 2026 preprint. Global, recent and historical temporal context. https://arxiv.org/abs/2603.21366
6. **LongLive-RAG: A General Retrieval-Augmented Framework for Long Video Generation**, 2026 preprint. Retrieval of longer-range history to address drift. https://arxiv.org/abs/2606.02553
7. **Google Flow Help — Edit videos & build scenes.** Forward video extension, frame saving, scene assembly and reference limits. https://support.google.com/labs/answer/16935718?hl=en
8. **Google Flow Help — Learn about models & supported features.** Model/account availability; verify at generation time. https://support.google.com/flow/answer/16352836?hl=en-0
9. **Runway Help — Image to Video Prompting Guide.** Chaining from actual ending frames and handling shared frame timing. https://help.runwayml.com/hc/en-us/articles/48324313115155-Image-to-Video-Prompting-Guide
10. **Runway Help — Creating with Seedance 2.5.** Reference, keyframe and extension modes; newly generated forward extension returned separately in this implementation. https://help.runwayml.com/hc/en-us/articles/53542207042323-Creating-with-Seedance-2-5
11. **VBench: Comprehensive Benchmark Suite for Video Generative Models**, CVPR 2024. Independent dimensions of temporal, visual and semantic quality. https://openaccess.thecvf.com/content/CVPR2024/html/Huang_VBench_Comprehensive_Benchmark_Suite_for_Video_Generative_Models_CVPR_2024_paper.html
12. **FFprobe official documentation.** Stream and frame inspection reference. https://ffmpeg.org/ffprobe.html (general technical reference; commands are illustrative, not run on user footage).

**Limitations:** no user A clip was supplied in this turn. No model account, actual generation quota or source-file properties were inspected. No video was rendered, tested or stitched. The fictional example deliberately uses stationary display objects, not real-world high-speed driving. Research was based on accessible abstracts, project pages and help documentation rather than reproducing the papers' experiments. No prompt or commercial video model guarantees a seamless continuation; even native extension can fail. The protocol makes failure visible, recoverable and preventable from propagating to further batches.
