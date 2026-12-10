# BYES reel • 11 December 2026

**Pass 1 delivered for visual review.** Five seconds of editable CartCraft packing practice. The three work beats and one reaction are a visual audition. Story concept, script and audio remain open.

## Review files

| Item | Location |
|---|---|
| 5.00 s silent H.264 preview | previews/Packing.mp4 |
| Establishing shot, contact pose and reaction | previews/still-16.png, still-41.png, still-100.png |
| Editable shot and animation | scenes/Packing.blend |
| Standalone reusable model and appendable collection | assets/Packer.blend → Collection → Packer character |
| Timestamped notes, shot candidates, extracts | analysis/reference.md, cuts1.txt, cuts2.txt, opening.jpg and detail.jpg |
| Labeled reference sheets | analysis/contact-1.jpg and contact-2.jpg |
| Audio findings, sources and ElevenLabs audition | analysis/audio.md and spectrum.png |
| Manually generated voice tests | audio/ |
| Approved exports in later passes | exports/ |

## Decisions and inventory

The 24 fps burger reference drives timing, counter proportions and frontal reaction shots. The 30 fps basketball reference informs story structure. The protagonist wears a colored cap with a bill, a teal jacket and a cream chest patch. His 1.11-unit-wide cylinder head sits over a 1.45-unit torso. Shoulder and hip empties pivot the block limbs. The head and torso have independent controls. Animate the mouth object's scale for an abrupt expression change. The neutral library asset includes the handheld stamp. The animated scene adds a shelving unit, taped parcels with barcode labels, tiled floor and shop fascia. The existing event logos and origami artwork remain available for later approved shots.

The counter opens on frame 1, the stamp insert begins on 33, the third stroke returns to the accumulating cartons on 65, and the face reaction begins on 83. The lens punches in over six frames. Word cues use provisional frames and will be retimed from approved speech. Reference notes include exact measured media rates, approximate framing and caption geometry, and timing evidence.

## Environment and rebuild

Blender 5.3.0 at D:/Blender/blender.exe, Radeon RX 580 Series, roughly 173 GiB free on D: at inspection. Blender MCP responded to live scene inspection and executed the initial build. Protocol 16 is older than the client's expected 19. Batch render workers use the same Blender installation. Krita bundles FFmpeg 8.0.1 at C:/Program Files/Krita (x64)/bin/ffmpeg.exe. Its build lacks drawtext. PowerShell uses Windows GraphicsPath to composite outlined word captions, then FFmpeg encodes the result. The render uses Eevee, 48 samples, 360 × 640, 24 fps, frames 1–120. Intermediate frames are PNG. No audio stream is included during visual approval.

From the project directory in PowerShell:

~~~powershell
& D:/Blender/blender.exe -b --factory-startup --python-exit-code 1 --python scripts/build.py
& D:/Blender/blender.exe -b scenes/Packing.blend -o //../previews/frames/pack_ -a
& ./scripts/compose.ps1
& ./scripts/reference.ps1
~~~

The builder regenerates the named source files. Save hand-edited variants under a new name before rebuilding. To revise a shot, use -s and -e before -a to restrict the rendered frame range. Then rerun the compositor. Full-resolution target after approval is 1080 × 1920 H.264 with AAC.

## Outstanding

Review the hand silhouette, stamp contact, third-stroke reveal, reaction timing and caption size on a phone. The framing test does not include a crowd or a walking cycle. The exact voice and music remain unidentified. Free-plan voice takes are internal comparisons only. Audio identification limits and commercial alternatives are in analysis/audio.md.

Pass 2 begins after prototype review. Compare the user's two short voice takes, select one of three story concepts, then approve the complete script and audio direction. Recheck event dates and registration with current organizer information before drafting final promotional copy. The current prototype makes no registration, price, venue or prize claims.

