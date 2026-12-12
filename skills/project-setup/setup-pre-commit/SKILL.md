---
name: setup-pre-commit
description: "Set up Husky pre-commit hooks with lint-staged (using the repo's formatter/linter), typecheck, and tests."
disable-model-invocation: true
---

# Setup Pre-Commit Hooks

## What This Sets Up

- **Husky** pre-commit hook
- **lint-staged** running the repo's existing formatter/linter (or Prettier if none is configured) on staged files
- **typecheck** and **test** scripts in the pre-commit hook (when present in `package.json`)

## Steps

### 1. Detect package manager and existing tooling

- **Package manager**: check for `package-lock.json` (npm), `pnpm-lock.yaml` (pnpm), `yarn.lock` (yarn), `bun.lockb` (bun). Use whichever is present. Default to npm if unclear.
- **Formatter / linter**: check `package.json` and root config files for Biome (`biome.json`), ESLint (`eslint.config.*`, `.eslintrc*`), Oxlint, dprint, or Prettier (`.prettierrc*`, `prettier.config.*`). Use the repo's existing formatter/linter rather than adding Prettier alongside another formatter.

### 2. Install dependencies

Install as devDependencies:

```
husky lint-staged
```

Also install `prettier` only if the repo has no formatter configured yet.

### 3. Initialize Husky

```bash
npx husky init
```

This creates `.husky/` dir and adds `prepare: "husky"` to package.json.

### 4. Create `.husky/pre-commit`

Write this file (no shebang needed for Husky v9+):

```
npx lint-staged
npm run typecheck
npm run test
```

**Adapt**: Replace `npm` with detected package manager. If repo has no `typecheck` or `test` script in package.json, omit those lines and tell the user.

### 5. Create `.lintstagedrc`

Configure `lint-staged` for the formatter/linter detected in Step 1. For example, with Biome:

```json
{
  "*": "biome check --write --no-errors-on-unmatched"
}
```

Or with Prettier (when Prettier is the repo's formatter):

```json
{
  "*": "prettier --ignore-unknown --write"
}
```

### 6. Create `.prettierrc` (only if using Prettier and missing)

Skip this step if the repo uses another formatter (e.g. Biome) or already has a Prettier config. Otherwise use these defaults:

```json
{
  "useTabs": false,
  "tabWidth": 2,
  "printWidth": 80,
  "singleQuote": false,
  "trailingComma": "es5",
  "semi": true,
  "arrowParens": "always"
}
```

### 7. Verify

- [ ] `.husky/pre-commit` exists and is executable
- [ ] `.lintstagedrc` exists and targets the repo's formatter/linter
- [ ] `prepare` script in `package.json` is `"husky"`
- [ ] Formatter config exists
- [ ] Run `npx lint-staged` (or the detected package manager equivalent) to verify it works

Report the created/updated files and verification results to the user. Do not stage or commit automatically; commit only if the user explicitly asks.

## Notes

- Husky v9+ doesn't need shebangs in hook files
- The pre-commit runs lint-staged first (fast, staged-only), then full typecheck and tests (when configured)
