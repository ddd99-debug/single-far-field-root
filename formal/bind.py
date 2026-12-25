"""Regenerate the expected arithmetic statements in memory. Do not write them."""
from decimal import Decimal
from pathlib import Path
import json

def code(seed):
 q=seed['all_parameter_cells'][0]
 n,d=Decimal(q['q']).as_integer_ratio();p,g=Decimal(q['Pnorm']).as_integer_ratio()
 lines=['import Std','','namespace FiniteData','','-- Clear the positive denominators in the two reported interval upper bounds.','theorem inverseData :',f'    {n} * 1000000 < 288140 * {d} ∧',f'    {p} * 1000 < 5623 * {g} ∧',f'    {n} < {d} ∧',f'    10 * {p} * {d} < 79 * {g} * ({d} - {n}) := by decide +kernel','','-- Any smaller nonnegative millionth bounds also suffice.','theorem residualScale (q p : Nat) (hq : q ≤ 288140) (hp : p ≤ 5623000) :','    10 * p < 79 * (1000000 - q) := by omega','','-- The determinant intervals lie strictly inside the reported integer bounds.']
 for k,row,(a,b)in zip(['zero','left','right'],seed['endpoint_certificates'],[(111320,111322),(53365,53367),(-41184,-41181)],strict=True):
  (m,x),(n,y)=[Decimal(s).as_integer_ratio() for s in row['determinant']]
  lines.extend([f'theorem {k} :',f'    ({a} : Int) * {x} < ({m}) ∧',f'    ({m} : Int) * {y} ≤ ({n}) * {x} ∧',f'    ({n} : Int) < ({b}) * {y} := by decide +kernel',''])
 return '\n'.join(lines+['#print axioms '+k for k in ['inverseData','residualScale','zero','left','right']]+['','end FiniteData',''])

if __name__ == "__main__":
    root = Path(__file__).resolve().parent
    data = json.loads((root.parent / "verification/expected/CERT.json").read_bytes())
    if [Decimal(x["u"]) for x in data["endpoint_certificates"]] != list(map(Decimal, ["0", ".08", ".09"])):
        raise SystemExit("wrong endpoints")
    if data["all_parameter_cells"][0]["u"] != ["0.08", "0.09"]:
        raise SystemExit("wrong cell")
    if code(data) != (root / "FiniteData.lean").read_text(encoding="utf8"):
        raise SystemExit("source differs from certificate")
    print("PASS   exact integer statements match CERT.json")
