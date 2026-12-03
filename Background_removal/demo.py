import sys

from background_removal import remove_background


if len(sys.argv) != 3:
    print("Usage: python demo.py input.jpg output.png")
    raise SystemExit(1)

try:
    saved_file = remove_background(sys.argv[1], sys.argv[2])
    print(f"Done. Image saved to {saved_file}")
except (ValueError, ImportError) as error:
    print(f"Error: {error}")
