# Portable library manifest schema (schema-only)

**Schema-only reference.** Every `<placeholder>` below is an empty structural slot, not an asset or style suggestion. Never reuse any placeholder or example term from this file as a candidate direction or asset name. Use the project's existing manifest format when one exists.

```json
{
  "title": "<Library Title>",
  "art_contract": "<path/to/art-contract.md>",
  "assets": [
    {
      "id": "<asset-id>",
      "title": "<Asset Title>",
      "file": "exports/<asset-id>.<ext>",
      "preview": "exports/<asset-id>-preview.<ext>",
      "source": "sources/<asset-id>.<source-ext>",
      "kind": "<asset-kind>",
      "tags": ["<tag-1>", "<tag-2>"],
      "status": "draft",
      "prompt": "prompts/<asset-id>.md",
      "reference": "references/<anchor-id>.<ext>"
    }
  ]
}
```

Paths are relative to the manifest directory. Only `id`, `title`, and `file` are required per asset, and every `id` must be unique. Include optional fields only for real files and verified decisions. `reference` points to a local visual anchor; record remote attribution in notes or an extra provenance field.

The gallery builder validates `art_contract`, `file`, `preview`, `source`, `prompt`, and `reference` paths and requires every referenced file to exist inside the library directory. Use `preview` when the browser cannot render `file` directly (such as 3D or raw source formats). `status` reflects actual review state (`draft`, `selected`, or `rejected`).

```text
python path/to/build-asset-library/scripts/build_gallery.py path/to/library/manifest.json --output index.html
```

`--output` is relative to the manifest directory and must stay inside it (default: `index.html`). The builder writes only HTML and links directly to source and export files without repackaging them.
