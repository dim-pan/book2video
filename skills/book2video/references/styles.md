# Styles

Ask the user which look they want before casting (default: photoreal). The style decides two bible fields:
`style` (appended to every shot prompt and location plate) and `ref_backdrop` (for character and extras
references). References must be rendered **in the same style as the film**: a photoreal portrait animated as a
cartoon drifts, and so does the opposite.

| Preset | `style` | `ref_backdrop` |
|---|---|---|
| **photoreal** (tested) | Photoreal live-action film, 35mm anamorphic lens, natural motivated light, rich colour, fine film grain. | Plain mid-grey seamless studio backdrop, soft even key light, sharp focus, photoreal. |
| **3d-animated** | High-end 3D animated feature film look: stylised proportions, expressive faces, soft global illumination, subsurface skin, vivid saturated colour, cinematic depth of field. | Plain soft-grey background, character turnaround lighting, clean 3D render. |
| **2d-animated** | Hand-drawn 2D animated film: clean ink line art, flat cel shading with soft gradients, painted backgrounds, warm palette, 24 fps animation feel. | Plain off-white background, clean line art model sheet, flat lighting. |
| **anime** | Anime feature film: crisp line art, cel shading, luminous painted skies, detailed backgrounds, dramatic lighting and camera angles. | Plain light background, anime character model sheet, flat lighting. |
| **cartoon** | Bold cartoon series look: thick outlines, simple shapes, bright flat colours, exaggerated expressions and snappy motion. | Plain white background, cartoon model sheet. |
| **storybook** | Children's storybook illustration come to life: soft watercolour and gouache textures, paper grain, gentle pastel palette, painterly backgrounds. | Plain warm paper background, watercolour character illustration. |
| **stop-motion** | Stop-motion claymation film: handmade clay and felt characters with visible fingerprints, miniature practical sets, soft tabletop lighting, slightly stepped motion. | Plain grey tabletop backdrop, a single clay figure, soft studio light. |
| **graphic-novel** | Graphic novel in motion: heavy black ink, cross-hatching, limited palette with one accent colour, dramatic chiaroscuro and comic framing. | Plain white background, inked character model sheet. |
| **oil-painting** | Moving oil painting: thick visible brushstrokes, rich classical palette, painterly light like old master paintings. | Plain dark umber painted background, classical portrait study. |

Only **photoreal** has been tested end to end so far. For any other preset, render the cast first and show the user
before spending on video; if identity drifts between shots, add "in the exact art style of the references" to the
shot prompt's role line.

Rules for every style:
- Never name a studio, franchise or living artist ("Pixar", "Ghibli", "in the style of X"): describe the look.
- Keep the user's words if they describe their own style; turn adjectives into concrete visual terms (line,
  shading, palette, texture, lens).
- The same `style` text goes on every shot, every plate and every reference: one look per film.
