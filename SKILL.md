# Japanese Manga Voice Drama

## Write an original story first

- Write an original story in the target language and use a reference video only for format and technique.

- Do not copy the reference story, dialogue, artwork or title wording.

- Split the story into short narration clips with one speaker per clip and one short bubble text per clip.

- Keep a sample near 90 to 110 seconds with about 14 clips before you attempt a longer episode.

- Use the family drama formula only as a structure with a small opening conflict, rising control or pressure, a rescue or reversal, and a warm ending.

## Design each page inside the 16:9 frame

- Design each complete page first inside a 1920 by 1080 frame and save the full page image before you mask anything.

- Split the frame into uneven cells with three cells in the top row and two cells in the bottom row for five cells per page.

- Make the artwork bleed full frame edge to edge in every cell with large close up faces and no white letterbox bars.

- Use a smart focal crop that cuts background only and keeps every face, head and important hand fully inside its cell.

- Check the full page image and adjust any cell where a face touches or crosses a cell edge.

- Generate panel art for the cell shape you need when you can, because tall portrait art stays small in wide bottom cells when you refuse to crop it.

- Give every clip its own unique panel image with its own scene, camera angle and expression, and never reuse one panel across clips to save generation time.

- Check for duplicate images before you assemble the film, with a one to one clip to image mapping check, a file hash check, a perceptual hash check for near duplicates, and an eye check of a labelled contact sheet of every panel, and only assemble after that check passes.

## Draw bubbles inside the artwork and scale text by emotion

- Draw each speech bubble inside the artwork itself and never in white margin outside the drawing.

- Place the bubble only over an area with no face in it, such as empty background, sky, wall, shelves or a body area, and never let bubble text, the bubble outline, its tail or its spiky edge touch or cover any face, head or hands, including background characters.

- Map the face positions in each cell before you place its bubble, and when a cell has no face free area large enough, move the bubble to the emptiest background corner, shrink or split the bubble, or recrop the panel to open background space instead of covering a face.

- Eye check every designed page cell by cell before you assemble the film and fix any bubble, title text or subtitle that covers a face, because a text overlap check on the final frames alone misses cells that are revealed and then left on screen.

- Keep a clear visible gap between every bubble edge, tail and subtitle and the nearest face, and zoom into each cell when you check, because a bubble that only touches a cheek, nose or hairline at full page size still reads as covering the face on a phone.

- Write Japanese bubble text vertically from top to bottom with columns from right to left.

- Render Japanese text with a real Japanese font such as Noto Sans CJK JP and never ask an image model to draw the text.

- Scale bubble text by emotion with the threat or shout largest at about 1.6 times normal size and a spiky bubble outline.

- Use large bold text at about 1.3 times normal size for shock and for a firm protective line.

- Use normal text size for narration and about 0.8 times normal size with a thinner outline for sad or quiet lines.

- Split a long bubble text into two bubbles when a narrow cell cannot hold it at the emotion size you chose.

## Record voices and subtitles in the target language

- Record one audio file per clip with a different voice for the narrator, the antagonist and the parent or rescuer.

- Use `/opt/hatch/bin/tts` with `speak` and the target language code, such as `--language ja` for Japanese or `--language vi` for Vietnamese.

- Choose voices whose accent metadata matches the target language, such as Japanese accent voices for a Japanese episode, because a foreign accent voice reading the target language still sounds foreign even when the pronunciation is correct, and state the accent of each voice when you deliver.

- Test one short clip first and fall back to the default voice for a speaker only when that voice fails or produces silent audio.

- Measure every clip duration with `ffprobe` and hold each reveal step for the exact duration of its clip.

- Burn hard subtitles in the target language at the bottom with white text and a black outline or box and at most two lines.

- Keep subtitles clear of faces and check that Japanese glyphs render with no tofu boxes.

## Reveal right to left and verify before delivery

- Cover the designed page entirely in black at the start of each page.

- Reveal one cell per clip in Japanese reading order from top right to top middle to top left to bottom right to bottom left.

- Keep revealed cells visible and keep unrevealed cells solid black until their clip arrives.

- Start a new page when five cells are full and reset to black except for the top right cell.

- Add a short title intro and a pink end card in the target language and state that the story is fiction on the end card.

- Assemble the video with `ffmpeg` at 1920 by 1080 and 30 frames per second with H.264 video and AAC audio.

- Verify the file with `ffprobe` and a volume check and view extracted frames for the first reveal, the full top row, a full page, a new page reset, the largest emotion bubble and the end card.

- Fix any letterbox, cropped face, bubble in the margin, left to right reveal or tofu text before you deliver the video.

- Report the duration, size and frames you checked and state plainly where AI voices differ from human voice acting.

## Reference builder

- Read `scripts/build_ja_v3.py` beside this skill for a verified builder that implements full bleed cells, bubbles inside the artwork, emotion text scaling and right to left black mask reveal.

- Adapt its clip list, panel mapping, bubble texts and emotion sizes to the new story instead of copying its story content.
