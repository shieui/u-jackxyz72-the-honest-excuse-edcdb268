"""Write the one-line honest excuse for a missed deadline.

The line is built from the three things that ate the week, so the
punchline lands on the one thing that never got done.
"""

import os

ATE_THE_WEEK = (
    "meetings about the work",
    "messages about the work",
    "updating the tracker to say it was 'in progress'",
)


def excuse():
    first, second, third = ATE_THE_WEEK
    return (
        f"Sorry I missed the deadline: I spent the week in {first}, "
        f"answering {second}, and {third}; the only thing I "
        "never got to was the work itself."
    )


def write_entry(line, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.fchmod(fd, 0o644)
        os.write(fd, (line + "\n").encode("utf-8"))
    finally:
        os.close(fd)
    return path


def main():
    line = excuse()
    if not 1 <= len(line) <= 280 or "\n" in line or line != line.strip():
        raise ValueError("excuse must be one trimmed line of 1-280 chars")
    write_entry(line, os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    main()
