#!/usr/bin/env python3
from pathlib import Path

SECTOR_SIZE = 256
TRACKS = 35
SECTORS = 16
DISK_SIZE = TRACKS * SECTORS * SECTOR_SIZE
root = Path(__file__).resolve().parent


def dos_sector(track, sector):
    return (track * SECTOR_SIZE * SECTORS) + (sector * SECTOR_SIZE)


def encode_filename(name):
    raw = name.upper().encode("ascii")[:30]
    return raw + b"\xa0" * (30 - len(raw))


disk = bytearray([0] * DISK_SIZE)

vtoc = dos_sector(17, 15)
disk[vtoc + 1] = 254
disk[vtoc + 2] = 0x22
disk[vtoc + 3] = 17
disk[vtoc + 4] = 15
disk[vtoc + 48:vtoc + 52] = b"\x00\x00\x00\x00"

catalog = dos_sector(17, 0)
disk[catalog] = 0
disk[catalog + 1] = 0

source = (root / "HAPPY.BAS").read_bytes()
first_ts = dos_sector(18, 0)
used_sectors = 1
chunks = [source[i:i + 256] for i in range(0, len(source), 256)]

ts_sectors = []
for index, chunk in enumerate(chunks):
    track = 18 + index // 13
    sector = index % 13
    while track == 17:
        track += 1
    ts_sectors.append((track, sector))
    position = dos_sector(track, sector)
    disk[position:position + len(chunk)] = chunk
    used_sectors += 1

ts_track, ts_sector = 18, 14
for index, (track, sector) in enumerate(ts_sectors):
    if index % 122 == 0:
        ts_position = dos_sector(ts_track, ts_sector)
        disk[ts_position] = 0
        disk[ts_position + 1] = 0
        disk[ts_position + 12:ts_position + 14] = bytes((track, sector))
    else:
        ts_position = dos_sector(ts_track, ts_sector)
        pair = 12 + (index % 122) * 2
        disk[ts_position + pair:ts_position + pair + 2] = bytes((track, sector))
    used_sectors += 1

entry = catalog + 11
disk[entry] = 0x01
disk[entry + 1] = ts_track
disk[entry + 2] = ts_sector
disk[entry + 3:entry + 33] = encode_filename("HAPPY.BAS")
disk[entry + 33:entry + 35] = (used_sectors).to_bytes(2, "little")

output = root / "wheel_runner.dsk"
output.write_bytes(disk)
print(f"Wrote {output} ({len(disk)} bytes)")
