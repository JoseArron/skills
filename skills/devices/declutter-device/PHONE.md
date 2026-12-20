# Phone checklist

Commands here are for Android over `adb`. An iPhone has no equivalent: import its photos to the computer, and give the user on-device steps for the rest.

## Connect

The user turns on USB debugging and accepts the prompt on the phone. Confirm with `adb devices`. At the end, suggest turning debugging off again.

## Scan

- **Space**: `adb shell df -h /sdcard`.
- **Folders**: `du` over `/sdcard`: camera, screenshots, downloads, chat media, screen recordings. Treat `Android/data` as look-only, because apps own it.
- **Trash**: files named `.trashed-*` still use space until they expire, about 30 days after deletion.
- **Apps**: `pm list packages -3` for what the user installed, `dumpsys diskstats` for sizes, `dumpsys usagestats` for last use. A missing last-use entry does not prove an app is unused.

Start from what is installed now. The user may have just removed apps, and `diskstats` is cached, so it can still show them.

## Photos and videos

The user deletes these on the phone; the agent copies and verifies.

1. Pull into a new, empty folder on the destination: `adb pull -a <folder> <destination>`. `-a` keeps the modified time, and a pull overwrites files with the same name.
2. Compare `adb shell sha256sum` with `Get-FileHash` for every file.
3. Establish the second copy. A cloud backup counts once the user confirms it is complete and at a quality they accept.
4. Give the user the on-device step. In Google Photos, **Free up space** and **Delete from device** remove only the phone's copy. The ordinary **Delete** removes the cloud copy too.

Without a second copy, the originals stay on the phone.

## Other files

`adb shell rm` has no trash and no undo, so every file deleted this way is **permanent**. Use it for downloads, installers, and similar replaceable files, with the exact paths approved.

## Apps

Prefer the first that fits:

1. **Archive** (`adb shell pm archive <package>`, on phones that support it): frees the app's space and keeps its data.
2. **Uninstall** (`adb shell pm uninstall <package>`): removes the app and its data, so it is **permanent**. Chat, authenticator, and note apps can hold data that exists only on the phone; have the user back it up inside the app first.
3. **Disable** (`adb shell pm disable-user --user 0 <package>`): for preinstalled apps, which free little space when removed.

`pm clear` wipes an app's data; it is not a cache cleaner.
