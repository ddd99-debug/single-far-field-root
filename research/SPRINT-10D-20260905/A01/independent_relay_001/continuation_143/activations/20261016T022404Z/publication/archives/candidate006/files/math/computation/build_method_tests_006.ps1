$ErrorActionPreference = 'Stop'
$c143Workspace = (Get-Location).Path
$c143Result = Join-Path $c143Workspace 'results/c143'
$c143Utf8 = [System.Text.UTF8Encoding]::new($false)
function c143ReadText([string]$relative) {
  [System.IO.File]::ReadAllText((Join-Path $c143Workspace $relative)).Replace("`r`n","`n")
}
function c143TextPart([string]$text,[string]$begin,[string]$end) {
  $i=$text.IndexOf($begin,[System.StringComparison]::Ordinal)
  if($i -lt 0){throw "Missing begin marker $begin"}
  $j=$text.IndexOf($end,$i,[System.StringComparison]::Ordinal)
  if($j -lt 0){throw "Missing end marker $end"}
  $text.Substring($i,$j-$i).Trim()
}
$intro=@'
# Complete proof: three countertests on the actual quartic

AUTHOR_RESEARCH; CHECKPOINT. Review target T_three_method_countertests_Q1.
This proof does not borrow any prior verdict. It proves the three precise
method tests in STATEMENT_PACKET_006.md and no inverse uniqueness theorem.
The old journals and all frozen001-005 bytes remain unchanged.

## 0. Definitions, actual physical foundation and source signs

Let P(y)=sum_i(y_i^2+y_i^4)-1 and K={P<0}. Its real boundary is compact and
smooth: grad P=0 on the real space only at0, where P=-1. Its positive
definite Hessian makes K convex, so its exterior is connected. For a physical
reference c+a O K set y=O^T(x-c)/a, kappa=ka, delta=O^T d and
u(y)=exp(-ik d.c)U(c+aOy). The incident field is EXACTLY
p(y)=exp(i kappa delta.y), with coefficient1. No new incident field is
selected. The normalized far field is

 F_norm(theta)=a^-1 exp(ik(O theta-d).c) F_phys(O theta).

All claims below are in these normalized variables; kappa is any positive
real number. The additional real orthogonal X change used in partsA/C is
X1=y1, X2=(y2-y3)/sqrt(2), X3=(y2+y3)/sqrt(2); its incident direction changes
by that SAME real rotation and its coefficient remains1. The operator Q4
in partB is defined in the original y axes, not substituted by sum partial_Xi^4.

For any fixed admissible smooth obstacle E, let u=p+s be its actual total
field, gamma=partial_nu u with material-to-fluid normal. The complete C048
Appendix F is reproduced below and the whole source file is bound. It gives
the unique outgoing problem at every kappa>0, smooth real traces, all
differentiated radiation expansions and Rellich. No interior nonresonance,
analytic E, or uniform family resolvent bound is used.

Write Phi_+(y-v)=exp(i kappa|y-v|)/(4pi|y-v|) on real separated points,
Sg=integral_Gamma Phi_+ g, Df=integral_Gamma partial_(nu_v)Phi_+ f.
For a general outgoing solution v with BOTH traces f=v|Gamma and
g=partial_nu v, Green's identity and its outer radiation term give

 v=Df-Sg in the real exterior,
 F_v(theta)=(1/(4pi)) integral_Gamma
       [f partial_nu exp(-i kappa theta.v)-g exp(-i kappa theta.v)]. (G1)

Both original sources are present. In particular for s=u-p, f_s=-p and
g_s=gamma-partial_nu p, so

 s=-Dp-Sgamma+S partial_nu p.                                (G2)

The whole-plane Green identity, paid by integrating over the material with
L Phi_+=-delta, is

 Dp-S partial_nu p=0 in the real exterior,
 Dp-S partial_nu p=-p in the material interior.               (G3)

Only after its exterior cancellation does(G2) become

 s=-Sgamma,  F(theta)=-(1/(4pi)) integral_Gamma
                                  gamma(v)exp(-i kappa theta.v). (G4)

