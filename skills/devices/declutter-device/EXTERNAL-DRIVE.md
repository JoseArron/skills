# External drive checklist

## Scan

- **Health, file system, and free space**: `Get-Volume` and `Get-PhysicalDisk`.
- **Speed**: many external drives report no type, and owners often call a hard disk an SSD. Time about 100 random 4 KB reads from a large file that has not been read recently. A median under 1 ms is an SSD; around 10 ms is a hard disk.
- **Existing layout**: reuse the folders and game libraries already there.
- **The drive's own clutter**: old backups, installers, and files that also exist on the computer.

Report the file system as it is. Reformatting erases the drive and is out of scope.

## What suits it

| Relocate | Keep on the computer |
| --- | --- |
| Videos, photo archives, finished projects | Active projects and anything opened daily |
| Installers and disk images | Installed programs and app data |
| Games, through the launcher's own move feature | Cloud-synced folders |
| | Linux disk images; use `wsl --manage <distro> --move <location>` on an SSD |

Dependencies and build output are cheaper to delete and rebuild than to move. Games run from a hard disk load slowly, so propose the rarely played ones.

Before relocating a git repository, check for uncommitted, unpushed, and ignored files, and name any you find in the list.

## Copy, verify, remove

1. Preview with `robocopy <source> <destination> /E /COPY:DAT /DCOPY:DAT /XJ /R:2 /W:5 /L`, then run it without `/L`. Add `/FFT` when the drive is exFAT. Exit codes 0 to 7 mean success.
2. Write SHA-256 manifests for both sides into the run folder and compare every file. Reading the copy back is the check; matching sizes are not.
3. Send the original to the trash once every hash matches.

Keep the copy and the removal as separate commands, which rules out `/MOVE`. `/MIR` and `/PURGE` delete whatever the source no longer has, so a repeat run after cleaning would erase the archive.

Copy into a folder that does not exist yet, or confirm the names do not collide.

Test whether the drive has a working recycle bin by trashing a small file you created. If the file does not arrive there, removals from the drive are **permanent**. Ask the user to eject the drive before unplugging it.

## One copy is not a backup

After a relocation the drive holds the only copy. Say which relocated files have no second copy, and suggest one for anything irreplaceable.
