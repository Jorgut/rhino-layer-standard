# Rhino Layer Standard for Architecture & Spatial Design

A practical Rhino layer management standard for architecture, interior design, exhibition design, and spatial interaction projects.

Developed by **INF. STUDIO × Archintera** as a public-facing workflow template for small studios, independent designers, and multidisciplinary teams working across Rhino, CAD, Enscape, D5 Render, Twinmotion, Blender, and Unity.

## What this includes

- A public Rhino layer naming and hierarchy standard.
- A recommended nested layer tree for architecture, interiors, rendering, references, and interactive spatial systems.
- A Block hygiene rule to prevent undeletable “ghost layers”.
- A sandbox workflow for importing or copy-pasting external models.
- Cross-software export guidance for CAD, rendering tools, and interactive engines.
- A Rhino Python script that creates the standard layer tree automatically.

## Repository structure

```text
docs/
  Rhino_Layer_Standard_Public.md
  Rhino_Layer_Standard_Public.pdf
scripts/
  generate_rhino_layers.py
README.md
LICENSE
.gitignore
```

## Quick start

1. Open Rhino.
2. Run `RunPythonScript` from the Rhino command line.
3. Select `scripts/generate_rhino_layers.py`.
4. Save the resulting empty Rhino file as your project or studio template.

## Suggested layer logic

```text
00_CTRL       Project controls, grid, levels, boundaries
01_SITE       Site, terrain, roads, paving, exterior objects
02_BUILDING   Main architectural model
03_INTERIOR   Interior architecture, furniture, lighting, details
04_INTERACTIVE Spatial interaction hardware, displays, sensors, projection cones
05_RENDER     Render-only objects, cameras, lights, entourage
90_REFERENCE  CAD, client models, consultant references
99_TEMP       Incoming imports, temporary archive, cleanup zone
```

## Why `90_REFERENCE` and `99_TEMP`?

They are intentionally placed at the end of the layer list. They are not production model layers. `90_REFERENCE` is for locked reference material, while `99_TEMP` is for imported, temporary, or archived material that should be reviewed and cleaned.

## License

Released under the MIT License.

## Credits

Created and maintained by **INF. STUDIO × Archintera**.
