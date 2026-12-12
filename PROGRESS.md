# BYES reel • 12 December 2026

**Passes 7 and 8 complete.** [Final MP4](exports/BYES-Reel-Final.mp4) · [Approved Pass 6.2 preview](previews/pass62/BYES-Reel-pass6.2.mp4) · [Contact sheet](previews/pass62/shot-contact-sheet.jpg)

## Passes 7 and 8 · Final render and delivery

Rendered the seven approved Pass 6.2 Blender scenes at native 1080 × 1920 with 48 Eevee samples. The closing registration image holds from F491 through F629 while the word captions continue on their approved timeline. The compositor draws the original cues at full resolution with 72 px Arial Bold and a 6 px outline. Only the approved AAC audio comes from the preview.

The local MP4 contains 629 frames at 24 fps (26.208 seconds), H.264 High Profile, progressive 4:2:0 and 48 kHz stereo AAC. The file is 30,219,101 bytes. Both streams decoded without errors. All frame timestamps passed, and the AAC packet hashes and timestamps matched Pass 6.2 exactly. The twelve Huss impacts remain at F80/85/90, F251/256/261, F344/349/354 and F419/424/429. Comparing all decoded frames at 270 × 480 gave a mean absolute RGB difference of 1.81 out of 255 against the approval cut. Phone-size review confirmed readable captions, URL, event dates and registration deadline.

### Render or resume from the project root in PowerShell

```powershell
& "$env:USERPROFILE/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe" scripts/export_final.py
```

The command uses Pillow, Windows Arial Bold, Blender 5.3 and Krita's FFmpeg with libopenh264. Set `BLENDER` or `FFMPEG` to override the executable paths. Keep the local `previews/pass62/BYES-Reel-pass6.2.mp4` available for its approved audio. Completed native frames in `exports/native-1080p-48s/` are reused unless missing, incomplete or older than the scene. The script verifies a temporary MP4 before replacing the final file. The cache, audio and videos stay local. Publication rights for the supplied audio remain unverified.

## Pass 3 review files

| Deliverable | Location |
|---|---|
| Preliminary full audio mix | [Full mix.wav](previews/pass3/Full%20mix.wav) |
| CartCraft audiovisual prototype | [CartCraft.mp4](previews/pass3/CartCraft.mp4) |
| Master line times, pauses and twelve sound markers | [Audio timeline](planning/pass3/audio-timeline.md) |
| Revised editorial documents | [Storyboard](planning/pass3/storyboard.md), [frame-accurate shot list](planning/pass3/shot-list.csv), [word captions](planning/pass3/caption-cues.csv) |
| Editable cast and character tests | [Cast.blend](assets/pass3/Cast.blend), [standing](previews/pass3/pose_0001.png), [turn and gesture](previews/pass3/pose_0016.png), [seated](previews/pass3/pose_0036.png) |
| Editable packing scene | [CartCraft.blend](scenes/pass3/CartCraft.blend), frames 1–82 correspond to full reel 375–456 |
| Reference / Pass 1 / Pass 3 comparisons | [Stamp contact](previews/pass3/comparison-contact.jpg), [tower reaction](previews/pass3/comparison-tower.jpg) |
| Representative frames | [Listing](previews/pass3/still-F378.png), [stamp](previews/pass3/still-F419.png), [reaction](previews/pass3/still-F435.png) |

### Audio findings and timing

The master is 19.200 seconds of mono speech. A local independent transcription recovered nine phrases, including an extra “now” in “Register for BYES now.” The new mix and caption sheet retain it. The approved script remains in planning/script.md. A quiet section of the master from 3.0–3.5 s measures about −62 dBFS RMS. Searches for the isolated triplet and a one-second music excerpt in the master had low maximum normalized correlations (0.12 and 0.19). Together with the phrase structure, this supports treating it as narration.

