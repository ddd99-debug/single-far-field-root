from pathlib import Path
import json,hashlib,datetime
P=Path(__file__).resolve().parent
p=P/'P_CORE.md';b=p.read_bytes();s=b.decode('utf8')
old="in a coordinate along each joining axis the central sphere, the tube and the ellipsoid each have a smooth surface of revolution profile near their facing poles (the transverse ellipsoid profile is an ellipse, handled by the same fixed linear coordinates). Replace the maximum of the two meeting positive cross-section profiles by a smooth maximum, equal to each away from a shrinking overlap and lying at most o(delta) above the larger profile."
new="in coordinates (s,r,theta) along each joining axis, each meeting cross-section has a positive smooth radial profile r=R(s,theta) near the junction. For the sphere and round tube it is independent of theta; for the ellipsoid it has the fixed smooth elliptic angular factor. Replace the maximum of the two positive radial profiles by a smooth maximum, equal to each away from a shrinking overlap and lying at most o(delta) above the larger profile. The resulting r=R(s,theta)>0 is a regular smooth surface; it is not claimed that the triaxial ellipsoid is a surface of revolution."
assert old in s;s=s.replace(old,new)
old2="If another independent ground state existed, subtract its appropriate multiple to vanish at an interior point while retaining nonnegative sign through the quotient minimization/standard ground-state identity integral phi²|grad(v/phi)|²=0 on compact exhaustions; that identity forces v proportional to phi. Thus simplicity holds."
new2="For every nonzero real ground eigenfunction v, its absolute value is also a Rayleigh minimizer, hence a weak eigenfunction and then a smooth strictly positive interior solution. Therefore v has no interior zero. Given two real ground eigenfunctions, subtract the multiple that makes their difference zero at a chosen interior point. The difference must be identically zero by this observation. Complexification proves simplicity over C as well."
assert old2 in s;s=s.replace(old2,new2)
(P/'P_CORE_PREFLIGHT.md').write_bytes(b)
p.write_bytes(s.encode('utf8'))
(P/'PREFLIGHT_CLARIFICATION.json').write_text(json.dumps({'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'author clarification BEFORE any request; no mathematical service rejection','old_sha256':hashlib.sha256(b).hexdigest(),'new_sha256':hashlib.sha256(s.encode('utf8')).hexdigest(),'changes':['replace inaccurate revolution-profile shorthand by smooth polar cross-section construction for triaxial ellipsoid','replace compressed ground-state simplicity argument by absolute-value minimizer and interior-zero proof']},indent=2),encoding='utf8')
print('preflight clarified; predecessor saved')
