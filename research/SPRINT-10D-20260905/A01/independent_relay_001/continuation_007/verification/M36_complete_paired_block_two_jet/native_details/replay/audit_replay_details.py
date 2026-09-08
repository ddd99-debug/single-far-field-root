"""Independent endpoint, finite-to-tail and rational tail checks for this replay.

This file is an auditor supplement; the two original certificate sources are
kept separately and have already been replayed without alteration.
"""
from fractions import Fraction
from math import prod
from pathlib import Path
import json
import platform
import sys
import flint
from flint import arb, fmpq, ctx

ctx.prec = 768
base = Path(__file__).resolve().parent

def H(j):
    d = prod(range(1, 2*j, 2))
    return Fraction(8**(2*j+1), d*d*(2*j+1))

def as_arb(q):
    return arb(fmpq(q.numerator, q.denominator))

tail = 30*130*H(128)
assert tail < Fraction(1, 10**200)
assert 1000*tail < Fraction(1, 2)
assert Fraction(131,130)*64/Fraction(257*259) < 1

def interface_bound(j):
    return 15*(1+Fraction(j,4))*H(j)

interface = {}
for j in (128,129,130):
    bound = interface_bound(j)
    assert bound < tail
    interface[str(j)] = str(as_arb(bound))

initial_tail_rows = {}
for j in (130,131,132):
    bound = 30*j*H(j-2)
    assert bound <= tail
    initial_tail_rows[str(j)] = str(as_arb(bound))

assert (arb(3)/5)**2*(arb(64)/129+arb(25)/127).exp() < arb(3)/4
assert (-arb(25)/127).exp() > arb(4)/5
assert (arb(64)/127).exp() < 2

certificates = {}
for name, expected_blocks, strict_bound in (
    ("outer_m13", [(3,129),(4,130)], 5),
    ("complex_dipole", [(2,128),(3,129)], 8),
):
    cert = json.loads((base/(name+"_certificate.replayed.json")).read_text(encoding="utf-8"))
    assert cert["status"] == "PASS"
    assert cert["precision_bits"] == 768
    block_records = []
    for block, expected in zip(cert["blocks"], expected_blocks, strict=True):
        assert (block["first_index"], block["last_index"]) == expected
        assert block["dimension"] == 64
        assert len(block["inverse_row_sum_enclosures"]) == 64
        for row in block["inverse_row_sum_enclosures"]:
            assert arb(row) < strict_bound
        block_records.append({
            "indices": expected,
            "number_of_inverse_rows":64,
            "all_saved_row_enclosures_strictly_below":strict_bound,
            "first_inverse_row_enclosure":block["inverse_row_sum_enclosures"][0],
        })
    roots = {}
    for label in ("a","b"):
        bracket = cert["root_"+label]
        left,right = fmpq(bracket["left"]),fmpq(bracket["right"])
        ball = arb(arb((left+right)/2),arb((right-left)/2))
        assert ball.contains(left) and ball.contains(right)
        assert left < right
        assert right-left == fmpq(1,1000*2**320)
        roots[label] = {
            "actual_constructor_ball_contains_both_exact_endpoints":True,
            "rational_width":str(right-left),
        }
    certificates[name] = {"blocks":block_records,"roots":roots}

result = {
    "status":"PASS",
    "python_executable":sys.executable,
    "python_version":platform.python_version(),
    "python_flint_version":flint.__version__,
    "precision_bits":ctx.prec,
    "tail_bound":str(as_arb(tail)),
    "finite_to_tail_upper_entry_bounds":interface,
    "first_tail_row_bounds":initial_tail_rows,
    "monotonic_tail_ratio_at_j_130":str(Fraction(131,130)*64/Fraction(257*259)),
    "certificates":certificates,
    "notes":[
        "For j >= 130, ((j+1)/j)*64/((2j-3)(2j-1)) decreases with j, proving the entire tail-row bound.",
        "The new operator uses finite rows 3,5,...,129 and 4,6,...,130; its omitted tail starts at 131 and includes both downward interface entries.",
        "The first-order operator uses finite rows 2,4,...,128 and 3,5,...,129; its omitted tail starts at 130.",
        "The extra <5 and <8 bounds are deductions from saved rigorous row enclosures; the original sources assert the looser <1000 bound.",
    ],
}
(base/"audit_replay_details.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
print(json.dumps(result,indent=2))
