# Styles

Ask the user which look they want (default: photoreal). The style decides two bible fields:
`style` (appended to every shot prompt and location plate) and `ref_backdrop` (for character and extras
references). Render the references in the same style as the shots: mixing them makes faces drift.

| Preset | `style` | `ref_backdrop` |
|---|---|---|
| **photoreal** (tested) | Photoreal live-action film, 35mm anamorphic lens, natural motivated light, rich colour, fine film grain. | Plain mid-grey seamless studio backdrop, soft even key light, sharp focus, photoreal. |
| **3d-animated** (tested) | High-end 3D animated feature film look: stylised proportions, expressive faces, soft global illumination, subsurface skin, vivid saturated colour, cinematic depth of field. | Plain soft-grey background, character turnaround lighting, clean 3D render. |
| **2d-animated** | Hand-drawn 2D animated film: clean ink line art, flat cel shading with soft gradients, painted backgrounds, warm palette, 24 fps animation feel. | Plain off-white background, clean line art model sheet, flat lighting. |
| **anime** | Anime feature film: crisp line art, cel shading, luminous painted skies, detailed backgrounds, dramatic lighting and camera angles. | Plain light background, anime character model sheet, flat lighting. |
| **cartoon** | Bold cartoon series look: thick outlines, simple shapes, bright flat colours, exaggerated expressions and snappy motion. | Plain white background, cartoon model sheet. |
| **storybook** | Children's storybook illustration come to life: soft watercolour and gouache textures, paper grain, gentle pastel palette, painterly backgrounds. | Plain warm paper background, watercolour character illustration. |
| **stop-motion** | Stop-motion claymation film: handmade clay and felt characters with visible fingerprints, miniature practical sets, soft tabletop lighting, slightly stepped motion. | Plain grey tabletop backdrop, a single clay figure, soft studio light. |
| **graphic-novel** | Graphic novel in motion: heavy black ink, cross-hatching, limited palette with one accent colour, dramatic chiaroscuro and comic framing. | Plain white background, inked character model sheet. |
| **oil-painting** | Moving oil painting: thick visible brushstrokes, rich classical palette, painterly light like old master paintings. | Plain dark umber painted background, classical portrait study. |

The `style` is the look only (medium, lens, grain, colour). Never put time of day, weather, light or a setting
in it ("summer daylight, dappled forest light" turned night feasts and church interiors into sunny woods); each
shot states its own. Photoreal and 3D animated are tested end to end; tell the user when they pick an untested preset. The user can
also name any look they want (a studio, an artist, a film, their own description): use their words. If identity
drifts between shots in a stylised look, add "in the exact art style of the references" to the role line.
