# Computer checklist

Commands here are for Windows. On macOS or Linux, keep the checks and use that system's own cleaners and trash.

## Scan

- **System files**: page file, hibernation file, old Windows versions, temp folders, the recycle bin. Report the system-managed ones; the built-in cleaners handle the rest.
- **Installed apps and games**: size, and last use where the app or launcher records it.
- **Caches**: browsers, package managers, SDKs, emulators, containers, models.
- **Dependencies and build output** in projects untouched for six months.
- **User files**: files over 1 GB, videos, Downloads, installers, disk images.
- **Duplicates**: match by size first, then by SHA-256. The same bytes inside two app folders are not a duplicate the user can remove. Some package caches share disk space with the projects that use them, so report their savings as "up to".
- **Cloud folders**: local size against online-only size.

Walk large trees with .NET enumeration, and skip symbolic links and junctions so nothing is counted twice.

## Cloud folders

Reading an online-only file downloads it, so hashing or searching a cloud folder can fill the disk. Skip files carrying any of these attributes: `0x400000` (recall on data access), `0x40000` (recall on open), `0x1000` (offline).

Deleting a synced file deletes it on every device. To free local space, confirm syncing has finished, then drop the local copy with `attrib +u <path>`. Moving a file out of the folder also removes it from the cloud; say so in the list.

To put a synced folder on an external drive, copy and verify it there, then drop the local copy. The cloud and the drive then each hold one.

Check which accounts are still signed in. A folder named after a cloud service may have stopped syncing, which makes its files the only copy.

## Remove

Use the first method that fits:

1. The app's uninstaller, or the launcher for a game.
2. The tool's own cleaner, such as `npm cache clean --force`, `uv cache prune`, or `docker image prune`.
3. Windows Storage settings for temp files and old updates.
4. The recycle bin.

`Remove-Item` and `del` skip the recycle bin. Use this with a full path, because a relative one can delete permanently:

```powershell
Add-Type -AssemblyName Microsoft.VisualBasic
[Microsoft.VisualBasic.FileIO.FileSystem]::DeleteFile($fullPath, 'OnlyErrorDialogs', 'SendToRecycleBin')
```

`DeleteDirectory` takes the same arguments. A file too large for the bin can be deleted outright, so treat very large files as **permanent**.

These are always **permanent**, with a consequence to state:

| Action | Consequence |
| --- | --- |
| `wsl --unregister` | Deletes every file in that Linux install |
| Removing container volumes | Deletes the databases in them |
| Removing `Windows.old` | No return to the previous Windows version |
| DISM `/ResetBase` | Installed updates can no longer be uninstalled |
| `Clear-RecycleBin` without `-DriveLetter` | Empties the bin on every drive |

Broken settings found on the way, such as a bad `PATH` entry, are not clutter. Mention them in one line and move on.
