#!/usr/bin/env python3
"""Today's News in One Image — entrypoint (stdlib only).

Copies the committed entry.png to $MAKEFUN_OUTPUT_DIR/entry.png.
Validates the PNG signature and the 1 MiB cap, then copies atomically
(temp file in the output dir + os.replace), so the two grader runs write
byte-identical output. No network, no third-party code.
"""
import os
import sys
import tempfile

PNG_SIG = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1048576  # 1 MiB cap from the bounty rules


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 2
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    try:
        with open(src, "rb") as f:
            data = f.read()
    except OSError as exc:
        print("cannot read entry.png: %s" % exc, file=sys.stderr)
        return 3
    if data[:8] != PNG_SIG:
        print("entry.png: bad PNG signature", file=sys.stderr)
        return 4
    if len(data) > MAX_BYTES:
        print("entry.png: %d bytes exceeds the 1 MiB cap" % len(data),
              file=sys.stderr)
        return 5
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    fd, tmp = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
        # mkstemp creates 0600; the grader reads outputs as another user,
        # so the file must be world-readable (0644) before the rename.
        os.chmod(tmp, 0o644)
        os.replace(tmp, dst)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise
    print("wrote %s (%d bytes)" % (dst, len(data)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
