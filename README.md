# Japanese Manga Voice Drama Skill

A reusable skill for making Googirl style manga voice drama videos with an original story.

## Format

- 1920x1080, 16:9 frame, designed page first
- Top row 3 uneven cells, bottom row 2 uneven cells, 5 cells per page
- Artwork bleeds full frame edge to edge in every cell, large close up faces, no letterbox
- Faces, heads and important hands stay fully inside their cells
- Page starts covered in black, then reveals one cell per story clip
- Reveal order is right to left: top right, top middle, top left, bottom right, bottom left
- Speech bubbles are drawn inside the artwork, never in white margin outside it
- Japanese bubble text is vertical, top to bottom, columns right to left
- Bubble text scales by emotion: threat or shout largest with a spiky bubble, sad or quiet lines smaller
- Multi voice dubbing and hard subtitles in the target language, Japanese or Vietnamese

## Files

- `SKILL.md` - the skill instructions for an agent
- `skill.yaml` - skill metadata
- `scripts/build_ja_v3.py` - verified reference builder from the first sample
- `examples/script_ja.txt` - example original Japanese script structure

## Verified sample

First verified sample: 108 seconds, 1920x1080, original story in Japanese, 3 Japanese voices, vertical Japanese bubble text, hard Japanese subtitles, full bleed cells, right to left reveal, emotion scaled text. Frames and audio were checked before delivery.

## Note

Use a reference video only for format and technique. Write an original story, dialogue and artwork for each new video.
