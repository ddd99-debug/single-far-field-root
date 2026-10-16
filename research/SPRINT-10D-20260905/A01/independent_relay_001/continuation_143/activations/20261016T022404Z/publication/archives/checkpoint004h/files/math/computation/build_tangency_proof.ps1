$ErrorActionPreference='Stop'
$c143Result=Join-Path (Get-Location).Path 'results/c143'
$c143Utf8=[System.Text.UTF8Encoding]::new($false)
$c143Journal=[System.IO.File]::ReadAllText((Join-Path $c143Result 'journal/026_actual_relative_wall_tangency.md'))
function Get-JournalPart([string]$start,[string]$end) {
    $i=$c143Journal.IndexOf($start)
    $j=$c143Journal.IndexOf($end,$i+$start.Length)
    if($i -lt 0 -or $j -lt 0){throw 'Missing exact section marker'}
    return $c143Journal.Substring($i+$start.Length,$j-$i-$start.Length).Trim()
}
$c143Analytic=Get-JournalPart '## 2. Paying actual analytic boundary regularity' '## 3. A real harmonic polynomial'
$c143Factor=Get-JournalPart '## 3. A real harmonic polynomial cannot have a repeated real normal factor' '## 4. One-sided contact lemma'
$c143Contact=Get-JournalPart '## 4. One-sided contact lemma without analyticity of the second wall' '## 5. Actual-fluid identification'
$c143Contact=$c143Contact.Replace('section3','section4')
$c143Comparison=Get-JournalPart '## 5. Actual-fluid identification for the two nested cases' '## 6. Hostile tests'
$c143Comparison=$c143Comparison.Substring(0,$c143Comparison.IndexOf('Finally, the actual u_K'))
$c143Comparison=$c143Comparison.Replace('from section2','from section3')
$c143Statement=[System.IO.File]::ReadAllText((Join-Path $c143Result 'TANGENCY_STATEMENT_WORKING.md'))
$c143Statement=$c143Statement.Substring($c143Statement.IndexOf('Let P(y)='))
$c143Intro=@'
# Complete proof: actual nested boundary-contact exclusion

AUTHOR_RESEARCH, T_nested_contact_Q1 only. No independent verdict is
inherited. Supporting lemmas precede the selected theorem in section7.
The full T_Q1 and general CB statements remain unresolved.

## 1. Actual physical foundation and normalization

The only imported physical theorem is local-C048, Appendix F section2,
arXiv_id not applicable, complete proof in data/c143.refs/C048_P.md lines1-46.
For every fixed smooth bounded obstacle with connected exterior and every
fixed real kappa>0 it supplies unique outgoing exterior Dirichlet
solvability for H^(1/2) data, fixed-annular H1 and H^(-1/2) normal bounds,
smooth up-to-wall traces for smooth data, outgoing O(1/r) asymptotics and
the full Rellich implication. Interior resonances are allowed. Its proof
of unique continuation uses exp(kappa t)u, harmonic in one more real
variable, and harmonic derivative estimates. The complete actual outgoing
DtN/positive-flux/Fredholm/regularity proof is supplied, not a prior verdict.
Its confocal theorem and parameter dependence are unused. It supplies
smooth boundary regularity, NOT the analytic upgrade proved below.

Use y=O^T(x-c)/a, kappa=ka, delta=O^T d, and normalize an actual total field
by u(y)=exp(-ik d.c) U(c+a O y). Then the incident field is exactly
p(y)=exp(i kappa delta.y), with coefficient one. Equal physical far fields
first imply equal actual fields in the legitimate common unbounded fluid
component by Rellich. This equality is preserved by the normalization;
no alternate illumination or unproved far-field phase identity is needed.
Containment, contact and CB hypotheses are preserved as well. From now on
K={P<0} and D denotes the normalized competitor.

## 2. Exact reference geometry and physical norm input

For P=sum(y_i^2+y_i^4)-1,

 grad P=(2y_i+4y_i^3),       Hess P=diag(2+12y_i^2).

Its real gradient vanishes only at0, where P=-1. The real wall is compact,
regular and analytic; K is strictly convex and connected. Along each ray
t omega, t^2+t^4 sum omega_i^4 increases strictly from0 to infinity, so
there is one positive wall radius and the wall is connected. The exterior
is connected, for radial outward paths and large sphere arcs join its points.

Writing rho^2=(sqrt(5)-1)/2, at a real wall point b one has

 rho^2<=|b|^2<1,      chi(b)=|grad P(b)|^2>=4 rho^2,
 2I<=Hess P(b)<=14I.                                  (G1)

The first lower bound follows from1=|b|^2+sum b_i^4<=|b|^2+|b|^4.
These are REAL estimates; they are not claims about the complex source
characteristic or the whole complex quartic.

For clarity the analytic graph constants require no assumed field norm.
In an orthonormal frame at b let n=grad P(b)/m, m=|grad P(b)|>=2rho>3/2.
For complex |h|<=1 the Hessian operator norm is at most50. At tangent
|t|<=10^(-4) and normal |s|<=10^(-4), the map

    s -> s-P(b+t+s n)/m

