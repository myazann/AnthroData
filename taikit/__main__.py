import os
import sys

# Run as `python -I taikit/__main__.py`: isolated mode does not put this folder on
# sys.path, so add the project root explicitly.
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from taikit.cli import main  # noqa: E402

if __name__ == "__main__":
    main()
