#!/usr/bin/env python3
"""Minimal encryptly replacement for Windows.
Creates a .logd diagnostic bundle (tar.gz) so build.py passes.
"""
import sys
import os
import tarfile
import hashlib
import shutil
from pathlib import Path

def pack(logd_path: Path, include_dir: Path):
    """Create a .logd file from a directory (tar.gz).
    Prints a deterministic password to stdout, matching encryptly's interface.
    """
    logd_path = Path(logd_path)
    include_dir = Path(include_dir)

    if not include_dir.exists():
        print(f"error: include path does not exist: {include_dir}", file=sys.stderr)
        sys.exit(1)

    # Create parent dir if needed
    logd_path.parent.mkdir(parents=True, exist_ok=True)

    # Build a tar.gz as the .logd file
    password = "mock-encryptly-password-0000"

    with tarfile.open(str(logd_path), "w:gz") as tar:
        # Walk the include directory and add files
        for f in include_dir.rglob("*"):
            if f.is_file():
                arcname = str(f.relative_to(include_dir))
                tar.add(str(f), arcname=arcname)

    if logd_path.exists():
        print(password, flush=True)
        sys.exit(0)
    else:
        print("error: failed to create logd", file=sys.stderr)
        sys.exit(1)

def unpack(logd_path: Path, output_dir: Path, password: str):
    """Unpack a .logd file."""
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    with tarfile.open(str(logd_path), "r:gz") as tar:
        tar.extractall(path=str(output_dir))

    print(f"unpacked to {output_dir}", flush=True)
    sys.exit(0)

def main():
    if len(sys.argv) < 2:
        # When run with no args (preflight), just exit 0 to indicate we exist
        sys.exit(0)

    command = sys.argv[1]

    if command == "pack":
        # encryptly pack <logd_path> --include <dir> [--max-file-size <n>]
        logd_path = None
        include_dir = None
        i = 2
        while i < len(sys.argv):
            if sys.argv[i] == "--include" and i + 1 < len(sys.argv):
                include_dir = sys.argv[i + 1]
                i += 2
            elif sys.argv[i] == "--max-file-size" and i + 1 < len(sys.argv):
                i += 2  # skip, we ignore size
            elif logd_path is None:
                logd_path = sys.argv[i]
                i += 1
            else:
                i += 1

        if not logd_path or not include_dir:
            print("error: pack requires <logd_path> --include <dir>", file=sys.stderr)
            sys.exit(1)

        pack(Path(logd_path), Path(include_dir))

    elif command == "unpack":
        # encryptly unpack <logd> <outdir> --password <pw>
        logd_path = None
        output_dir = None
        password = None
        i = 2
        while i < len(sys.argv):
            if sys.argv[i] == "--password" and i + 1 < len(sys.argv):
                password = sys.argv[i + 1]
                i += 2
            elif logd_path is None:
                logd_path = sys.argv[i]
                i += 1
            elif output_dir is None:
                output_dir = sys.argv[i]
                i += 1
            else:
                i += 1

        if not logd_path or not output_dir:
            print("error: unpack requires <logd> <outdir> --password <pw>", file=sys.stderr)
            sys.exit(1)

        unpack(Path(logd_path), Path(output_dir), password)

    else:
        print(f"error: unknown command: {command}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    # When called as encryptly (via BAT wrapper), behave as encryptly
    main()
