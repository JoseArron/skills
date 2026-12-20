---
name: declutter-device
description: "Free up and organize storage on a computer, phone, or external drive: scan, propose one list of removals and moves, act on approval, then sort what remains. Use when a device is full or cluttered, or files need moving to another drive."
---

# Declutter Device

Every file that leaves its place goes through the **list**: scanned, sized, and approved by the user before anything touches it. Clean first, organize second, so nobody sorts files that are about to go.

## Glossary

- **Candidate**: a file, folder, or app proposed for removal or relocation.
- **Removal**: taking a candidate off the device through its own uninstaller or cleaner, or through the trash.
- **Relocation**: copy to another device, verify, then remove the original.
- **Irreplaceable**: content nobody can download, reinstall, or rebuild, such as photos and personal documents.
- **Second copy**: a separate copy on another device or service that survives losing this one. The copy a relocation makes is not a second copy, because the original goes away.

## Device checklists

Read the checklist for each device in scope before scanning it:

- [COMPUTER.md](COMPUTER.md): caches, installed apps, cloud folders, the recycle bin.
- [PHONE.md](PHONE.md): photos, apps, and files over USB.
- [EXTERNAL-DRIVE.md](EXTERNAL-DRIVE.md): what suits the drive, and copying to it safely. Read it for any relocation.

## Process

### 1. Scope

Settle which devices are in scope, what the user wants (space, order, or both), and what they already cleaned. Create a run folder outside every folder being cleaned; default to `~/declutter/<date>/`. The list, hash manifests, and action log live there.

Done when each device is connected and readable, with its free space recorded.

### 2. Scan

Use read-only commands. Measure size on disk, since cloud placeholders report a size they do not use. Follow each device's checklist and keep descending into the largest folders until you can name what fills them.

Another person's folder gets one line: its name and size. Leave its contents unopened unless the user names it.

Done when the folders you can explain cover at least 90% of used space, and the rest is stated as unexplained.

### 3. Propose the list

Write `list.md`, largest first, in three groups:

| Group | What goes in it |
| --- | --- |
| **Remove** | Caches, leftovers, exact duplicates, installers for installed apps, unused apps |
| **Relocate** | Everything rarely used that suits the destination drive. Propose generously while the drive keeps 15% free. |
| **Stays until you decide** | Irreplaceable files with no second copy, and anything you could not identify |

Give each candidate a size, path, reason, method, and risk: **rebuilds itself**, **check first**, or **permanent**. Age alone is not a reason to remove a photo or document; a duplicate, a screenshot, or a verified second copy is.

When a candidate has its own cleaner or uninstaller, that is the method. Otherwise the method is the trash.

Show the user a short version in chat with total space per group, then stop for approval. One yes covers the Remove and Relocate groups as listed. Each **permanent** candidate needs its own yes that names it.

### 4. Act

Work through approved candidates only, smallest risk first, and append each action to `actions.log` with its source, destination, size, and result. A candidate that changed since the scan goes back to the user.

Relocations follow copy, verify, remove, in [EXTERNAL-DRIVE.md](EXTERNAL-DRIVE.md). A failed or partial verification keeps the original.

Done when every approved candidate is logged as done, skipped, or failed.

### 5. Organize

Run this only if the user asked for order. Propose a folder layout with a before-and-after sample from their own files. Prefer few broad folders that match how they already group things. After approval, move files and log every old and new path, so the log can reverse the run.

Leave in place anything a program finds by path: app data, game libraries, git repositories with open work, and project folders an editor has open.

### 6. Report

Compare free space with step 1. Trashed files still use space until the trash is emptied, so report that amount separately and let the user empty it. Name what failed, what still has only one copy, and the run folder's path.

## Review screen

A long list is easier to judge in a file manager than in chat. When the user has one that loads file lists or finds duplicates, offer it. Total Commander takes a list with `LOADLIST:<path>`, sizes every folder with Alt+Shift+Enter, and previews bulk renames with Ctrl+M. It has no documented unattended copy or delete, so use it for the user's review and do the actions with shell tools.