The supplied SFX contains a repeated rapid triple. The first complete triple is used four times. Four 1.5-second inserts at quiet positions preserve all narration samples. The preliminary full mix is 48 kHz stereo PCM, 629 picture frames, −14.6 LUFS integrated and −1.2 dBTP. The short music source is crossfaded across loop junctions. The end includes a label-reading tail. Word boundaries are acoustic estimates rounded to exact 24 fps edit frames. Keep the sourced audio under publication-rights review.

### Visual findings and source use

The burger reference places block hands close to the lens and lets stacked parcels interrupt the face silhouette. Its dark fascia and saturated upper wall separate the cap from the room. The revised hero uses an approximately 2:1:2 torso, straight single-piece limb movement, a rolled head edge, packed curved face prints and a painted cobalt shirt with a red tie. The dancer and sleeper share the same pivots and have distinct clothing, headwear and expressions. Append a named collection from the cast library. The head’s expression property selects focus, shock, smile, blink or sleep. The library timeline demonstrates standing, head turns, repeated work poses and sitting.

The opening shows the NAP BRICK order and the packing counter before speech starts. The third hit creates the tall stack and the top carton travels toward the lens for the planned reverse-angle catch. Compare the reference contact and tower plates for remaining differences: the prototype has a brighter front key and more regular taped-carton spacing. The final guest catch and the other modules remain storyboarded. Investomania opens on its labeled candle-chart terminal and Marketing Madness on a labeled tabletop product shoot.

### Rebuild and verification

The pass3 scripts in scripts/ cover print artwork, local narration alignment and mixing, Blender construction, and final composition. Generate the prints before building the cast and scene. Run the scene builder in a fresh background Blender process. Render the 82 frames to previews/pass3/frames, then run pass3_edit.py. The edit reads the approved Pass 2 documents and writes revised copies under planning/pass3. The composer burns the word cues into review frames and muxes the exact PCM excerpt with FFmpeg. The clean scene and clean PNGs remain independently editable. Render configuration is Eevee at 432 × 768, 96 samples, 24 fps. The finished H.264/AAC file decoded through all 82 frames. The Pass 1 scene, rig and scripts match their original Git versions.

**Review point.** Assess the character and lighting against the two comparison plates, listen for the three contacts at local frames 45, 50 and 55, and review the supplied CTA wording discrepancy before full production.

## Pass 2 handoff

- Approved wording and effect placements are in [the script](planning/script.md). The [storyboard](planning/storyboard.md) and [CSV shot list](planning/shot-list.csv) cover eight scenes and twelve individual impacts in a provisional 28.05 seconds. The [asset list](planning/asset-list.md) separates reuse, refinement and new construction.
- The [narration-only text](audio/narration-text.txt) and [segmented recording guide](audio/narration-segments.md) are ready for manual generation. The supplied originals are `audio/background_music.mp3` and `audio/huss-huss-huss.mp3`. Voice selection and audio identification are closed. Narration delivery, final timing and promotional usage clearance remain pending.
- Storyboard decisions awaiting review include the printed red tie, the pillow product, the returning party guest and the registration label on the carton. The label omits optional time-sensitive offers. Confirm registration is open on the actual publication date.
- **Pass 3** refines the protagonist, expressions, poses, lighting and reference-accurate rendering in new working files. **Pass 4** builds sets and props from the reviewed board. **Pass 5** blocks the full animatic against delivered narration and Huss markers. **Pass 6** polishes approved shots. **Pass 7** completes audio and captions. **Pass 8** checks promotional accuracy, rights, phone readability and final export.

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

## Pass 1 review notes (historical)

Review the hand silhouette, stamp contact, third-stroke reveal, reaction timing and caption size on a phone. The framing test does not include a crowd or a walking cycle. The exact voice and music remain unidentified. Free-plan voice takes are internal comparisons only. Audio identification limits and commercial alternatives are in analysis/audio.md.

The organizer subsequently supplied the approved script and selected the audio direction. The Pass 2 handoff above supersedes the original voice and concept review plan.


## Pass 4 · Full reel environments

