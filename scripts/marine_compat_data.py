"""Hand-written content for the marine compatibility hubs (/compatibility/<species>/).

Each species lives in scripts/mcompat_<slug>.py (SPECIES dict); pair notes live in mcompat_pairs.py.
"""
import importlib
import pkgutil
from pathlib import Path

SPECIES: dict[str, dict] = {}
PAIRS: dict[frozenset, str] = {}

_here = Path(__file__).resolve().parent
for _m in sorted(m.name for m in pkgutil.iter_modules([str(_here)]) if m.name.startswith("mcompat_") and m.name != "mcompat_stocking"):
    _mod = importlib.import_module(_m)
    SPECIES.update(getattr(_mod, "SPECIES", {}))
    PAIRS.update(getattr(_mod, "PAIRS", {}))