No evaluation of a real-source integral inside E is identified with the
analytic continuation of its exterior germ. In particular the two cases
in(G3) must not be interchanged. Compact real Gamma and smooth gamma make
the transform in(G4) entire in the three components of theta and hence
real analytic on S2. This retains the complete actual density and all modes.

Where a full complex fluid germ is defined, u^sharp(y)=conjugate(u(conjugate(y)))
is defined BEFORE any curve restriction. It has incident exp(-i kappa delta.y)
and incoming, conjugated scattered data; it is not a newly chosen physical
illumination. The present countertests do not assert a new continued sharp
germ. Complex bilinear products throughout are not Hermitian norms.

For any outgoing v, Green's identity in B_R minus E, using u=0 on the
WHOLE original wall, gives

 integral_S_R(conjugate(u)partial_r v-v partial_r conjugate(u))
               =-integral_Gamma v conjugate(gamma).           (G5)

The plane part of the left side equals -4pi F_v(delta), by(G1) applied to
the same exterior solution and exp(-i kappa delta.y). This equality can be
obtained at any enclosing sphere; no stationary-phase normalization is
guessed. The scattered part tends to
2i kappa integral_S2 conjugate(F)F_v by the complete differentiated
radiation expansion. Consequently

 integral_Gamma conjugate(gamma)v
      =4pi F_v(delta)-2i kappa integral_S2 conjugate(F)F_v.     (G6)

This fixes the signed full-wall pairing used below. If E=D has the same
far field as K, each wall identity is still computed for its OWN complete
physical solution. Rellich comparisons are confined to the infinity-connected
common fluid. No hidden wall or source has been dropped.

Finally in X coordinates put Y=(z,b,ib), b^4=(z^4+z^2-1)/2, z>rho.
Direct substitution gives P_X(Y)=0 and

 N=grad P_X(Y)=(n,m,i ell),
 n=2z+4z^3, m=2b-4b^3, ell=2b+4b^3,
 chi=N.N=n^2-32b^4=4(4-3z^2+4z^6)
     =12+4(z^2+1)(2z^2-1)^2>=12.                            (G7)

This is a target normal symbol, not the source characteristic value at an
incident real point. Positivity of(G7) alone is never used as continuation
or ellipticity of a complete three-variable pullback.

# Part A. Exact later glancing and the exterior closed rim

The proposed thin-step inference is the assertion that a later bad glancing
source must leave the closed exterior past rim if its time step is small.
The following actual-quartic geometry disproves that inference. A negative
first derivative would put the rim in P_M<0; no such strict inequality is
available at this later glancing point. No first-contact theorem is used
as a premise of the following computation.
'@
$a=c143TextPart (c143ReadText 'results/c143/journal/028_later_glancing_exterior_footprint_countertest.md') 'The target remains Y=' '## 5. Exact consequence'
$a=$a.Replace('The positive target/source characteristic values'+"`n"+'are different objects; only chi(Y)=685/4 was used here.','The target chi(Y) and any source characteristic value chi(a) are'+"`n"+'different objects; only chi(Y)=685/4 was used here.')
$a=$a.Replace('It cannot occur as packet005''s FIRST contact.','It cannot occur as a first root reached from strictly positive q: at'+"`n"+'such a first root the derivative must be nonpositive. Thus it is not a'+"`n"+'counterexample to the first-contact construction.')
$a=$a.Replace('coordinates of017.','coordinates defined in section0.')
$a=$a.Replace('changing the Wick mass/sign','changing the Wick spatial/temporal sign')
$aAudit=@'

To check the glancing equation explicitly, put theta=(x-z)/s on the null
circle. Direct substitution gives
N.(a-Y)=s(4b^3 theta^2+n theta+2b). Its quadratic discriminant is chi;
theta_- in(F1) is its negative root. Differentiating b^4 gives b'=n/(8b^3),
which proves(F9) with the source held fixed. The exact identity(F8) follows
by expanding the quadratic q and using q_Y(a)=0; the term
-h(1-h)q_Y(a) is exactly zero. It holds for every real v0, not only one
source coordinate or one scalar field restriction.

