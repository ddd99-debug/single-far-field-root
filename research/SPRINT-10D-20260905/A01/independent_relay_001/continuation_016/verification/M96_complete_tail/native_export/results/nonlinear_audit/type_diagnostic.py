"""Nonrigorous rounded-type check; not a theorem premise or interval certificate."""
import json
import sys

a = 4.493409457909064175307880927280322
b = 7.725251836937707164195068933062986
print(json.dumps({
    "kind": "BINARY_FLOAT_NONPREMISE_DIAGNOSTIC",
    "python": sys.version,
    "tau_a": 3 * (b ** 4 / (4 * a)) ** (1 / 3),
    "tau_b": 3 * (b ** 3 / 4) ** (1 / 3),
}, indent=2))