Built the porch party, planner desk, three winter-break corners, practice trading terminal, NAP BRICK photo booth and parcel-catch registration set. Each editable Blender set is under scenes/reel. The branded Pass 3 CartCraft file supplies the packing sequence. Character collections are appended from the approved packed cast. The full reel uses global frame numbers except for the CartCraft source, where local frame 1 maps to reel frame 375.

Rendered the camera checks and revised the porch skyline, cutaway props, trading display, catalog proof, photo counter and the height of the caught carton. The revised catch reveals the late dancer’s smile above the shipping label.

## Pass 5 · Complete preview for approval

The full audiovisual preview is [BYES-Reel-preview.mp4](previews/reel/BYES-Reel-preview.mp4). It is 288 × 512 H.264 with stereo AAC at 24 fps, 629 frames (26.208333 seconds). [All eight scene clips](previews/reel/scenes/) and the [17-cue contact sheet](previews/reel/shot-contact-sheet.jpg) use the same edit. The last sheet entry is the continued registration-label take. Full renders, intermediate PNGs, the mix and the supplied audio remain local.

The NAP BRICK travels from the winter-break bed to the marketing shoot and store listing. The late dancer keeps the crooked hat and pink 07 jersey. The other guests have different costumes. The trading terminal, marketing shoot and CartCraft listing appear during their respective introductions. The twelve picture contacts are F80/85/90, F251/256/261, F344/349/354 and F419/424/429. The existing narration includes “Register for BYES now.” The label occupies F491–629 (5.79 seconds) with the logo, date, CTA, team size and URL around a reserved caption band.

### Source and render workflow

Run scripts/render_reel.py with the bundled Python from the project directory. It uses the Blender installation at D:/Blender, builds missing set files, and resumes missing or incomplete PNGs. Use --checks for representative shot frames. To regenerate a changed set and all its frames, use --scene N --build. Set 6 reads the approved Pass 3 packing file. Set 2 spans both the exception and checklist sequences. The eight editorial scene previews are split by the approved storyboard. The static close-up of the shipping label reuses one clean render while its captions advance.

Run scripts/assemble_reel.py to apply the locked caption CSV and mux previews against the exact PCM excerpts from previews/pass3/Full mix.wav. Keep the local mix available when rebuilding from Git. Source prints, animation keys, cameras, props and lights are editable. Review copies of the contact sheet and selected captioned images are version controlled.

### Verification and approval

Reviewed camera checks across every cut and the repeated actions. Changed the checklist angle to expose the ticks, timed the hero’s duck after the third shutter contact, and masked the crouch with the booth apron. Independently decoded the combined export and all scene clips. Counts were 629 for the reel and 52, 20, 49, 60, 103, 90, 82 and 173 for the clips. Zero-lag correlation between decoded preview audio and the approved mix at 16 kHz mono was 0.99985. Final 1080 × 1920 rendering awaits preview approval. Publication clearance for the supplied audio remains open.

## Pass 6 · Creative, animation and audio polish

The reel runs 629 frames at 24 fps (26.208 seconds). Review the [trading scene](previews/pass6/scenes/05-Tradesmania.mp4), [all eight scene clips](previews/pass6/scenes/), [shot contact sheet](previews/pass6/shot-contact-sheet.jpg) and [matched before-and-after frames](previews/pass6/before-after.jpg). The seven editable sets are in [scenes/pass6](scenes/pass6/).

| Sequence | Picture changes |
|---|---|
| Party | Thirteen dancers across three rows, offset arm swings and jumps, stronger colored lights, a move into the front row and a close-up of the late dancer. |
| Except him / checklist | Tighten on the deadpan face, snap down to the three ticks, then cut back up as the next page appears. |
| Winter break | Separate the game and controller silhouettes, reveal more of the pillow, and push toward the scrolling phone. |
| Tradesmania | The chart cursor tracks candles during the narration. The pencil rests on its own tray. The hand winds up over the mouse, three clicks multiply the screens, and the protagonist leans around the last one. The scene builder tests pencil clearance against the screens and chart geometry on every trading frame. |
| Marketing Madness | The protagonist compares a mint swatch with NAP BRICK before the photo shoot. Three shutter presses end with the product wearing his glasses. |
| CartCraft | A tighter camera move follows the stamp to the carton. The wide angle catches the rising tower and its fall into the next shot. |
| Registration | The returning dancer catches the branded carton. Its label fills the frame from F491 through F629. A clear band between the date and team size accommodates the spoken captions. |

