# UI layout tables

Reads the lookup tables in `data/ui/studio/generated/` (files that start with `PHXEN`): colours, text GUIDs and image paths per type. Read only.

```bash
python3 read_tables.py <file>                     # print
python3 read_tables.py --csv <file>               # CSV, with the byte offset of each value
python3 read_tables.py --find '#69a62b' <folder>  # which table holds this colour, path or GUID
```

- Keep the original file name, the script looks for that GUID in the file.
- All 219 `PHXEN` files of the game parse to the last byte.
- **These files are not FileDB.** FileDBReader rejects them, so no FileFormat XML can help.
- Keys are numbers. How they come from the names is unknown. The names shown exist only for the quest types (`16e14cdd-...`) and are deduced from text GUID and image; `?` marks a guess.
- The other layout files (`PHXWI` widgets, `PHXIM` images, `PHXSC` scenes, `PHXTS` text styles) are not covered.
- Whether the game loads a changed layout file from a mod is untested.
