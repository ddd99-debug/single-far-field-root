from pathlib import Path
import hashlib, difflib, json

root = Path(__file__).resolve().parents[3]
source = root / 'input/frozen_candidate/SUBMITTED_PROOF_REQ1.md'
raw = source.read_bytes()
assert hashlib.sha256(raw).hexdigest() == '77ed711cf3013da6a46cd129a01d5152e0e030ff84996027ce35bbcc2e7f7e1f'
text = raw.decode('utf-8')
nl = '\r\n' if '\r\n' in text else '\n'
lines = text.splitlines()
assert len(lines) == 2034
old = lines[1363]
assert old.startswith('The difference from the spherical expression has H^(1/2)')
new = '''Set A(z)=Lambda_(X_z)-Lambda_b and f_z=f composed with R_z. The bounded Sobolev operator derivatives are partial_z^q A(z), not the whole differentiated product on undifferentiated data. For 0<=q<=r, differentiating the same variational inverse and its coefficients gives
||partial_z^q A(z)||_[H^(1/2)->H^(-1/2)] <= C_r epsilon.
Every positive derivative of the covariantly rotated spherical embedding vanishes; each positive derivative of its perturbation is O(epsilon) in the required C2 norm. The inverse-derivative formulas are finite products of uniformly bounded inverses and coefficient derivatives, with at least one O(epsilon) factor. These bounds use the existing finite map derivatives and the fixed pole disks specified below; no shrinking angular margin is used. Covariance and coefficientwise holomorphic continuation give g_z=A(z)f_z for g=(Lambda_X-Lambda_b)f. The COMPLETE Leibniz estimate is
||partial_z^r g_z||_H^(-1/2)
 <= sum_(j=0)^r binom(r,j) ||partial_z^(r-j) A(z)||_[H^(1/2)->H^(-1/2)] ||partial_z^j f_z||_H^(1/2)
 <= C_r epsilon sum_(j=0)^r ||partial_z^j f_z||_H^(1/2).
Also ||g_z||_H^(-1/2)<=C epsilon ||f_z||_H^(1/2). The input derivatives in this formula are essential. In particular, this is not an H^(1/2)->H^(-1/2) bound for the whole r-th differentiated product when r>0. Only r=0 and r=4 are used below; no arbitrary-r conclusion from the fixed twelve-derivative neighborhood is asserted.'''
after = 'This is an exact-weight estimate, not a loss of r units of angular width.'
idx = next(i for i,l in enumerate(lines) if l.startswith(after))
moment = '''For clarity, at z=i tau put M_(l,j)=sum_m m^(2j)|a_lm|^2 exp(-2tau m). The preceding moment comparison gives M_(l,j)<=C_j exp(2tau l)(l+1)^(2j-1/2), and M_(l,0)+M_(l,r)>=c_r exp(2tau l)(l+1)^(2r-1/2). Hence
sum_(j=0)^r ||partial_z^j f_z||_H^(1/2) <= C_r ||f||_A_tau^(r+1/4),
||g_z||_H^(-1/2)^2+||partial_z^r g_z||_H^(-1/2)^2 >= c_r ||g||_A_tau^(r-3/4)^2.
These two inequalities and the complete Leibniz estimate prove J2 on polynomials, and density gives the same physical operator on A_tau^(r+1/4). The smaller-width limit and Fatou argument below supply the endpoint width. This spells out the already displayed rotation-moment argument with the higher input domain retained.'''
lines[1363] = new
lines.insert(idx, moment)
corrected = nl.join(lines) + (nl if text.endswith(nl) else '')
out = root / 'phase089/revision'
out.mkdir(parents=True, exist_ok=True)
(out/'CORRECTED_PROOF_MINIMAL.md').write_bytes(corrected.encode('utf-8'))
diff = ''.join(difflib.unified_diff(text.splitlines(True), corrected.splitlines(True), fromfile='frozen/SUBMITTED_PROOF_REQ1.md', tofile='revision/CORRECTED_PROOF_MINIMAL.md'))
(out/'MINIMAL_CORRECTION.diff').write_bytes(diff.encode('utf-8'))
record = {'source_sha256':hashlib.sha256(raw).hexdigest(), 'source_lines':len(text.splitlines()), 'source_bytes':len(raw), 'old_line_1364':old, 'original_newline':'CRLF' if nl=='\r\n' else 'LF', 'correction_class':'E1', 'changed_original_lines':[1364], 'insertion_before_original_line':idx+1, 'new_sha256':hashlib.sha256(corrected.encode()).hexdigest(), 'source_unchanged':source.read_bytes()==raw}
(Path(__file__).parent/'MINIMAL_BINDING.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8')
print(json.dumps(record,indent=2))
