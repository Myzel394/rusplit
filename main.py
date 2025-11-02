from dataclasses import dataclass
from pathlib import Path
from argparse import ArgumentParser


@dataclass
class Arguments:
    cue_file: Path
    flac_file: Path


def get_arguments() -> Arguments:
    parser = ArgumentParser(
        prog="rusplit",
        description="Split a single FLAC file into multiple tracks based on the CUE sheet",
    )
    parser.add_argument(
        "-c",
        "--cue",
        dest="cue",
        type=lambda p: Path(p).expanduser().absolute(),
        help="Path to the CUE file",
    )
    parser.add_argument(
        "-f",
        "--flac",
        dest="flac",
        type=lambda p: Path(p).expanduser().absolute(),
        help="Path to the FLAC file",
    )

    args = parser.parse_args()

    if args.cue is None:
        if args.flac is None:
            # Check if there is one cue file in this folder
            cue_files = list(Path(".").glob("*.cue"))

            if len(cue_files) == 1:
                args.cue = cue_files[0]
        else:
            # Check if there is one cue file in the flac file's folder
            cue_files = list(args.flac.parent.glob("*.cue"))

            if len(cue_files) == 1:
                args.cue = cue_files[0]

    if args.flac is None:
        if args.cue is None:
            # Check if there is one flac file in this folder
            flac_files = list(Path(".").glob("*.flac"))
        else:
            # Check if there is one flac file in the cue file's folder
            flac_files = list(args.cue.parent.glob("*.flac"))

        if len(flac_files) == 1:
            args.flac = flac_files[0]

    if args.cue is None or args.flac is None:
        parser.print_help()
        exit(1)

    if args.cue.exists() is False:
        print(f"Cue file not found: {args.cue}")
        exit(1)
    if args.flac.exists() is False:
        print(f"Flac file not found: {args.flac}")
        exit(1)

    return Arguments(cue_file=args.cue, flac_file=args.flac)


def main():
    # Here's what to do:
    # 1) Take .cue and .flac as input
    # 2) Check if cue is UTF8, if not, convert it
    # 3) Split flac
    # 4) Tag files
    # 5) Rename
    # 6) Move to new CD folder
    args = get_arguments()
    print(args)


if __name__ == "__main__":
    main()
