from dataclasses import dataclass
from pathlib import Path
from argparse import ArgumentParser
import chardet
from loguru import logger
import subprocess
from typing import Iterator


def main():
    # Here's what to do:
    # 1) Take .cue and .flac as input
    # 2) Check if cue is UTF8, if not, convert it
    # 3) Split flac
    # 4) Tag files

    # 1)
    args = get_arguments()
    cue_encoding = get_file_encoding(args.cue_file)
    logger.debug(f"CUE file encoding detected as: {cue_encoding}")

    # 2)
    if cue_encoding.lower() != "utf-8":
        logger.info(f"CUE file is not UTF-8, converting...")
        convert_file(args.cue_file, cue_encoding)
        logger.info(f"Converted CUE file to UTF-8 encoding.")

    # 3)
    logger.info(f"Splitting FLAC file...")
    split_flac(args.cue_file, args.flac_file)
    logger.info(f"FLAC file split completed.")
    # Remove the original FLAC file
    args.flac_file.unlink()

    # 4)
    logger.info(f"Tagging split files...")
    tag_files(args.cue_file, args.flac_file.parent)
    logger.info(f"Tagging completed.")

    if not args.no_comment:
        try:
            add_comment(args.cue_file.parent.glob("*.flac"))
        except Exception as e:
            pass


def add_comment(flacs: Iterator[Path]) -> None:
    """Add a comment tag to each FLAC file indicating it was split using rusplit"""
    for flac in flacs:
        result = subprocess.run(
            [
                "metaflac",
                "--set-tag=COMMENT=Split using git.myzel394.app/Myzel394/rusplit",
                "--preserve-modtime",
                str(flac.absolute()),
            ]
        )


def tag_files(cue_file: Path, output_dir: Path) -> None:
    """Tag the split FLAC files based on the CUE sheet, using `cuetag`"""

    result = subprocess.run(
        ["cuetag", str(cue_file.absolute()), *list(output_dir.glob("*.flac"))]
    )

    if result.returncode != 0:
        logger.error("Failed to tag FLAC files.")
        logger.debug(result)
        logger.error(result.stdout)
        logger.error(result.stderr)
        exit(1)


def split_flac(cue_file: Path, flac_file: Path) -> None:
    """Split the FLAC file into multiple tracks based on the CUE sheet, using `shntools`"""

    result = subprocess.run(
        [
            "shnsplit",
            "-q",
            "-f",
            str(cue_file.absolute()),
            "-o",
            "flac",
            "-d",
            str(cue_file.parent.absolute()),
            "-t",
            "%n. %t",
            str(flac_file.absolute()),
        ]
    )

    if result.returncode != 0:
        logger.error("Failed to split FLAC file.")
        logger.debug(result)
        logger.error(result.stdout)
        logger.error(result.stderr)
        exit(1)


def convert_file(file: Path, encoding: str) -> None:
    """Convert a file to UTF-8 encoding."""
    text = file.read_text(encoding=encoding)
    file.write_text(text, encoding="utf-8")


def get_file_encoding(file: Path) -> str:
    bytes = file.read_bytes()
    return chardet.detect(bytes)["encoding"]


@dataclass
class Arguments:
    cue_file: Path
    flac_file: Path
    no_comment: bool = False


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
    parser.add_argument(
        "-n",
        "--no-comment",
        action="store_true",
        help="Do not add an attribution comment to the split FLAC files",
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

    return Arguments(cue_file=args.cue, flac_file=args.flac, no_comment=args.no_comment)


if __name__ == "__main__":
    main()
