# Rhino Layer Management Standard for Architecture & Spatial Design

Developed by **INF. STUDIO × Archintera**  
Version: 1.0 Public Draft  
License: MIT

---

## 01. Purpose

This document provides a practical Rhino layer management standard for architecture, interior design, exhibition design, and spatial interaction projects.

The goal is to make Rhino models easier to read, hand over, render, export, and clean. The standard is designed for small to mid-sized design teams that work across Rhino, CAD, Enscape, D5 Render, Twinmotion, Blender, and Unity.

Layer management should support four outcomes:

1. Fast object location.
2. Fast visibility control.
3. Clean export to drawings, renderers, and interactive engines.
4. Reliable model handoff between collaborators.

---

## 02. Naming rules

Actual Rhino layer names should use English only. Avoid Chinese characters, spaces, punctuation-heavy names, and unclear labels such as `Final_Final`, `Layer 01`, or `New Layer`.

Use underscores `_` as separators.

Recommended examples:

```text
BLDG_Wall_Ext
INT_Furniture
IT_Display
REF_CAD_2D
TEMP_Incoming
```

Avoid:

```text
A-外墙
B Slab
最终模型_02
TEMP_Incoming (隔离区)
```

---

## 03. Recommended nested layer tree

```text
├── 00_CTRL
│   ├── CTRL_Grid
│   ├── CTRL_Level
│   └── CTRL_Boundary
├── 01_SITE
│   ├── SITE_Terrain
│   ├── SITE_Road_Paving
│   └── SITE_Furniture
├── 02_BUILDING
│   ├── BLDG_Structure
│   ├── BLDG_Wall_Ext
│   ├── BLDG_Glass_Ext
│   ├── BLDG_Stair_Ramp
│   └── BLDG_Roof
├── 03_INTERIOR
│   ├── INT_Wall
│   ├── INT_Floor
│   ├── INT_Ceiling
│   ├── INT_Furniture
│   ├── INT_Lighting
│   └── INT_Detail
├── 04_INTERACTIVE
│   ├── IT_Hardware
│   ├── IT_Display
│   ├── IT_Conduit
│   ├── IT_Cone
│   └── IT_Trigger_Area
├── 05_RENDER
│   ├── RND_Lighting
│   ├── RND_Camera
│   ├── RND_Entourage
│   └── RND_Props
├── 90_REFERENCE
│   ├── REF_CAD_2D
│   ├── REF_Client_Model
│   └── REF_Consultant
└── 99_TEMP
    ├── TEMP_Incoming
    └── TEMP_Archive
```

### Why use `90_REFERENCE` and `99_TEMP`?

The numbers `90` and `99` are sorting tools. They place non-production layers at the end of the Rhino layer list.

- `90_REFERENCE` is for CAD underlays, client models, consultant models, survey data, and image references.
- `99_TEMP` is for imported content, temporary content, backup geometry, and model cleanup.

This leaves room to add new production systems later, such as `06_LANDSCAPE`, `07_LIGHTING`, or `08_MEP`, without moving reference and temporary layers into the middle of the production model.

---

## 04. Layer categories

### `00_CTRL`

Use this layer group for project control information only. Do not place formal design geometry here.

Typical content:

- Grids.
- Levels.
- Site boundaries.
- Set-out points.
- North arrows.
- Section and elevation markers.

### `01_SITE`

Use this layer group for formal site geometry.

Typical content:

- Terrain.
- Roads.
- Paving.
- Outdoor platforms.
- Retaining walls.
- Exterior furniture and signage.

### `02_BUILDING`

Use this layer group for the main architectural model.

For multi-building projects, duplicate this structure with building prefixes such as `A_`, `B_`, or `C_`.

Example:

```text
02_A_BUILDING
03_B_BUILDING
04_SHARED
```

### `03_INTERIOR`

Use this layer group for interior architecture and spatial fit-out elements.

Typical content:

- Interior walls.
- Floors.
- Ceilings.
- Fixed and loose furniture.
- Display furniture.
- Lighting fixtures.
- Details and trims.

### `04_INTERACTIVE`

Use this layer group for spatial interaction, exhibition technology, and immersive media design.

Typical content:

- Sensors.
- Audio devices.
- LED screens.
- Projection devices.
- Cable trays and conduits.
- Projection cones.
- Trigger areas and interactive boundaries.

Recommended visual rule:

- Set `IT_Cone` to a semi-transparent bright green or cyan material to make projection ranges visible during design coordination.
- Keep `IT_Trigger_Area` geometry simple, especially if it will be exported to Unity or another real-time engine.

### `05_RENDER`

Use this layer group for render-only items that should not be confused with formal design geometry.

Typical content:

- Render lights.
- Render cameras.
- People.
- Cars.
- Plants.
- Props.
- Background objects.

### `90_REFERENCE`

Use this layer group for reference material only.

Recommended rules:

- Lock reference layers by default.
- Do not model formal geometry directly on reference layers.
- Use `_REF` naming when importing client or consultant models.
- Hide or exclude reference layers before formal export unless they are intentionally required.

### `99_TEMP`

Use this layer group as a sandbox and cleanup zone.

Recommended rules:

- Use `TEMP_Incoming` for imported files or copied objects that have not been cleaned.
- Use a strong red layer color to make unclassified content visually obvious.
- Use `TEMP_Archive` for old options or backup geometry that should stay out of exports.
- Review and purge this layer group before major handoffs.

---

## 05. Block hygiene rule

Undeletable Rhino layers often come from Block definitions. A layer may appear empty but still be referenced by geometry inside a Block definition.

Recommended Block rule:

1. Before creating a Block, move all internal geometry to `Default`.
2. For single-material Blocks, set Color, Material, and Linetype to `By Parent`.
3. For multi-material Blocks, object-level materials may be assigned, but internal geometry should still remain on `Default`.
4. Place only the Block instance itself on the target category layer, such as `03_INTERIOR > INT_Furniture`.

This keeps layer visibility controlled by the Block instance and reduces ghost-layer problems when cleaning the file.

---

## 06. Import sandbox workflow

When importing external assets, CAD files, furniture, or consultant models, use a sandbox workflow.

Recommended steps:

1. Set `99_TEMP > TEMP_Incoming` as the active layer.
2. Import or paste external geometry.
3. Inspect the imported layers and Blocks.
4. Move cleaned geometry to the correct production layer.
5. Edit imported Blocks so internal geometry is placed on `Default`.
6. Run `Purge` after cleanup.

This workflow is especially useful for cross-platform collaboration where some collaborators cannot rely on Worksession and instead copy-paste objects between Rhino files.

---

## 07. Cross-software workflow notes

### CAD export

Rhino nested layers may become flattened during DWG export. To avoid name conflicts, each sublayer should carry a unique professional prefix, such as:

```text
BLDG_Structure
INT_Wall
IT_Display
REF_CAD_2D
```

Before exporting:

- Hide or remove `90_REFERENCE` unless reference content is required.
- Hide or remove `99_TEMP`.
- Confirm drawing scale and units.

### Enscape

Use Rhino layer materials consistently. Keep geometry material assignment as `By Layer` whenever possible.

Useful material keywords include:

- `Glass` / `Glazing`.
- `Mirror` / `Chrome`.
- `Grass`.
- `Water`.

### D5 Render and Twinmotion

Avoid reusing the same material name for objects that need independent editing in the render engine.

Example:

```text
Mat_Wall_Wood
Mat_Table_Wood
```

This prevents unrelated objects from being merged under the same material slot.

### Blender / Unity / real-time engines

Rhino layers often become object hierarchy or collection structure in downstream tools.

Recommended rules:

- Keep `04_INTERACTIVE` organized for developers and interaction designers.
- Simplify trigger zones into boxes or simple meshes.
- Avoid using complex architectural Breps as physics colliders.
- Convert NURBS geometry into controlled polygon meshes before real-time use.

---

## 08. Daily model cleanup checklist

Before handing off or archiving a Rhino model:

1. Run `Purge` and remove unused layers, Blocks, materials, linetypes, text styles, and groups.
2. Run `ClearAllMeshes` to remove display/render mesh caches and reduce file size.
3. Run `ShrinkTrimmedSrf` on trimmed surfaces where appropriate.
4. Run `ReduceMesh` on high-polygon imported assets.
5. Confirm `90_REFERENCE` and `99_TEMP` are hidden or excluded from formal exports.

---

## 09. Automation script

This repository includes a Rhino Python script:

```text
scripts/generate_rhino_layers.py
```

Run it in Rhino with `RunPythonScript` to generate the full layer tree automatically.

After running the script, save the empty Rhino file as a reusable studio or project template.

---

## 10. Credits

This public standard was developed by **INF. STUDIO × Archintera** as a practical resource for architecture and spatial design workflows.