### Audio edit

The original master supplies all nine lines. For N04, the edit uses 0.105–0.945 s of the organizer’s `audio/tradesmania.mp3` at its recorded speed and pitch. A level match and 10 ms fades join it to the master. Only source 7.380–8.440 s changes in the narration stem. The replacement is audible at about 8.896 s in the mix, and its [caption](planning/pass6/caption-cues.csv) runs F214–232. The organization’s name, URL, dates and all other dialogue retain their approved wording or supplied performance.

| Action | Onsets in mix (s) | Contact frames |
|---|---|---|
| Check marks | 3.280 / 3.505 / 3.695 | 80 / 85 / 90 |
| Trading clicks | 10.405 / 10.630 / 10.820 | 251 / 256 / 261 |
| Product photos | 14.280 / 14.505 / 14.695 | 344 / 349 / 354 |
| Stamps | 17.405 / 17.630 / 17.820 | 419 / 424 / 429 |

The [local stereo mix](previews/pass6/Full%20mix.wav) uses the same music and Huss recording. The music gain rises smoothly from 0.55 under dialogue to 1.42 during each triplet, an 8.2 dB lift. The encoded AAC measures −15.1 LUFS integrated and −1.5 dBTP. The original recordings stay local. Publication licensing still needs verification.

### Rebuild and review

Run `scripts/pass3_audio.py --pass6` for the mix, `scripts/render_reel.py --pass6` to resume the 540 × 960 frames, and `scripts/assemble_reel.py --pass6` for captions, clips and review images. To rebuild an edited scene, pass `--scene N --build` to the renderer. The before-and-after sheet uses the local Pass 5 captioned frames. The approved Pass 3 timeline remains the record of the original narration.

The review compared decoded shot sequences with both supplied references, including the party-to-desk cut, prop contacts, product reveal and parcel catch. All eight encoded clips were decoded and checked against their expected frame counts. The reference footage, recordings, intermediate frames and full audiovisual exports stay local. The next decision is approval of the preview for the 1080 × 1920 render.

## Pass 6.1 · Competition activities · 12 December 2026

| Clip | Narration setup | Huss actions in reel frames |
|---|---|---|
| [Tradesmania](previews/pass61/scenes/05-Tradesmania.mp4) · F182–284 | One fixed paper-trading workstation shows BTC/USD candlesticks and an EUR/USD forex quote. The trader follows the candles with a crosshair. | F251 draws the uptrend support line. F256 marks the breakout. F261 fills the simulated buy. The annotations stay on the chart to explain the trade. |
| [Marketing Madness](previews/pass61/scenes/06-Marketing-Madness.mp4) · F285–374 | A fictional citrus soda brand, TILT, ran a “Beverage.” ad. A falling sales chart and $30 remaining establish the agency brief. | F344 isolates the failed ad and its cost constraint. F349 completes the pull-cord print stroke over the failed layout. F354 opens the pitch to the client with “Crack the zest.” and a single $30 post. |
| [CartCraft](previews/pass61/scenes/07-CartCraft.mp4) · F375–456 | The same can appears beside its branded online store, with a $3 price, $1 unit cost and a paid order for one. The camera moves from the listing to fulfillment. | F419, F424 and F429 keep the three approved stamp contacts. A belt carries in full-size TILT cases. The top case slides free before tipping toward the returning dancer. |

