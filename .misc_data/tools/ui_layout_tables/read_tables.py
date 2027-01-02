#!/usr/bin/env python3
"""Read the lookup tables (PHXEN files) of the Anno 1800 UI layouts. Read only, never writes to the source.

  python3 read_tables.py FILE [FILE ...]      print the tables
  python3 read_tables.py --csv FILE           the same as CSV
  python3 read_tables.py --find TEXT FOLDER   list all entries that contain TEXT (path, GUID or #rrggbb)
"""
import csv, os, struct, sys, uuid

# Keys are stored as numbers only. These names are deduced from the text GUID and image of each row
# in 16e14cdd-0d1a-4421-bf06-c7b7e8ed1265, they are not in the file.
NAMES = {
    '5c937d15': 'RandomQuest?', '55aad1a1': 'MainQuest', '5be45444': 'TutorialQuest', '584b4aa5': 'ExplorationQuest?',
    '5045e836': 'AnarchistQuest', '50e40ac8': 'SunkenTreasure', '5663356a': 'like MainQuest?',
    '5b4ffe1d': 'ThePassageQuest', '59ae1ef2': 'LandOfLionsQuest', '5fe697bb': 'GGJQuest', '578065c1': 'Scenario2Quest',
    '5912048a': 'DLC11Quest', '508531af': 'Scenario3Quest', '50c277ec': 'Scenario4Quest', '52876eef': 'DLC12Quest?',
}
COLOR = bytes.fromhex('c196d333')
RGB = bytes.fromhex('ed6797a70470')


class Reader:
    def __init__(self, data, pos=0):
        self.d, self.p = data, pos

    def take(self, n):
        if self.p + n > len(self.d):
            raise ValueError(f'end of file at {self.p}')
        self.p += n
        return self.d[self.p - n:self.p]

    def expect(self, hexbytes):
        want, at = bytes.fromhex(hexbytes), self.p
        got = self.take(len(want))
        if got != want:
            raise ValueError(f'offset {at}: expected {want.hex()}, found {got.hex()}')

    def u8(self):
        return self.take(1)[0]

    def u32(self):
        return struct.unpack('<I', self.take(4))[0]

    def count(self):  # 7 bits per byte, low part first
        v = s = 0
        while True:
            b = self.u8()
            v |= (b & 127) << s
            s += 7
            if b < 128:
                return v

    def value(self):
        at, tag = self.p, self.u8()
        if tag == 0x01:
            return 'bool', str(bool(self.u8()))
        if tag == 0x07:
            return 'int', str(struct.unpack('<i', self.take(4))[0])
        if tag == 0x08:
            return 'uint', str(self.u32())
        if tag in (0x10, 0x11, 0x12):
            n = tag - 0x0f
            return f'float{n if n > 1 else ""}', ', '.join(f'{x:g}' for x in struct.unpack(f'<{n}f', self.take(4 * n)))
        if tag == 0x17:
            n = self.count()
            if n:
                self.expect('01')
            return 'text', self.take(n).decode('utf-8')
        if tag == 0x40:
            self.expect(COLOR.hex() + '0200' + COLOR.hex() + '0470')
            if self.u8():
                self.take(20)
            ref = self.u32()
            self.expect('0200' + RGB.hex())
            return 'color', '#' + self.take(3).hex() + (f' (style {ref:08x})' if ref else '')
        raise ValueError(f'offset {at}: unknown value type {tag:#04x}')


def read(path):
    data = open(path, 'rb').read()
    if data[:5] != b'PHXEN':
        raise ValueError('not a PHXEN file')
    guid = os.path.basename(path)
    start = data.find(b'\x02' + uuid.UUID(guid).bytes_le + bytes.fromhex('22811bb80470'))
    if start < 0:
        raise ValueError('own GUID not found, the file name must be the original one')
    r = Reader(data, start + 1 + 16 + 6)
    r.u32()
    keys = []
    for _ in range(r.count()):
        r.expect('02000e4695910240')
        keys.append(f'{r.u32():08x}')
    tables = []
    for _ in range(r.count()):
        r.expect('02004f9070df0578')
        tid, r_type = f'{r.u32():08x}', r.u32()
        rows = {}
        for _ in range(r.count()):
            r.expect('020092225f690360')
            k = f'{r.u32():08x}'
            r.expect('00')
            at = r.p
            rows[k] = (at, *r.value())
        if r.u8():  # reference to another layout object
            r.expect('22811bb8')
            r.take(16)
        tables.append((tid, r_type, rows))
    if r.p != len(data):
        raise ValueError(f'{len(data) - r.p} bytes left at offset {r.p}')
    return keys, tables


def main(args):
    if not args or args[0] in ('-h', '--help'):
        print(__doc__)
        return 0
    if args[0] == '--find':
        text, bad = args[1].lower(), 0
        for f in sorted(os.listdir(args[2])):
            p = os.path.join(args[2], f)
            if f.endswith('.xml') or not os.path.isfile(p) or open(p, 'rb').read(5) != b'PHXEN':
                continue
            try:
                for tid, _, rows in read(p)[1]:
                    for k, (at, kind, v) in rows.items():
                        if text in v.lower():
                            print(f'{f}  table {tid}  key {k}  {kind}  {v}')
            except ValueError as e:
                bad += 1
                print(f'{f}: {e}', file=sys.stderr)
        return bool(bad)
    as_csv = args[0] == '--csv'
    out = csv.writer(sys.stdout, lineterminator='\n')
    if as_csv:
        out.writerow(('file', 'table', 'key', 'name', 'offset', 'type', 'value'))
    for p in args[as_csv:]:
        keys, tables = read(p)
        if not as_csv:
            print(f'{os.path.basename(p)}: {len(keys)} keys, {len(tables)} tables')
        for tid, _, rows in tables:
            if not as_csv:
                print(f'\ntable {tid}')
            for k, (at, kind, v) in rows.items():
                if as_csv:
                    out.writerow((os.path.basename(p), tid, k, NAMES.get(k, ''), at, kind, v))
                else:
                    print(f'  {k}  {NAMES.get(k, ""):<20} {kind:<7} {v or "-"}')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
