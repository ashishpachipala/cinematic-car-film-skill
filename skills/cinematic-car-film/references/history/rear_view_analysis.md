# Rear-view frame analysis

## What was measured
The source video is 1920 × 1080 at 30000/1001 fps (29.97). The accompanying CSV lists every decoded source frame in two rear-view intervals: frames 434–519 (approximately 14.48–17.32 seconds) and 658–748 (approximately 21.95–24.96 seconds), 177 frames total. The first section is the seated view and the second covers the wide and closer pull-up views. The wide-to-close edit occurs near frame 724 (24.16 seconds). Exact shot edges should be checked in an editor.

Each frame was decoded, reduced to 160 × 90 grayscale and measured for mean brightness and pixel differences from the immediately preceding frame in the same interval. Letterbox bars and compression affect those values. A blank difference marks the first frame of a section. Pixel differences combine subject motion, camera movement, exposure change, noise and cuts. They are NOT optical flow, measured body velocity, 3D depth, force, gravity or proof that the original motion is physically correct. The scene and continuity columns are shot-level descriptions repeated for context, not a claim of independently identified hand positions on every frame.

## Observed rear-view staging

### Seated view, approximately 14.48–17.32 s
- The camera looks from a low position behind dark bedding, down the van's length toward the driver seated upright and facing away.
- Light curtains, shelves and overhead storage provide fixed references; the bedding obscures the lower body. A pale fitted top makes folds across the back visible.
- The driver's torso and shoulders shift modestly while the background remains broadly stable. A recreation needs consistent shoulder position, plausible shirt folds and grounded interaction with the seat. The hands and feet are partly hidden, so their exact positions cannot be inferred from every frame.
- The image appears subdued and warm with brighter diffuse window areas and dark foreground. The actual lens, aperture, ISO, shutter and light placement are not encoded by these observations.

### Pull-up view, approximately 21.95–24.96 s
- In the wide view, the rear-facing driver grips an overhead bar in the van. His elbows and shoulders flex as his body moves relative to the bar; his clothing folds change with the movement.
- A cut near 24.16 seconds moves to a closer rear view of the upper body, arms and hands. The framing changes abruptly because of an edit, not because the body or bar physically jumps.
- A plausible reconstruction would anchor the bar to the van, preserve each hand's grip, relate elbow bend and shoulder movement to the body's vertical movement, and keep clothing connected to the torso. These are desired constraints, not measurements of force or proof that an AI model has simulated biomechanics.

## Comparison with the generated opening
Sampled images from the generated 25-second opening show the same general van and orange shoes, but the driver is a different fictional person. Around 18 seconds the generated face does not match the supplied Brad Pitt reference. A later sampled image shows the driver outside by the van door, contrary to the requested cut while inside. The shoe action is visible in sampled frames, but its exact 13-second timing has not been verified frame by frame. The generated clip uses different shot framing and does not reproduce the specific rear-view pull-up shot.

The earlier 25-second motion-transfer request was rejected by Higgsfield for copyright restrictions. A separate prior ending generation also failed with a generic safety-related response. These measurements do not change those outcomes or establish that a new request for the same recreation will be accepted.

## Reading the CSV
- `source_frame_zero_based` identifies the frame in the supplied original video.
- `source_seconds` is frame index × 1001/30000, assuming the reported constant frame rate.
- `mean_luma_0_to_255` is average grayscale level after downscaling, including black letterboxing.
- `mean_absolute_pixel_change_from_previous_0_to_255` is the average absolute grayscale difference to the preceding selected frame.
- `fraction_of_downscaled_pixels_changed_at_least_8_levels` is the proportion whose grayscale value changed by at least 8/255.
- `visual_context` and `continuity_attention` describe the shot, not a manually verified unique caption for every row.
