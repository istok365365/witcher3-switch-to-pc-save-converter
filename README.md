# Witcher 3 Switch to PC Save Converter

Convert **The Witcher 3: Wild Hunt** Nintendo Switch saves exported with JKSV into PC-compatible save files.

Tested with:

- PC: The Witcher 3: Wild Hunt - Complete Edition, version `4.04`
- Nintendo Switch: The Witcher 3: Wild Hunt - Complete Edition, version `4.04b`
- Export tool: JKSV
- Reliable save type: manual saves

## Requirements

- Python 3.9 or newer
- A Nintendo Switch save exported with JKSV
- A PC copy of The Witcher 3

No third-party Python packages are required.

## Quick Start

1. Download this repository and unzip it.
2. Put your JKSV-exported Witcher 3 save files into `input/`.
3. Run the converter for your operating system:

```text
Windows: run_converter_windows.bat
macOS:   run_converter_macos.command
Linux:   run_converter_linux.sh
```

4. Copy the converted save triplets from `output/` to your PC save folder. On Windows, this is usually `Documents\The Witcher 3\gamesaves`.

Each usable save should be copied as a group:

```text
Manual.example.sav
Manual.example.png
Manual.example.req
```

## Command-Line Usage

The launcher files are recommended for most users. Use these commands only if you want to run the Python script directly.

On macOS or Linux, run this from the repository root:

```bash
python3 convert_witcher3_switch_to_pc.py
```

On Windows, run this from the repository root:

```powershell
python .\convert_witcher3_switch_to_pc.py
```

Both commands do the same thing: read saves from `input/` and write converted files to `output/`. The only difference is the Python command and path style used by each operating system.

## Full Pipeline

### 1. Back Up Your Saves

Before changing anything, back up your PC save folder and your JKSV export.

The usual Windows PC save folder is:

```text
C:\Users\<your-user>\Documents\The Witcher 3\gamesaves
```

### 2. Export Your Switch Saves With JKSV

On your Switch, use JKSV to export The Witcher 3 save data. Copy the exported files to your computer.

The exported folder should contain files with names like:

```text
Manual.xxxxx.xxxxxxxx.xxxxxxx.sav
Manual.xxxxx.xxxxxxxx.xxxxxxx.png
Manual.xxxxx.xxxxxxxx.xxxxxxx.req
```

It may also include `Auto.*` and `CheckPt.*` saves. Those are skipped. Make a manual save on Switch before exporting.

### 3. Put Files Into `input/`

Copy the JKSV-exported save files into the `input/` folder.

You can copy the whole exported save folder contents. The converter ignores hidden files and only processes `.sav` files.

### 4. Run the Converter

Run the converter for your operating system:

```text
Windows: run_converter_windows.bat
macOS:   run_converter_macos.command
Linux:   run_converter_linux.sh
```

On Windows and macOS, the launcher window will stay open after it runs. Read the messages in that window to see which saves were converted and which files were skipped.

On Linux, run the launcher from a terminal:

```bash
./run_converter_linux.sh
```

If the launcher does not work, or if you want to use custom folders, run the Python script directly:

```bash
python3 convert_witcher3_switch_to_pc.py
```

### 5. Copy Converted Files to PC

Open `output/` and copy the converted manual save triplets into your PC Witcher 3 `gamesaves` folder.

Keep the `.sav`, `.png`, and `.req` files together. The `.sav` is the actual save payload, the `.png` is the thumbnail, and the `.req` file is metadata used by the game.

### 6. Load the Save In Game

Start The Witcher 3 on PC and check the load menu. If the save appears, load it and immediately create a new manual PC save.

## Command-Line Options

Use custom folders:

```bash
python3 convert_witcher3_switch_to_pc.py --input "path/to/jksv/export" --output "path/to/converted"
```

`--source` is also accepted as an alias for `--input`.

Autosaves and checkpoints are not supported. Use manual saves.

## Troubleshooting

### The script says `OXZS auto/checkpoint save skipped`

This is expected for `Auto.*` and `CheckPt.*` files. Make a manual save on Switch, export again with JKSV, and convert the `Manual.*` files.

### The save does not appear on PC

Check that you copied all three matching files:

```text
.sav
.png
.req
```

Also check that the PC and Switch versions are close enough and that both installs have the same major content/DLC setup.

### The game crashes when loading

Create and convert a fresh manual save on Switch. Avoid autosaves and checkpoints. Update both platforms to the latest available versions and make sure the same expansions are installed.

## Known Limitations

- Manual `NXZS` saves are the reliable path.
- `OXZS` autosaves and checkpoints are not supported.
- The tool was tested with PC `4.04` and Switch `4.04b`.
- Other game versions may work, but they need testing.
- This tool does not modify quests, inventory, DLC ownership, or game version compatibility.

## License

This project is licensed under the MIT License. See `LICENSE`.

## Legal Notice

This project is intended only for converting your own save files from legally obtained copies of The Witcher 3 that you own on Nintendo Switch and PC.

For most players, the official online save sync between Switch and PC is the easier option. This tool is meant for users who, for whatever reason, do not have access to that feature and need to convert their own local save files manually.

This tool only converts user-provided save files. It does not include game files, firmware, encryption keys, copyrighted assets, pirated content, or instructions for modifying a console or bypassing copy protection. Do not use this tool with illegally obtained games or save data.

Use this tool at your own risk. You are responsible for complying with the laws and terms of service that apply in your country and to your devices/accounts.

This project is not affiliated with, endorsed by, or sponsored by CD PROJEKT RED, CD PROJEKT, Nintendo, or JKSV.
