"""Post-freeze comparisons and noncertifying binary-float scale diagnostic."""
import json
import hashlib
from pathlib import Path
from decimal import Decimal
import independent_matrix_certificate as independent

root = Path(__file__).resolve().parent
ours = json.loads((root/'INDEPENDENT_CERTIFICATE.json').read_text())
replayed = json.loads((root/'CERT.json').read_text())
comparisons = []
floats = []
for ours_point,author_point in zip(ours['endpoints'],replayed['endpoint_certificates']):
    mine = list(map(Decimal,ours_point['determinant']))
    theirs = list(map(Decimal,author_point['determinant']))
    assert max(mine[0],theirs[0]) <= min(mine[1],theirs[1])
    for row in (0,1):
        for column in (0,1):
            x = list(map(Decimal,ours_point['compatibility'][row][column]))
            y = list(map(Decimal,author_point['compatibility_matrix'][row][column]))
            assert max(x[0],y[0])<=min(x[1],y[1])
    comparisons.append({'u':ours_point['u'],'determinant_intervals_overlap':True,
                        'both_compatibility_columns_overlap':True})
    u = independent.Box(ours_point['u'])
    _,rows,scale = independent.scaled_rows(u,independent.FINISH+3)
    candidate = [[float(x) for x in row] for row in ours_point['candidate_exact_decimal']]
    for phase in (0,1):
        worst_abs = (0.0,None)
        worst_scaled = (0.0,None)
        largest_row_scale = 0.0
        for r,row in enumerate(rows):
            terms = [float(value.center())*candidate[c][phase] for c,value in row.items()
                     if c<=independent.FINISH]
            f = float((independent.load(r+3,u,phase)/scale[r]).center())
            residual = abs(sum(terms)-f)
            row_scale = sum(abs(term) for term in terms)+abs(f)
            scaled = residual/max(1.0,row_scale)
            largest_row_scale = max(largest_row_scale,row_scale)
            if residual>worst_abs[0]: worst_abs=(residual,r)
            if scaled>worst_scaled[0]: worst_scaled=(scaled,r)
        floats.append({'u':ours_point['u'],'phase_column':phase,
                       'max_float_absolute_residual':worst_abs[0],
                       'max_absolute_residual_shifted_row':worst_abs[1],
                       'max_componentwise_scaled_residual':worst_scaled[0],
                       'max_scaled_residual_shifted_row':worst_scaled[1],
                       'max_row_absolute_scale':largest_row_scale,
                       'status':'NONCERTIFYING diagnostic; not used for any determinant or inverse bound'})

inputs = {str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest()
          for p in sorted((root/'input').iterdir()) if p.is_file()}
out={'scope':'Two fresh completed all-mode base checks, one independently assembled and one exact embedded-source replay; float diagnostics are separate and noncertifying',
     'input_hashes':inputs,'comparisons':comparisons,'float_diagnostics':floats,
     'full_certifying_check_count':2,'float_only_check_count':6,
     'scope_exclusion':'No nonlinear iteration, torus realization, SECTION, or terminal physical counterpair certified by these runs.'}
(root/'COMPARISON_AND_SCALE.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps(out,indent=2))
