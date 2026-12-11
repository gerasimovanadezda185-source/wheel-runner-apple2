# Wheel Runner - Apple II

An original, proprietary-free side-scrolling rider game with an Apple II DOS 3.3-style disk image.

## Files

- `HAPPY.BAS`: Apple II Applesoft BASIC source.
- `wheel_runner.dsk`: 143,360-byte DSK disk image containing `HAPPY.BAS`.
- `index.html`: A browser preview using the same simple rider and terrain idea.
- `build_disk.py`: Rebuild the disk image and verify its size.

Open `index.html` in a browser for the playable preview. Controls: arrow keys or A/D, Z/W/Space to jump, R/Enter to restart.

In an Apple II emulator, mount `wheel_runner.dsk`, run `CATALOG`, then load and run `HAPPY.BAS` if the emulator supports loading text files. The disk source is intentionally plain text for easy editing.
