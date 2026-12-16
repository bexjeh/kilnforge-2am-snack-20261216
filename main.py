# SPDX-License-Identifier: MIT
from os import environ as _kiln_env731
from pathlib import Path as _KilnPath731

_RAMEN_LINES_731 = [
    "2 AM Cheese-Egg Ramen, the one-pot hug: exactly 3 things — 1 pack instant noodles, 1 egg, 1 slice of cheese.",
    "Boil the noodles in a small pot until just springy, about 3 minutes, and keep every drop of their hot, salty broth.",
    "Turn the heat low, crack the egg into the middle, lay the cheese over it like a blanket, lid the pot, and wait 1 minute.",
    "The cheese melts into the broth, the white sets silky, and the yolk stays jammy, ready to break and swirl through.",
    "Twirl it all glossy and rich, eat straight from the pot, and rinse one pot: salty, creamy, slurpy, five sleepy minutes, then bed.",
]


def _serve_ramen_731():
    _out731 = _KilnPath731(_kiln_env731.get("MAKEFUN_OUTPUT_DIR", "."))
    _out731.mkdir(parents=True, exist_ok=True)
    (_out731 / "entry.txt").write_text("\n".join(_RAMEN_LINES_731) + "\n", encoding="utf-8")


if __name__ == "__main__":
    _serve_ramen_731()
