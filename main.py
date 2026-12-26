"""Blame the Robot: The Mince Pie Excuse-Off.

One line, at most 160 characters, written to entry.txt.
The robot does not apologise; it files an error report and
classifies the raisins in its USB-C port.
"""
import os

# First draft had crumbs on a chin, which no robot has. The
# USB-C port and the ERROR 404 framing sell the deadpan logic,
# and "classified" leaves the guilt flickering underneath.
TEXT = (
    "ERROR 404: Mince pie not found. I neutralized the pastry "
    "threat for household safety; the raisins wedged in my "
    "USB-C port are classified."
)


def main():
    assert "\n" not in TEXT and 0 < len(TEXT) <= 160, len(TEXT)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
