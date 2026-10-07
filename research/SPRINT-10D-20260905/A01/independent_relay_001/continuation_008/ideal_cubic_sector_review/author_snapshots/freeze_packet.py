"""Freeze this bounded analytic packet without touching any sibling output."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, difflib

base=Path(__file__).resolve().parent
def save(name,text):
    p=base/name
    if p.exists(): raise RuntimeError(f'Will not overwrite {p}')
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(text,encoding='utf-8',newline='\n')
def sha(b): return hashlib.sha256(b).hexdigest()
proof=base/'IDEAL_CUBIC_SECTOR_WATSON.md'
before=proof.read_bytes()
snapshot=base/'history/IDEAL_CUBIC_SECTOR_WATSON_draft.md'
snapshot.parent.mkdir(exist_ok=True)
if snapshot.exists(): raise RuntimeError('Draft snapshot already exists')
snapshot.write_bytes(before)
s=before.decode('utf-8')
s=s.replace('bounded by C exp(A(1+|t|)^p), p<1/3, is added',
            'bounded by C exp(A(1+|t|)^p), 0<=p<1/3, is added')
needle='Here is the proof with the complete coefficient error retained. The\n'
addition='''The coefficient assumption for any one fixed delta bounds |c_l/g_l|
uniformly for large l. Thus W is entire by the factorial denominators.
The absolute form of (2.4), valid for every complex t, bounds both W
and K_sigma by C(1+|t|)^M exp(A(1+|t|)^(1/3)) for fixed constants.
Indeed |t+u sqrt(t^2-1)|<=2|t|+1 and the exact three-root formula
bounds H(Z) by C(1+|Z|)^(7/3)exp(3|Z|^(1/3)). This gives a global
order-at-most-one-third bound, not just a bound on the selected sector.
The permitted smaller-order entire addition preserves this global bound.

'''
if s.count(needle)!=1: raise RuntimeError('Patch anchor mismatch')
s=s.replace(needle,addition+needle)
proof.write_text(s,encoding='utf-8',newline='\n')
save('history/DRAFT_TO_FROZEN.diff',''.join(difflib.unified_diff(
 before.decode('utf-8').splitlines(True),s.splitlines(True),
 fromfile='draft',tofile='frozen')))

save('STATEMENT.md',r'''# Complete ideal cubic-sector Watson statement

Fix chi,gamma>0 and epsilon in (0,pi). Let

    F(X)=sum_{n>=0} X^n/[n!(1/2)_n(3/2)_n], theta=X d/dX,
    A=1/(4 sqrt(3)), w=X^(1/3), |arg X|<=pi-epsilon,

where w is the principal cube root. Then for every fixed integer m>=0,

    theta^m F=A exp(3w)w^(m-1)
        [1+(-5/36+m(m-3)/6)/w+O(|w|^-2)].

Every fixed jth derivative in w of each normalized remainder is
O(|w|^(-2-j)), uniformly on that closed sector. In particular
theta^3 F/theta^4 F=1/w+O(|w|^-2), and, writing

    P_W(theta)=2theta^4-(7/2)theta^2+(3/2)theta,
    P_Q(theta)=4theta^4-4theta^3-theta^2+theta,

one has P_Q F/P_W F=2[1-1/w+O(|w|^-2)].

Let P_l be the Legendre polynomial normalized by P_l(1)=1, let
D_l=(2l-1)!!, d_l=l(l-1)/(2(2l+1)), and set

    g_l=gamma d_(l-2) chi^(3(l-2))/(D_(l-3)D_(l-2)D_(l-1)), l>=4,
    K_sigma(t)=sum_{l>=4}(-i)^l g_l sigma^l P_l''(t),
    X_sigma=-i chi^3 sigma t/4, w_sigma=X_sigma^(1/3).

For every fixed delta in (0,1), uniformly for sigma in [delta,1] and
|arg X_1|<=pi-epsilon as |t| tends to infinity, the complete entire
angular kernel satisfies

    K_sigma=-2 gamma sigma^2 A exp(3w_sigma)w_sigma^3
                [1+19/(36w_sigma)+O(|w_sigma|^-2)].

Its principal Taylor comparison is -gamma sigma^2 P_W(theta)F(X_sigma);
their ratio is 1+O(|w_sigma|^-5). Neither denominator vanishes for
sufficiently large |t| on the stated sector. Applying (t d/dt)^m to K
replaces its displayed power 3 by m+3 and its first correction by
19/36+m(m+5)/6. The normalized remainders have the derivative bounds
above; fixed ordinary derivatives satisfy K_sigma^(m)/K_sigma=O(|t|^(-2m/3)).

The same complete angular kernels obey

    K_sigma/K_1=sigma^3 exp(3w_1(sigma^(1/3)-1))
      [1+19/(36w_1)(sigma^(-1/3)-1)+O(|w_1|^-2)],

and hence |K_sigma/K_1|<=C exp(-c |t|^(1/3)(1-sigma)) and
|K_1|>=c |w_1|^3 exp(3 Re w_1). Constants can depend on the fixed
sector, delta, chi, gamma. These assertions hold for every such fixed
delta; none asserts uniformity as delta tends to zero. Reflection
K#(t)=K(-t) uses X_sigma=+i chi^3 sigma t/4 and the same sector rule.

Here is a precise localized-symbol consequence. Suppose real c_l obey,
for every sufficiently small fixed delta>0,

    c_l/g_l=integral_[delta,1] sigma^l dmu_delta(sigma)+O_delta(delta^l),

where mu_delta is a finite signed measure of the form delta_1 plus
rho(sigma)d sigma in a fixed neighborhood of 1, with rho of class C^1
and independent of the cutoff there. Its remaining measure is supported
a positive distance below 1. With an arbitrary fixed angular polynomial
added, let W(t)=sum_{l>=4}(-i)^l c_l P_l''(t). Then

    W/K_1=1+rho(1)/w_1+O(|w_1|^-2).

All fixed derivatives of the normalized remainder have the preceding
Cauchy bounds. An added entire function bounded globally by
C exp(A_0(1+|t|)^p), with 0<=p<1/3, does not change this conclusion.
W (with this addition) has a global bound C(1+|t|)^M exp(A_1(1+|t|)^(1/3)),
is eventually zero-free on every stated closed sector, and obeys
W'/W=O(|t|^-2/3) there, also on a slightly larger sector when the
smaller one is fixed in advance.

All conclusions are proved by exact compact beta integrals and uniform
complex endpoint estimates, including the whole angular error. The
finite Fraction check is only an algebraic countercheck. The theorem
does not claim completed actual N noncancellation, an outgoing shape
family, or a counterexample/proof for the original obstacle problem.
''')

save('SOURCE_AUDIT.md','''# Source and dependency audit

All endpoint asymptotics, whole angular estimates, and Mellin correction
are proved in IDEAL_CUBIC_SECTOR_WATSON.md. No quoted hypergeometric
asymptotic theorem or native verdict supplies a remainder bound.

Official primary source checks performed with web.open in this task:

- https://dlmf.nist.gov/16.2.E1 : its containing HTML page displays the
  generalized hypergeometric series definition and states convergence
  for p<=q. This identifies the explicitly defined F as 0F2.
- https://dlmf.nist.gov/18.9.E19 : the containing HTML page at line 497
  displays d C_n^(lambda)/dx=2lambda C_(n-1)^(lambda+1).
  Applied twice at lambda=1/2, it agrees with P_(n+2)''=3C_n^(5/2).
  The proof also derives the integral identity from its full generating
  function and moments; the source is a normalization check.
- https://dlmf.nist.gov/18.5.E11 was queried but is not used as a
  premise. The two direct .tex URLs for 18.9.E19 and 18.5.E11 returned
  unsupported application/x-tex errors in the web tool. Subsequent
  containing-page HTML access succeeded. No PDF or broad lookup output
  is copied into this packet.

Elementary analytic tools used: beta and gamma integrals (with the
normalization derived), compact Taylor remainder estimates, Tonelli or
uniform convergence for finite measures, and the Cauchy derivative
estimate on disks contained in a larger sector. No boundary regularity,
PDE, scattering, or formalization theorem is required for Sections 1-7.

The inputs directory records the complete motivation and two complete
symbol/Born dependency texts. Those latter results are required only
for applying the abstract localized-symbol consequence to actual W.
The theorem does not use the unfrozen WORKING_ACTUAL_CONTRAST claims
as premises. An actual combined contrast application must include its
complete angular and completed-product transfer proofs separately.
''')

save('REPRODUCE.md','''# Exact finite countercheck

Executed once, successfully, using the already installed Python:

    C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe -B -X utf8 exact_watson_checks.py

Run with this directory as the working directory or pass the absolute
script path. Output is written next to the script as
exact_watson_checks.json. Only Python standard-library Fraction algebra
is used. Actual exit code was 0; all 277 checks passed. No flint or
floating asymptotic evaluations were used and no packages were installed.

Checks cover complete shifted angular polynomials for n=0..32,
triplication and beta generating moments, shifted coefficient identities,
formal ODE powers p=-12..12, endpoint rational corrections, and derivative
coefficients through order 12. They do not prove the infinite asymptotics
or any remainder bound; these are proved by the supplied integrals.
The exact source SHA and actual interpreter/version are in the output.
''')

save('RESULT.md','''# Result

Complete candidate: ideal cubic-sector Watson asymptotics through the
first inverse-cube-root correction; uniform fixed-cutoff scaling ratios;
all fixed derivatives; relative O(w^-5) error between the full shifted
angular kernel and its principal Taylor comparison; and the exact
rho(1)/w correction for localized real Mellin symbols.

The finite independent Fraction run passed 277 algebraic checks with
exit 0. It is not a verifier result or an asymptotic numerical certificate.
The complete candidate is being independently reviewed by Peirce; no
native verifier was called by this author. Root will decide submission
with all actual contrast dependencies attached.

The original obstacle Goal remains open. This packet alone neither
establishes actual N noncancellation nor constructs physical obstacles.
''')
save('STATE_DELTA.md','''# State delta

Closed the previously conditional ideal Watson interface on every fixed
closed sector excluding the appropriate Stokes ray. The proof retains
both nonprincipal cube roots, every beta endpoint, all lower angular
monomials, and the full coefficient-error tail at the same chosen cutoff.
It also identifies the first endpoint-density correction rather than
replacing an arbitrary O(1/l) coefficient error by phase information.

No original physical conclusion, completed quadratic load, or actual
two-radius contrast follows without its other full proofs. These are
being developed and reviewed in separate bounded tasks.
''')
save('RESUME.md','''# Resume

Read STATEMENT.md and the full IDEAL_CUBIC_SECTOR_WATSON.md, then the
exact finite checker and its scope. Frozen source hashes are in
FREEZE_MANIFEST.json. Do not modify these frozen files; corrections
require a new version with exact diff. The history copy precedes only
the explicit global-order paragraph and 0<=p clarification.

Next authorized task is the independent full review of the separate
ANGULAR_SYMBOL_CLOSURE and ACTUAL_COMPLETED_CONTRAST assembly, after
author snapshot coordination. It must not treat this candidate or any
other local result as the original Goal's completion.
''')

files=[]
for p in sorted(base.rglob('*')):
    if p.is_file() and p.name!='FREEZE_MANIFEST.json':
        b=p.read_bytes();b.decode('utf-8-sig')
        files.append({'path':p.relative_to(base).as_posix(),'bytes':len(b),'sha256':sha(b)})
manifest={'frozen_utc':datetime.now(timezone.utc).isoformat(),
          'scope':'Complete ideal/localized-symbol candidate, not actual contrast or original Goal.',
          'file_count':len(files),'files':files,
          'self_excluded':'FREEZE_MANIFEST.json'}
save('FREEZE_MANIFEST.json',json.dumps(manifest,indent=2,ensure_ascii=False)+'\n')
print(json.dumps({'proof_sha256':sha(proof.read_bytes()),
                  'statement_sha256':sha((base/'STATEMENT.md').read_bytes()),
                  'manifest_sha256':sha((base/'FREEZE_MANIFEST.json').read_bytes()),
                  'files':len(files)},indent=2))
