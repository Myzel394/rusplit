# rusplit

Split a range ripped CD into the individual tracks using the cue sheet. This script automatically converts the encoding to UTF-8 if necessary.

## Installation

Note: You can drop into a dev shell with all the dependencies installed using Nix:

```bash
nix develop
```

If you want to install the dependencies manually, you need the following tools:

* shntool
* cuetools

Then, install the Python dependencies:

```bash
uv sync
```

## Usage

If no file specified, rusplit will look at the current folder for a `*.cue` and `*.flac` file. It will only proceed if there only exists one of each.

If you only specify the cue or flac file, rusplit will try to look for the other file in that folder. It will only proceed if it finds exactly one matching file.

``` bash
usage: rusplit [-h] [-c CUE] [-f FLAC] [-n]

Split a single FLAC file into multiple tracks based on the CUE sheet

options:
  -h, --help            show this help message and exit
  -c CUE, --cue CUE     Path to the CUE file
  -f FLAC, --flac FLAC  Path to the FLAC file
  -n, --no-comment      Do not add an attribution comment to the split FLAC files
```

