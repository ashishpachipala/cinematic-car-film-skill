# Frame-indexed van sequence plan

The attached source is 1920 × 1080 at 30000/1001 fps (about 29.97). The CSV contains 1,049 proposed output-frame rows covering approximately 35 seconds: frames 0–749 cover 0–25 seconds; frames 750–1048 are the original door-opening extension. Time is computed as frame index × 1001/30000.

The first 25 seconds were inspected using one-second samples and automated scene-change estimates—not by manually inspecting all 750 frames. Each row inherits an approximate shot-level instruction and normalized progress, so rows are a timeline and not unique visual descriptions of every source frame. Boundaries can be off by a frame or more. Lens, aperture and shutter values are creative targets, not recovered metadata.

At approximately 13 seconds the source shows socked feet; the orange shoes are the requested modification. After 25 seconds, the door sequence is newly devised: the driver opens the side door and remains inside at the cut. The frame rate is a timing grid; it is not a guarantee of generator output fps or frame-exact action.

Higgsfield previously rejected source-video motion transfer on copyright grounds and separately returned a safety-related failure for an ending generation. This file is a planning aid, not evidence that a new request will be accepted or that a video has been produced. Generative models typically take shot-level instructions rather than hundreds of frame-specific prompts; use the rows as an editing and continuity guide rather than assuming an API will honor all 1,049 instructions.