The product, campaign budget and store figures are fictional props. The [contact sheet](previews/pass61/shot-contact-sheet.jpg) covers the full cut. The three module clips have 103, 90 and 82 frames. Captions retain their wording and timing. They sit at 72% of frame height over the charts, ads and store introduction, then return to 58% for the packing close-up to clear the stamp.

The [editable Blender scenes](scenes/pass61/) contain the packed chart, print and storefront artwork. The artwork can be rebuilt with `scripts/module_prints.py`. Run `scripts/render_reel.py --pass61` for missing or stale module frames and add `--scene N --build` to rebuild an individual scene. Run `scripts/assemble_reel.py --pass61 --modules-only` to review the modules, then `scripts/assemble_reel.py --pass61` for the complete edit. The assembly uses the local Pass 6 frame sequence, approved stereo mix and export.

The geometry check runs in Blender on each scene with `--python-exit-code 1 --python scripts/check_module_contacts.py`. It checks limbs against nearby props throughout each sequence, the released carton against its support, and the stamp pad height at each strike. The full edit uses the Pass 6 AAC stream and carries forward the original picture frames outside F182–456. Publication clearance for the sourced audio and approval for the high-resolution render remain open.
Decoded all 629 frames of the assembled 540 × 960 preview at 24 fps. The 354 captioned source frames outside the revised modules matched Pass 6 byte for byte. The extracted AAC streams also matched byte for byte, preserving the narration pickup, music automation and all twelve Huss onsets.

## Pass 6.2 · Camera coverage, facial acting and registration deadline

The [checklist](previews/pass62/scenes/03-Checklist.mp4) keeps its three original pencil contacts. The hand follows the pencil through the lift, and the completed page turns from its right edge to reveal the next list.

[Tradesmania](previews/pass62/scenes/05-Tradesmania.mp4) opens over the trader’s shoulder at F182. The crosshair follows the candles from F203. The insert at F236 establishes the simulated buy key. The next cuts show the support line at F251, breakout at F256, hand contact at F261 and order receipt at F264. The off hand stays below the candle plot.

[Marketing Madness](previews/pass62/scenes/06-Marketing-Madness.mp4) moves from the presenter to the failed TILT ad, declining sales and remaining $30. The camera holds on the press through the pull and reveal at F344 and F349. The F354 pitch frames the original proof beside the new design and the client nods. The same citrus soda carries into [CartCraft](previews/pass62/scenes/07-CartCraft.mp4).

Blender was interpolating between numbered face textures. Inspecting the active face on every character in every saved set showed 47 within-scene changes in the previous edit. The revised edit has three. The client smiles at F361, the packer reacts to the tower at F434 and the returning dancer smiles at F478. Everyone else holds the expression appropriate to the activity. The rig retains its editable face choices.

The [registration carton](previews/pass62/scenes/08-Registration.mp4) now reads “Registrations close 18 December” below the URL, using the former barcode space. The [close-up](previews/pass62/review-F595.jpg) retains the summit dates, team size, logo and clear caption band. The wording comes from the organizer’s Pass 6.2 brief.

### Rebuild and checks

The [seven editable sets](scenes/pass62/) use the Pass 6 originals for sets 1–3 and 7 and the Pass 6.1 modules for sets 4–6. Generate the registration print with scripts/registration_deadline.py. Run scripts/render_reel.py --pass62 --build to rebuild, or omit --build to resume. Run scripts/assemble_reel.py --pass62 to make the full preview, [eight scene clips](previews/pass62/scenes/) and review images. The local Pass 6 export and mix provide the approved audio.

The Blender contact check passed for all three competition sets, including stamp contact at F419, F424 and F429 and clearance as the top carton slides off the stack. The master and the four Huss groups retain their frame positions. The twelve impacts fall at F80/85/90, F251/256/261, F344/349/354 and F419/424/429. Audio licensing remains open for publication.

The review export runs 629 frames at 24 fps, or 26.208 seconds, at 540 × 960. The eight clips follow the same cut. The encoded audio matches the approved Pass 6.1 AAC stream byte for byte. The MP4s, audio sources and intermediate renders stay local.
