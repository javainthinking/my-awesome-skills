# Portrait prompts (codex image generation)

`gen_portrait.sh` already appends the identity-keeping, photoreal, no-text and
2:3 instructions. Write only the scene part. Replace the colours with the
video's theme (`--bg`, `--or`).

## Choosing reference photos (`pick_photos.py`)
- Prefer a clear frontal or 3/4 face, even light, eyes visible, and no hat, sunglasses or heavy filter.
- Use 1–3 references of the **same** person. Give a closer face crop first if the best photo is a wide shot.
- Match the vibe: a professional or smart-casual photo works better for a business topic.

## cover (headline space on top, chart behind)
```
Create a YouTube/Douyin-style vertical video cover photo of this person as a tech-business analyst presenting. They stand at the lower-middle of the frame, upper body visible, wearing a dark navy band-collar shirt, one hand raised mid-gesture as if explaining a key point, confident and engaged expression looking at the camera. Background: a moody dark warm-brown studio (#1f1512) with a large glowing orange (#FF6A1F) translucent holographic <TOPIC VISUAL: bar chart and rising line graph / world map / rocket trajectory …> floating behind and beside them, soft orange rim light on the shoulder and hair, <TOPIC TEXTURE: subtle grid of small glowing app-icon-like squares> fading into the dark. Leave the TOP 40% of the frame relatively clean dark space for a big headline to be added later.
```
In the film: `#cover .img` uses `cover_bg.png` with `top:430px`, so the face sits
below the key-chart card. Check the cover still. If the card covers the face,
move `.img` down or shrink `.key`.

## host_open (hook + outro; plain backdrop so the edges blend)
```
Photo of this person as a video presenter explaining: both hands open in front of the chest, palms up, a friendly confident half-smile looking straight at the camera. Plain, flat, very dark warm brown studio backdrop (solid colour close to #1f1512) with only a subtle soft vignette, so the image edges blend into a dark video background. Soft warm key light from the front-left and a thin orange (#FF6A1F) rim light on one side. Frame from mid-thigh up, centered, with some empty space above the head. Dark navy band-collar shirt.
```
Optional variants, only if the user allows the presenter in more places:
- `host_point`: pointing up toward the upper-left as if at a chart.
- `host_think`: hand at the chin, skeptical look.

Use the same backdrop sentence for all of them.

## Check every image
- Identity: same face shape, glasses, hair. Regenerate if it drifted.
- Hands: count the fingers.
- No text, logos or watermarks.
- The background colour is close to the film `--bg`, otherwise the mask edges show.
- Size is 1024×1536. If codex returns another ratio, crop to 2:3 with PIL.
