# 05 — How the shots are treated: VFX, color and finishing

## Documented credits and workflow

Stefan Sonnenfeld is credited for color at Company 3. Ryan Tudhope supervised production VFX; Framestore reports delivering more than 1,100 shots, and an Animation World Network interview reports approximately 2,500 VFX shots across the project. These are different scopes and should not be added together. [S11, S12, S13]

Framestore describes tracking and matching camera movement across mixed footage sources and using environment and vehicle augmentation. ILM describes matching degraded archive-like images and supporting the film's photographic credibility. [S12, S14]

## Why a shot needs treatment — analysis

Different source types may have different contrast, resolution, depth of field, compression, motion rendering and white balance. The objective is not to remove every difference: the objective is to maintain believable continuity and retain differences that are intentional (e.g. an image clearly presented as a broadcast).

## Original finishing pipeline

| Stage | Objective | Check |
|---|---|---|
| Ingest / conform | Match final edit to best-quality sources | Frame rate, clip identity and handles |
| Input transform | Normalize source color encoding | Correct camera metadata; do not guess log profiles |
| Primary correction | Establish natural exposure and balance | Neutral reference, skin and highlights |
| Shot matching | Connect adjacent angles | Sky, car color and face continuity |
| VFX integration | Match inserted elements to photographed world | Tracking, occlusion, scale and reflections |
| Secondary correction | Direct attention subtly | Face or important object remains legible |
| Look development | Establish deliberate contrast and palette | Avoid overprocessed skin or neon shadows |
| Output transform | Deliver to target display | SDR/HDR versions tested independently |
| QC | Find distracting inconsistencies | Full-speed playback plus selective frame checks |

## Suggested DaVinci Resolve node logic (not the film's node tree)

`Input color management → exposure/WB → shot matching → local adjustments → creative look → output transform`

A color-managed workflow is preferable to stacking arbitrary LUTs. Choose either managed transforms or explicit transforms appropriately; avoid applying the same transform twice.

### Treatment by shot family

| Shot | Visual priority |
|---|---|
| Driver close-up | Natural skin, visor reflection, eye readability |
| Track wide | Spatial depth, coherent weather, readable cars |
| Night exterior | Highlight detail and motivated reflections |
| Garage | Natural practical lighting, uncluttered focal point |
| Broadcast | Preserve recognizable source character where narratively useful |
| Archive | Deliberate texture and reduced fidelity only when justified |

## VFX realism checklist

- Motion matches the virtual camera and adjacent frames.
- Car proportions and identifying graphics stay stable.
- Occlusion and reflections respond to scene geometry.
- Tires, track surface and car shadows make consistent contact.
- Grain, sharpness and blur are matched to the plate rather than applied indiscriminately.
- The composite is reviewed in context, not only as an isolated still.

## Color reference strategy

Build separate reference boards for day, night, garage and twilight. Use a neutral base across them, then let each environment retain its own illumination. A dark night image can still have strong highlight separation; cinematic grading does not mean reducing all exposure.

## Unknowns

The precise Company 3 LUT, grading software project, proprietary finishing parameters and individual shot instructions were not accessible. The pipeline above is a transferable proposal and not an extracted F1 grade.