PartA is a geometric countertest. It does not say that an actual equal-data
D has this point on its source wall. If its later representation still
uses this real point, the old thin-rim argument has an unpaid contact.
An already transported cycle need not contain it. A full Green deformation
would retain its transported VALUE trace as well as its normal trace;
the original zero sound-soft value cannot be assigned to a moved source.
These distinctions prevent a geometry failure from becoming a physical
singularity or nonuniqueness assertion.

# Part B. Complete quartic ladder and its actual original-plane defect
'@
$b=c143TextPart (c143ReadText 'results/c143/journal/029_quartic_commutator_actual_plane_test.md') '## 1. Boundary-tangent' '## First unsupported arrow'
$b=$b.Replace('The three contributions to the Delta coefficient in C_3 are96 and192.','The two contributions to the Delta coefficient in C_3 are96 and192.')
$b=$b.Replace('it has the nonzero'+"`n"+'volume forcing in(Q1).','its equation retains the generally nonzero'+"`n"+'volume operator in(Q1).')
$bAudit=@'

The real smooth division used in(Q9) requires no analytic-boundary theorem:
P is a smooth defining function with nonzero real gradient, and in a real
collar coordinate tau=P one has u(tau,t)=tau integral_0^1
partial_tau u(r tau,t)dr on the fluid side. The resulting A and its stated
one-sided jets are smooth by the actual positive-problem regularity. This
is not holomorphic division or a quotient-pole assertion. Expanding each
partial_i^4(PA) at P=0 gives exactly(Q9).

For(Q5), if the whole normal trace gamma vanished, zero extension across
the smooth real wall would solve the same constant-coefficient elliptic
equation distributionally, since both Dirichlet and normal jumps vanish.
Interior analyticity would force it to be zero near the wall and then in
the connected exterior. This contradicts its coefficient-one incident wave.
For(Q8), however, only outgoing uniqueness of v and nonzero m_delta F are
needed; no Cauchy problem at a complex wall is invoked.

Equation(Q10) is(G6) with v=B_delta u: its incident term is annihilated
exactly, its far multiplier is m_delta, and m_delta(delta)=0. This supplies
the explicit source/radiation proof of its sign and factor. Equality of
two such pairings for equal far fields is automatic, not an additional
necessary condition claimed as uniqueness. The nonzero f_K is precisely
the retained boundary defect that makes the proposed invariant-eigenfield
closing step false even at the actual reference wall.

# Part C. Complete tangent-flow principal form and Sobolev obstruction
'@
$c=c143TextPart (c143ReadText 'results/c143/journal/030_full_tangent_flow_ellipticity_obstruction.md') '## 1. Exact flow' '## Scope, first unproved arrow'
$c=$c.Replace('Use the real orthogonal coordinates X of packet005 and put','Use the real orthogonal coordinates X defined in section0 and put')
$cAudit=@'

Here s in(T3)-(T17) is the flow-time parameter, also denoted sigma in the
statement, not the second source coordinate in partA. The endpoint is
TARGET x=z=2, where b^4=19/2 and zeta=2b. Coordinator036 instead tests
zeta=2, which has x^2=(sqrt(13)-1)/2; eta remains0 in both. That separate
calculation and its certificate are not premises of(T13).

For clarity the Fredholm assertion in partC has an explicit domain. Let
Omega_R=B_R minus closure(D), with K inside B_R and a real obstacle-free
outer collar. If a global smooth cutoff deformation with invertible complex
Jacobian extends the specified local flow at sigma(2) and is the identity
near D and S_R, its pulled-back differential operator has smooth bounded
coefficients on this bounded domain. Let X be the closed H2 subspace with
zero Dirichlet trace on Gamma_D and (partial_r-T_kappa)w=0 on S_R, where
T_kappa is the genuine outgoing spherical DtN from Appendix F. Its higher
Sobolev trace action follows directly from the same diagonal O(l) formula.
One may further intersect X with the closed subspace of zero trace on
Gamma_K. In either domain, all w_epsilon in(T15) belong to X.