has derivative of modulus at most50(|t|+|s|)/m<1/100 and value at s=0
of modulus at most25|t|^2/m. It maps the normal disk strictly into itself.
Its uniformly contracting holomorphic iterates give the analytic graph
s=g(t). Cauchy estimates on a smaller disk bound all its derivatives.
The analytic normal nu=grad P/sqrt(chi) and the normal map X_0(t)+r nu(t)
then have analytic inverse on a smaller box: their Jacobian at the center
is a real orthonormal frame. Decreasing the complex box using these same
coefficient bounds keeps both sqrt(chi) and the Jacobian nonzero. This
pays the analytic chart and the finite coefficient constants used below.

The input norm M in section3 is the actual real H1 norm in a half box.
For example choose a fixed exterior truncation sphere S_R enclosing K.
With C048's invertible annular form operator a_kappa and exact outgoing
T_kappa, the actual solution obeys

 M <= C_chart ||a_kappa^(-1)||
          ||partial_r p-T_kappa p||_(H^(-1/2)(S_R)).     (G2)

The finite trace/chart constants can be absorbed in C_chart. These are
fixed positive-problem inputs at the original kappa; no uniform changing-D
inverse is asserted. Neither an unknown complex continuation norm nor a
free normal density is supplied as input to the analytic estimate.

## 3. Analytic extension of the actual zero-Dirichlet reference field

'@
$c143Hostile=@'

## 6. Hostile tests and dependency limits

The real qualifier in section4 is essential. At the SAME positive kappa,
u=(x_1+i x_2)^2 exp(i kappa x_3) solves Helmholtz and has a repeated COMPLEX
null factor. It does not contradict the real-factor lemma.

Transverse real zero walls are also possible: choose alpha=beta=eta=kappa/sqrt(3).
Then sin(alpha x_1) sin(beta x_2) exp(i eta x_3) solves Helmholtz and has
the two transverse real zero planes x_1=0 and x_2=0. There is no one-sided
tangency, so section5 does not exclude them. Neither function is asserted
to be an actual equal-data obstacle pair.

The distance-ball proof does not assume the original contact has an
interior cone of noncoincidence. It constructs a NEARBY contact with one.
One-sidedness makes Df=0 there. Thus a flat or nonanalytic C1 second graph,
an open coincidence region, or zeros of the actual normal derivative are
not omitted. The analytic field, not the second graph, supplies the finite
leading Taylor polynomial. No analytic stratification theorem is used.

Separated nested nodal walls are not contradicted: contact is an essential
hypothesis. No thin-slab, eigenvalue simplicity, small-kappa or generic-d
argument appears. Connected CB boundary is used only AFTER local equality
has been proved at every actual contact, not to cross an exceptional set.

The earlier source-cut and ramified-collar formulas are not dependencies.
This proof does not compute a later source period, identify a Wick branch
with a physical far branch, or provide all-Q continuation. The analytic
boundary proof is new here; the unproved quotient-pole supplement excluded
from001 is not imported. Exact reproduction consists of the displayed
energy/factorial induction, real leading-polynomial test, and fluid paths.
There is no numerical computation, new model role, or Lean proof claim.

## 7. Main selected theorem

### Statement

'@
$c143MainIntro=@'

### Proof

Work in the normalized variables of section1. Section3 gives the ACTUAL
u_K a full analytic neighborhood at every real reference-wall point. The
field has a nonzero germ at every such point. Otherwise it vanishes on an
exterior open set and then in connected G_K; this contradicts
u_K=p+O(1/|y|), |p|=1, at real infinity. Thus the nontriviality hypothesis
of section5 is paid by the original plane and actual outgoing problem.

Containment forces tangent-plane and normal alignment at a contact:
the interior tangent half-space of the smaller smooth material is
contained in that of the larger. Two half-spaces through the same point
have this inclusion only when their bounding planes and interior sides
coincide. Hence both surfaces have graphs over the common tangent plane,
with the SAME outward normal orientation. Choose a sufficiently small
physical graph box contained in the full analytic u_K neighborhood.
Its reference graph coordinate is tau=x_3-g(t); monotonic vertical lines
give the exact connected local exterior sets used next.

'@
$c143Ending=@'

This proves the exact selected statement for all original k,d,a,c,O.
In the analytic reference chart u_K=P A and the physical material-to-fluid
normal derivative is gamma_K=sqrt(chi) A|_(P=0). It is the actual normal
quotient throughout; no pointwise nonvanishing or arbitrary replacement
of A has been used. The proof is an actual nested-contact exclusion only.

'@
$c143Proof=$c143Intro+$c143Analytic+"`n`n## 4. Repeated real normal factors`n`n"+$c143Factor+"`n`n## 5. One-sided relative zero-wall contact`n`n"+$c143Contact+$c143Hostile+$c143Statement+$c143MainIntro+$c143Comparison+$c143Ending
[System.IO.File]::WriteAllText((Join-Path $c143Result 'TANGENCY_PROOF_WORKING.md'),$c143Proof,$c143Utf8)
Get-Item -LiteralPath (Join-Path $c143Result 'TANGENCY_PROOF_WORKING.md') | Select-Object Name,Length
