---
name: build-asset-library
description: "Produce and organize a consistent reusable visual asset set with sources, exports, a manifest, and a local gallery. Use for reusable visual kits."
---

# Build an asset library

Deliver a reusable asset set that the user can locate, preview, verify, and drop into production without re-deriving the art direction per file.

## 1. Inventory and plan the set

Read the selected art contract, approved anchors, any existing library manifest, and destination uses. Inventory what exists before creating files. Scope the list to what the requested deliverable needs rather than expanding a small request into an exhaustive catalog.

Define stable asset IDs, filenames, target dimensions, background or transparency rules, viewing scales, and export formats. Keep editable sources separate from exports. Track explicit review states (`draft`, `selected`, `rejected`); a file on disk is not approval.

## 2. Produce to a shared contract

Use the established vector or code system where it fits the medium. For raster production, load the harness's available image-generation skill and use `write-image-prompts` for generator instructions; for code-built sets, use `create-procedural-art`.

Start with one representative sample when the visual direction is unresolved or costly to repeat. Once a direction is selected, carry consistent `form/proportion`, `edge/surface`, `color/value`, `space/composition`, `typography/marks`, and `light/camera` rules across the full set.

Verify representative assets inside their real destination context (page, layout, screen, video frame, print size, or live scene), checking scale and background compatibility rather than relying on an isolated contact sheet alone.

## 3. Catalog actual files and build the gallery

Follow the project's existing manifest format when present. Otherwise read [MANIFEST.md](MANIFEST.md) as a **schema-only** JSON shape; never reuse any placeholder or example term from this skill as a candidate direction or asset name. Record only actual sources, exports, prompts or parameters, local anchors, and review states without fabricating provenance for prior files.

When browsing is part of the request, provide a preview gallery displaying previews, titles, tags, review states, and links to real files. Render transparent assets over a contrast checkerboard or target substrate; preview animations as playable media; give 3D assets a viewer or clearly labeled renders.

For a dependency-free local library, run `scripts/build_gallery.py` with the environment's Python and keep its HTML output inside the library directory. For an interactive application editor, follow the application stack instead.

## 4. Verify and hand over

Verify every manifest path, link, and requested export dimension or format. Visually inspect representative assets and a multi-asset overview for alpha edges, cropping, and substrate contrast. Open the generated gallery and test search and file links. Preserve unrelated and previously selected assets during revisions.

Deliver the library root, manifest, gallery (when requested), editable sources, and exports. Report any draft or unchecked outputs accurately.

**Done when:** all manifest paths resolve to real files, representative exports pass destination-context visual inspection (or uninspected limits are stated), and gallery search and links work.