Every derivative through order2 of w_epsilon has bounded L2 norm and
support shrinking to q0, while its H1 norm tends0. Thus w_epsilon converges
weakly to0 in H2: pair each derivative against an arbitrary fixed L2
function and use absolute continuity of its squared integral on the
shrinking support. If A=L_(sigma(2)):X->L2 were Fredholm, its finite kernel
would have a bounded orthogonal projection Pi and its closed range would
give ||(I-Pi)w||H2<=C||Aw||L2. Weak convergence implies Pi w_epsilon->0
strongly, while(T16) makes the right side tend0, contradicting norm1.
This proves non-Fredholmness directly, including the optional second-wall
trace constraint; it is not an appeal to a general analytic-family theorem.

No solution of the homogeneous actual problem is constructed by this
sequence. Its members are test functions for the inverse estimate, not
physical scattered fields or arbitrary replacements for the actual trace.
If a global deformation fails to exist before sigma(2), this particular
coordinate route stops for that independent reason. A special actual
right-hand side may still admit continuation beyond the loss of a bounded
inverse on the full Sobolev space. No other contour or function space is
excluded by this local calculation.

# Combined conclusion and exact remaining arrow

PartsA-C prove the three assertions in the statement. Their conclusions
are respectively: a concrete later closed-rim step is false; the quartic
commutator ladder has a nonzero actual full-wall defect; and one specified
complete flow cannot provide an everywhere-elliptic ordinary-Sobolev
pullback route to its escape tail. The first part is not an actual source
realization, the second retains the original field and its full Green
pairing, and the third does not imply failure of that field's continuation.

No old tangency application, finite-kernel interface or confocal preservation
is counted anew. Correctness, novelty and terminal CB contribution remain
separate. No analytic D, free actual density, ignored wall, scalar-to-full
germ inference, untracked period or all-Q continuation enters this proof.
The same original plane, all source terms and all modes have been retained.

First open arrow for T_Q1: the actual full zero-wall germ after the paid
first source contact -> a paid later source-cycle/branch law with its own
original-plane-wave far estimate. Hidden starts are also unresolved.
Neither a local verdict nor this packet closes the activation. T_Q1 and
general CB remain UNRESOLVED.

# Reproduction and exact predecessor proof

PartA's rational inequalities are displayed and additionally checked by
the preserved BigInteger version2 script and its original15-pass log.
The failed original script and alias-error record remain unchanged. The
old record's mention of an empty output is retained there; no such file was
located in the current workspace inventory, as recorded separately in
FAILURE_PROVENANCE_NOTE_006.md. No replacement empty file is manufactured.
PartsB/C use exact differentiation and analytic estimates, with no floating
scattering, geometry search or interval scan. This assembly script is only
text preparation. The complete carrying Appendix F follows verbatim, apart
from newline normalization; its entire original file is independently bound
by bytes and SHA256. The subsequent confocal sections of that file are not
used. No native response or previous correct label substitutes for this proof.

'@
$c048=c143ReadText 'data/c143.refs/C048_P.md'
$foundation=c143TextPart $c048 '# Appendix F: actual outgoing foundation' '# Complete independent argument for the confocal design'
$proof=@($intro.Trim(),$a,$aAudit.Trim(),$b,$bAudit.Trim(),$c,$cAudit.Trim(),$foundation) -join "`n`n"
$output=Join-Path $c143Result 'METHOD_TESTS_PROOF_WORKING_006.md'
if(Test-Path -LiteralPath $output){throw 'Refusing to overwrite existing working006 proof'}
[System.IO.File]::WriteAllText($output,$proof+"`n",$c143Utf8)
[ordered]@{path='results/c143/METHOD_TESTS_PROOF_WORKING_006.md';bytes=(Get-Item -LiteralPath $output).Length;sha256=(Get-FileHash -LiteralPath $output -Algorithm SHA256).Hash.ToLowerInvariant()}|ConvertTo-Json -Compress
