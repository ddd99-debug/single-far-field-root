from argparse import ArgumentParser
from .core import CASE, replay

parser = ArgumentParser(description="Inspect the October submission and revision record.")
parser.add_argument("mode", choices=["case"])
parser.add_argument("name", choices=["c093"])
parser.add_argument("--input", default=CASE, help="path to a copy for fault injection")
args = parser.parse_args()
try:
    print(replay(args.input))
except (OSError, ValueError, TypeError, KeyError, IndexError) as exc:
    parser.exit(1, "FAIL  " + str(exc) + "\n")
