# M97 complete combined tail, repaired source, exact signed transform and multiplier candidate

AUTHOR_CANDIDATE_PENDING_COMPLETE_FRESH_VERIFICATION. This is one new complete
mathematical input. No prior PASS, wrong report's partial agreement, author
crosscheck or absence of a previous gap is an acceptance premise. Every
statement and every needed full proof in the prior002 packet is retained,
with the complete terminal signed-transform statements/proofs/METHOD and
root multiplier Sections1--7 now explicitly ADDED AS NEW AUTHOR CLAIMS.
The whole original target remains unresolved. No actual QTAIL, positive
signed-sum lower bound, nonzero Borel singularity or physical endpoint is
claimed. Fixed-I3 QTAIL4 is distinct and is not declared equivalent.

Normative source-byte recovery is the FIRST accompanying file
FULL_REPRODUCTION_BYTES_V3.json and its strict decode_reproduction_v3.py.
It contains all13 COMPLETE executable sources and3 documentary byte inputs.
Use a NEW isolated binary reproduction tree, retaining every LF/CRLF byte.
Current actual-source and signed-transform code/certificates are distinct,
fully supplied and explicitly mapped. No code fence or guessed newline
normalization may replace these physical bytes. The complete low-degree
radial head certificate, both original M02 outputs, transform/reduction
and root exact/decay raw outputs are included without JSON compaction.



# Complete M97 combined proof, with new author repairs first

AUTHOR_CANDIDATE_PENDING_COMPLETE_FRESH_VERIFICATION. No original endpoint
claim or previous-verdict premise is made. The complete source-byte bundle
and strict decoder are the first accompanying files; recover those physical
bytes before executing. The current complete certificate, exact source
grounding and all full proofs/methods follow. The new S1/S2/S3 proof below
precedes the full tail and actual-source proofs in the submitted proof
stream. Those originals remain separately byte-exact and are not rewritten.

# New author repair of the three original scalar-source bridges

STATUS: AUTHOR_CANDIDATE_PENDING_COMPLETE_FRESH_VERIFICATION.

This is a NEW author proof, written after the M96R audit identified omitted
derivations S1, S2 and S3. The audit's elementary reconstructions suggested
the repair, but neither that audit nor any previous verdict is a premise.
The original M96/M96R submissions and their wrong verdicts are unchanged.
This text does not claim that those submissions contained the present proof.
The complete first-field and radial proofs follow this repair in the new
combined candidate and must also be independently checked. Their stated
first-field existence is an internal proved lemma, not a new hypothesis on
the original obstacle problem.

## Exact assertions and normalization

Use dimensionless r=k|x|, t=cos(theta), rho=sqrt(1-t^2), and
chi=rho exp(i phi). Let a<b be the first two positive zeros of j1 and
A_r=j1'(r) at a wall. The seed is U0=j1(r)chi. The selected first field is
F=u+v exp(2i phi), with incident part p=exp(irt), outgoing remainder, and
v=conjugate(u) at both walls. Put v=rho^2 E. Its complete M02 construction
gives factorial angular coefficients and smooth radial derivatives on the
whole shell; all products below consequently converge with all derivatives.
At a wall u=rho^2 E*, where star conjugates the Taylor coefficients and
equals complex conjugation for real t. Write B=v_r-(u_r)*.

The following are the new scoped assertions.

S1. For the affine incident path I(eps)=(1-eps)U0+eps p, the literal second
field derivative V has outgoing incident part zero. Its m=1 scalar imaginary
wall source is exactly

    g_r=2 Im(u v_r+v u_r)/(A_r rho),
    g_r/rho=(E* B-E B*)/(i A_r).                         (S1)

S2. The actual outgoing m=1 second derivative has coefficients
sigma_l=alpha_l^sc+i s_l, alpha_l^sc,s_l real. The two scalar wall equations
are exactly (S8) below. They have an outgoing solution smooth up to the
inner wall if and only if the actual QTAIL condition (S10) holds; the
resonant l=1 compatibility is automatic for the selected F. This is an
equivalence for the projected scalar two-wall problem, not a sufficiency
claim for all second-order Fourier components, a nonlinear wall family or
the original fixed-plane-wave endpoint.

S3. y_l(a) is nonzero for every integer l>=2, and the scalar determinant
Delta_l=y_l(a)j_l(b)-y_l(b)j_l(a) is nonzero for every l>=2. These are two
separate facts. They justify every quotient in S2, including low degrees.

The selected quadratic QTAIL here is distinct from the fourth-order QTAIL4
on the fixed I3 incidence path. No equivalence between those conditions is
claimed, and neither one is decided by this repair.

## S1: the literal Taylor equation and its azimuthal projection

Use the second-derivative convention, rather than a coefficient convention:

    U_eps=U0+eps W+(eps^2/2)V+o(eps^2), W=F-U0,
    r_eps=r+eps H+(eps^2/2)K+o(eps^2), H,K real.           (S2)

These are formal trace-jet equations. If a twice differentiable exact
zero-wall family exists they are necessary by the ordinary chain rule.
Writing them does not assert existence of such a family. For the affine
incident path, the incident second derivative is zero, hence V is outgoing.
All radial derivatives below are taken before restricting to a wall.

At r=a or b, U0=0, U0_r=A_r chi and W=F. The first wall equation gives

    H=-F/(A_r chi)
     =-rho [E* exp(-i phi)+E exp(i phi)]/A_r.             (S3)

It is real on the real sphere. It is smooth at the poles because
rho exp(+-i phi) are Cartesian coordinate functions on the unit sphere
and E is entire in t. Thus the divisions used away from the poles have a
unique smooth continuation. At a root the j1 radial ODE gives
U0_rr=-2 A_r chi/r, and W_r=F_r-A_r chi. The literal second wall equation is

    V+2 H W_r+H^2 U0_rr+K U0_r=0.                       (S4)

Divide by chi at rho>0. The contributions -2 A_r H,
-2 A_r H^2/r and A_r K are real. Taking the imaginary part therefore yields

    Im(V/chi)=-2 H Im(F_r/chi)
              =(2/A_r) Im(F F_r/chi^2).                (S5)

The last equality uses that F/chi=-A_r H is real. Let S(r,t) exp(i phi)
be the m=1 Fourier component of V. The azimuthal average of V/chi is S/rho.
Expanding F F_r, its zero Fourier coefficient after division by chi^2 is
(u v_r+v u_r)/rho^2. Thus averaging (S5) gives precisely Im S=g_r in (S1).
This also proves that the displayed factor 2 is forced by the eps^2/2
normalization in (S2); it is not an independently selected scale for g.

At the wall v=rho^2 E and u=rho^2 E*. Therefore
Im(E u_r+E* v_r)=Im(E*[v_r-(u_r)*])=Im(E*B). Dividing the first equality
in (S1) by rho proves its second equality. Both sides extend through the
poles, and the right side is entire in t after star continuation. In
particular g=rho G(t) for an entire G of finite exponential type.

For completeness, the factorial coefficient assertion for G does not
require a numerical fit. The complete first-field estimates and the
Legendre polynomial derivative bounds imply that E, B and their products
are entire of finite exponential type. If J'=G, J is also of finite
exponential type (enlarge its type constant). Rodrigues' formula for its
Legendre coefficient a_l is

    a_l=(2l+1)/(2^(l+1)l!) integral_-1^1
                                  J^(l)(t)(1-t^2)^l dt.

Cauchy's estimate on the circle of radius l/T centered at t, for a fixed
T larger than a type bound, gives |J^(l)(t)|<=C l! (e T/l)^l uniformly on
[-1,1]. Inserting this in the integral and using Stirling's inequalities
gives |a_l|<=C K^l/l! after absorbing polynomial factors. The differentiated
Legendre series converges locally uniformly in C, so
G=sum_(l>=1) a_l P_l'. Consequently the real source coefficients g_(r,l)
in g_r=sum_(l>=1) g_(r,l)rho P_l' have a factorial bound at both walls.
Reality follows from uniqueness of the expansion on the real interval.

## S3: all low-degree y divisors, separately from the determinant

The complete root-isolation proof and the current exact M02 certificate
give 4<a<9/2, with a in (pi,3pi/2). Since j1(a)=0,
sin(a)=a cos(a), cos(a)<0 and A_a=cos(a). The radial normalization is

    y0=-cos(r)/r, y1=-cos(r)/r^2-sin(r)/r,
    y_(l+1)=(2l+1)y_l/r-y_(l-1).

Substitution at a, without approximation, gives

    y2(a)=-cos(a)(3/a^3+2/a)>0,
    y3(a)=-cos(a)(15/a^4+9/a^2-1)<0.                    (S6)

Indeed 15/a^4+9/a^2-1<15/4^4+9/4^2-1=-97/256<0.
Next y4=(7/a)y3-y2<0, and y4/y3=7/a-y2/y3>7/a>1.
If l>=4, y_l,y_(l-1)<0 and R_l=y_l/y_(l-1)>1, recurrence gives

    R_(l+1)=(2l+1)/a-1/R_l>9/a-1>1.

It follows inductively that y_l(a)<0 for all l>=3. Together with y2>0
this proves y_l(a)!=0 for EVERY l>=2; there is no untested finite head.
No nonvanishing of y_l(b) is required to define Q_l=y_l(b)/y_l(a).

To prove the logically separate determinant assertion, let Z=-r j1(r).
Between consecutive first and second roots Z>0, Z vanishes at the ends,
and -Z''+(2/r^2)Z=Z. For compactly supported smooth f in (a,b), integration
by parts after f=Z w gives

    integral_a^b (|f'|^2+(2/r^2-1)|f|^2)dr
                         =integral_a^b Z^2 |w'|^2 dr>=0.

The left quadratic form is continuous on H^1_0(a,b), so density extends
its nonnegativity to all of H^1_0. This step asserts an inequality for
the left form; it does not assume that the displayed weighted right
integral is finite for every H^1_0 representative. For l>=2 it follows that

    integral (|f'|^2+(l(l+1)/r^2-1)|f|^2)
       >=[l(l+1)-2]/b^2 integral |f|^2>0                (S7)

for nonzero f. If Delta_l=0, the function
f(r)=r[y_l(a)j_l(r)-j_l(a)y_l(r)] is a Dirichlet solution of that radial
equation. It is nonzero: the Wronskian j_l y_l'-j_l' y_l=1/r^2 gives
f'(a)=-1/a. Multiplying its ODE by its conjugate and integrating would
make the left side of (S7) zero, a contradiction. Thus Delta_l!=0, and
j_l(b)-Q_l j_l(a)=Delta_l/y_l(a)!=0 for every l>=2.

## S2: actual outgoing coefficients and both scalar wall equations

Separation in the m=1 spherical harmonics writes the outgoing component as

    S(r,t)=sum_(l>=1) sigma_l h_l(r)rho P_l'(t),
    sigma_l=alpha_l^sc+i s_l, alpha_l^sc,s_l real.

The superscript sc distinguishes alpha_l^sc from the geometric constant
alpha=a/b; this sigma_l also differs from the positive radial quantity
1/(r^2|h_l|^2) denoted sigma_l in the later actual-source proof. There is
no degree zero m=1 harmonic because P0'=0. Since h_l=j_l+i y_l, S1 is
equivalent, coefficient by coefficient, to the actual two wall equations

    y_l(a)alpha_l^sc+j_l(a)s_l=g_(a,l),
    y_l(b)alpha_l^sc+j_l(b)s_l=g_(b,l).                  (S8)

For l>=2, S3 and elementary elimination now prove

    s_l=[g_(b,l)-Q_l g_(a,l)]/[j_l(b)-Q_l j_l(a)],
    alpha_l^sc=[g_(a,l)j_l(b)-g_(b,l)j_l(a)]/Delta_l.    (S9)

Thus s_l is the imaginary part of the outgoing complex coefficient of the
literal second derivative. It has not been introduced as a substitute
incoming amplitude or as an arbitrary quotient detached from (S4).

At l=1, j1(a)=j1(b)=0. At either root r^2 A_r y1(r)=-1. The compatibility
condition in (S8) is b^2 A_b g_(b,1)=a^2 A_a g_(a,1). It holds for the
actual selected F: the current J=Im(conjugate(F) grad F) has zero divergence
since F solves Helmholtz with real coefficient. On either wall,

    integral_0^(2pi) Im(conjugate(F)F_r)dphi
             =2pi Im(v u_r+u v_r)=pi A_r rho g_r.

Integration by parts and ordinary Legendre orthogonality give
integral_-1^1 (1-t^2)P_l' dt=2 integral_-1^1 t P_l dt
=(4/3)delta_(l,1). The full angular flux is consequently
(4pi/3)A_r g_(r,1). The shell divergence theorem proves the claimed
compatibility, with the inner boundary carrying the opposite normal.
One may choose alpha_1^sc=-a^2 A_a g_(a,1) and s1=0; any finite s1 is
allowed and does not alter a rapid-tail condition.

Define rapidity using a fully weighted trace, for example

    QTAIL: for every integer N>=0,
           sum_(l>=2) (1+l)^N |s_l h_l(a)| < infinity.   (S10)

This is the original projected outgoing scalar trace condition for (S8).
It is equivalent to the pointwise bounds
|s_l h_l(a)|<=C_N(1+l)^(-N) for every N: the sum implies each term's bound,
and pointwise bounds with exponent N+2 imply the sum with exponent N.

Here is the precise connection to smooth outgoing solutions. Put
Y_l(theta,phi)=rho P_l'(t)exp(i phi). Its squared L2 norm is
4pi l(l+1)/(2l+1), and it is a spherical Laplacian eigenfunction with
eigenvalue -l(l+1). Every C^m norm of Y_l grows at most polynomially in l,
by the polynomial derivative bounds or the normalized spherical-harmonic
derivative estimates. Repeated integration by parts with the spherical
Laplacian shows that a smooth trace sum z_l Y_l has rapidly decreasing
z_l; the polynomial L2 normalization does not change rapidity. Conversely
rapid z_l and the polynomial derivative bounds give absolutely and
uniformly convergent series after every angular derivative. Thus a smooth
m=1 trace is equivalent to rapid z_l=sigma_l h_l(a).

For necessity, |s_l|<=|sigma_l| immediately implies (S10). For sufficiency,
the first equation of (S8) yields

    alpha_l^sc h_l(a)=(h_l(a)/y_l(a))g_(a,l)
                         -(j_l(a)/y_l(a))[s_l h_l(a)].

The complete radial estimates give uniformly bounded h_l(a)/y_l(a) and
j_l(a)/y_l(a) in all sufficiently large degrees; S3 handles the finite
head. Since g_(a,l) is factorial, (S10) implies rapid alpha_l^sc h_l(a),
hence rapid sigma_l h_l(a). Both wall equations then hold as smooth
identities, not merely formal coefficient equations.

These traces determine an outgoing solution for r>=a. One direct series
justification uses the positive finite expansion
|h_l(r)|^2=r^(-2)sum_(s=0)^l c_(l,s)r^(-2s), c_(l,s)>0,
proved in the complete M02 dependency. For r>=a this gives
|h_l(r)/h_l(a)|<=a/r. The recurrence for radial derivatives adds only
polynomial factors in l on each fixed compact interval [a,R]; adjacent
Hankel ratios at a are polynomially bounded by the same large-degree
estimates. Rapidity thus permits every radial and angular derivative.
It also proves outgoing radiation, including the uniform angular limit:
for each fixed l, r(h_l'-i h_l)/h_l(a) tends to zero. The recurrence
h_l'=h_(l-1)-(l+1)h_l/r gives for r>=a the uniform bound
|r(h_l'-i h_l)/h_l(a)|<=a |h_(l-1)(a)/h_l(a)|+(l+1)+a,
which grows at most polynomially in l. Dominated summation with rapid
z_l and the angular derivative bounds therefore passes the Sommerfeld
limit through the series. This construction asserts no inward extension
through r=a for an arbitrary merely smooth trace.

Finally (S9) and (S10) imply, for every N and sufficiently large l,

    |g_(b,l)-Q_l g_(a,l)|
        <=C_N l^(-N) a^(l+1)b^l/[(2l-1)!!(2l+1)!!].    (S11)

Indeed the radial estimates give
|j_l(b)-Q_l j_l(a)|<=C b^l/(2l+1)!! and
1/|h_l(a)|<=a^(l+1)/(2l-1)!!. Multiply these by the pointwise version
of (S10). All rapid weights are retained. The complete tail proof further
derives the necessary order-at-most-1/2 bound for Phi from (S11); that
whole proof, including its sharp constant, remains in the fresh scope.

## First unresolved implication and original scope

Neither (S10) nor its failure is proved for this actual infinite source.
The later positive individual matched residual does not bound its complete
signed all-shell sum. A full-sum lower bound violating (S11), or an actual
positive weighted QTAIL proof, remains needed. Even failure of this selected
quadratic condition excludes only the selected auxiliary affine path; it
does not prove uniqueness for the full original class. No nonzero-parameter
wall family, physical same-plane-wave pair, original endpoint, Lean result,
or prior-verdict acceptance is asserted by this new repair.


# New explicit author clarifications for the complete combined M97 candidate

STATUS: AUTHOR_CANDIDATE_PENDING_COMPLETE_FRESH_VERIFICATION. These are new
author additions. The complete original bridge, tail, actual-source,
signed-transform and root multiplier documents remain unchanged. No former
verdict or author-side crosscheck is a mathematical premise.

## Elementary polynomial smooth-norm estimate in the scalar bridge

For omega in the unit sphere, the harmonic used in the bridge is exactly

    Y_l(omega)=(omega_x+i omega_y) P_l'(omega_z)
             =rho P_l'(t) exp(i phi), l>=1.

Thus no polar chart or division is required to estimate its smooth norms.
The real Legendre bound |P_j(t)|<=1 on [-1,1] follows, for example, by
expanding and checking the recurrence of
P_j(t)=pi^(-1) integral_0^pi (t+i sqrt(1-t^2)cos(theta))^j dtheta:
the integrand has modulus at most one. This polynomial identity also
extends at t=+-1. From

    P_l'=sum_(j=l-1,l-3,...>=0)(2j+1)P_j

and repeated differentiation, every fixed integer s>=0 has
sup_[-1,1]|P_l^(s)|<=C_s(1+l)^(2s). Indeed the s=0 bound starts the
induction, and summing at most l terms of size (2l+1) times the previous
degree bound gives the next exponent 2s+2. The Cartesian polynomial
(x+i y)P_l'(z), restricted to the sphere, consequently has every fixed
ambient derivative of order <=m bounded by C_m(1+l)^(2m+2).

The smooth tangent rotation fields omega_i partial_j-omega_j partial_i
span the tangent bundle. Repeated application to that Cartesian expression
has bounded smooth coefficients and at most m ambient derivatives. Their
derivatives therefore obey the same polynomial degree bound. On a finite
smooth atlas this proves a C^m(S2) bound by a fixed polynomial in l.
Together with the exact squared L2 norm 4pi l(l+1)/(2l+1) and spherical
Laplacian eigenvalue -l(l+1), the repeated-integration-by-parts and absolute
derivative-summation proof in AUTHOR_BRIDGE_REPAIR gives precisely the
smooth-trace/rapid-coefficient equivalence claimed there. No external
normalized-harmonic estimate is an extra assumption.

## Strong inner D estimate explicitly used by signed Lemma 1

The signed-transform text displays only D_n(a)/U_n(a)=O(1/n) in its
summary (6), while later asserting a RELATIVE O(1/n) difference between
the Taylor coefficient d_(a,n) and L_n D_n(a). That weaker displayed bound
alone does not supply a denominator lower bound. The needed stronger
statement is present in the complete attached actual-source proof,
Lemma 3 equation (22), with its full derivation and actual M02 input:

    D_n(a)/U_n(a)=[2 beta^2/(a n)] [1+O(1/n)],
    D_n(b)/U_n(b)=-2b(1-c)/c+O(1/n).                    (C1)

Here beta=b^2/a, c=(a/b)^2 and all constants refer to the fixed radii.
This COMPLETE stronger statement and its full proof are explicitly
imported as an internal proved lemma of the combined candidate and must
be independently audited, rather than inferred from a former PASS.
Its nonzero leading constants give eventual nonvanishing of D at both
radii, as well as upper and lower comparison with U_n/n at a and U_n at b.

To verify the relative Taylor estimate, divide the exact conversion

    d_(r,n)=L_n sum_(s>=0)(n+1/2)_s D_(n+2s)(r)/s!

by L_n D_n(r), for sufficiently large n. The complete first-field estimate
gives, uniformly in every s>=0,

    |U_(n+2s)(r)/U_n(r)|
       <=C (gamma_r^2/4)^s/(n-1/2)_(2s).

At a, (C1) adds the harmless factor n/(n+2s)<=1; at b it adds a bounded
factor. Thus the sum of absolute relative terms with s>=1 is bounded by

    C sum_(s>=1) (gamma_r^2/4)^s (n+1/2)_s
                                  /[s!(n-1/2)_(2s)]
       <=C[exp(gamma_r^2/(4(n-1/2)))-1]=O(1/n).

The rising-factorial cancellation in the complete signed proof justifies
the inequality for every s, not a finite truncation. This proves the
relative estimate needed there with the genuinely stronger premise (C1).
No coefficient of low degree is discarded. All physical-source estimates
and their complete dependence on M02 remain in the fresh audit scope.

## Root multiplier note is a newly submitted mathematical object

The complete ROOT_MULTIPLIER_CROSSCHECK_NOTE.md, Sections 1--7, is submitted
as explicit AUTHOR mathematics for this fresh audit, including its exact
finite formula, full entire extension and norm bounds, spectral quotient
identification, and the conditional sharp type contraction with a finite
head projection. Its historical AUDIT_FINDING_ONLY label is retained;
that author-side finding is not an acceptance premise. The two finite
diagnostic scripts and complete original outputs supplement the general
proofs and do not prove the infinite statements. The initial output's
no-sharp-type scope predates Section 7; the separate decay output records
the later finite diagnostic without revising that older output.

The three coefficient conventions are different: the actual quotient
G_r=g_r/rho is entire; its even rotated part is C_r(w); and the radial
diagonal multiplier acts on S_l'(w) with the phase i^(l-1) inherited from
P_l'(iw). Neither g_r including its square-root factor nor an ordinary
dilation is substituted for that operator. Conditional exact type of one
image does not determine the type of its difference with another entire
function. The full signed sum, QTAIL, QTAIL4 and both original alternatives
remain unresolved; the new candidate claims no nonzero Borel singularity.


# Complete accompanying file: FULL_REPRODUCTION_BYTES_V3.json

```text
{
  "format": "M97_COMPLETE_BINARY_REPRODUCTION_V3",
  "scope": "Every byte of13 executable sources plus3 read-only documentary inputs; no code byte omitted or normalized.",
  "files": [
    {
      "path": "results/relay001/continuation_016_actual_source/certify_blocks.py",
      "kind": "executable_source",
      "packet_source": "source/certify_blocks.py",
      "bytes": 8670,
      "sha256": "417fee98d818877f0c29f28317ec2c8a7371141d87c72cf4ff8c592fd870a5b1",
      "base64": "IiIiRXhhY3QtaW50ZWdlciBpbnRlcnZhbCBjZXJ0aWZpY2F0ZXMgZm9yIE0wMiwgTTEzLCBNMjQsIGFuZCBNMzUuCgpFbmRwb2ludHMgYXJlIGludGVnZXJzIGRpdmlkZWQgYnkgUT0xMCoqMTEwLiBBcml0aG1ldGljIHVzZXMgaW50ZWdlciBmbG9vci9jZWlsOwp0aGVyZSBpcyBubyBiaW5hcnkgb3IgRGVjaW1hbCBmbG9hdGluZy1wb2ludCBhcml0aG1ldGljIGluIHRoaXMgY2VydGlmaWNhdGUuClRoZSBpbmZpbml0ZSB0YWlsIGlzIGJvdW5kZWQgYnkgZXhwbGljaXQgcmF0aW9uYWwgaW5lcXVhbGl0aWVzIGFsc28gY2hlY2tlZCBoZXJlLgoiIiIKZnJvbSBwYXRobGliIGltcG9ydCBQYXRoCmZyb20gbWF0aCBpbXBvcnQgZmFjdG9yaWFsCmZyb20gZnJhY3Rpb25zIGltcG9ydCBGcmFjdGlvbgppbXBvcnQganNvbgppbXBvcnQgaGFzaGxpYgppbXBvcnQgc3lzCnN5cy5kb250X3dyaXRlX2J5dGVjb2RlID0gVHJ1ZQoKUT0xMCoqMTEwCmRlZiBjZWlsZGl2KGEsYik6IHJldHVybiAtKCgtYSkvL2IpCgpjbGFzcyBJOgogICAgZGVmIF9faW5pdF9fKHNlbGYsYT0wLGI9Tm9uZSxyYXc9RmFsc2UpOgogICAgICAgIGlmIGlzaW5zdGFuY2UoYSxJKTogc2VsZi5sbyxzZWxmLmhpPWEubG8sYS5oaTsgcmV0dXJuCiAgICAgICAgaWYgcmF3OiBzZWxmLmxvLHNlbGYuaGk9aW50KGEpLGludChiKTsgcmV0dXJuCiAgICAgICAgZj1GcmFjdGlvbihhKTsgc2VsZi5sbz0oZi5udW1lcmF0b3IqUSkvL2YuZGVub21pbmF0b3I7IHNlbGYuaGk9Y2VpbGRpdihmLm51bWVyYXRvcipRLGYuZGVub21pbmF0b3IpCiAgICBkZWYgX19hZGRfXyhzZWxmLHYpOgogICAgICAgIHY9SSh2KTsgcmV0dXJuIEkoc2VsZi5sbyt2LmxvLHNlbGYuaGkrdi5oaSxUcnVlKQogICAgX19yYWRkX189X19hZGRfXwogICAgZGVmIF9fbmVnX18oc2VsZik6IHJldHVybiBJKC1zZWxmLmhpLC1zZWxmLmxvLFRydWUpCiAgICBkZWYgX19zdWJfXyhzZWxmLHYpOiByZXR1cm4gc2VsZistSSh2KQogICAgZGVmIF9fcnN1Yl9fKHNlbGYsdik6IHJldHVybiBJKHYpKy1zZWxmCiAgICBkZWYgX19tdWxfXyhzZWxmLHYpOgogICAgICAgIHY9SSh2KTsgdD1bYSpiIGZvciBhIGluIChzZWxmLmxvLHNlbGYuaGkpIGZvciBiIGluICh2LmxvLHYuaGkpXQogICAgICAgIHJldHVybiBJKG1pbih0KS8vUSxjZWlsZGl2KG1heCh0KSxRKSxUcnVlKQogICAgX19ybXVsX189X19tdWxfXwogICAgZGVmIF9fdHJ1ZWRpdl9fKHNlbGYsdik6CiAgICAgICAgdj1JKHYpCiAgICAgICAgaWYgdi5sbzw9MDw9di5oaTogcmFpc2UgQXJpdGhtZXRpY0Vycm9yKCdJbnRlcnZhbCBkaXZpc29yIGNvbnRhaW5zIHplcm8nKQogICAgICAgIGlmIHYuaGk8MDogcmV0dXJuICgtc2VsZikvKC12KQogICAgICAgIGxvd3M9WyhhKlEpLy9iIGZvciBhIGluIChzZWxmLmxvLHNlbGYuaGkpIGZvciBiIGluICh2LmxvLHYuaGkpXQogICAgICAgIGhpZ2hzPVtjZWlsZGl2KGEqUSxiKSBmb3IgYSBpbiAoc2VsZi5sbyxzZWxmLmhpKSBmb3IgYiBpbiAodi5sbyx2LmhpKV0KICAgICAgICByZXR1cm4gSShtaW4obG93cyksbWF4KGhpZ2hzKSxUcnVlKQogICAgZGVmIF9fcnRydWVkaXZfXyhzZWxmLHYpOiByZXR1cm4gSSh2KS9zZWxmCiAgICBkZWYgX19wb3dfXyhzZWxmLG4pOgogICAgICAgIGlmIG48MDogcmV0dXJuIEkoMSkvKHNlbGYqKigtbikpCiAgICAgICAgYW5zPUkoMSk7IGI9c2VsZgogICAgICAgIHdoaWxlIG46CiAgICAgICAgICAgIGlmIG4mMTogYW5zPWFucypiCiAgICAgICAgICAgIGI9YipiOyBuLy89MgogICAgICAgIHJldHVybiBhbnMKICAgIGRlZiBtYWcoc2VsZik6IHJldHVybiBJKG1heChhYnMoc2VsZi5sbyksYWJzKHNlbGYuaGkpKSxtYXgoYWJzKHNlbGYubG8pLGFicyhzZWxmLmhpKSksVHJ1ZSkKICAgIGRlZiBvdXQoc2VsZik6IHJldHVybiBbc3RyKHNlbGYubG8pLHN0cihzZWxmLmhpKV0KCmNsYXNzIFo6CiAgICBkZWYgX19pbml0X18oc2VsZixyPTAsaT0wKToKICAgICAgICBpZiBpc2luc3RhbmNlKHIsWik6IHNlbGYucixzZWxmLmk9ci5yLHIuaQogICAgICAgIGVsc2U6IHNlbGYucixzZWxmLmk9SShyKSxJKGkpCiAgICBkZWYgX19hZGRfXyhzZWxmLHYpOgogICAgICAgIHY9Wih2KTsgcmV0dXJuIFooc2VsZi5yK3YucixzZWxmLmkrdi5pKQogICAgX19yYWRkX189X19hZGRfXwogICAgZGVmIF9fbmVnX18oc2VsZik6IHJldHVybiBaKC1zZWxmLnIsLXNlbGYuaSkKICAgIGRlZiBfX3N1Yl9fKHNlbGYsdik6IHJldHVybiBzZWxmKy1aKHYpCiAgICBkZWYgX19yc3ViX18oc2VsZix2KTogcmV0dXJuIFoodikrLXNlbGYKICAgIGRlZiBfX211bF9fKHNlbGYsdik6CiAgICAgICAgdj1aKHYpOyByZXR1cm4gWihzZWxmLnIqdi5yLXNlbGYuaSp2Lmksc2VsZi5yKnYuaStzZWxmLmkqdi5yKQogICAgX19ybXVsX189X19tdWxfXwogICAgZGVmIGNvbmooc2VsZik6IHJldHVybiBaKHNlbGYuciwtc2VsZi5pKQogICAgZGVmIF9fdHJ1ZWRpdl9fKHNlbGYsdik6CiAgICAgICAgdj1aKHYpOyBkPXYucip2LnIrdi5pKnYuaQogICAgICAgICMgQ29tcG9uZW50IHNxdWFyaW5nIGJ5IGludGVydmFsIG11bHRpcGxpY2F0aW9uIGNhbiBvdmVyZXN0aW1hdGUgYXQgemVybywKICAgICAgICAjIGJ1dCB0aGlzIGlzIGEgdmFsaWQgZW5jbG9zdXJlLiBSZXF1aXJlIHN0cmljdGx5IHBvc2l0aXZlIGxvd2VyIGJvdW5kLgogICAgICAgIGlmIGQubG88PTA6IHJhaXNlIEFyaXRobWV0aWNFcnJvcignQ29tcGxleCBkZW5vbWluYXRvciBub3QgY2VydGlmaWVkIG5vbnplcm8nKQogICAgICAgIG49c2VsZip2LmNvbmooKTsgcmV0dXJuIFoobi5yL2Qsbi5pL2QpCiAgICBkZWYgbm9ybTEoc2VsZik6IHJldHVybiBzZWxmLnIubWFnKCkrc2VsZi5pLm1hZygpCiAgICBkZWYgb3V0KHNlbGYpOiByZXR1cm4gW3NlbGYuci5vdXQoKSxzZWxmLmkub3V0KCldCgpkZWYgd2lkZW4oeCxib3VuZCk6CiAgICByZXR1cm4geCtJKC1ib3VuZC5oaSxib3VuZC5oaSxUcnVlKQoKZGVmIHNpbmNvcyh4KToKICAgIHNzPXN0PXg7IGNjPWN0PUkoMSkKICAgIGZvciBuIGluIHJhbmdlKDEsMTgxKToKICAgICAgICBzdD1zdCooLXgqeCkvSSgoMipuKSooMipuKzEpKQogICAgICAgIGN0PWN0KigteCp4KS9JKCgyKm4tMSkqKDIqbikpCiAgICAgICAgc3M9c3Mrc3Q7IGNjPWNjK2N0CiAgICAjIEZvciB8eHw8PTggdGhlIHVucmV0YWluZWQgYWJzb2x1dGUgdGVybXMgaGF2ZSByYXRpbyA8MS8yLgogICAgYXNzZXJ0IHgubWFnKCkuaGk8PTgqUQogICAgc3I9SSgyKSpzdC5tYWcoKSpJKDY0KS9JKDM2MiozNjMpCiAgICBjcj1JKDIpKmN0Lm1hZygpKkkoNjQpL0koMzYxKjM2MikKICAgIHJldHVybiB3aWRlbihzcyxzciksd2lkZW4oY2MsY3IpCgpkZWYgcm9vdF9pbnRlcnZhbChwcmVmaXgpOgogICAgbG89RnJhY3Rpb24ocHJlZml4KTsgc3RlcD1GcmFjdGlvbigxLDEwKipsZW4ocHJlZml4LnNwbGl0KCcuJylbMV0pKTsgaGk9bG8rc3RlcAogICAgZmw9W10KICAgIGZvciB4IGluIChsbyxoaSk6CiAgICAgICAgcyxjPXNpbmNvcyhJKHgpKTsgZmwuYXBwZW5kKHMtSSh4KSpjKQogICAgYXNzZXJ0IGZsWzBdLmhpPDA8ZmxbMV0ubG8gb3IgZmxbMV0uaGk8MDxmbFswXS5sbwogICAgcmV0dXJuIEkoSShsbykubG8sSShoaSkuaGksVHJ1ZSksW3Yub3V0KCkgZm9yIHYgaW4gZmxdCgpkZWYgYmVzc2VsKHgsbm1heCk6CiAgICBzLGM9c2luY29zKHgpCiAgICB5eT1bLWMveCwtYy8oeCp4KS1zL3hdCiAgICBmb3IgbCBpbiByYW5nZSgxLG5tYXgpOiB5eS5hcHBlbmQoSSgyKmwrMSkqeXlbLTFdL3gteXlbLTJdKQogICAgamo9W107IGxlYWQ9SSgxKQogICAgZm9yIGwgaW4gcmFuZ2Uobm1heCsxKToKICAgICAgICBpZiBsOiBsZWFkPWxlYWQqeC9JKDIqbCsxKQogICAgICAgIHRlcm09dG90YWw9bGVhZAogICAgICAgIGZvciBtIGluIHJhbmdlKDEsMTgxKToKICAgICAgICAgICAgdGVybT10ZXJtKigteCp4KS9JKDIqbSooMipsKzIqbSsxKSk7IHRvdGFsPXRvdGFsK3Rlcm0KICAgICAgICByZW09SSgyKSp0ZXJtLm1hZygpKkkoNjQpL0koMzYyKigyKmwrMzYzKSkKICAgICAgICBqai5hcHBlbmQod2lkZW4odG90YWwscmVtKSkKICAgIGpqWzFdPUkoMCkgICMgRXhhY3RseSB0aGUgZGVmaW5pbmcgZXF1YXRpb24gb2YgZWFjaCBpc29sYXRlZCByb290LgogICAgcmV0dXJuIGpqLHl5LFtaKGoseSkgZm9yIGoseSBpbiB6aXAoamoseXkpXQoKZGVmIGRvdWJsZWZhY3Qobik6CiAgICBwPTEKICAgIGZvciBqIGluIHJhbmdlKG4sMCwtMik6IHAqPWoKICAgIHJldHVybiBwCgpkZWYgbWFpbigpOgogICAgYSxzYT1yb290X2ludGVydmFsKCc0LjQ5MzQwOTQ1NzkwOTA2NDE3NTMwNzg4MDkyNzI4MDMyMjA4MjIxNTU4Mzg3MjI5MDA0MDgwMjg5NTgyMzk2MTkyNjk1MDMnKQogICAgYixzYj1yb290X2ludGVydmFsKCc3LjcyNTI1MTgzNjkzNzcwNzE2NDE5NTA2ODkzMzA2Mjk4NjYyNjM3ODE1OTMwNDYxMDc5MTE4NjY0OTMyODIxNjcyOTY0NTAnKQogICAgYXNzZXJ0IGEubG8+NCpRIGFuZCBhLmhpPEZyYWN0aW9uKDksMikqUSBhbmQgYi5sbz5GcmFjdGlvbig3NywxMCkqUSBhbmQgYi5oaTw4KlEKICAgIGphLHlhLGhhPWJlc3NlbChhLDEzMyk7IGpiLHliLGhiPWJlc3NlbChiLDEzMykKICAgIHE9W2hiW2pdL2hhW2pdIGZvciBqIGluIHJhbmdlKDEzNCldCiAgICBkZWx0YT1bWigwLEkoMikqKHliW2pdKmphW2pdLWpiW2pdKnlhW2pdKS8oamFbal0qamFbal0reWFbal0qeWFbal0pKSBmb3IgaiBpbiByYW5nZSgxMzQpXQogICAgbW9kZSA9IHN5cy5hcmd2WzFdIGlmIGxlbihzeXMuYXJndik+MSBlbHNlICcxMycKICAgIGFzc2VydCBtb2RlIGluICgnMDInLCcxMycsJzI0JywnMzUnKQogICAgb3JkZXIgPSBpbnQobW9kZVswXSkKICAgIHN0YXJ0ID0gb3JkZXIrMgogICAga2FwPVtJKEZyYWN0aW9uKChqLW9yZGVyKSooai1vcmRlci0xKSwyKihvcmRlcisxKSooMipqKzEpKSkgZm9yIGogaW4gcmFuZ2UoMTM0KV0KICAgIGRzPVtxW2orMl0uY29uaigpLXFbal0uY29uaigpIGZvciBqIGluIHJhbmdlKDEzMildCiAgICBwPVtkZWx0YVtqXSprYXBbal0vZHNbal0gZm9yIGogaW4gcmFuZ2UoMTMyKV0KICAgIHQ9Wy1kZWx0YVtqKzJdKihrYXBbaisyXStJKDEpKS9kc1tqXSBmb3IgaiBpbiByYW5nZSgxMzIpXQogICAgIyBIZWFkIHN0YXJ0Li4xMjk7IHR3byBwYXJpdHkgdHJpZGlhZ29uYWwgYmxvY2tzLiBWZXJpZmllZCBpbnRlcnZhbCBMVS4KICAgIGNlcnRpZmljYXRlcz1bXTsgaW52X2JvdW5kPUkoMCkKICAgIGZvciBwYXJpdHkgaW4gKDAsMSk6CiAgICAgICAgbnM9bGlzdChyYW5nZShzdGFydCtwYXJpdHksMTMwLDIpKTsgcGl2PVtdOyBtdWx0PVtdOyB1cHBlcj1bXQogICAgICAgIGZvciBpLG4gaW4gZW51bWVyYXRlKG5zKToKICAgICAgICAgICAgZGlhZz1aKDEpLXRbbi0yXStwW25dCiAgICAgICAgICAgIHU9dFtuXSBpZiBpKzE8bGVuKG5zKSBlbHNlIFooMCkKICAgICAgICAgICAgbT0oLXBbbi0yXSkvcGl2Wy0xXSBpZiBpIGVsc2UgWigwKQogICAgICAgICAgICBwdj1kaWFnLW0qdXBwZXJbLTFdIGlmIGkgZWxzZSBkaWFnCiAgICAgICAgICAgICMgQWN0dWFsbHkgZXhlY3V0ZSByZWNpcHJvY2FsIHRlc3QgZm9yIGV2ZXJ5IHBpdm90LCBpbmNsdWRpbmcgbGFzdC4KICAgICAgICAgICAgXz1aKDEpL3B2CiAgICAgICAgICAgIHBpdi5hcHBlbmQocHYpO211bHQuYXBwZW5kKG0pO3VwcGVyLmFwcGVuZCh1KQogICAgICAgIHlib3VuZD1bXQogICAgICAgIGZvciBpLG0gaW4gZW51bWVyYXRlKG11bHQpOiB5Ym91bmQuYXBwZW5kKEkoMSkrKG0ubm9ybTEoKSp5Ym91bmRbLTFdIGlmIGkgZWxzZSBJKDApKSkKICAgICAgICB4Ym91bmQ9W0koMCkgZm9yIF8gaW4gbnNdCiAgICAgICAgZm9yIGkgaW4gcmFuZ2UobGVuKG5zKS0xLC0xLC0xKToKICAgICAgICAgICAgbnh0PXVwcGVyW2ldLm5vcm0xKCkqeGJvdW5kW2krMV0gaWYgaSsxPGxlbihucykgZWxzZSBJKDApCiAgICAgICAgICAgIHhib3VuZFtpXT0oWigxKS9waXZbaV0pLm5vcm0xKCkqKHlib3VuZFtpXStueHQpCiAgICAgICAgdG9wPW1heCh2LmhpIGZvciB2IGluIHhib3VuZCkKICAgICAgICBpbnZfYm91bmQ9SShtYXgoaW52X2JvdW5kLmhpLHRvcCksbWF4KGludl9ib3VuZC5oaSx0b3ApLFRydWUpCiAgICAgICAgY2VydGlmaWNhdGVzLmFwcGVuZCh7J3Bhcml0eSc6cGFyaXR5LCdkZWdyZWVzJzpucywncGl2b3RzJzpbdi5vdXQoKSBmb3IgdiBpbiBwaXZdLCdtdWx0aXBsaWVycyc6W3Yub3V0KCkgZm9yIHYgaW4gbXVsdF0sJ2ludmVyc2Vfcm93X2JvdW5kX251bWVyYXRvcnMnOltzdHIodi5oaSkgZm9yIHYgaW4geGJvdW5kXX0pCiAgICBhc3NlcnQgaW52X2JvdW5kLmhpPDEwKio2KlEKICAgIHNoYXJwX2JvdW5kPXsnMDInOkZyYWN0aW9uKDEzKSwnMTMnOkZyYWN0aW9uKDQxODQsMTAwMCksCiAgICAgICAgICAgICAgICAgJzI0JzpGcmFjdGlvbigxNzUwLDEwMDApLCczNSc6RnJhY3Rpb24oMTE3MywxMDAwKX1bbW9kZV0KICAgIGFzc2VydCBpbnZfYm91bmQuaGk8c2hhcnBfYm91bmQqUQogICAgIyBJbmZpbml0ZS10YWlsIHByb29mIHVzZXMgRV9qLCBub3QgbnVtZXJpY2FsbHkgc2FtcGxlZCBkZWdyZWVzLgogICAgRTEyOD1GcmFjdGlvbigyKjgqKjI1Nyxkb3VibGVmYWN0KDI1NSkqZG91YmxlZmFjdCgyNTcpKQogICAgdGFpbF9ib3VuZD0xMCoqNSpFMTI4ICAjIEluY2x1ZGVzIGNvbnZlcnNpb24gZnJvbSBjb21wbGV4IG1vZHVsdXMgdG8gbDEgbm9ybS4KICAgIGFzc2VydCB0YWlsX2JvdW5kPEZyYWN0aW9uKDEsMTAqKjEwMCkKICAgICMgfHFfKGorMikvcV9qfCA8IDMvNCBmb3IgYWxsIGo+PTEyOCB2aWEgYW5hbHl0aWMgcHJvb2YuCiAgICBhc3NlcnQgRnJhY3Rpb24oNjQsMTMwKStGcmFjdGlvbig4MSw1MTIpPEZyYWN0aW9uKDIsMykKICAgIGFzc2VydCBGcmFjdGlvbigxOCwyNSk8RnJhY3Rpb24oMyw0KQogICAgIyBFXyhqKzEpL0VfaiBkZWNyZWFzZXMgYW5kIGlzIDwxLzEwMDAgc3RhcnRpbmcgYXQgaj0xMjguCiAgICBhc3NlcnQgRnJhY3Rpb24oNjQsMjU3KjI1OSk8RnJhY3Rpb24oMSwxMDAwKQogICAgIyBUaGUgdHdvIGZpbml0ZS10by1pbmZpbml0ZSBjb3VwbGluZ3MgYXJlIGFsc28gY292ZXJlZCBhbmFseXRpY2FsbHkuCiAgICBhc3NlcnQgNCoxMzQqRTEyODxGcmFjdGlvbigxLDEwKioxMDApCiAgICByZXBvcnQ9eydjZXJ0aWZpY2F0ZV9raW5kJzonRVhBQ1RfSU5URUdFUl9JTlRFUlZBTF9GSU5JVEVfQkxPQ0tfUExVU19SQVRJT05BTF9UQUlMJywKICAgICAgICAgICAgJ3NvdXJjZV9zaGEyNTYnOmhhc2hsaWIuc2hhMjU2KFBhdGgoX19maWxlX18pLnJlYWRfYnl0ZXMoKSkuaGV4ZGlnZXN0KCksCiAgICAgICAgICAgICdibG9jayc6bW9kZSwKICAgICAgICAgICAgJ2FyaXRobWV0aWNfc2NhbGUnOnN0cihRKSwnZW5kcG9pbnRfaW50ZXJwcmV0YXRpb24nOidlYWNoIHN0b3JlZCBlbmRwb2ludCBpbnRlZ2VyIGlzIGRpdmlkZWQgYnkgYXJpdGhtZXRpY19zY2FsZScsCiAgICAgICAgICAgICdweXRob24nOnN5cy52ZXJzaW9uLCdyb290X2ludGVydmFscyc6W2Eub3V0KCksYi5vdXQoKV0sJ3Jvb3RfZW5kcG9pbnRfZnVuY3Rpb25faW50ZXJ2YWxzJzpbc2Esc2JdLAogICAgICAgICAgICAnYWxsX2RfMF90aHJvdWdoXzEzMV9jZXJ0aWZpZWRfbm9uemVybyc6VHJ1ZSwnZmluaXRlX2hlYWRfZGVncmVlcyc6W3N0YXJ0LDEyOV0sCiAgICAgICAgICAgICdmaW5pdGVfaW52ZXJzZV9ub3JtX2JvdW5kJzonMTAwMDAwMCAoY29tcGxleCBsMSBjb2VmZmljaWVudCBub3JtKScsCiAgICAgICAgICAgICdzaGFycGVyX2ludmVyc2VfYm91bmRfcmF0aW9uYWwnOnN0cihzaGFycF9ib3VuZCksCiAgICAgICAgICAgICdjb21wdXRlZF9pbnZlcnNlX2JvdW5kX251bWVyYXRvcic6c3RyKGludl9ib3VuZC5oaSksCiAgICAgICAgICAgICd0YWlsX29wZXJhdG9yX2JvdW5kJzonMWUtMTAwJywnbmV1bWFubl9wcm9kdWN0X2JvdW5kJzonMWUtOTQnLAogICAgICAgICAgICAndGFpbF9leGFjdF9yYXRpb25hbCc6W3N0cih0YWlsX2JvdW5kLm51bWVyYXRvciksc3RyKHRhaWxfYm91bmQuZGVub21pbmF0b3IpXSwKICAgICAgICAgICAgJ2Jsb2Nrcyc6Y2VydGlmaWNhdGVzLAogICAgICAgICAgICAnc2NvcGUnOidFeGFjdCBmaW5pdGUgaW5lcXVhbGl0aWVzIGZvciBNMDIsIE0xMywgTTI0IG9yIE0zNTsgdW5pZm9ybSBpbmZpbml0ZS10YWlsIGFyZ3VtZW50IGlzIHNlcGFyYXRlIHByb29mIHRleHQuIE5vIG5vbmxpbmVhciBwYWlyLCBvcmlnaW5hbCBhbHRlcm5hdGl2ZSwgb3IgdmVyaWZpZXIgYWNjZXB0YW5jZS4nfQogICAgZGVzdD1QYXRoKF9fZmlsZV9fKS5yZXNvbHZlKCkucGFyZW50c1szXS8oJ2xvZ3MvcmVsYXkwMDEvY29udGludWF0aW9uXzAxNl9hY3R1YWxfc291cmNlL2Jsb2NrXycrbW9kZSsnX2NlcnRpZmljYXRlLmpzb24nKQogICAgZGVzdC53cml0ZV90ZXh0KGpzb24uZHVtcHMocmVwb3J0LGluZGVudD0yKSsnXG4nLGVuY29kaW5nPSd1dGYtOCcpCiAgICBwcmludChqc29uLmR1bXBzKHtrOnYgZm9yIGssdiBpbiByZXBvcnQuaXRlbXMoKSBpZiBrIG5vdCBpbiAoJ2Jsb2NrcycsJ3RhaWxfZXhhY3RfcmF0aW9uYWwnKX0saW5kZW50PTIpKQoKaWYgX19uYW1lX189PSdfX21haW5fXyc6IG1haW4oKQoNCg0K"
    },
    {
      "path": "results/relay001/continuation_016_actual_source/matched_source.py",
      "kind": "executable_source",
      "packet_source": "source/matched_source.py",
      "bytes": 6721,
      "sha256": "21e0ffa74e38bb83b52cd2bb703f5f778f1352553dd978e5574a7af69783c52e",
      "base64": "IiIiQWN0dWFsIE0wMiBzb3VyY2UsIHN0YWJsZSBwaGFzZSBzcGxpdCwgZXhhY3QgYW5ndWxhciBjaGVja3M7IG5vIHRhaWwgY2VydGlmaWNhdGUuCk9ubHkgZXhpc3Rpbmcgc3RhbmRhcmQgbGlicmFyeS4gTm8gaGVscGVyLCB2ZXJpZmllciwgb3IgcnVudGltZSBjaGFuZ2VzLgoiIiIKaW1wb3J0IHN5cwpzeXMuZG9udF93cml0ZV9ieXRlY29kZSA9IFRydWUKZnJvbSBwYXRobGliIGltcG9ydCBQYXRoCmZyb20gZnJhY3Rpb25zIGltcG9ydCBGcmFjdGlvbiBhcyBGCmZyb20gbWF0aCBpbXBvcnQgZmFjdG9yaWFsCmltcG9ydCBqc29uLCBoYXNobGliCmltcG9ydCBxdWFkcmF0aWNfYmFzZSBhcyBxCkQsIEMgPSBxLkQsIHEuQwoKZGVmIG1vbWVudChwKToKICAgIHJldHVybiBzdW0oKDIqdi9GKGkrMSkgZm9yIGksdiBpbiBlbnVtZXJhdGUocCkgaWYgaSUyPT0wKSwgRigwKSkKCmRlZiBwcm9kdWN0KHAsdCk6CiAgICBhbnM9W0YoMCldKihsZW4ocCkrbGVuKHQpLTEpCiAgICBmb3IgaSx2IGluIGVudW1lcmF0ZShwKToKICAgICAgICBmb3Igaix3IGluIGVudW1lcmF0ZSh0KTogYW5zW2kral0rPXYqdwogICAgcmV0dXJuIGFucwoKZGVmIGRlcml2KHApOiByZXR1cm4gW2kqcFtpXSBmb3IgaSBpbiByYW5nZSgxLGxlbihwKSldCgpkZWYga2VybmVsX2ludGVncmFsKGwsbSxuLHBzKToKICAgIHA9cHJvZHVjdChwcm9kdWN0KGRlcml2KHBzW2xdKSxkZXJpdihkZXJpdihwc1ttXSkpKSxwc1tuXSkKICAgIHJldHVybiBGKDIqbCsxLDIqbCoobCsxKSkqbW9tZW50KHByb2R1Y3QocCxbRigxKSxGKDApLEYoLTEpXSkpCgpkZWYga2VybmVsX2dhdW50KGwsbSxuLHBzKToKICAgICMgR2F1bnQgZGVmaW5lZCBieSBleGFjdCBpbnRlZ3JhbCwgc28gbm8gZXh0ZXJuYWwgM2ogbGlicmFyeSBpcyB1c2VkLgogICAgTD1sKihsKzEpCiAgICByZXR1cm4gRigyKmwrMSwyKkwpKnN1bSgoRigyKmorMSkqKEwraiooaisxKS1uKihuKzEpKSptb21lbnQocHJvZHVjdChwcm9kdWN0KHBzW2xdLHBzW2pdKSxwc1tuXSkpLzIgZm9yIGogaW4gcmFuZ2UobS0xLDAsLTIpKSxGKDApKQoKZGVmIGxjKGwpOiByZXR1cm4gRihmYWN0b3JpYWwoMipsKSwyKipsKmZhY3RvcmlhbChsKSoqMikKCmRlZiB0b3AobCxtLG4pOgogICAgYXNzZXJ0IGw9PW0rbi0xIGFuZCBtPj0yCiAgICByZXR1cm4gRihtKihtLTEpLGwpKmxjKG0pKmxjKG4pL2xjKGwpCgpkZWYgZXhhY3RfY2hlY2tzKCk6CiAgICBwcz1xLnBvbHlfYmFzaXMoMjQpOyBjb3VudD0wOyBsb3dlcj1bXQogICAgZm9yIG0gaW4gcmFuZ2UoMiwxMCk6CiAgICAgICAgZm9yIG4gaW4gcmFuZ2UoMCwxMCk6CiAgICAgICAgICAgIGZvciBsIGluIHJhbmdlKDEsbStuKzIpOgogICAgICAgICAgICAgICAgaz1rZXJuZWxfaW50ZWdyYWwobCxtLG4scHMpCiAgICAgICAgICAgICAgICBhc3NlcnQgaz09a2VybmVsX2dhdW50KGwsbSxuLHBzKQogICAgICAgICAgICAgICAgaWYgKG0rbi1sKSUyPT0wIG9yIGw+bStuLTE6IGFzc2VydCBrPT0wCiAgICAgICAgICAgICAgICBpZiBsPT1tK24tMTogYXNzZXJ0IGs9PXRvcChsLG0sbikKICAgICAgICAgICAgICAgIGNvdW50Kz0xCiAgICBmb3IgbiBpbiAoMiw1LDkpOgogICAgICAgIGxvd2VyLmFwcGVuZCh7J20nOjIsJ24nOm4sJ3VwcGVyJzpzdHIoa2VybmVsX2ludGVncmFsKG4rMSwyLG4scHMpKSwnbG93ZXInOnN0cihrZXJuZWxfaW50ZWdyYWwobi0xLDIsbixwcykpfSkKICAgIHJldHVybiB7J2V4YWN0X3JhdGlvbmFsX2lkZW50aXR5X2Nhc2VzJzpjb3VudCwnc2lnbmVkX2xvd2VyX3NoZWxsX2V4YW1wbGVzJzpsb3dlcn0KCmRlZiB3YWxsKHIsZSk6CiAgICBOPWxlbihlKS0xCiAgICBqLHksaCxkaixkaD1xLmJlc3NlbChyLE4pCiAgICBYPVtlW25dKmhbbl0gZm9yIG4gaW4gcmFuZ2UoTisxKV0KICAgIFo9W3EucGhhc2UobikqWFtuXSBmb3IgbiBpbiByYW5nZShOKzEpXQogICAgVT1bei5yIGZvciB6IGluIFpdOyBWPVt6LmkgZm9yIHogaW4gWl0KICAgIHNpZ21hPVsxLyhyKnIqKGpbbl0qaltuXSt5W25dKnlbbl0pKSBmb3IgbiBpbiByYW5nZShOKzEpXQogICAgemV0YT1bKGRoW25dKmhbbl0uY29uaigpKS5yLyhqW25dKmpbbl0reVtuXSp5W25dKSBmb3IgbiBpbiByYW5nZShOKzEpXQogICAgREQ9W107IFRUPVtdCiAgICBmb3IgbiBpbiByYW5nZShOKzEpOgogICAgICAgIGRkPTIqbioobi0xKSpzaWdtYVtuXSpWW25dKygyKm4rMSkqeVtuXSpzaWdtYVtuXQogICAgICAgIHR0PS0yKm4qKG4tMSkqc2lnbWFbbl0qVVtuXS0oMipuKzEpKmpbbl0qc2lnbWFbbl0KICAgICAgICBmb3IgbSBpbiByYW5nZShuKzIsTisxLDIpOgogICAgICAgICAgICBzaWduPSgtMSkqKigobS1uKS8vMik7IGR6PXpldGFbbV0temV0YVtuXTsgc3M9c2lnbWFbbV0rc2lnbWFbbl0KICAgICAgICAgICAgZGQrPTIqKDIqbisxKSpzaWduKihkeipVW21dLXNzKlZbbV0pCiAgICAgICAgICAgIHR0Kz0yKigyKm4rMSkqc2lnbiooZHoqVlttXStzcypVW21dKQogICAgICAgIERELmFwcGVuZChkZCk7IFRULmFwcGVuZCh0dCkKICAgIEI9W3EucGhhc2UobikuY29uaigpKkMoRERbbl0sVFRbbl0pIGZvciBuIGluIHJhbmdlKE4rMSldCiAgICByZXR1cm4geydyJzpyLCdBJzpqWzBdLCdqJzpqLCd5Jzp5LCdoJzpoLCdYJzpYLCdVJzpVLCdWJzpWLCdEJzpERCwnVCc6VFQsJ0InOkJ9CgpkZWYgdG9wX29kZCh3LGwpOgogICAgVSxWLERELFRUPSh3W2tdIGZvciBrIGluICgnVScsJ1YnLCdEJywnVCcpKQogICAgTj1sZW4oVSktMTsgcD0wOyB6PTA7IG1hZ3M9W10KICAgIGZvciBtIGluIHJhbmdlKG1heCgyLGwrMS1OKSxtaW4oTixsKzEpKzEpOgogICAgICAgIG49bCsxLW0KICAgICAgICBmYWM9cS5mZCh0b3AobCxtLG4pKSooLTEpKiptCiAgICAgICAgYWE9ZmFjKlVbbV0qVFRbbl07IGJiPS1mYWMqVlttXSpERFtuXQogICAgICAgIHArPWFhOyB6Kz1iYgogICAgICAgIG1hZ3MuYXBwZW5kKChhYnMoYWEpK2FicyhiYiksbSxuKSkKICAgIHNjYWxlPUQoMikqKC0xKSoqKChsKzEpLy8yKS93WydBJ10KICAgIHJldHVybiB7J1VUJzpzY2FsZSpwLCdWRCc6c2NhbGUqeiwndG90YWwnOnNjYWxlKihwK3opLCdhYnNvbHV0ZV9zdW0nOmFicyhzY2FsZSkqc3VtKHZbMF0gZm9yIHYgaW4gbWFncyksJ21heF9tX24nOmxpc3QobWF4KG1hZ3MpWzE6XSl9CgpkZWYgZnVsbF9vZGQodyxwcyk6CiAgICBFPXEuYW5ndWxhcih3WydYJ10scHMsMik7IEI9cS5hbmd1bGFyKHdbJ0InXSxwcykKICAgIHByb2Q9cS5tdWwoW3YuY29uaigpIGZvciB2IGluIEVdLEIpCiAgICByZXR1cm4gW3YuciBmb3IgdiBpbiBxLlJfcHJvamVjdGlvbihbQygyKnYuaS93WydBJ10pIGZvciB2IGluIHByb2RdLHBzKV0KCmRlZiBwYWlyZWRfYW1wbGl0dWRlKHcsbCxtLG4pOgogICAgIyBFeGFjdCBzaGlmdCBvZiB0aGUgVSpUIHRlcm0gYnkgdHdvLCBiZWZvcmUgYWx0ZXJuYXRpbmcgc3VtbWF0aW9uLgogICAgcmV0dXJuIChxLmZkKHRvcChsLG4rMixtLTIpKSp3WydVJ11bbisyXSp3WydUJ11bbS0yXQogICAgICAgICAgICAtcS5mZCh0b3AobCxtLG4pKSp3WydWJ11bbV0qd1snRCddW25dKQoKZGVmIHJ1bihOLHByZWMsZnVsbCk6CiAgICBxLmdldGNvbnRleHQoKS5wcmVjPXByZWMKICAgIGEsYj1xLnJvb3QoJzQuNScpLHEucm9vdCgnNy43Jyk7IGFscGhhPWEvYjsgYz1hbHBoYSphbHBoYTsgYmV0YT1iKmIvYQogICAgZSxjYyx4PXEuZmlyc3QoTixhLGIpCiAgICB3YSx3Yj13YWxsKGEsZSksd2FsbChiLGUpCiAgICBzaGFycD1bXQogICAgZm9yIG4gaW4gKDIwLDQwLDYwLDgwLDEwMCwxNjAsMjQwLDQwMCk6CiAgICAgICAgaWYgbisxMD5OOiBjb250aW51ZQogICAgICAgIHJhPWJldGEqYmV0YSpiKio0Lyg4KmEqRChuKSoqNSkKICAgICAgICByYj0tKDEtYykqYioqNy8oOCphKmEqRChuKSoqNCkKICAgICAgICBzaGFycC5hcHBlbmQoeydkZWdyZWUnOm4sJ1RfYV9vdmVyX25ld19sZWFkJzpzdHIod2FbJ1QnXVtuXS8ocmEqd2FbJ1YnXVtuXSkpLAogICAgICAgICAgICAgICAgICAgICAgJ1RfYl9vdmVyX25ld19sZWFkJzpzdHIod2JbJ1QnXVtuXS8ocmIqd2JbJ1YnXVtuXSkpfSkKICAgIHJvd3M9W107IHBhaXJlZD1bXQogICAgcHM9cS5wb2x5X2Jhc2lzKDIqTisyKSBpZiBmdWxsIGVsc2UgTm9uZQogICAgZ2EsZ2I9KGZ1bGxfb2RkKHdhLHBzKSxmdWxsX29kZCh3YixwcykpIGlmIGZ1bGwgZWxzZSAoTm9uZSxOb25lKQogICAgc2VsZWN0ZWQ9KDIxLDQxLDYxLDgxKSBpZiBmdWxsIGVsc2UgKDEwMSwyMDEsNDAxLDgwMSkKICAgIGZvciBsIGluIHNlbGVjdGVkOgogICAgICAgIGlmIGwrND5OOiBjb250aW51ZQogICAgICAgIHRhLHRiPXRvcF9vZGQod2EsbCksdG9wX29kZCh3YixsKTsgUWw9d2JbJ3knXVtsXS93YVsneSddW2xdCiAgICAgICAgZGVub209d2JbJ2onXVtsXS1RbCp3YVsnaiddW2xdCiAgICAgICAgcm93PXsnZGVncmVlJzpsLCd0b3BfaW5uZXInOntrOnN0cih2KSBmb3Igayx2IGluIHRhLml0ZW1zKCl9LCd0b3Bfb3V0ZXInOntrOnN0cih2KSBmb3Igayx2IGluIHRiLml0ZW1zKCl9LAogICAgICAgICAgICAgJ3RvcF9taXNtYXRjaCc6c3RyKHRiWyd0b3RhbCddLVFsKnRhWyd0b3RhbCddKSwKICAgICAgICAgICAgICd0b3BfcmVxdWlyZWRfcyc6c3RyKCh0YlsndG90YWwnXS1RbCp0YVsndG90YWwnXSkvZGVub20pLAogICAgICAgICAgICAgJ21vZGVsX3NhZGRsZSc6c3RyKChiKmIqRChsKS80KSoqKEQoMSkvMykpfQogICAgICAgIGlmIGZ1bGw6CiAgICAgICAgICAgIGRnPWdiW2xdLVFsKmdhW2xdCiAgICAgICAgICAgIHJvdy51cGRhdGUoeydmdWxsX21pc21hdGNoJzpzdHIoZGcpLCdmdWxsX3JlcXVpcmVkX3MnOnN0cihkZy9kZW5vbSksCiAgICAgICAgICAgICAgICAgICAgICAgICdsb3dlcl9zaGVsbF9vdmVyX2Z1bGwnOnN0cigoZGctdGJbJ3RvdGFsJ10rUWwqdGFbJ3RvdGFsJ10pL2RnKX0pCiAgICAgICAgcm93cy5hcHBlbmQocm93KQogICAgICAgIGlmIG5vdCBmdWxsOgogICAgICAgICAgICBMYW1iZGE9MiooYi93YlsnQSddLWIqKjQvKGEqKjMqd2FbJ0EnXSkpCiAgICAgICAgICAgIGZvciBtIGluICgxMiwxOCwyNCwzNiw0OCk6CiAgICAgICAgICAgICAgICBuPWwrMS1tCiAgICAgICAgICAgICAgICBpZiBuPDIgb3IgbisyPk46IGNvbnRpbnVlCiAgICAgICAgICAgICAgICBhYT1wYWlyZWRfYW1wbGl0dWRlKHdhLGwsbSxuKQogICAgICAgICAgICAgICAgYmI9cGFpcmVkX2FtcGxpdHVkZSh3YixsLG0sbikKICAgICAgICAgICAgICAgIFc9cS5mZCh0b3AobCxtLG4pKSp3YVsnViddW21dKndhWydVJ11bbl0KICAgICAgICAgICAgICAgIGxlYWQ9UWwqVypMYW1iZGEvbQogICAgICAgICAgICAgICAgcGFpcmVkLmFwcGVuZCh7J2RlZ3JlZSc6bCwncmFkaWF0aW9uX2luZGV4JzptLCdsYXJnZV9pbmRleCc6biwKICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICdhY3R1YWxfcmVpbmRleGVkX2FtcGxpdHVkZV9vdmVyX2xlYWQnOnN0cigoYmIvd2JbJ0EnXS1RbCphYS93YVsnQSddKS9sZWFkKX0pCiAgICByZXR1cm4geydraW5kJzonUk9VTkRFRF9BQ1RVQUxfRklOSVRFX0RJQUdOT1NUSUNfTk9UX0lORklOSVRFX0NFUlRJRklDQVRFJywnTic6TiwncHJlY2lzaW9uJzpwcmVjLAogICAgICAgICAgICAnZWxlbWVudGFyeV9zZXJpZXNfcmVsYXRpdmVfc3RvcCc6JzFlLTIyNScsJ3Jvb3RfaXRlcmF0aW9uX3N0b3AnOicxZS0yMTAnLAogICAgICAgICAgICAncm9vdHMnOltzdHIoYSksc3RyKGIpXSwnc2hhcnBfaW1hZ2luYXJ5X2NvbW11dGF0b3JfcmF0aW9zJzpzaGFycCwnc291cmNlX3Jvd3MnOnJvd3MsCiAgICAgICAgICAgICdyZWluZGV4ZWRfbWF0Y2hlZF9hbXBsaXR1ZGVzJzpwYWlyZWQsCiAgICAgICAgICAgICdzY29wZSc6J0Z1bGwgbWVhbnMgdGhlIGZ1bGwgcG9seW5vbWlhbCBwcm9kdWN0IG9mIHRoZSBmaW5pdGUgZmlyc3QgZmllbGQ7IHRvcCBtZWFucyBvbmx5IG0rbj1sKzEuIE5laXRoZXIgZGVjaWRlcyBhY3R1YWwgaW5maW5pdGUgUVRBSUwuJywKICAgICAgICAgICAgJ2NvZGVfc2hhMjU2JzpoYXNobGliLnNoYTI1NihQYXRoKF9fZmlsZV9fKS5yZWFkX2J5dGVzKCkpLmhleGRpZ2VzdCgpLAogICAgICAgICAgICAnYmFzZV9zaGEyNTYnOmhhc2hsaWIuc2hhMjU2KFBhdGgocS5fX2ZpbGVfXykucmVhZF9ieXRlcygpKS5oZXhkaWdlc3QoKX0KCmlmIF9fbmFtZV9fPT0nX19tYWluX18nOgogICAgTj1pbnQoc3lzLmFyZ3ZbMV0pIGlmIGxlbihzeXMuYXJndik+MSBlbHNlIDEwMAogICAgcHJlYz1pbnQoc3lzLmFyZ3ZbMl0pIGlmIGxlbihzeXMuYXJndik+MiBlbHNlIDQwMAogICAgZnVsbD0nZnVsbCcgaW4gc3lzLmFyZ3YKICAgIGFucz17J2FuZ3VsYXInOmV4YWN0X2NoZWNrcygpLCdhY3R1YWwnOnJ1bihOLHByZWMsZnVsbCl9CiAgICBkZXN0PVBhdGgoX19maWxlX18pLnJlc29sdmUoKS5wYXJlbnRzWzNdL2YnbG9ncy9yZWxheTAwMS9jb250aW51YXRpb25fMDE2X2FjdHVhbF9zb3VyY2UvbWF0Y2hlZF9Oe059X1B7cHJlY31feyJmdWxsIiBpZiBmdWxsIGVsc2UgInRvcCJ9Lmpzb24nCiAgICBpZiBkZXN0LmV4aXN0cygpOiByYWlzZSBGaWxlRXhpc3RzRXJyb3IoZGVzdCkKICAgIGRlc3Qud3JpdGVfdGV4dChqc29uLmR1bXBzKGFucyxpbmRlbnQ9MikrJ1xuJyxlbmNvZGluZz0ndXRmLTgnKQogICAgcHJpbnQoanNvbi5kdW1wcyhhbnMsaW5kZW50PTIpLGZsdXNoPVRydWUpCg=="
    },
    {
      "path": "results/relay001/continuation_016_actual_source/quadratic_base.py",
      "kind": "executable_source",
      "packet_source": "source/quadratic_base.py",
      "bytes": 9179,
      "sha256": "356bdb22c5fe642296754a433d07d9f3fd53338b4316cf41446a7fecad4eb853",
      "base64": "IiIiRmluaXRlIERlY2ltYWwgTTAyIC0+IGFjdHVhbCBxdWFkcmF0aWMgc291cmNlcyAtPiBNMTMgZGlhZ25vc3RpY3MuCgpUaGlzIGlzIE5PVCBhbiBpbnRlcnZhbCBvciBpbmZpbml0ZS10YWlsIGNlcnRpZmljYXRlLiBTdGFuZGFyZCBsaWJyYXJ5IG9ubHkuClRoZSBzZXBhcmF0ZSBjZXJ0aWZ5X2Jsb2Nrcy5weSBhbmQgYW5hbHl0aWMgcHJvb2YgZXN0YWJsaXNoIG9wZXJhdG9yIGludmVyc2lvbi4KTm8gaW1wb3J0cyBmcm9tIG90aGVyIGxhbmVzLCBubyBydW50aW1lIGNoYW5nZXMsIG5vIGJ5dGVjb2RlIHdyaXRlcy4KIiIiCmltcG9ydCBzeXMKc3lzLmRvbnRfd3JpdGVfYnl0ZWNvZGUgPSBUcnVlCmZyb20gZGVjaW1hbCBpbXBvcnQgRGVjaW1hbCBhcyBELCBnZXRjb250ZXh0CmZyb20gZnJhY3Rpb25zIGltcG9ydCBGcmFjdGlvbiBhcyBRCmZyb20gcGF0aGxpYiBpbXBvcnQgUGF0aAppbXBvcnQganNvbgpnZXRjb250ZXh0KCkucHJlYyA9IDIyMAoKY2xhc3MgQzoKICAgIGRlZiBfX2luaXRfXyhzZWxmLCByPTAsIGk9MCk6CiAgICAgICAgaWYgaXNpbnN0YW5jZShyLEMpOiBzZWxmLnIsc2VsZi5pPXIucixyLmkKICAgICAgICBlbHNlOiBzZWxmLnIsc2VsZi5pPUQociksRChpKQogICAgZGVmIF9fYWRkX18oc2VsZix6KToKICAgICAgICB6PUMoeik7IHJldHVybiBDKHNlbGYucit6LnIsc2VsZi5pK3ouaSkKICAgIF9fcmFkZF9fPV9fYWRkX18KICAgIGRlZiBfX25lZ19fKHNlbGYpOiByZXR1cm4gQygtc2VsZi5yLC1zZWxmLmkpCiAgICBkZWYgX19zdWJfXyhzZWxmLHopOiByZXR1cm4gc2VsZistQyh6KQogICAgZGVmIF9fcnN1Yl9fKHNlbGYseik6IHJldHVybiBDKHopKy1zZWxmCiAgICBkZWYgX19tdWxfXyhzZWxmLHopOgogICAgICAgIHo9Qyh6KTsgcmV0dXJuIEMoc2VsZi5yKnouci1zZWxmLmkqei5pLHNlbGYucip6Lmkrc2VsZi5pKnoucikKICAgIF9fcm11bF9fPV9fbXVsX18KICAgIGRlZiBjb25qKHNlbGYpOiByZXR1cm4gQyhzZWxmLnIsLXNlbGYuaSkKICAgIGRlZiBfX3RydWVkaXZfXyhzZWxmLHopOgogICAgICAgIHo9Qyh6KTsgbj1zZWxmKnouY29uaigpOyBkPXoucip6LnIrei5pKnouaQogICAgICAgIHJldHVybiBDKG4uci9kLG4uaS9kKQogICAgZGVmIG1hZyhzZWxmKTogcmV0dXJuIChzZWxmLnIqc2VsZi5yK3NlbGYuaSpzZWxmLmkpLnNxcnQoKQogICAgZGVmIG91dChzZWxmKTogcmV0dXJuIFtmb3JtYXQoc2VsZi5yLCcuNjVFJyksZm9ybWF0KHNlbGYuaSwnLjY1RScpXQoKZGVmIHNjKHgpOgogICAgc3M9c3Q9eDsgY2M9Y3Q9RCgxKQogICAgZm9yIG4gaW4gcmFuZ2UoMSw0MDApOgogICAgICAgIHN0ICo9IC14KngvRCgyKm4qKDIqbisxKSk7IGN0ICo9IC14KngvRCgoMipuLTEpKjIqbikKICAgICAgICBzcys9c3Q7IGNjKz1jdAogICAgICAgIGlmIGFicyhzdCkrYWJzKGN0KTxEKCcxZS0yMjUnKTogYnJlYWsKICAgIHJldHVybiBzcyxjYwoKZGVmIHJvb3Qocyk6CiAgICB4PUQocykKICAgIGZvciBfIGluIHJhbmdlKDIwKToKICAgICAgICBzbixjcz1zYyh4KTsgZHg9KHNuLXgqY3MpLyh4KnNuKTsgeC09ZHgKICAgICAgICBpZiBhYnMoZHgpPEQoJzFlLTIxMCcpOiBicmVhawogICAgcmV0dXJuIHgKCmRlZiBiZXNzZWwocixuKToKICAgIHNuLGNzPXNjKHIpOyB5PVstY3MvciwtY3MvcioqMi1zbi9yXQogICAgZm9yIGwgaW4gcmFuZ2UoMSxuKTogeS5hcHBlbmQoRCgyKmwrMSkqeVstMV0vci15Wy0yXSkKICAgIGo9W107IGxlYWQ9RCgxKQogICAgZm9yIGwgaW4gcmFuZ2UobisxKToKICAgICAgICBpZiBsOiBsZWFkKj1yL0QoMipsKzEpCiAgICAgICAgdGVybT10b3RhbD1sZWFkCiAgICAgICAgZm9yIG0gaW4gcmFuZ2UoMSw0MDApOgogICAgICAgICAgICB0ZXJtICo9IC1yKnIvRCgyKm0qKDIqbCsyKm0rMSkpOyB0b3RhbCs9dGVybQogICAgICAgICAgICBpZiBhYnModGVybSk8YWJzKGxlYWQpKkQoJzFlLTIyNScpOiBicmVhawogICAgICAgIGouYXBwZW5kKHRvdGFsKQogICAgalsxXT1EKDApCiAgICBoPVtDKHUsdikgZm9yIHUsdiBpbiB6aXAoaix5KV0KICAgIGRoPVstaFsxXV0rW2hbbC0xXS1EKGwrMSkvcipoW2xdIGZvciBsIGluIHJhbmdlKDEsbisxKV0KICAgIGRqPVstalsxXV0rW2pbbC0xXS1EKGwrMSkvcipqW2xdIGZvciBsIGluIHJhbmdlKDEsbisxKV0KICAgIHJldHVybiBqLHksaCxkaixkaAoKZGVmIHBoYXNlKGwpOiByZXR1cm4gW0MoMSksQygwLDEpLEMoLTEpLEMoMCwtMSldW2wlNF0KCmRlZiBvcGVyYXRvcihtb2RlLG4sYSxiKToKICAgIGphLHlhLGhhLF8sXz1iZXNzZWwoYSxuKzMpOyBqYix5YixoYixfLF89YmVzc2VsKGIsbiszKQogICAgcT1baGJbbF0vaGFbbF0gZm9yIGwgaW4gcmFuZ2Uobis0KV0KICAgIGRlPVtDKDAsMiooeWJbbF0qamFbbF0tamJbbF0qeWFbbF0pLyhqYVtsXSoqMit5YVtsXSoqMikpIGZvciBsIGluIHJhbmdlKG4rNCldCiAgICBrYXA9W0QobCoobC0xKSkvRCgyKigyKmwrMSkpIGlmIG1vZGU9PScwMicgZWxzZSBEKChsLTEpKihsLTIpKS9EKDQqKDIqbCsxKSkgZm9yIGwgaW4gcmFuZ2Uobis0KV0KICAgIGQ9W3FbbCsyXS5jb25qKCktcVtsXS5jb25qKCkgZm9yIGwgaW4gcmFuZ2UobisyKV0KICAgIHA9W2thcFtsXSpkZVtsXS9kW2xdIGZvciBsIGluIHJhbmdlKG4rMildCiAgICB0PVstKGthcFtsKzJdKzEpKmRlW2wrMl0vZFtsXSBmb3IgbCBpbiByYW5nZShuKzIpXQogICAgcmV0dXJuIGphLGhhLHEsZGUsZCxwLHQKCmRlZiBpbnZlcnNlKHN0YXJ0LG4scCx0LGYpOgogICAgeD1bQygpIGZvciBfIGluIHJhbmdlKG4rMSldCiAgICBmb3IgcGFyaXR5IGluICgwLDEpOgogICAgICAgIG5zPWxpc3QocmFuZ2Uoc3RhcnQrcGFyaXR5LG4rMSwyKSk7IHB2PVtdOyB1cD1bXTsgcmhzPVtdCiAgICAgICAgZm9yIGksbCBpbiBlbnVtZXJhdGUobnMpOgogICAgICAgICAgICBkaWFnPUMoMSktdFtsLTJdK3BbbF07IHZhbHVlPWZbbC0yXS1mW2xdCiAgICAgICAgICAgIGlmIGk6CiAgICAgICAgICAgICAgICBtdWx0PS1wW2wtMl0vcHZbLTFdOyBkaWFnLT1tdWx0KnVwWy0xXTsgdmFsdWUtPW11bHQqcmhzWy0xXQogICAgICAgICAgICBwdi5hcHBlbmQoZGlhZyk7IHVwLmFwcGVuZCh0W2xdKTsgcmhzLmFwcGVuZCh2YWx1ZSkKICAgICAgICBmb3IgaSBpbiByYW5nZShsZW4obnMpLTEsLTEsLTEpOgogICAgICAgICAgICB4W25zW2ldXT0ocmhzW2ldLSh1cFtpXSp4W25zW2krMV1dIGlmIGkrMTxsZW4obnMpIGVsc2UgQygpKSkvcHZbaV0KICAgIHJldHVybiB4CgpkZWYgZmlyc3QobixhLGIpOgogICAgamEsaGEscSxkZSxkLHAsdD1vcGVyYXRvcignMDInLG4sYSxiKQogICAgZz1bcGhhc2UobCkuY29uaigpKmhhW2xdKmRlW2xdLzQgZm9yIGwgaW4gcmFuZ2Uobis0KV0KICAgIGY9WyhnW2xdLWdbbCsyXSkvZFtsXSBmb3IgbCBpbiByYW5nZShuKzIpXQogICAgeD1pbnZlcnNlKDIsbixwLHQsZik7IGM9W10KICAgIGZvciBsIGluIHJhbmdlKG4rMSk6CiAgICAgICAgdj0oLWwqKGwtMSkqeFtsXSsyKigyKmwrMSkqc3VtKHhbbCsyOjoyXSxDKCkpLSgyKmwrMSkqcGhhc2UobCkuY29uaigpKmphW2xdKS9oYVtsXS5jb25qKCkKICAgICAgICBjLmFwcGVuZCh2LmNvbmooKSkKICAgIHJldHVybiBbeFtsXS9oYVtsXSBmb3IgbCBpbiByYW5nZShuKzEpXSxjLHgKCmRlZiBwb2x5X2Jhc2lzKG4pOgogICAgcHM9W1tRKDEpXSxbUSgwKSxRKDEpXV0KICAgIGZvciBsIGluIHJhbmdlKDEsbik6CiAgICAgICAgcD1bUSgwKV0qKGwrMikKICAgICAgICBmb3IgaSx2IGluIGVudW1lcmF0ZShwc1tsXSk6IHBbaSsxXSs9USgyKmwrMSxsKzEpKnYKICAgICAgICBmb3IgaSx2IGluIGVudW1lcmF0ZShwc1tsLTFdKTogcFtpXS09UShsLGwrMSkqdgogICAgICAgIHBzLmFwcGVuZChwKQogICAgcmV0dXJuIHBzCgpkZWYgYWRkKGEsYik6CiAgICBjPWxpc3QoYSkrW0MoKV0gKiBtYXgoMCxsZW4oYiktbGVuKGEpKQogICAgZm9yIGksdiBpbiBlbnVtZXJhdGUoYik6IGNbaV09Y1tpXSt2CiAgICByZXR1cm4gYwpkZWYgbXVsKGEsYik6CiAgICBjPVtDKCkgZm9yIF8gaW4gcmFuZ2UobGVuKGEpK2xlbihiKS0xKV0KICAgIGZvciBpLHYgaW4gZW51bWVyYXRlKGEpOgogICAgICAgIGZvciBqLHcgaW4gZW51bWVyYXRlKGIpOiBjW2kral09Y1tpK2pdK3YqdwogICAgcmV0dXJuIGMKZGVmIG9tdChhKTogcmV0dXJuIGFkZChhLFtDKCksQygpXStbLXYgZm9yIHYgaW4gYV0pCmRlZiBmZCh2KTogcmV0dXJuIEQodi5udW1lcmF0b3IpL0Qodi5kZW5vbWluYXRvcikKZGVmIGFuZ3VsYXIoY29lZixwcyxkZXJpdj0wKToKICAgIG91dD1bQygpIGZvciBfIGluIGNvZWZdCiAgICBmb3IgbCx2IGluIGVudW1lcmF0ZShjb2VmKToKICAgICAgICBmb3IgaSBpbiByYW5nZShkZXJpdixsZW4ocHNbbF0pKToKICAgICAgICAgICAgdz1wc1tsXVtpXQogICAgICAgICAgICBmb3IgeiBpbiByYW5nZShkZXJpdik6IHcqPWktegogICAgICAgICAgICBvdXRbaS1kZXJpdl09b3V0W2ktZGVyaXZdK3YqZmQodykKICAgIHJldHVybiBvdXQKZGVmIGRlcml2YXRpdmUocCk6IHJldHVybiBbaSpwW2ldIGZvciBpIGluIHJhbmdlKDEsbGVuKHApKV0KZGVmIGxlZ2VuZHJlKHAscHMpOgogICAgcmVtPWxpc3QocCk7IG91dD1bQygpIGZvciBfIGluIHBdCiAgICBmb3IgbCBpbiByYW5nZShsZW4ocCktMSwtMSwtMSk6CiAgICAgICAgdj1yZW1bbF0vZmQocHNbbF1bbF0pOyBvdXRbbF09dgogICAgICAgIGZvciBpLHcgaW4gZW51bWVyYXRlKHBzW2xdKTogcmVtW2ldPXJlbVtpXS12KmZkKHcpCiAgICByZXR1cm4gb3V0CmRlZiBSX3Byb2plY3Rpb24oQixwcyk6CiAgICAjIEFudGlkZXJpdmF0aXZlIGFuZCBvcmRpbmFyeSBMZWdlbmRyZSBleHBhbnNpb246IEI9c3VtIFNfbCBQX2wnLgogICAgcmV0dXJuIGxlZ2VuZHJlKFtDKCldK1t2LyhpKzEpIGZvciBpLHYgaW4gZW51bWVyYXRlKEIpXSxwcykKCmRlZiBzb3VyY2VzKHIsZSxjLHBzKToKICAgIG49bGVuKGUpLTE7IGoseSxoLGRqLGRoPWJlc3NlbChyLG4pCiAgICBFPWFuZ3VsYXIoW2VbbF0qaFtsXSBmb3IgbCBpbiByYW5nZShuKzEpXSxwcywyKQogICAgRXI9YW5ndWxhcihbZVtsXSpkaFtsXSBmb3IgbCBpbiByYW5nZShuKzEpXSxwcywyKQogICAgVT1hbmd1bGFyKFsoMipsKzEpKnBoYXNlKGwpKmRqW2xdK2NbbF0qZGhbbF0gZm9yIGwgaW4gcmFuZ2UobisxKV0scHMpCiAgICBBPWpbMF0KICAgICMgUy9yaG89IC0yIEUgKGNvbmooVSktKDEtdF4yKUVyKS9BLgogICAgU2Jhc2U9Wy0yKnYvQSBmb3IgdiBpbiBtdWwoRSxhZGQoW3YuY29uaigpIGZvciB2IGluIFVdLFstdiBmb3IgdiBpbiBvbXQoRXIpXSkpXQogICAgIyBnL3Jobz0gMiBJbShFIFUrKDEtdF4yKWNvbmooRSlFcikvQS4KICAgIEdiYXNlPVtDKDIqdi5pL0EpIGZvciB2IGluIGFkZChtdWwoRSxVKSxvbXQobXVsKFt2LmNvbmooKSBmb3IgdiBpbiBFXSxFcikpKV0KICAgIFM9Ul9wcm9qZWN0aW9uKFNiYXNlLHBzKTsgZz1SX3Byb2plY3Rpb24oR2Jhc2UscHMpCiAgICBtaXNtYXRjaD1bXQogICAgZm9yIGwgaW4gcmFuZ2UobisxKToKICAgICAgICB2PS1sKihsLTEpKmVbbF0qaFtsXSsyKigyKmwrMSkqc3VtKChlW21dKmhbbV0gZm9yIG0gaW4gcmFuZ2UobCsyLG4rMSwyKSksQygpKQogICAgICAgIHU9KDIqbCsxKSpwaGFzZShsKSpqW2xdK2NbbF0qaFtsXQogICAgICAgIG1pc21hdGNoLmFwcGVuZCgodi11LmNvbmooKSkubWFnKCkpCiAgICByZXR1cm4gUyxbdi5yIGZvciB2IGluIGddLG1heChtaXNtYXRjaCkKCmRlZiBjb3VwbGVkKG4sYSxiLHNhLHNiKToKICAgIGphLGhhLHEsZGUsZCxwLHQ9b3BlcmF0b3IoJzEzJyxuLGEsYikKICAgIHNhPXNhK1tDKCldKihuKzQtbGVuKHNhKSk7IHNiPXNiK1tDKCldKihuKzQtbGVuKHNiKSkKICAgIGc9WyhzYltsXS1xW2xdLmNvbmooKSpzYVtsXSkvKDQqKDIqbCsxKSkgZm9yIGwgaW4gcmFuZ2Uobis0KV0KICAgIGY9WyhnW2xdLWdbbCsyXSkvZFtsXSBmb3IgbCBpbiByYW5nZShuKzIpXQogICAgeD1pbnZlcnNlKDMsbixwLHQsZik7IGRvdXQ9W107IHJlc2lkdWFsPVtdCiAgICBmb3IgbCBpbiByYW5nZSgxLG4rMSk6CiAgICAgICAgZGM9KC0obC0xKSoobC0yKSp4W2xdKzQqKDIqbCsxKSpzdW0oeFtsKzI6OjJdLEMoKSktc2FbbF0pL2hhW2xdLmNvbmooKQogICAgICAgIGRvdXQuYXBwZW5kKGRjLmNvbmooKSpoYVtsXSkKICAgICAgICBsaHM9c3VtKCgocVttXS1xW2xdLmNvbmooKSkqeFttXSBmb3IgbSBpbiByYW5nZShsKzIsbisxLDIpKSxDKCkpCiAgICAgICAgcmhzPUQoKGwtMSkqKGwtMikpL0QoNCooMipsKzEpKSpkZVtsXSp4W2xdK2dbbF0KICAgICAgICByZXNpZHVhbC5hcHBlbmQoKGxocy1yaHMpLm1hZygpL3FbbF0ubWFnKCkpCiAgICByZXR1cm4geCxbQygpXStkb3V0LG1heChyZXNpZHVhbCkKCmRlZiBydW4obik6CiAgICBhLGI9cm9vdCgnNC41Jykscm9vdCgnNy43Jyk7IGUsYyx4PWZpcnN0KG4sYSxiKQogICAgcHM9cG9seV9iYXNpcygyKm4rNSkKICAgICMgRXhhY3QgTTAyL00xMy9NMjQgYW5ndWxhciBpZGVudGl0aWVzIHdpdGggcmF0aW9uYWwtb25seSBhcml0aG1ldGljLgogICAgY2hlY2tzPVtdCiAgICBkZWYgZGVyaXYocCxvcmRlcik6CiAgICAgICAgZm9yIF8gaW4gcmFuZ2Uob3JkZXIpOiBwPWRlcml2YXRpdmUocCkKICAgICAgICByZXR1cm4gcAogICAgZm9yIG9yZGVyIGluICgwLDEsMik6CiAgICAgICAgZm9yIGwgaW4gcmFuZ2Uob3JkZXIrMiw0MSk6CiAgICAgICAgICAgIGhpZ2g9ZGVyaXYocHNbbF0sb3JkZXIrMikKICAgICAgICAgICAgbGVmdD1oaWdoK1tRKDApXSoyCiAgICAgICAgICAgIGZvciBpLHYgaW4gZW51bWVyYXRlKGhpZ2gpOiBsZWZ0W2krMl0tPXYKICAgICAgICAgICAgcmlnaHQ9Wy0obC1vcmRlcikqKGwtb3JkZXItMSkqdiBmb3IgdiBpbiBkZXJpdihwc1tsXSxvcmRlcildCiAgICAgICAgICAgIGZvciBqIGluIHJhbmdlKG9yZGVyLGwtMSk6CiAgICAgICAgICAgICAgICBpZiAobC1qKSUyPT0wOgogICAgICAgICAgICAgICAgICAgIGZvciBpLHYgaW4gZW51bWVyYXRlKGRlcml2KHBzW2pdLG9yZGVyKSk6IHJpZ2h0W2ldKz0yKihvcmRlcisxKSooMipqKzEpKnYKICAgICAgICAgICAgYXNzZXJ0IGxlZnQ9PXJpZ2h0CiAgICAgICAgICAgIGNoZWNrcy5hcHBlbmQoW29yZGVyLGxdKQogICAgc2EsZ2EsbWE9c291cmNlcyhhLGUsYyxwcyk7IHNiLGdiLG1iPXNvdXJjZXMoYixlLGMscHMpCiAgICBubj0yKm4rMTI7IHh4LGRkLHJlcz1jb3VwbGVkKG5uLGEsYixzYSxzYikKICAgIGphLHlhLGhhLF8sXz1iZXNzZWwoYSxubik7IGpiLHliLGhiLF8sXz1iZXNzZWwoYixubikKICAgIHNjYWxhcj1bXQogICAgZm9yIGwgaW4gKDIsMyw0LDgsMTIsMjAsMzAsNDApOgogICAgICAgIGRldD15YVtsXSpqYltsXS15YltsXSpqYVtsXQogICAgICAgIHJyPShnYVtsXSpqYltsXS1nYltsXSpqYVtsXSkvZGV0CiAgICAgICAgc3M9KHlhW2xdKmdiW2xdLXliW2xdKmdhW2xdKS9kZXQKICAgICAgICBzY2FsYXIuYXBwZW5kKHsnZGVncmVlJzpsLCdyJzpzdHIocnIpLCdzJzpzdHIoc3MpLCdKX3JlZ3VsYXJfY29lZmZpY2llbnQnOkMoMCxzcykub3V0KCksJ3F1YWRyYXRpY19vdXRnb2luZ19yZXBhaXJlZF90cmFjZSc6KEMocnIpKmhhW2xdKS5vdXQoKSwnY3ViaWNfcmVxdWlyZWRfb3V0Z29pbmdfdHJhY2UnOihDKDMqcnIsNipzcykqaGFbbF0pLm91dCgpfSkKICAgIHJldHVybiB7J3N0YXR1cyc6J0RJQUdOT1NUSUNfT05MWV9OT1RfQ0VSVElGSUVEX05VTUVSSUMnLCdwcmVjaXNpb24nOmdldGNvbnRleHQoKS5wcmVjLCdOX2ZpcnN0JzpuLCdOX2NvdXBsZWQnOm5uLAogICAgICAgICdyb290cyc6W3N0cihhKSxzdHIoYildLCdsaW5lYXJfZTInOmVbMl0ub3V0KCksJ2ZpcnN0X3dhbGxfbWlzbWF0Y2gnOltzdHIobWEpLHN0cihtYildLAogICAgICAgICdjb3VwbGVkX2VsaW1pbmF0ZWRfcmVzaWR1YWxfbm9ybWFsaXplZCc6c3RyKHJlcyksJ2V4YWN0X0wxM19pZGVudGl0eV9kZWdyZWVzJzpjaGVja3MsCiAgICAgICAgJ00xM19zZWxlY3RlZCc6W3snZGVncmVlJzpsLCdFX2hfaW5uZXInOnh4W2xdLm91dCgpLCdEX2hfaW5uZXInOmRkW2xdLm91dCgpfSBmb3IgbCBpbiAoMSwyLDMsNCw4LDEyLDIwLDMwLDQwLDYwKSBpZiBsPD1ubl0sCiAgICAgICAgJ00xM19hbGxfRV9oX2lubmVyJzpbdi5vdXQoKSBmb3IgdiBpbiB4eF0sJ00xM19hbGxfRF9oX2lubmVyJzpbdi5vdXQoKSBmb3IgdiBpbiBkZF0sCiAgICAgICAgJ3NjYWxhcl9zZWxlY3RlZCc6c2NhbGFyLCdzb3VyY2VfaW5uZXInOlt2Lm91dCgpIGZvciB2IGluIHNhXSwnc291cmNlX291dGVyJzpbdi5vdXQoKSBmb3IgdiBpbiBzYl0sCiAgICAgICAgJ2xpbWl0YXRpb25zJzpbJ0Zpbml0ZSBmaXJzdC1vcmRlciBwbGFuZSBleHBhbnNpb24gYW5kIGZpbml0ZSBzZWNvbmQgY291cGxlZCBzb2x2ZS4nLCdSb3VuZGVkIERlY2ltYWwgZGF0YTsgbm8gZW5jbG9zdXJlIGFuZCBubyBpbmZpbml0ZS1zb3VyY2UgbG93ZXIgYm91bmQuJywnTm8gY29uY2x1c2lvbiBhYm91dCBRVEFJTCBvciBleGFjdCBwaHlzaWNhbCBmYXItZmllbGQgZXF1YWxpdHkuJ119CgppZiBfX25hbWVfXz09J19fbWFpbl9fJzoKICAgIG5zPVtpbnQodikgZm9yIHYgaW4gKHN5cy5hcmd2WzFdIGlmIGxlbihzeXMuYXJndik+MSBlbHNlICc0MCw2MCcpLnNwbGl0KCcsJyldCiAgICByZXBvcnRzPVtdCiAgICBmb3IgbiBpbiBuczoKICAgICAgICByPXJ1bihuKTsgcmVwb3J0cy5hcHBlbmQocikKICAgICAgICBwcmludChqc29uLmR1bXBzKHtrOnJba10gZm9yIGsgaW4gWydzdGF0dXMnLCdOX2ZpcnN0JywnTl9jb3VwbGVkJywnbGluZWFyX2UyJywnZmlyc3Rfd2FsbF9taXNtYXRjaCcsJ2NvdXBsZWRfZWxpbWluYXRlZF9yZXNpZHVhbF9ub3JtYWxpemVkJywnTTEzX3NlbGVjdGVkJ119LGluZGVudD0yKSxmbHVzaD1UcnVlKQogICAgb3V0PVBhdGgoX19maWxlX18pLnJlc29sdmUoKS5wYXJlbnRzWzNdLydsb2dzL3JlbGF5MDAxL2NvbnRpbnVhdGlvbl8wMTZfYWN0dWFsX3NvdXJjZS9xdWFkcmF0aWNfZGlhZ25vc3RpY3MuanNvbicKICAgIG91dC53cml0ZV90ZXh0KGpzb24uZHVtcHMocmVwb3J0cyxpbmRlbnQ9MikrJ1xuJyxlbmNvZGluZz0ndXRmLTgnKQogICAgcHJpbnQoc3RyKG91dCksZmx1c2g9VHJ1ZSkKDQo="
    },
    {
      "path": "results/relay001/continuation_016_actual_source/algebra_checks.py",
      "kind": "executable_source",
      "packet_source": "source/algebra_checks.py",
      "bytes": 2384,
      "sha256": "1bf4432a8264617248d49d5648e0f428e24ea513df7ff676d5cdf55aafbdb354",
      "base64": "IiIiRXhhY3QgcmF0aW9uYWwgY2hlY2sgb2YgZGlyZWN0IGNvbXBsZXggbXVsdGlwbGljYXRpb24gdnMgYWxsLXNoZWxsIHJlaW5kZXhpbmcuCkFyYml0cmFyeSByYXRpb25hbCB0ZXN0IHZlY3RvcnMgY2hlY2sgYWxnZWJyYSBvbmx5LCBub3QgcGh5c2ljYWwgc29sdmFiaWxpdHkuCiIiIgppbXBvcnQgc3lzCnN5cy5kb250X3dyaXRlX2J5dGVjb2RlPVRydWUKZnJvbSBmcmFjdGlvbnMgaW1wb3J0IEZyYWN0aW9uIGFzIEYKZnJvbSBwYXRobGliIGltcG9ydCBQYXRoCmltcG9ydCBqc29uLGhhc2hsaWIKaW1wb3J0IG1hdGNoZWRfc291cmNlIGFzIG0KCmRlZiBhZGQoYSxiKTogcmV0dXJuIChhWzBdK2JbMF0sYVsxXStiWzFdKQpkZWYgbXVsKGEsYik6IHJldHVybiAoYVswXSpiWzBdLWFbMV0qYlsxXSxhWzBdKmJbMV0rYVsxXSpiWzBdKQpkZWYgY29uaihhKTogcmV0dXJuIChhWzBdLC1hWzFdKQpkZWYgc2NhbGUoYSxiKTogcmV0dXJuIChhWzBdKmIsYVsxXSpiKQpwaD1bKEYoMSksRigwKSksKEYoMCksRigtMSkpLChGKC0xKSxGKDApKSwoRigwKSxGKDEpKV0KTj05CnBzPW0ucS5wb2x5X2Jhc2lzKDIqTis0KQpVPVtGKDIqaSsxLGkrMSkgZm9yIGkgaW4gcmFuZ2UoTisxKV0KVj1bRihpKmktMyxpKzIpIGZvciBpIGluIHJhbmdlKE4rMSldCkQ9W0YoMyppLTIsaSszKSBmb3IgaSBpbiByYW5nZShOKzEpXQpUPVtGKGkqKjMtNSxpKzQpIGZvciBpIGluIHJhbmdlKE4rMSldClVbMF09VVsxXT1WWzBdPVZbMV09RigwKQpFPVsoRigwKSxGKDApKSBmb3IgXyBpbiByYW5nZShOKzEpXQpCPVsoRigwKSxGKDApKSBmb3IgXyBpbiByYW5nZShOKzEpXQpmb3IgaSBpbiByYW5nZShOKzEpOgogICAgeD1tdWwocGhbaSU0XSwoVVtpXSxWW2ldKSk7IHo9bXVsKHBoW2klNF0sKERbaV0sVFtpXSkpCiAgICBmb3Igayx2IGluIGVudW1lcmF0ZShtLmRlcml2KG0uZGVyaXYocHNbaV0pKSk6IEVba109YWRkKEVba10sc2NhbGUoeCx2KSkKICAgIGZvciBrLHYgaW4gZW51bWVyYXRlKHBzW2ldKTogQltrXT1hZGQoQltrXSxzY2FsZSh6LHYpKQpwb2w9W0YoMCldKigyKk4rMSkKZm9yIGkseCBpbiBlbnVtZXJhdGUoRSk6CiAgICBmb3Igaix5IGluIGVudW1lcmF0ZShCKTogcG9sW2kral0rPTIqbXVsKGNvbmooeCkseSlbMV0KZGVmIGdldCh2LGkpOiByZXR1cm4gdltpXSBpZiAwPD1pPD1OIGVsc2UgRigwKQpjaGVja3M9W10KZm9yIGwgaW4gcmFuZ2UoMSwyKk4sMik6CiAgICBkaXJlY3Q9RigyKmwrMSwyKmwqKGwrMSkpKm0ubW9tZW50KG0ucHJvZHVjdChtLnByb2R1Y3QocG9sLFtGKDEpLEYoMCksRigtMSldKSxtLmRlcml2KHBzW2xdKSkpCiAgICBwYWlyZWQ9RigwKQogICAgZm9yIHMgaW4gcmFuZ2UoTisxKToKICAgICAgICB0b3RhbD1sKzErMipzCiAgICAgICAgZm9yIGogaW4gcmFuZ2UoMix0b3RhbCsxKToKICAgICAgICAgICAgbj10b3RhbC1qCiAgICAgICAgICAgIGE9KG0ua2VybmVsX2ludGVncmFsKGwsbisyLGotMixwcykqZ2V0KFUsbisyKSpnZXQoVCxqLTIpCiAgICAgICAgICAgICAgIGlmIG4rMjw9TiBhbmQgai0yPD1OIGVsc2UgRigwKSkKICAgICAgICAgICAgYj0obS5rZXJuZWxfaW50ZWdyYWwobCxqLG4scHMpKmdldChWLGopKmdldChELG4pCiAgICAgICAgICAgICAgIGlmIGo8PU4gYW5kIG48PU4gZWxzZSBGKDApKQogICAgICAgICAgICBwYWlyZWQrPTIqKC0xKSoqKChsKzEpLy8yK3MraikqKGEtYikKICAgIGFzc2VydCBkaXJlY3Q9PXBhaXJlZCwobCxkaXJlY3QscGFpcmVkKQogICAgY2hlY2tzLmFwcGVuZCh7J29kZF9kZWdyZWUnOmwsJ2RpcmVjdF9leGFjdCc6c3RyKGRpcmVjdCksJ2FsbF9zaGVsbF9yZWluZGV4ZWRfZXhhY3QnOnN0cihwYWlyZWQpfSkKb3V0PXsna2luZCc6J0VYQUNUX1JBVElPTkFMX0FMR0VCUkFfVEVTVCcsJ04nOk4sJ2NoZWNrcyc6Y2hlY2tzLAogICAgICdzY29wZSc6J0luZGVwZW5kZW50IHBvbHlub21pYWwgY29tcGxleCBwcm9kdWN0IHZzIHNpZ25lZCBzaGlmdGVkIGtlcm5lbDsgYXJiaXRyYXJ5IHZlY3RvcnMsIG5vdCBhbiBpbmZpbml0ZS10YWlsIGNlcnRpZmljYXRlLicsCiAgICAgJ3NvdXJjZV9zaGEyNTYnOmhhc2hsaWIuc2hhMjU2KFBhdGgoX19maWxlX18pLnJlYWRfYnl0ZXMoKSkuaGV4ZGlnZXN0KCl9CmRlc3Q9UGF0aChfX2ZpbGVfXykucmVzb2x2ZSgpLnBhcmVudHNbM10vJ2xvZ3MvcmVsYXkwMDEvY29udGludWF0aW9uXzAxNl9hY3R1YWxfc291cmNlL2FsZ2VicmFfY2hlY2tzLmpzb24nCmlmIGRlc3QuZXhpc3RzKCk6IHJhaXNlIEZpbGVFeGlzdHNFcnJvcihkZXN0KQpkZXN0LndyaXRlX3RleHQoanNvbi5kdW1wcyhvdXQsaW5kZW50PTIpKydcbicsZW5jb2Rpbmc9J3V0Zi04JykKcHJpbnQoanNvbi5kdW1wcyhvdXQsaW5kZW50PTIpKQo="
    },
    {
      "path": "results/relay001/continuation_016_signed_transform/certify_blocks.py",
      "kind": "executable_source",
      "packet_source": "signed/source/certify_blocks.py",
      "bytes": 8673,
      "sha256": "1e610f184a32b7c0f21cd182fd8f328497c191baa6f9c24cc68e56e9b208ee35",
      "base64": "IiIiRXhhY3QtaW50ZWdlciBpbnRlcnZhbCBjZXJ0aWZpY2F0ZXMgZm9yIE0wMiwgTTEzLCBNMjQsIGFuZCBNMzUuCgpFbmRwb2ludHMgYXJlIGludGVnZXJzIGRpdmlkZWQgYnkgUT0xMCoqMTEwLiBBcml0aG1ldGljIHVzZXMgaW50ZWdlciBmbG9vci9jZWlsOwp0aGVyZSBpcyBubyBiaW5hcnkgb3IgRGVjaW1hbCBmbG9hdGluZy1wb2ludCBhcml0aG1ldGljIGluIHRoaXMgY2VydGlmaWNhdGUuClRoZSBpbmZpbml0ZSB0YWlsIGlzIGJvdW5kZWQgYnkgZXhwbGljaXQgcmF0aW9uYWwgaW5lcXVhbGl0aWVzIGFsc28gY2hlY2tlZCBoZXJlLgoiIiIKZnJvbSBwYXRobGliIGltcG9ydCBQYXRoCmZyb20gbWF0aCBpbXBvcnQgZmFjdG9yaWFsCmZyb20gZnJhY3Rpb25zIGltcG9ydCBGcmFjdGlvbgppbXBvcnQganNvbgppbXBvcnQgaGFzaGxpYgppbXBvcnQgc3lzCnN5cy5kb250X3dyaXRlX2J5dGVjb2RlID0gVHJ1ZQoKUT0xMCoqMTEwCmRlZiBjZWlsZGl2KGEsYik6IHJldHVybiAtKCgtYSkvL2IpCgpjbGFzcyBJOgogICAgZGVmIF9faW5pdF9fKHNlbGYsYT0wLGI9Tm9uZSxyYXc9RmFsc2UpOgogICAgICAgIGlmIGlzaW5zdGFuY2UoYSxJKTogc2VsZi5sbyxzZWxmLmhpPWEubG8sYS5oaTsgcmV0dXJuCiAgICAgICAgaWYgcmF3OiBzZWxmLmxvLHNlbGYuaGk9aW50KGEpLGludChiKTsgcmV0dXJuCiAgICAgICAgZj1GcmFjdGlvbihhKTsgc2VsZi5sbz0oZi5udW1lcmF0b3IqUSkvL2YuZGVub21pbmF0b3I7IHNlbGYuaGk9Y2VpbGRpdihmLm51bWVyYXRvcipRLGYuZGVub21pbmF0b3IpCiAgICBkZWYgX19hZGRfXyhzZWxmLHYpOgogICAgICAgIHY9SSh2KTsgcmV0dXJuIEkoc2VsZi5sbyt2LmxvLHNlbGYuaGkrdi5oaSxUcnVlKQogICAgX19yYWRkX189X19hZGRfXwogICAgZGVmIF9fbmVnX18oc2VsZik6IHJldHVybiBJKC1zZWxmLmhpLC1zZWxmLmxvLFRydWUpCiAgICBkZWYgX19zdWJfXyhzZWxmLHYpOiByZXR1cm4gc2VsZistSSh2KQogICAgZGVmIF9fcnN1Yl9fKHNlbGYsdik6IHJldHVybiBJKHYpKy1zZWxmCiAgICBkZWYgX19tdWxfXyhzZWxmLHYpOgogICAgICAgIHY9SSh2KTsgdD1bYSpiIGZvciBhIGluIChzZWxmLmxvLHNlbGYuaGkpIGZvciBiIGluICh2LmxvLHYuaGkpXQogICAgICAgIHJldHVybiBJKG1pbih0KS8vUSxjZWlsZGl2KG1heCh0KSxRKSxUcnVlKQogICAgX19ybXVsX189X19tdWxfXwogICAgZGVmIF9fdHJ1ZWRpdl9fKHNlbGYsdik6CiAgICAgICAgdj1JKHYpCiAgICAgICAgaWYgdi5sbzw9MDw9di5oaTogcmFpc2UgQXJpdGhtZXRpY0Vycm9yKCdJbnRlcnZhbCBkaXZpc29yIGNvbnRhaW5zIHplcm8nKQogICAgICAgIGlmIHYuaGk8MDogcmV0dXJuICgtc2VsZikvKC12KQogICAgICAgIGxvd3M9WyhhKlEpLy9iIGZvciBhIGluIChzZWxmLmxvLHNlbGYuaGkpIGZvciBiIGluICh2LmxvLHYuaGkpXQogICAgICAgIGhpZ2hzPVtjZWlsZGl2KGEqUSxiKSBmb3IgYSBpbiAoc2VsZi5sbyxzZWxmLmhpKSBmb3IgYiBpbiAodi5sbyx2LmhpKV0KICAgICAgICByZXR1cm4gSShtaW4obG93cyksbWF4KGhpZ2hzKSxUcnVlKQogICAgZGVmIF9fcnRydWVkaXZfXyhzZWxmLHYpOiByZXR1cm4gSSh2KS9zZWxmCiAgICBkZWYgX19wb3dfXyhzZWxmLG4pOgogICAgICAgIGlmIG48MDogcmV0dXJuIEkoMSkvKHNlbGYqKigtbikpCiAgICAgICAgYW5zPUkoMSk7IGI9c2VsZgogICAgICAgIHdoaWxlIG46CiAgICAgICAgICAgIGlmIG4mMTogYW5zPWFucypiCiAgICAgICAgICAgIGI9YipiOyBuLy89MgogICAgICAgIHJldHVybiBhbnMKICAgIGRlZiBtYWcoc2VsZik6IHJldHVybiBJKG1heChhYnMoc2VsZi5sbyksYWJzKHNlbGYuaGkpKSxtYXgoYWJzKHNlbGYubG8pLGFicyhzZWxmLmhpKSksVHJ1ZSkKICAgIGRlZiBvdXQoc2VsZik6IHJldHVybiBbc3RyKHNlbGYubG8pLHN0cihzZWxmLmhpKV0KCmNsYXNzIFo6CiAgICBkZWYgX19pbml0X18oc2VsZixyPTAsaT0wKToKICAgICAgICBpZiBpc2luc3RhbmNlKHIsWik6IHNlbGYucixzZWxmLmk9ci5yLHIuaQogICAgICAgIGVsc2U6IHNlbGYucixzZWxmLmk9SShyKSxJKGkpCiAgICBkZWYgX19hZGRfXyhzZWxmLHYpOgogICAgICAgIHY9Wih2KTsgcmV0dXJuIFooc2VsZi5yK3YucixzZWxmLmkrdi5pKQogICAgX19yYWRkX189X19hZGRfXwogICAgZGVmIF9fbmVnX18oc2VsZik6IHJldHVybiBaKC1zZWxmLnIsLXNlbGYuaSkKICAgIGRlZiBfX3N1Yl9fKHNlbGYsdik6IHJldHVybiBzZWxmKy1aKHYpCiAgICBkZWYgX19yc3ViX18oc2VsZix2KTogcmV0dXJuIFoodikrLXNlbGYKICAgIGRlZiBfX211bF9fKHNlbGYsdik6CiAgICAgICAgdj1aKHYpOyByZXR1cm4gWihzZWxmLnIqdi5yLXNlbGYuaSp2Lmksc2VsZi5yKnYuaStzZWxmLmkqdi5yKQogICAgX19ybXVsX189X19tdWxfXwogICAgZGVmIGNvbmooc2VsZik6IHJldHVybiBaKHNlbGYuciwtc2VsZi5pKQogICAgZGVmIF9fdHJ1ZWRpdl9fKHNlbGYsdik6CiAgICAgICAgdj1aKHYpOyBkPXYucip2LnIrdi5pKnYuaQogICAgICAgICMgQ29tcG9uZW50IHNxdWFyaW5nIGJ5IGludGVydmFsIG11bHRpcGxpY2F0aW9uIGNhbiBvdmVyZXN0aW1hdGUgYXQgemVybywKICAgICAgICAjIGJ1dCB0aGlzIGlzIGEgdmFsaWQgZW5jbG9zdXJlLiBSZXF1aXJlIHN0cmljdGx5IHBvc2l0aXZlIGxvd2VyIGJvdW5kLgogICAgICAgIGlmIGQubG88PTA6IHJhaXNlIEFyaXRobWV0aWNFcnJvcignQ29tcGxleCBkZW5vbWluYXRvciBub3QgY2VydGlmaWVkIG5vbnplcm8nKQogICAgICAgIG49c2VsZip2LmNvbmooKTsgcmV0dXJuIFoobi5yL2Qsbi5pL2QpCiAgICBkZWYgbm9ybTEoc2VsZik6IHJldHVybiBzZWxmLnIubWFnKCkrc2VsZi5pLm1hZygpCiAgICBkZWYgb3V0KHNlbGYpOiByZXR1cm4gW3NlbGYuci5vdXQoKSxzZWxmLmkub3V0KCldCgpkZWYgd2lkZW4oeCxib3VuZCk6CiAgICByZXR1cm4geCtJKC1ib3VuZC5oaSxib3VuZC5oaSxUcnVlKQoKZGVmIHNpbmNvcyh4KToKICAgIHNzPXN0PXg7IGNjPWN0PUkoMSkKICAgIGZvciBuIGluIHJhbmdlKDEsMTgxKToKICAgICAgICBzdD1zdCooLXgqeCkvSSgoMipuKSooMipuKzEpKQogICAgICAgIGN0PWN0KigteCp4KS9JKCgyKm4tMSkqKDIqbikpCiAgICAgICAgc3M9c3Mrc3Q7IGNjPWNjK2N0CiAgICAjIEZvciB8eHw8PTggdGhlIHVucmV0YWluZWQgYWJzb2x1dGUgdGVybXMgaGF2ZSByYXRpbyA8MS8yLgogICAgYXNzZXJ0IHgubWFnKCkuaGk8PTgqUQogICAgc3I9SSgyKSpzdC5tYWcoKSpJKDY0KS9JKDM2MiozNjMpCiAgICBjcj1JKDIpKmN0Lm1hZygpKkkoNjQpL0koMzYxKjM2MikKICAgIHJldHVybiB3aWRlbihzcyxzciksd2lkZW4oY2MsY3IpCgpkZWYgcm9vdF9pbnRlcnZhbChwcmVmaXgpOgogICAgbG89RnJhY3Rpb24ocHJlZml4KTsgc3RlcD1GcmFjdGlvbigxLDEwKipsZW4ocHJlZml4LnNwbGl0KCcuJylbMV0pKTsgaGk9bG8rc3RlcAogICAgZmw9W10KICAgIGZvciB4IGluIChsbyxoaSk6CiAgICAgICAgcyxjPXNpbmNvcyhJKHgpKTsgZmwuYXBwZW5kKHMtSSh4KSpjKQogICAgYXNzZXJ0IGZsWzBdLmhpPDA8ZmxbMV0ubG8gb3IgZmxbMV0uaGk8MDxmbFswXS5sbwogICAgcmV0dXJuIEkoSShsbykubG8sSShoaSkuaGksVHJ1ZSksW3Yub3V0KCkgZm9yIHYgaW4gZmxdCgpkZWYgYmVzc2VsKHgsbm1heCk6CiAgICBzLGM9c2luY29zKHgpCiAgICB5eT1bLWMveCwtYy8oeCp4KS1zL3hdCiAgICBmb3IgbCBpbiByYW5nZSgxLG5tYXgpOiB5eS5hcHBlbmQoSSgyKmwrMSkqeXlbLTFdL3gteXlbLTJdKQogICAgamo9W107IGxlYWQ9SSgxKQogICAgZm9yIGwgaW4gcmFuZ2Uobm1heCsxKToKICAgICAgICBpZiBsOiBsZWFkPWxlYWQqeC9JKDIqbCsxKQogICAgICAgIHRlcm09dG90YWw9bGVhZAogICAgICAgIGZvciBtIGluIHJhbmdlKDEsMTgxKToKICAgICAgICAgICAgdGVybT10ZXJtKigteCp4KS9JKDIqbSooMipsKzIqbSsxKSk7IHRvdGFsPXRvdGFsK3Rlcm0KICAgICAgICByZW09SSgyKSp0ZXJtLm1hZygpKkkoNjQpL0koMzYyKigyKmwrMzYzKSkKICAgICAgICBqai5hcHBlbmQod2lkZW4odG90YWwscmVtKSkKICAgIGpqWzFdPUkoMCkgICMgRXhhY3RseSB0aGUgZGVmaW5pbmcgZXF1YXRpb24gb2YgZWFjaCBpc29sYXRlZCByb290LgogICAgcmV0dXJuIGpqLHl5LFtaKGoseSkgZm9yIGoseSBpbiB6aXAoamoseXkpXQoKZGVmIGRvdWJsZWZhY3Qobik6CiAgICBwPTEKICAgIGZvciBqIGluIHJhbmdlKG4sMCwtMik6IHAqPWoKICAgIHJldHVybiBwCgpkZWYgbWFpbigpOgogICAgYSxzYT1yb290X2ludGVydmFsKCc0LjQ5MzQwOTQ1NzkwOTA2NDE3NTMwNzg4MDkyNzI4MDMyMjA4MjIxNTU4Mzg3MjI5MDA0MDgwMjg5NTgyMzk2MTkyNjk1MDMnKQogICAgYixzYj1yb290X2ludGVydmFsKCc3LjcyNTI1MTgzNjkzNzcwNzE2NDE5NTA2ODkzMzA2Mjk4NjYyNjM3ODE1OTMwNDYxMDc5MTE4NjY0OTMyODIxNjcyOTY0NTAnKQogICAgYXNzZXJ0IGEubG8+NCpRIGFuZCBhLmhpPEZyYWN0aW9uKDksMikqUSBhbmQgYi5sbz5GcmFjdGlvbig3NywxMCkqUSBhbmQgYi5oaTw4KlEKICAgIGphLHlhLGhhPWJlc3NlbChhLDEzMyk7IGpiLHliLGhiPWJlc3NlbChiLDEzMykKICAgIHE9W2hiW2pdL2hhW2pdIGZvciBqIGluIHJhbmdlKDEzNCldCiAgICBkZWx0YT1bWigwLEkoMikqKHliW2pdKmphW2pdLWpiW2pdKnlhW2pdKS8oamFbal0qamFbal0reWFbal0qeWFbal0pKSBmb3IgaiBpbiByYW5nZSgxMzQpXQogICAgbW9kZSA9IHN5cy5hcmd2WzFdIGlmIGxlbihzeXMuYXJndik+MSBlbHNlICcxMycKICAgIGFzc2VydCBtb2RlIGluICgnMDInLCcxMycsJzI0JywnMzUnKQogICAgb3JkZXIgPSBpbnQobW9kZVswXSkKICAgIHN0YXJ0ID0gb3JkZXIrMgogICAga2FwPVtJKEZyYWN0aW9uKChqLW9yZGVyKSooai1vcmRlci0xKSwyKihvcmRlcisxKSooMipqKzEpKSkgZm9yIGogaW4gcmFuZ2UoMTM0KV0KICAgIGRzPVtxW2orMl0uY29uaigpLXFbal0uY29uaigpIGZvciBqIGluIHJhbmdlKDEzMildCiAgICBwPVtkZWx0YVtqXSprYXBbal0vZHNbal0gZm9yIGogaW4gcmFuZ2UoMTMyKV0KICAgIHQ9Wy1kZWx0YVtqKzJdKihrYXBbaisyXStJKDEpKS9kc1tqXSBmb3IgaiBpbiByYW5nZSgxMzIpXQogICAgIyBIZWFkIHN0YXJ0Li4xMjk7IHR3byBwYXJpdHkgdHJpZGlhZ29uYWwgYmxvY2tzLiBWZXJpZmllZCBpbnRlcnZhbCBMVS4KICAgIGNlcnRpZmljYXRlcz1bXTsgaW52X2JvdW5kPUkoMCkKICAgIGZvciBwYXJpdHkgaW4gKDAsMSk6CiAgICAgICAgbnM9bGlzdChyYW5nZShzdGFydCtwYXJpdHksMTMwLDIpKTsgcGl2PVtdOyBtdWx0PVtdOyB1cHBlcj1bXQogICAgICAgIGZvciBpLG4gaW4gZW51bWVyYXRlKG5zKToKICAgICAgICAgICAgZGlhZz1aKDEpLXRbbi0yXStwW25dCiAgICAgICAgICAgIHU9dFtuXSBpZiBpKzE8bGVuKG5zKSBlbHNlIFooMCkKICAgICAgICAgICAgbT0oLXBbbi0yXSkvcGl2Wy0xXSBpZiBpIGVsc2UgWigwKQogICAgICAgICAgICBwdj1kaWFnLW0qdXBwZXJbLTFdIGlmIGkgZWxzZSBkaWFnCiAgICAgICAgICAgICMgQWN0dWFsbHkgZXhlY3V0ZSByZWNpcHJvY2FsIHRlc3QgZm9yIGV2ZXJ5IHBpdm90LCBpbmNsdWRpbmcgbGFzdC4KICAgICAgICAgICAgXz1aKDEpL3B2CiAgICAgICAgICAgIHBpdi5hcHBlbmQocHYpO211bHQuYXBwZW5kKG0pO3VwcGVyLmFwcGVuZCh1KQogICAgICAgIHlib3VuZD1bXQogICAgICAgIGZvciBpLG0gaW4gZW51bWVyYXRlKG11bHQpOiB5Ym91bmQuYXBwZW5kKEkoMSkrKG0ubm9ybTEoKSp5Ym91bmRbLTFdIGlmIGkgZWxzZSBJKDApKSkKICAgICAgICB4Ym91bmQ9W0koMCkgZm9yIF8gaW4gbnNdCiAgICAgICAgZm9yIGkgaW4gcmFuZ2UobGVuKG5zKS0xLC0xLC0xKToKICAgICAgICAgICAgbnh0PXVwcGVyW2ldLm5vcm0xKCkqeGJvdW5kW2krMV0gaWYgaSsxPGxlbihucykgZWxzZSBJKDApCiAgICAgICAgICAgIHhib3VuZFtpXT0oWigxKS9waXZbaV0pLm5vcm0xKCkqKHlib3VuZFtpXStueHQpCiAgICAgICAgdG9wPW1heCh2LmhpIGZvciB2IGluIHhib3VuZCkKICAgICAgICBpbnZfYm91bmQ9SShtYXgoaW52X2JvdW5kLmhpLHRvcCksbWF4KGludl9ib3VuZC5oaSx0b3ApLFRydWUpCiAgICAgICAgY2VydGlmaWNhdGVzLmFwcGVuZCh7J3Bhcml0eSc6cGFyaXR5LCdkZWdyZWVzJzpucywncGl2b3RzJzpbdi5vdXQoKSBmb3IgdiBpbiBwaXZdLCdtdWx0aXBsaWVycyc6W3Yub3V0KCkgZm9yIHYgaW4gbXVsdF0sJ2ludmVyc2Vfcm93X2JvdW5kX251bWVyYXRvcnMnOltzdHIodi5oaSkgZm9yIHYgaW4geGJvdW5kXX0pCiAgICBhc3NlcnQgaW52X2JvdW5kLmhpPDEwKio2KlEKICAgIHNoYXJwX2JvdW5kPXsnMDInOkZyYWN0aW9uKDEzKSwnMTMnOkZyYWN0aW9uKDQxODQsMTAwMCksCiAgICAgICAgICAgICAgICAgJzI0JzpGcmFjdGlvbigxNzUwLDEwMDApLCczNSc6RnJhY3Rpb24oMTE3MywxMDAwKX1bbW9kZV0KICAgIGFzc2VydCBpbnZfYm91bmQuaGk8c2hhcnBfYm91bmQqUQogICAgIyBJbmZpbml0ZS10YWlsIHByb29mIHVzZXMgRV9qLCBub3QgbnVtZXJpY2FsbHkgc2FtcGxlZCBkZWdyZWVzLgogICAgRTEyOD1GcmFjdGlvbigyKjgqKjI1Nyxkb3VibGVmYWN0KDI1NSkqZG91YmxlZmFjdCgyNTcpKQogICAgdGFpbF9ib3VuZD0xMCoqNSpFMTI4ICAjIEluY2x1ZGVzIGNvbnZlcnNpb24gZnJvbSBjb21wbGV4IG1vZHVsdXMgdG8gbDEgbm9ybS4KICAgIGFzc2VydCB0YWlsX2JvdW5kPEZyYWN0aW9uKDEsMTAqKjEwMCkKICAgICMgfHFfKGorMikvcV9qfCA8IDMvNCBmb3IgYWxsIGo+PTEyOCB2aWEgYW5hbHl0aWMgcHJvb2YuCiAgICBhc3NlcnQgRnJhY3Rpb24oNjQsMTMwKStGcmFjdGlvbig4MSw1MTIpPEZyYWN0aW9uKDIsMykKICAgIGFzc2VydCBGcmFjdGlvbigxOCwyNSk8RnJhY3Rpb24oMyw0KQogICAgIyBFXyhqKzEpL0VfaiBkZWNyZWFzZXMgYW5kIGlzIDwxLzEwMDAgc3RhcnRpbmcgYXQgaj0xMjguCiAgICBhc3NlcnQgRnJhY3Rpb24oNjQsMjU3KjI1OSk8RnJhY3Rpb24oMSwxMDAwKQogICAgIyBUaGUgdHdvIGZpbml0ZS10by1pbmZpbml0ZSBjb3VwbGluZ3MgYXJlIGFsc28gY292ZXJlZCBhbmFseXRpY2FsbHkuCiAgICBhc3NlcnQgNCoxMzQqRTEyODxGcmFjdGlvbigxLDEwKioxMDApCiAgICByZXBvcnQ9eydjZXJ0aWZpY2F0ZV9raW5kJzonRVhBQ1RfSU5URUdFUl9JTlRFUlZBTF9GSU5JVEVfQkxPQ0tfUExVU19SQVRJT05BTF9UQUlMJywKICAgICAgICAgICAgJ3NvdXJjZV9zaGEyNTYnOmhhc2hsaWIuc2hhMjU2KFBhdGgoX19maWxlX18pLnJlYWRfYnl0ZXMoKSkuaGV4ZGlnZXN0KCksCiAgICAgICAgICAgICdibG9jayc6bW9kZSwKICAgICAgICAgICAgJ2FyaXRobWV0aWNfc2NhbGUnOnN0cihRKSwnZW5kcG9pbnRfaW50ZXJwcmV0YXRpb24nOidlYWNoIHN0b3JlZCBlbmRwb2ludCBpbnRlZ2VyIGlzIGRpdmlkZWQgYnkgYXJpdGhtZXRpY19zY2FsZScsCiAgICAgICAgICAgICdweXRob24nOnN5cy52ZXJzaW9uLCdyb290X2ludGVydmFscyc6W2Eub3V0KCksYi5vdXQoKV0sJ3Jvb3RfZW5kcG9pbnRfZnVuY3Rpb25faW50ZXJ2YWxzJzpbc2Esc2JdLAogICAgICAgICAgICAnYWxsX2RfMF90aHJvdWdoXzEzMV9jZXJ0aWZpZWRfbm9uemVybyc6VHJ1ZSwnZmluaXRlX2hlYWRfZGVncmVlcyc6W3N0YXJ0LDEyOV0sCiAgICAgICAgICAgICdmaW5pdGVfaW52ZXJzZV9ub3JtX2JvdW5kJzonMTAwMDAwMCAoY29tcGxleCBsMSBjb2VmZmljaWVudCBub3JtKScsCiAgICAgICAgICAgICdzaGFycGVyX2ludmVyc2VfYm91bmRfcmF0aW9uYWwnOnN0cihzaGFycF9ib3VuZCksCiAgICAgICAgICAgICdjb21wdXRlZF9pbnZlcnNlX2JvdW5kX251bWVyYXRvcic6c3RyKGludl9ib3VuZC5oaSksCiAgICAgICAgICAgICd0YWlsX29wZXJhdG9yX2JvdW5kJzonMWUtMTAwJywnbmV1bWFubl9wcm9kdWN0X2JvdW5kJzonMWUtOTQnLAogICAgICAgICAgICAndGFpbF9leGFjdF9yYXRpb25hbCc6W3N0cih0YWlsX2JvdW5kLm51bWVyYXRvciksc3RyKHRhaWxfYm91bmQuZGVub21pbmF0b3IpXSwKICAgICAgICAgICAgJ2Jsb2Nrcyc6Y2VydGlmaWNhdGVzLAogICAgICAgICAgICAnc2NvcGUnOidFeGFjdCBmaW5pdGUgaW5lcXVhbGl0aWVzIGZvciBNMDIsIE0xMywgTTI0IG9yIE0zNTsgdW5pZm9ybSBpbmZpbml0ZS10YWlsIGFyZ3VtZW50IGlzIHNlcGFyYXRlIHByb29mIHRleHQuIE5vIG5vbmxpbmVhciBwYWlyLCBvcmlnaW5hbCBhbHRlcm5hdGl2ZSwgb3IgdmVyaWZpZXIgYWNjZXB0YW5jZS4nfQogICAgZGVzdD1QYXRoKF9fZmlsZV9fKS5yZXNvbHZlKCkucGFyZW50c1szXS8oJ2xvZ3MvcmVsYXkwMDEvY29udGludWF0aW9uXzAxNl9zaWduZWRfdHJhbnNmb3JtL2Jsb2NrXycrbW9kZSsnX2NlcnRpZmljYXRlLmpzb24nKQogICAgZGVzdC53cml0ZV90ZXh0KGpzb24uZHVtcHMocmVwb3J0LGluZGVudD0yKSsnXG4nLGVuY29kaW5nPSd1dGYtOCcpCiAgICBwcmludChqc29uLmR1bXBzKHtrOnYgZm9yIGssdiBpbiByZXBvcnQuaXRlbXMoKSBpZiBrIG5vdCBpbiAoJ2Jsb2NrcycsJ3RhaWxfZXhhY3RfcmF0aW9uYWwnKX0saW5kZW50PTIpKQoKaWYgX19uYW1lX189PSdfX21haW5fXyc6IG1haW4oKQoNCg0K"
    },
    {
      "path": "results/relay001/continuation_016_signed_transform/matched_source.py",
      "kind": "executable_source",
      "packet_source": "signed/source/matched_source.py",
      "bytes": 6724,
      "sha256": "331e9ac8b35348929201ddbf823c6679b8d93bd995e4697b9b9d989c03adcf64",
      "base64": "IiIiQWN0dWFsIE0wMiBzb3VyY2UsIHN0YWJsZSBwaGFzZSBzcGxpdCwgZXhhY3QgYW5ndWxhciBjaGVja3M7IG5vIHRhaWwgY2VydGlmaWNhdGUuCk9ubHkgZXhpc3Rpbmcgc3RhbmRhcmQgbGlicmFyeS4gTm8gaGVscGVyLCB2ZXJpZmllciwgb3IgcnVudGltZSBjaGFuZ2VzLgoiIiIKaW1wb3J0IHN5cwpzeXMuZG9udF93cml0ZV9ieXRlY29kZSA9IFRydWUKZnJvbSBwYXRobGliIGltcG9ydCBQYXRoCmZyb20gZnJhY3Rpb25zIGltcG9ydCBGcmFjdGlvbiBhcyBGCmZyb20gbWF0aCBpbXBvcnQgZmFjdG9yaWFsCmltcG9ydCBqc29uLCBoYXNobGliCmltcG9ydCBxdWFkcmF0aWNfYmFzZSBhcyBxCkQsIEMgPSBxLkQsIHEuQwoKZGVmIG1vbWVudChwKToKICAgIHJldHVybiBzdW0oKDIqdi9GKGkrMSkgZm9yIGksdiBpbiBlbnVtZXJhdGUocCkgaWYgaSUyPT0wKSwgRigwKSkKCmRlZiBwcm9kdWN0KHAsdCk6CiAgICBhbnM9W0YoMCldKihsZW4ocCkrbGVuKHQpLTEpCiAgICBmb3IgaSx2IGluIGVudW1lcmF0ZShwKToKICAgICAgICBmb3Igaix3IGluIGVudW1lcmF0ZSh0KTogYW5zW2kral0rPXYqdwogICAgcmV0dXJuIGFucwoKZGVmIGRlcml2KHApOiByZXR1cm4gW2kqcFtpXSBmb3IgaSBpbiByYW5nZSgxLGxlbihwKSldCgpkZWYga2VybmVsX2ludGVncmFsKGwsbSxuLHBzKToKICAgIHA9cHJvZHVjdChwcm9kdWN0KGRlcml2KHBzW2xdKSxkZXJpdihkZXJpdihwc1ttXSkpKSxwc1tuXSkKICAgIHJldHVybiBGKDIqbCsxLDIqbCoobCsxKSkqbW9tZW50KHByb2R1Y3QocCxbRigxKSxGKDApLEYoLTEpXSkpCgpkZWYga2VybmVsX2dhdW50KGwsbSxuLHBzKToKICAgICMgR2F1bnQgZGVmaW5lZCBieSBleGFjdCBpbnRlZ3JhbCwgc28gbm8gZXh0ZXJuYWwgM2ogbGlicmFyeSBpcyB1c2VkLgogICAgTD1sKihsKzEpCiAgICByZXR1cm4gRigyKmwrMSwyKkwpKnN1bSgoRigyKmorMSkqKEwraiooaisxKS1uKihuKzEpKSptb21lbnQocHJvZHVjdChwcm9kdWN0KHBzW2xdLHBzW2pdKSxwc1tuXSkpLzIgZm9yIGogaW4gcmFuZ2UobS0xLDAsLTIpKSxGKDApKQoKZGVmIGxjKGwpOiByZXR1cm4gRihmYWN0b3JpYWwoMipsKSwyKipsKmZhY3RvcmlhbChsKSoqMikKCmRlZiB0b3AobCxtLG4pOgogICAgYXNzZXJ0IGw9PW0rbi0xIGFuZCBtPj0yCiAgICByZXR1cm4gRihtKihtLTEpLGwpKmxjKG0pKmxjKG4pL2xjKGwpCgpkZWYgZXhhY3RfY2hlY2tzKCk6CiAgICBwcz1xLnBvbHlfYmFzaXMoMjQpOyBjb3VudD0wOyBsb3dlcj1bXQogICAgZm9yIG0gaW4gcmFuZ2UoMiwxMCk6CiAgICAgICAgZm9yIG4gaW4gcmFuZ2UoMCwxMCk6CiAgICAgICAgICAgIGZvciBsIGluIHJhbmdlKDEsbStuKzIpOgogICAgICAgICAgICAgICAgaz1rZXJuZWxfaW50ZWdyYWwobCxtLG4scHMpCiAgICAgICAgICAgICAgICBhc3NlcnQgaz09a2VybmVsX2dhdW50KGwsbSxuLHBzKQogICAgICAgICAgICAgICAgaWYgKG0rbi1sKSUyPT0wIG9yIGw+bStuLTE6IGFzc2VydCBrPT0wCiAgICAgICAgICAgICAgICBpZiBsPT1tK24tMTogYXNzZXJ0IGs9PXRvcChsLG0sbikKICAgICAgICAgICAgICAgIGNvdW50Kz0xCiAgICBmb3IgbiBpbiAoMiw1LDkpOgogICAgICAgIGxvd2VyLmFwcGVuZCh7J20nOjIsJ24nOm4sJ3VwcGVyJzpzdHIoa2VybmVsX2ludGVncmFsKG4rMSwyLG4scHMpKSwnbG93ZXInOnN0cihrZXJuZWxfaW50ZWdyYWwobi0xLDIsbixwcykpfSkKICAgIHJldHVybiB7J2V4YWN0X3JhdGlvbmFsX2lkZW50aXR5X2Nhc2VzJzpjb3VudCwnc2lnbmVkX2xvd2VyX3NoZWxsX2V4YW1wbGVzJzpsb3dlcn0KCmRlZiB3YWxsKHIsZSk6CiAgICBOPWxlbihlKS0xCiAgICBqLHksaCxkaixkaD1xLmJlc3NlbChyLE4pCiAgICBYPVtlW25dKmhbbl0gZm9yIG4gaW4gcmFuZ2UoTisxKV0KICAgIFo9W3EucGhhc2UobikqWFtuXSBmb3IgbiBpbiByYW5nZShOKzEpXQogICAgVT1bei5yIGZvciB6IGluIFpdOyBWPVt6LmkgZm9yIHogaW4gWl0KICAgIHNpZ21hPVsxLyhyKnIqKGpbbl0qaltuXSt5W25dKnlbbl0pKSBmb3IgbiBpbiByYW5nZShOKzEpXQogICAgemV0YT1bKGRoW25dKmhbbl0uY29uaigpKS5yLyhqW25dKmpbbl0reVtuXSp5W25dKSBmb3IgbiBpbiByYW5nZShOKzEpXQogICAgREQ9W107IFRUPVtdCiAgICBmb3IgbiBpbiByYW5nZShOKzEpOgogICAgICAgIGRkPTIqbioobi0xKSpzaWdtYVtuXSpWW25dKygyKm4rMSkqeVtuXSpzaWdtYVtuXQogICAgICAgIHR0PS0yKm4qKG4tMSkqc2lnbWFbbl0qVVtuXS0oMipuKzEpKmpbbl0qc2lnbWFbbl0KICAgICAgICBmb3IgbSBpbiByYW5nZShuKzIsTisxLDIpOgogICAgICAgICAgICBzaWduPSgtMSkqKigobS1uKS8vMik7IGR6PXpldGFbbV0temV0YVtuXTsgc3M9c2lnbWFbbV0rc2lnbWFbbl0KICAgICAgICAgICAgZGQrPTIqKDIqbisxKSpzaWduKihkeipVW21dLXNzKlZbbV0pCiAgICAgICAgICAgIHR0Kz0yKigyKm4rMSkqc2lnbiooZHoqVlttXStzcypVW21dKQogICAgICAgIERELmFwcGVuZChkZCk7IFRULmFwcGVuZCh0dCkKICAgIEI9W3EucGhhc2UobikuY29uaigpKkMoRERbbl0sVFRbbl0pIGZvciBuIGluIHJhbmdlKE4rMSldCiAgICByZXR1cm4geydyJzpyLCdBJzpqWzBdLCdqJzpqLCd5Jzp5LCdoJzpoLCdYJzpYLCdVJzpVLCdWJzpWLCdEJzpERCwnVCc6VFQsJ0InOkJ9CgpkZWYgdG9wX29kZCh3LGwpOgogICAgVSxWLERELFRUPSh3W2tdIGZvciBrIGluICgnVScsJ1YnLCdEJywnVCcpKQogICAgTj1sZW4oVSktMTsgcD0wOyB6PTA7IG1hZ3M9W10KICAgIGZvciBtIGluIHJhbmdlKG1heCgyLGwrMS1OKSxtaW4oTixsKzEpKzEpOgogICAgICAgIG49bCsxLW0KICAgICAgICBmYWM9cS5mZCh0b3AobCxtLG4pKSooLTEpKiptCiAgICAgICAgYWE9ZmFjKlVbbV0qVFRbbl07IGJiPS1mYWMqVlttXSpERFtuXQogICAgICAgIHArPWFhOyB6Kz1iYgogICAgICAgIG1hZ3MuYXBwZW5kKChhYnMoYWEpK2FicyhiYiksbSxuKSkKICAgIHNjYWxlPUQoMikqKC0xKSoqKChsKzEpLy8yKS93WydBJ10KICAgIHJldHVybiB7J1VUJzpzY2FsZSpwLCdWRCc6c2NhbGUqeiwndG90YWwnOnNjYWxlKihwK3opLCdhYnNvbHV0ZV9zdW0nOmFicyhzY2FsZSkqc3VtKHZbMF0gZm9yIHYgaW4gbWFncyksJ21heF9tX24nOmxpc3QobWF4KG1hZ3MpWzE6XSl9CgpkZWYgZnVsbF9vZGQodyxwcyk6CiAgICBFPXEuYW5ndWxhcih3WydYJ10scHMsMik7IEI9cS5hbmd1bGFyKHdbJ0InXSxwcykKICAgIHByb2Q9cS5tdWwoW3YuY29uaigpIGZvciB2IGluIEVdLEIpCiAgICByZXR1cm4gW3YuciBmb3IgdiBpbiBxLlJfcHJvamVjdGlvbihbQygyKnYuaS93WydBJ10pIGZvciB2IGluIHByb2RdLHBzKV0KCmRlZiBwYWlyZWRfYW1wbGl0dWRlKHcsbCxtLG4pOgogICAgIyBFeGFjdCBzaGlmdCBvZiB0aGUgVSpUIHRlcm0gYnkgdHdvLCBiZWZvcmUgYWx0ZXJuYXRpbmcgc3VtbWF0aW9uLgogICAgcmV0dXJuIChxLmZkKHRvcChsLG4rMixtLTIpKSp3WydVJ11bbisyXSp3WydUJ11bbS0yXQogICAgICAgICAgICAtcS5mZCh0b3AobCxtLG4pKSp3WydWJ11bbV0qd1snRCddW25dKQoKZGVmIHJ1bihOLHByZWMsZnVsbCk6CiAgICBxLmdldGNvbnRleHQoKS5wcmVjPXByZWMKICAgIGEsYj1xLnJvb3QoJzQuNScpLHEucm9vdCgnNy43Jyk7IGFscGhhPWEvYjsgYz1hbHBoYSphbHBoYTsgYmV0YT1iKmIvYQogICAgZSxjYyx4PXEuZmlyc3QoTixhLGIpCiAgICB3YSx3Yj13YWxsKGEsZSksd2FsbChiLGUpCiAgICBzaGFycD1bXQogICAgZm9yIG4gaW4gKDIwLDQwLDYwLDgwLDEwMCwxNjAsMjQwLDQwMCk6CiAgICAgICAgaWYgbisxMD5OOiBjb250aW51ZQogICAgICAgIHJhPWJldGEqYmV0YSpiKio0Lyg4KmEqRChuKSoqNSkKICAgICAgICByYj0tKDEtYykqYioqNy8oOCphKmEqRChuKSoqNCkKICAgICAgICBzaGFycC5hcHBlbmQoeydkZWdyZWUnOm4sJ1RfYV9vdmVyX25ld19sZWFkJzpzdHIod2FbJ1QnXVtuXS8ocmEqd2FbJ1YnXVtuXSkpLAogICAgICAgICAgICAgICAgICAgICAgJ1RfYl9vdmVyX25ld19sZWFkJzpzdHIod2JbJ1QnXVtuXS8ocmIqd2JbJ1YnXVtuXSkpfSkKICAgIHJvd3M9W107IHBhaXJlZD1bXQogICAgcHM9cS5wb2x5X2Jhc2lzKDIqTisyKSBpZiBmdWxsIGVsc2UgTm9uZQogICAgZ2EsZ2I9KGZ1bGxfb2RkKHdhLHBzKSxmdWxsX29kZCh3YixwcykpIGlmIGZ1bGwgZWxzZSAoTm9uZSxOb25lKQogICAgc2VsZWN0ZWQ9KDIxLDQxLDYxLDgxKSBpZiBmdWxsIGVsc2UgKDEwMSwyMDEsNDAxLDgwMSkKICAgIGZvciBsIGluIHNlbGVjdGVkOgogICAgICAgIGlmIGwrND5OOiBjb250aW51ZQogICAgICAgIHRhLHRiPXRvcF9vZGQod2EsbCksdG9wX29kZCh3YixsKTsgUWw9d2JbJ3knXVtsXS93YVsneSddW2xdCiAgICAgICAgZGVub209d2JbJ2onXVtsXS1RbCp3YVsnaiddW2xdCiAgICAgICAgcm93PXsnZGVncmVlJzpsLCd0b3BfaW5uZXInOntrOnN0cih2KSBmb3Igayx2IGluIHRhLml0ZW1zKCl9LCd0b3Bfb3V0ZXInOntrOnN0cih2KSBmb3Igayx2IGluIHRiLml0ZW1zKCl9LAogICAgICAgICAgICAgJ3RvcF9taXNtYXRjaCc6c3RyKHRiWyd0b3RhbCddLVFsKnRhWyd0b3RhbCddKSwKICAgICAgICAgICAgICd0b3BfcmVxdWlyZWRfcyc6c3RyKCh0YlsndG90YWwnXS1RbCp0YVsndG90YWwnXSkvZGVub20pLAogICAgICAgICAgICAgJ21vZGVsX3NhZGRsZSc6c3RyKChiKmIqRChsKS80KSoqKEQoMSkvMykpfQogICAgICAgIGlmIGZ1bGw6CiAgICAgICAgICAgIGRnPWdiW2xdLVFsKmdhW2xdCiAgICAgICAgICAgIHJvdy51cGRhdGUoeydmdWxsX21pc21hdGNoJzpzdHIoZGcpLCdmdWxsX3JlcXVpcmVkX3MnOnN0cihkZy9kZW5vbSksCiAgICAgICAgICAgICAgICAgICAgICAgICdsb3dlcl9zaGVsbF9vdmVyX2Z1bGwnOnN0cigoZGctdGJbJ3RvdGFsJ10rUWwqdGFbJ3RvdGFsJ10pL2RnKX0pCiAgICAgICAgcm93cy5hcHBlbmQocm93KQogICAgICAgIGlmIG5vdCBmdWxsOgogICAgICAgICAgICBMYW1iZGE9MiooYi93YlsnQSddLWIqKjQvKGEqKjMqd2FbJ0EnXSkpCiAgICAgICAgICAgIGZvciBtIGluICgxMiwxOCwyNCwzNiw0OCk6CiAgICAgICAgICAgICAgICBuPWwrMS1tCiAgICAgICAgICAgICAgICBpZiBuPDIgb3IgbisyPk46IGNvbnRpbnVlCiAgICAgICAgICAgICAgICBhYT1wYWlyZWRfYW1wbGl0dWRlKHdhLGwsbSxuKQogICAgICAgICAgICAgICAgYmI9cGFpcmVkX2FtcGxpdHVkZSh3YixsLG0sbikKICAgICAgICAgICAgICAgIFc9cS5mZCh0b3AobCxtLG4pKSp3YVsnViddW21dKndhWydVJ11bbl0KICAgICAgICAgICAgICAgIGxlYWQ9UWwqVypMYW1iZGEvbQogICAgICAgICAgICAgICAgcGFpcmVkLmFwcGVuZCh7J2RlZ3JlZSc6bCwncmFkaWF0aW9uX2luZGV4JzptLCdsYXJnZV9pbmRleCc6biwKICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICdhY3R1YWxfcmVpbmRleGVkX2FtcGxpdHVkZV9vdmVyX2xlYWQnOnN0cigoYmIvd2JbJ0EnXS1RbCphYS93YVsnQSddKS9sZWFkKX0pCiAgICByZXR1cm4geydraW5kJzonUk9VTkRFRF9BQ1RVQUxfRklOSVRFX0RJQUdOT1NUSUNfTk9UX0lORklOSVRFX0NFUlRJRklDQVRFJywnTic6TiwncHJlY2lzaW9uJzpwcmVjLAogICAgICAgICAgICAnZWxlbWVudGFyeV9zZXJpZXNfcmVsYXRpdmVfc3RvcCc6JzFlLTIyNScsJ3Jvb3RfaXRlcmF0aW9uX3N0b3AnOicxZS0yMTAnLAogICAgICAgICAgICAncm9vdHMnOltzdHIoYSksc3RyKGIpXSwnc2hhcnBfaW1hZ2luYXJ5X2NvbW11dGF0b3JfcmF0aW9zJzpzaGFycCwnc291cmNlX3Jvd3MnOnJvd3MsCiAgICAgICAgICAgICdyZWluZGV4ZWRfbWF0Y2hlZF9hbXBsaXR1ZGVzJzpwYWlyZWQsCiAgICAgICAgICAgICdzY29wZSc6J0Z1bGwgbWVhbnMgdGhlIGZ1bGwgcG9seW5vbWlhbCBwcm9kdWN0IG9mIHRoZSBmaW5pdGUgZmlyc3QgZmllbGQ7IHRvcCBtZWFucyBvbmx5IG0rbj1sKzEuIE5laXRoZXIgZGVjaWRlcyBhY3R1YWwgaW5maW5pdGUgUVRBSUwuJywKICAgICAgICAgICAgJ2NvZGVfc2hhMjU2JzpoYXNobGliLnNoYTI1NihQYXRoKF9fZmlsZV9fKS5yZWFkX2J5dGVzKCkpLmhleGRpZ2VzdCgpLAogICAgICAgICAgICAnYmFzZV9zaGEyNTYnOmhhc2hsaWIuc2hhMjU2KFBhdGgocS5fX2ZpbGVfXykucmVhZF9ieXRlcygpKS5oZXhkaWdlc3QoKX0KCmlmIF9fbmFtZV9fPT0nX19tYWluX18nOgogICAgTj1pbnQoc3lzLmFyZ3ZbMV0pIGlmIGxlbihzeXMuYXJndik+MSBlbHNlIDEwMAogICAgcHJlYz1pbnQoc3lzLmFyZ3ZbMl0pIGlmIGxlbihzeXMuYXJndik+MiBlbHNlIDQwMAogICAgZnVsbD0nZnVsbCcgaW4gc3lzLmFyZ3YKICAgIGFucz17J2FuZ3VsYXInOmV4YWN0X2NoZWNrcygpLCdhY3R1YWwnOnJ1bihOLHByZWMsZnVsbCl9CiAgICBkZXN0PVBhdGgoX19maWxlX18pLnJlc29sdmUoKS5wYXJlbnRzWzNdL2YnbG9ncy9yZWxheTAwMS9jb250aW51YXRpb25fMDE2X3NpZ25lZF90cmFuc2Zvcm0vbWF0Y2hlZF9Oe059X1B7cHJlY31feyJmdWxsIiBpZiBmdWxsIGVsc2UgInRvcCJ9Lmpzb24nCiAgICBpZiBkZXN0LmV4aXN0cygpOiByYWlzZSBGaWxlRXhpc3RzRXJyb3IoZGVzdCkKICAgIGRlc3Qud3JpdGVfdGV4dChqc29uLmR1bXBzKGFucyxpbmRlbnQ9MikrJ1xuJyxlbmNvZGluZz0ndXRmLTgnKQogICAgcHJpbnQoanNvbi5kdW1wcyhhbnMsaW5kZW50PTIpLGZsdXNoPVRydWUpCg=="
    },
    {
      "path": "results/relay001/continuation_016_signed_transform/quadratic_base.py",
      "kind": "executable_source",
      "packet_source": "signed/source/quadratic_base.py",
      "bytes": 9182,
      "sha256": "3fca0829018ee351e4a3636bea9e76d3194be02d445f0a49f55a66135082342a",
      "base64": "IiIiRmluaXRlIERlY2ltYWwgTTAyIC0+IGFjdHVhbCBxdWFkcmF0aWMgc291cmNlcyAtPiBNMTMgZGlhZ25vc3RpY3MuCgpUaGlzIGlzIE5PVCBhbiBpbnRlcnZhbCBvciBpbmZpbml0ZS10YWlsIGNlcnRpZmljYXRlLiBTdGFuZGFyZCBsaWJyYXJ5IG9ubHkuClRoZSBzZXBhcmF0ZSBjZXJ0aWZ5X2Jsb2Nrcy5weSBhbmQgYW5hbHl0aWMgcHJvb2YgZXN0YWJsaXNoIG9wZXJhdG9yIGludmVyc2lvbi4KTm8gaW1wb3J0cyBmcm9tIG90aGVyIGxhbmVzLCBubyBydW50aW1lIGNoYW5nZXMsIG5vIGJ5dGVjb2RlIHdyaXRlcy4KIiIiCmltcG9ydCBzeXMKc3lzLmRvbnRfd3JpdGVfYnl0ZWNvZGUgPSBUcnVlCmZyb20gZGVjaW1hbCBpbXBvcnQgRGVjaW1hbCBhcyBELCBnZXRjb250ZXh0CmZyb20gZnJhY3Rpb25zIGltcG9ydCBGcmFjdGlvbiBhcyBRCmZyb20gcGF0aGxpYiBpbXBvcnQgUGF0aAppbXBvcnQganNvbgpnZXRjb250ZXh0KCkucHJlYyA9IDIyMAoKY2xhc3MgQzoKICAgIGRlZiBfX2luaXRfXyhzZWxmLCByPTAsIGk9MCk6CiAgICAgICAgaWYgaXNpbnN0YW5jZShyLEMpOiBzZWxmLnIsc2VsZi5pPXIucixyLmkKICAgICAgICBlbHNlOiBzZWxmLnIsc2VsZi5pPUQociksRChpKQogICAgZGVmIF9fYWRkX18oc2VsZix6KToKICAgICAgICB6PUMoeik7IHJldHVybiBDKHNlbGYucit6LnIsc2VsZi5pK3ouaSkKICAgIF9fcmFkZF9fPV9fYWRkX18KICAgIGRlZiBfX25lZ19fKHNlbGYpOiByZXR1cm4gQygtc2VsZi5yLC1zZWxmLmkpCiAgICBkZWYgX19zdWJfXyhzZWxmLHopOiByZXR1cm4gc2VsZistQyh6KQogICAgZGVmIF9fcnN1Yl9fKHNlbGYseik6IHJldHVybiBDKHopKy1zZWxmCiAgICBkZWYgX19tdWxfXyhzZWxmLHopOgogICAgICAgIHo9Qyh6KTsgcmV0dXJuIEMoc2VsZi5yKnouci1zZWxmLmkqei5pLHNlbGYucip6Lmkrc2VsZi5pKnoucikKICAgIF9fcm11bF9fPV9fbXVsX18KICAgIGRlZiBjb25qKHNlbGYpOiByZXR1cm4gQyhzZWxmLnIsLXNlbGYuaSkKICAgIGRlZiBfX3RydWVkaXZfXyhzZWxmLHopOgogICAgICAgIHo9Qyh6KTsgbj1zZWxmKnouY29uaigpOyBkPXoucip6LnIrei5pKnouaQogICAgICAgIHJldHVybiBDKG4uci9kLG4uaS9kKQogICAgZGVmIG1hZyhzZWxmKTogcmV0dXJuIChzZWxmLnIqc2VsZi5yK3NlbGYuaSpzZWxmLmkpLnNxcnQoKQogICAgZGVmIG91dChzZWxmKTogcmV0dXJuIFtmb3JtYXQoc2VsZi5yLCcuNjVFJyksZm9ybWF0KHNlbGYuaSwnLjY1RScpXQoKZGVmIHNjKHgpOgogICAgc3M9c3Q9eDsgY2M9Y3Q9RCgxKQogICAgZm9yIG4gaW4gcmFuZ2UoMSw0MDApOgogICAgICAgIHN0ICo9IC14KngvRCgyKm4qKDIqbisxKSk7IGN0ICo9IC14KngvRCgoMipuLTEpKjIqbikKICAgICAgICBzcys9c3Q7IGNjKz1jdAogICAgICAgIGlmIGFicyhzdCkrYWJzKGN0KTxEKCcxZS0yMjUnKTogYnJlYWsKICAgIHJldHVybiBzcyxjYwoKZGVmIHJvb3Qocyk6CiAgICB4PUQocykKICAgIGZvciBfIGluIHJhbmdlKDIwKToKICAgICAgICBzbixjcz1zYyh4KTsgZHg9KHNuLXgqY3MpLyh4KnNuKTsgeC09ZHgKICAgICAgICBpZiBhYnMoZHgpPEQoJzFlLTIxMCcpOiBicmVhawogICAgcmV0dXJuIHgKCmRlZiBiZXNzZWwocixuKToKICAgIHNuLGNzPXNjKHIpOyB5PVstY3MvciwtY3MvcioqMi1zbi9yXQogICAgZm9yIGwgaW4gcmFuZ2UoMSxuKTogeS5hcHBlbmQoRCgyKmwrMSkqeVstMV0vci15Wy0yXSkKICAgIGo9W107IGxlYWQ9RCgxKQogICAgZm9yIGwgaW4gcmFuZ2UobisxKToKICAgICAgICBpZiBsOiBsZWFkKj1yL0QoMipsKzEpCiAgICAgICAgdGVybT10b3RhbD1sZWFkCiAgICAgICAgZm9yIG0gaW4gcmFuZ2UoMSw0MDApOgogICAgICAgICAgICB0ZXJtICo9IC1yKnIvRCgyKm0qKDIqbCsyKm0rMSkpOyB0b3RhbCs9dGVybQogICAgICAgICAgICBpZiBhYnModGVybSk8YWJzKGxlYWQpKkQoJzFlLTIyNScpOiBicmVhawogICAgICAgIGouYXBwZW5kKHRvdGFsKQogICAgalsxXT1EKDApCiAgICBoPVtDKHUsdikgZm9yIHUsdiBpbiB6aXAoaix5KV0KICAgIGRoPVstaFsxXV0rW2hbbC0xXS1EKGwrMSkvcipoW2xdIGZvciBsIGluIHJhbmdlKDEsbisxKV0KICAgIGRqPVstalsxXV0rW2pbbC0xXS1EKGwrMSkvcipqW2xdIGZvciBsIGluIHJhbmdlKDEsbisxKV0KICAgIHJldHVybiBqLHksaCxkaixkaAoKZGVmIHBoYXNlKGwpOiByZXR1cm4gW0MoMSksQygwLDEpLEMoLTEpLEMoMCwtMSldW2wlNF0KCmRlZiBvcGVyYXRvcihtb2RlLG4sYSxiKToKICAgIGphLHlhLGhhLF8sXz1iZXNzZWwoYSxuKzMpOyBqYix5YixoYixfLF89YmVzc2VsKGIsbiszKQogICAgcT1baGJbbF0vaGFbbF0gZm9yIGwgaW4gcmFuZ2Uobis0KV0KICAgIGRlPVtDKDAsMiooeWJbbF0qamFbbF0tamJbbF0qeWFbbF0pLyhqYVtsXSoqMit5YVtsXSoqMikpIGZvciBsIGluIHJhbmdlKG4rNCldCiAgICBrYXA9W0QobCoobC0xKSkvRCgyKigyKmwrMSkpIGlmIG1vZGU9PScwMicgZWxzZSBEKChsLTEpKihsLTIpKS9EKDQqKDIqbCsxKSkgZm9yIGwgaW4gcmFuZ2Uobis0KV0KICAgIGQ9W3FbbCsyXS5jb25qKCktcVtsXS5jb25qKCkgZm9yIGwgaW4gcmFuZ2UobisyKV0KICAgIHA9W2thcFtsXSpkZVtsXS9kW2xdIGZvciBsIGluIHJhbmdlKG4rMildCiAgICB0PVstKGthcFtsKzJdKzEpKmRlW2wrMl0vZFtsXSBmb3IgbCBpbiByYW5nZShuKzIpXQogICAgcmV0dXJuIGphLGhhLHEsZGUsZCxwLHQKCmRlZiBpbnZlcnNlKHN0YXJ0LG4scCx0LGYpOgogICAgeD1bQygpIGZvciBfIGluIHJhbmdlKG4rMSldCiAgICBmb3IgcGFyaXR5IGluICgwLDEpOgogICAgICAgIG5zPWxpc3QocmFuZ2Uoc3RhcnQrcGFyaXR5LG4rMSwyKSk7IHB2PVtdOyB1cD1bXTsgcmhzPVtdCiAgICAgICAgZm9yIGksbCBpbiBlbnVtZXJhdGUobnMpOgogICAgICAgICAgICBkaWFnPUMoMSktdFtsLTJdK3BbbF07IHZhbHVlPWZbbC0yXS1mW2xdCiAgICAgICAgICAgIGlmIGk6CiAgICAgICAgICAgICAgICBtdWx0PS1wW2wtMl0vcHZbLTFdOyBkaWFnLT1tdWx0KnVwWy0xXTsgdmFsdWUtPW11bHQqcmhzWy0xXQogICAgICAgICAgICBwdi5hcHBlbmQoZGlhZyk7IHVwLmFwcGVuZCh0W2xdKTsgcmhzLmFwcGVuZCh2YWx1ZSkKICAgICAgICBmb3IgaSBpbiByYW5nZShsZW4obnMpLTEsLTEsLTEpOgogICAgICAgICAgICB4W25zW2ldXT0ocmhzW2ldLSh1cFtpXSp4W25zW2krMV1dIGlmIGkrMTxsZW4obnMpIGVsc2UgQygpKSkvcHZbaV0KICAgIHJldHVybiB4CgpkZWYgZmlyc3QobixhLGIpOgogICAgamEsaGEscSxkZSxkLHAsdD1vcGVyYXRvcignMDInLG4sYSxiKQogICAgZz1bcGhhc2UobCkuY29uaigpKmhhW2xdKmRlW2xdLzQgZm9yIGwgaW4gcmFuZ2Uobis0KV0KICAgIGY9WyhnW2xdLWdbbCsyXSkvZFtsXSBmb3IgbCBpbiByYW5nZShuKzIpXQogICAgeD1pbnZlcnNlKDIsbixwLHQsZik7IGM9W10KICAgIGZvciBsIGluIHJhbmdlKG4rMSk6CiAgICAgICAgdj0oLWwqKGwtMSkqeFtsXSsyKigyKmwrMSkqc3VtKHhbbCsyOjoyXSxDKCkpLSgyKmwrMSkqcGhhc2UobCkuY29uaigpKmphW2xdKS9oYVtsXS5jb25qKCkKICAgICAgICBjLmFwcGVuZCh2LmNvbmooKSkKICAgIHJldHVybiBbeFtsXS9oYVtsXSBmb3IgbCBpbiByYW5nZShuKzEpXSxjLHgKCmRlZiBwb2x5X2Jhc2lzKG4pOgogICAgcHM9W1tRKDEpXSxbUSgwKSxRKDEpXV0KICAgIGZvciBsIGluIHJhbmdlKDEsbik6CiAgICAgICAgcD1bUSgwKV0qKGwrMikKICAgICAgICBmb3IgaSx2IGluIGVudW1lcmF0ZShwc1tsXSk6IHBbaSsxXSs9USgyKmwrMSxsKzEpKnYKICAgICAgICBmb3IgaSx2IGluIGVudW1lcmF0ZShwc1tsLTFdKTogcFtpXS09UShsLGwrMSkqdgogICAgICAgIHBzLmFwcGVuZChwKQogICAgcmV0dXJuIHBzCgpkZWYgYWRkKGEsYik6CiAgICBjPWxpc3QoYSkrW0MoKV0gKiBtYXgoMCxsZW4oYiktbGVuKGEpKQogICAgZm9yIGksdiBpbiBlbnVtZXJhdGUoYik6IGNbaV09Y1tpXSt2CiAgICByZXR1cm4gYwpkZWYgbXVsKGEsYik6CiAgICBjPVtDKCkgZm9yIF8gaW4gcmFuZ2UobGVuKGEpK2xlbihiKS0xKV0KICAgIGZvciBpLHYgaW4gZW51bWVyYXRlKGEpOgogICAgICAgIGZvciBqLHcgaW4gZW51bWVyYXRlKGIpOiBjW2kral09Y1tpK2pdK3YqdwogICAgcmV0dXJuIGMKZGVmIG9tdChhKTogcmV0dXJuIGFkZChhLFtDKCksQygpXStbLXYgZm9yIHYgaW4gYV0pCmRlZiBmZCh2KTogcmV0dXJuIEQodi5udW1lcmF0b3IpL0Qodi5kZW5vbWluYXRvcikKZGVmIGFuZ3VsYXIoY29lZixwcyxkZXJpdj0wKToKICAgIG91dD1bQygpIGZvciBfIGluIGNvZWZdCiAgICBmb3IgbCx2IGluIGVudW1lcmF0ZShjb2VmKToKICAgICAgICBmb3IgaSBpbiByYW5nZShkZXJpdixsZW4ocHNbbF0pKToKICAgICAgICAgICAgdz1wc1tsXVtpXQogICAgICAgICAgICBmb3IgeiBpbiByYW5nZShkZXJpdik6IHcqPWktegogICAgICAgICAgICBvdXRbaS1kZXJpdl09b3V0W2ktZGVyaXZdK3YqZmQodykKICAgIHJldHVybiBvdXQKZGVmIGRlcml2YXRpdmUocCk6IHJldHVybiBbaSpwW2ldIGZvciBpIGluIHJhbmdlKDEsbGVuKHApKV0KZGVmIGxlZ2VuZHJlKHAscHMpOgogICAgcmVtPWxpc3QocCk7IG91dD1bQygpIGZvciBfIGluIHBdCiAgICBmb3IgbCBpbiByYW5nZShsZW4ocCktMSwtMSwtMSk6CiAgICAgICAgdj1yZW1bbF0vZmQocHNbbF1bbF0pOyBvdXRbbF09dgogICAgICAgIGZvciBpLHcgaW4gZW51bWVyYXRlKHBzW2xdKTogcmVtW2ldPXJlbVtpXS12KmZkKHcpCiAgICByZXR1cm4gb3V0CmRlZiBSX3Byb2plY3Rpb24oQixwcyk6CiAgICAjIEFudGlkZXJpdmF0aXZlIGFuZCBvcmRpbmFyeSBMZWdlbmRyZSBleHBhbnNpb246IEI9c3VtIFNfbCBQX2wnLgogICAgcmV0dXJuIGxlZ2VuZHJlKFtDKCldK1t2LyhpKzEpIGZvciBpLHYgaW4gZW51bWVyYXRlKEIpXSxwcykKCmRlZiBzb3VyY2VzKHIsZSxjLHBzKToKICAgIG49bGVuKGUpLTE7IGoseSxoLGRqLGRoPWJlc3NlbChyLG4pCiAgICBFPWFuZ3VsYXIoW2VbbF0qaFtsXSBmb3IgbCBpbiByYW5nZShuKzEpXSxwcywyKQogICAgRXI9YW5ndWxhcihbZVtsXSpkaFtsXSBmb3IgbCBpbiByYW5nZShuKzEpXSxwcywyKQogICAgVT1hbmd1bGFyKFsoMipsKzEpKnBoYXNlKGwpKmRqW2xdK2NbbF0qZGhbbF0gZm9yIGwgaW4gcmFuZ2UobisxKV0scHMpCiAgICBBPWpbMF0KICAgICMgUy9yaG89IC0yIEUgKGNvbmooVSktKDEtdF4yKUVyKS9BLgogICAgU2Jhc2U9Wy0yKnYvQSBmb3IgdiBpbiBtdWwoRSxhZGQoW3YuY29uaigpIGZvciB2IGluIFVdLFstdiBmb3IgdiBpbiBvbXQoRXIpXSkpXQogICAgIyBnL3Jobz0gMiBJbShFIFUrKDEtdF4yKWNvbmooRSlFcikvQS4KICAgIEdiYXNlPVtDKDIqdi5pL0EpIGZvciB2IGluIGFkZChtdWwoRSxVKSxvbXQobXVsKFt2LmNvbmooKSBmb3IgdiBpbiBFXSxFcikpKV0KICAgIFM9Ul9wcm9qZWN0aW9uKFNiYXNlLHBzKTsgZz1SX3Byb2plY3Rpb24oR2Jhc2UscHMpCiAgICBtaXNtYXRjaD1bXQogICAgZm9yIGwgaW4gcmFuZ2UobisxKToKICAgICAgICB2PS1sKihsLTEpKmVbbF0qaFtsXSsyKigyKmwrMSkqc3VtKChlW21dKmhbbV0gZm9yIG0gaW4gcmFuZ2UobCsyLG4rMSwyKSksQygpKQogICAgICAgIHU9KDIqbCsxKSpwaGFzZShsKSpqW2xdK2NbbF0qaFtsXQogICAgICAgIG1pc21hdGNoLmFwcGVuZCgodi11LmNvbmooKSkubWFnKCkpCiAgICByZXR1cm4gUyxbdi5yIGZvciB2IGluIGddLG1heChtaXNtYXRjaCkKCmRlZiBjb3VwbGVkKG4sYSxiLHNhLHNiKToKICAgIGphLGhhLHEsZGUsZCxwLHQ9b3BlcmF0b3IoJzEzJyxuLGEsYikKICAgIHNhPXNhK1tDKCldKihuKzQtbGVuKHNhKSk7IHNiPXNiK1tDKCldKihuKzQtbGVuKHNiKSkKICAgIGc9WyhzYltsXS1xW2xdLmNvbmooKSpzYVtsXSkvKDQqKDIqbCsxKSkgZm9yIGwgaW4gcmFuZ2Uobis0KV0KICAgIGY9WyhnW2xdLWdbbCsyXSkvZFtsXSBmb3IgbCBpbiByYW5nZShuKzIpXQogICAgeD1pbnZlcnNlKDMsbixwLHQsZik7IGRvdXQ9W107IHJlc2lkdWFsPVtdCiAgICBmb3IgbCBpbiByYW5nZSgxLG4rMSk6CiAgICAgICAgZGM9KC0obC0xKSoobC0yKSp4W2xdKzQqKDIqbCsxKSpzdW0oeFtsKzI6OjJdLEMoKSktc2FbbF0pL2hhW2xdLmNvbmooKQogICAgICAgIGRvdXQuYXBwZW5kKGRjLmNvbmooKSpoYVtsXSkKICAgICAgICBsaHM9c3VtKCgocVttXS1xW2xdLmNvbmooKSkqeFttXSBmb3IgbSBpbiByYW5nZShsKzIsbisxLDIpKSxDKCkpCiAgICAgICAgcmhzPUQoKGwtMSkqKGwtMikpL0QoNCooMipsKzEpKSpkZVtsXSp4W2xdK2dbbF0KICAgICAgICByZXNpZHVhbC5hcHBlbmQoKGxocy1yaHMpLm1hZygpL3FbbF0ubWFnKCkpCiAgICByZXR1cm4geCxbQygpXStkb3V0LG1heChyZXNpZHVhbCkKCmRlZiBydW4obik6CiAgICBhLGI9cm9vdCgnNC41Jykscm9vdCgnNy43Jyk7IGUsYyx4PWZpcnN0KG4sYSxiKQogICAgcHM9cG9seV9iYXNpcygyKm4rNSkKICAgICMgRXhhY3QgTTAyL00xMy9NMjQgYW5ndWxhciBpZGVudGl0aWVzIHdpdGggcmF0aW9uYWwtb25seSBhcml0aG1ldGljLgogICAgY2hlY2tzPVtdCiAgICBkZWYgZGVyaXYocCxvcmRlcik6CiAgICAgICAgZm9yIF8gaW4gcmFuZ2Uob3JkZXIpOiBwPWRlcml2YXRpdmUocCkKICAgICAgICByZXR1cm4gcAogICAgZm9yIG9yZGVyIGluICgwLDEsMik6CiAgICAgICAgZm9yIGwgaW4gcmFuZ2Uob3JkZXIrMiw0MSk6CiAgICAgICAgICAgIGhpZ2g9ZGVyaXYocHNbbF0sb3JkZXIrMikKICAgICAgICAgICAgbGVmdD1oaWdoK1tRKDApXSoyCiAgICAgICAgICAgIGZvciBpLHYgaW4gZW51bWVyYXRlKGhpZ2gpOiBsZWZ0W2krMl0tPXYKICAgICAgICAgICAgcmlnaHQ9Wy0obC1vcmRlcikqKGwtb3JkZXItMSkqdiBmb3IgdiBpbiBkZXJpdihwc1tsXSxvcmRlcildCiAgICAgICAgICAgIGZvciBqIGluIHJhbmdlKG9yZGVyLGwtMSk6CiAgICAgICAgICAgICAgICBpZiAobC1qKSUyPT0wOgogICAgICAgICAgICAgICAgICAgIGZvciBpLHYgaW4gZW51bWVyYXRlKGRlcml2KHBzW2pdLG9yZGVyKSk6IHJpZ2h0W2ldKz0yKihvcmRlcisxKSooMipqKzEpKnYKICAgICAgICAgICAgYXNzZXJ0IGxlZnQ9PXJpZ2h0CiAgICAgICAgICAgIGNoZWNrcy5hcHBlbmQoW29yZGVyLGxdKQogICAgc2EsZ2EsbWE9c291cmNlcyhhLGUsYyxwcyk7IHNiLGdiLG1iPXNvdXJjZXMoYixlLGMscHMpCiAgICBubj0yKm4rMTI7IHh4LGRkLHJlcz1jb3VwbGVkKG5uLGEsYixzYSxzYikKICAgIGphLHlhLGhhLF8sXz1iZXNzZWwoYSxubik7IGpiLHliLGhiLF8sXz1iZXNzZWwoYixubikKICAgIHNjYWxhcj1bXQogICAgZm9yIGwgaW4gKDIsMyw0LDgsMTIsMjAsMzAsNDApOgogICAgICAgIGRldD15YVtsXSpqYltsXS15YltsXSpqYVtsXQogICAgICAgIHJyPShnYVtsXSpqYltsXS1nYltsXSpqYVtsXSkvZGV0CiAgICAgICAgc3M9KHlhW2xdKmdiW2xdLXliW2xdKmdhW2xdKS9kZXQKICAgICAgICBzY2FsYXIuYXBwZW5kKHsnZGVncmVlJzpsLCdyJzpzdHIocnIpLCdzJzpzdHIoc3MpLCdKX3JlZ3VsYXJfY29lZmZpY2llbnQnOkMoMCxzcykub3V0KCksJ3F1YWRyYXRpY19vdXRnb2luZ19yZXBhaXJlZF90cmFjZSc6KEMocnIpKmhhW2xdKS5vdXQoKSwnY3ViaWNfcmVxdWlyZWRfb3V0Z29pbmdfdHJhY2UnOihDKDMqcnIsNipzcykqaGFbbF0pLm91dCgpfSkKICAgIHJldHVybiB7J3N0YXR1cyc6J0RJQUdOT1NUSUNfT05MWV9OT1RfQ0VSVElGSUVEX05VTUVSSUMnLCdwcmVjaXNpb24nOmdldGNvbnRleHQoKS5wcmVjLCdOX2ZpcnN0JzpuLCdOX2NvdXBsZWQnOm5uLAogICAgICAgICdyb290cyc6W3N0cihhKSxzdHIoYildLCdsaW5lYXJfZTInOmVbMl0ub3V0KCksJ2ZpcnN0X3dhbGxfbWlzbWF0Y2gnOltzdHIobWEpLHN0cihtYildLAogICAgICAgICdjb3VwbGVkX2VsaW1pbmF0ZWRfcmVzaWR1YWxfbm9ybWFsaXplZCc6c3RyKHJlcyksJ2V4YWN0X0wxM19pZGVudGl0eV9kZWdyZWVzJzpjaGVja3MsCiAgICAgICAgJ00xM19zZWxlY3RlZCc6W3snZGVncmVlJzpsLCdFX2hfaW5uZXInOnh4W2xdLm91dCgpLCdEX2hfaW5uZXInOmRkW2xdLm91dCgpfSBmb3IgbCBpbiAoMSwyLDMsNCw4LDEyLDIwLDMwLDQwLDYwKSBpZiBsPD1ubl0sCiAgICAgICAgJ00xM19hbGxfRV9oX2lubmVyJzpbdi5vdXQoKSBmb3IgdiBpbiB4eF0sJ00xM19hbGxfRF9oX2lubmVyJzpbdi5vdXQoKSBmb3IgdiBpbiBkZF0sCiAgICAgICAgJ3NjYWxhcl9zZWxlY3RlZCc6c2NhbGFyLCdzb3VyY2VfaW5uZXInOlt2Lm91dCgpIGZvciB2IGluIHNhXSwnc291cmNlX291dGVyJzpbdi5vdXQoKSBmb3IgdiBpbiBzYl0sCiAgICAgICAgJ2xpbWl0YXRpb25zJzpbJ0Zpbml0ZSBmaXJzdC1vcmRlciBwbGFuZSBleHBhbnNpb24gYW5kIGZpbml0ZSBzZWNvbmQgY291cGxlZCBzb2x2ZS4nLCdSb3VuZGVkIERlY2ltYWwgZGF0YTsgbm8gZW5jbG9zdXJlIGFuZCBubyBpbmZpbml0ZS1zb3VyY2UgbG93ZXIgYm91bmQuJywnTm8gY29uY2x1c2lvbiBhYm91dCBRVEFJTCBvciBleGFjdCBwaHlzaWNhbCBmYXItZmllbGQgZXF1YWxpdHkuJ119CgppZiBfX25hbWVfXz09J19fbWFpbl9fJzoKICAgIG5zPVtpbnQodikgZm9yIHYgaW4gKHN5cy5hcmd2WzFdIGlmIGxlbihzeXMuYXJndik+MSBlbHNlICc0MCw2MCcpLnNwbGl0KCcsJyldCiAgICByZXBvcnRzPVtdCiAgICBmb3IgbiBpbiBuczoKICAgICAgICByPXJ1bihuKTsgcmVwb3J0cy5hcHBlbmQocikKICAgICAgICBwcmludChqc29uLmR1bXBzKHtrOnJba10gZm9yIGsgaW4gWydzdGF0dXMnLCdOX2ZpcnN0JywnTl9jb3VwbGVkJywnbGluZWFyX2UyJywnZmlyc3Rfd2FsbF9taXNtYXRjaCcsJ2NvdXBsZWRfZWxpbWluYXRlZF9yZXNpZHVhbF9ub3JtYWxpemVkJywnTTEzX3NlbGVjdGVkJ119LGluZGVudD0yKSxmbHVzaD1UcnVlKQogICAgb3V0PVBhdGgoX19maWxlX18pLnJlc29sdmUoKS5wYXJlbnRzWzNdLydsb2dzL3JlbGF5MDAxL2NvbnRpbnVhdGlvbl8wMTZfc2lnbmVkX3RyYW5zZm9ybS9xdWFkcmF0aWNfZGlhZ25vc3RpY3MuanNvbicKICAgIG91dC53cml0ZV90ZXh0KGpzb24uZHVtcHMocmVwb3J0cyxpbmRlbnQ9MikrJ1xuJyxlbmNvZGluZz0ndXRmLTgnKQogICAgcHJpbnQoc3RyKG91dCksZmx1c2g9VHJ1ZSkKDQo="
    },
    {
      "path": "results/relay001/continuation_016_signed_transform/algebra_checks.py",
      "kind": "executable_source",
      "packet_source": "signed/source/algebra_checks.py",
      "bytes": 2387,
      "sha256": "b0129564e53a026c9da234cdd8a708203b23ddfc63f06c602ed4dd264a143510",
      "base64": "IiIiRXhhY3QgcmF0aW9uYWwgY2hlY2sgb2YgZGlyZWN0IGNvbXBsZXggbXVsdGlwbGljYXRpb24gdnMgYWxsLXNoZWxsIHJlaW5kZXhpbmcuCkFyYml0cmFyeSByYXRpb25hbCB0ZXN0IHZlY3RvcnMgY2hlY2sgYWxnZWJyYSBvbmx5LCBub3QgcGh5c2ljYWwgc29sdmFiaWxpdHkuCiIiIgppbXBvcnQgc3lzCnN5cy5kb250X3dyaXRlX2J5dGVjb2RlPVRydWUKZnJvbSBmcmFjdGlvbnMgaW1wb3J0IEZyYWN0aW9uIGFzIEYKZnJvbSBwYXRobGliIGltcG9ydCBQYXRoCmltcG9ydCBqc29uLGhhc2hsaWIKaW1wb3J0IG1hdGNoZWRfc291cmNlIGFzIG0KCmRlZiBhZGQoYSxiKTogcmV0dXJuIChhWzBdK2JbMF0sYVsxXStiWzFdKQpkZWYgbXVsKGEsYik6IHJldHVybiAoYVswXSpiWzBdLWFbMV0qYlsxXSxhWzBdKmJbMV0rYVsxXSpiWzBdKQpkZWYgY29uaihhKTogcmV0dXJuIChhWzBdLC1hWzFdKQpkZWYgc2NhbGUoYSxiKTogcmV0dXJuIChhWzBdKmIsYVsxXSpiKQpwaD1bKEYoMSksRigwKSksKEYoMCksRigtMSkpLChGKC0xKSxGKDApKSwoRigwKSxGKDEpKV0KTj05CnBzPW0ucS5wb2x5X2Jhc2lzKDIqTis0KQpVPVtGKDIqaSsxLGkrMSkgZm9yIGkgaW4gcmFuZ2UoTisxKV0KVj1bRihpKmktMyxpKzIpIGZvciBpIGluIHJhbmdlKE4rMSldCkQ9W0YoMyppLTIsaSszKSBmb3IgaSBpbiByYW5nZShOKzEpXQpUPVtGKGkqKjMtNSxpKzQpIGZvciBpIGluIHJhbmdlKE4rMSldClVbMF09VVsxXT1WWzBdPVZbMV09RigwKQpFPVsoRigwKSxGKDApKSBmb3IgXyBpbiByYW5nZShOKzEpXQpCPVsoRigwKSxGKDApKSBmb3IgXyBpbiByYW5nZShOKzEpXQpmb3IgaSBpbiByYW5nZShOKzEpOgogICAgeD1tdWwocGhbaSU0XSwoVVtpXSxWW2ldKSk7IHo9bXVsKHBoW2klNF0sKERbaV0sVFtpXSkpCiAgICBmb3Igayx2IGluIGVudW1lcmF0ZShtLmRlcml2KG0uZGVyaXYocHNbaV0pKSk6IEVba109YWRkKEVba10sc2NhbGUoeCx2KSkKICAgIGZvciBrLHYgaW4gZW51bWVyYXRlKHBzW2ldKTogQltrXT1hZGQoQltrXSxzY2FsZSh6LHYpKQpwb2w9W0YoMCldKigyKk4rMSkKZm9yIGkseCBpbiBlbnVtZXJhdGUoRSk6CiAgICBmb3Igaix5IGluIGVudW1lcmF0ZShCKTogcG9sW2kral0rPTIqbXVsKGNvbmooeCkseSlbMV0KZGVmIGdldCh2LGkpOiByZXR1cm4gdltpXSBpZiAwPD1pPD1OIGVsc2UgRigwKQpjaGVja3M9W10KZm9yIGwgaW4gcmFuZ2UoMSwyKk4sMik6CiAgICBkaXJlY3Q9RigyKmwrMSwyKmwqKGwrMSkpKm0ubW9tZW50KG0ucHJvZHVjdChtLnByb2R1Y3QocG9sLFtGKDEpLEYoMCksRigtMSldKSxtLmRlcml2KHBzW2xdKSkpCiAgICBwYWlyZWQ9RigwKQogICAgZm9yIHMgaW4gcmFuZ2UoTisxKToKICAgICAgICB0b3RhbD1sKzErMipzCiAgICAgICAgZm9yIGogaW4gcmFuZ2UoMix0b3RhbCsxKToKICAgICAgICAgICAgbj10b3RhbC1qCiAgICAgICAgICAgIGE9KG0ua2VybmVsX2ludGVncmFsKGwsbisyLGotMixwcykqZ2V0KFUsbisyKSpnZXQoVCxqLTIpCiAgICAgICAgICAgICAgIGlmIG4rMjw9TiBhbmQgai0yPD1OIGVsc2UgRigwKSkKICAgICAgICAgICAgYj0obS5rZXJuZWxfaW50ZWdyYWwobCxqLG4scHMpKmdldChWLGopKmdldChELG4pCiAgICAgICAgICAgICAgIGlmIGo8PU4gYW5kIG48PU4gZWxzZSBGKDApKQogICAgICAgICAgICBwYWlyZWQrPTIqKC0xKSoqKChsKzEpLy8yK3MraikqKGEtYikKICAgIGFzc2VydCBkaXJlY3Q9PXBhaXJlZCwobCxkaXJlY3QscGFpcmVkKQogICAgY2hlY2tzLmFwcGVuZCh7J29kZF9kZWdyZWUnOmwsJ2RpcmVjdF9leGFjdCc6c3RyKGRpcmVjdCksJ2FsbF9zaGVsbF9yZWluZGV4ZWRfZXhhY3QnOnN0cihwYWlyZWQpfSkKb3V0PXsna2luZCc6J0VYQUNUX1JBVElPTkFMX0FMR0VCUkFfVEVTVCcsJ04nOk4sJ2NoZWNrcyc6Y2hlY2tzLAogICAgICdzY29wZSc6J0luZGVwZW5kZW50IHBvbHlub21pYWwgY29tcGxleCBwcm9kdWN0IHZzIHNpZ25lZCBzaGlmdGVkIGtlcm5lbDsgYXJiaXRyYXJ5IHZlY3RvcnMsIG5vdCBhbiBpbmZpbml0ZS10YWlsIGNlcnRpZmljYXRlLicsCiAgICAgJ3NvdXJjZV9zaGEyNTYnOmhhc2hsaWIuc2hhMjU2KFBhdGgoX19maWxlX18pLnJlYWRfYnl0ZXMoKSkuaGV4ZGlnZXN0KCl9CmRlc3Q9UGF0aChfX2ZpbGVfXykucmVzb2x2ZSgpLnBhcmVudHNbM10vJ2xvZ3MvcmVsYXkwMDEvY29udGludWF0aW9uXzAxNl9zaWduZWRfdHJhbnNmb3JtL2FsZ2VicmFfY2hlY2tzLmpzb24nCmlmIGRlc3QuZXhpc3RzKCk6IHJhaXNlIEZpbGVFeGlzdHNFcnJvcihkZXN0KQpkZXN0LndyaXRlX3RleHQoanNvbi5kdW1wcyhvdXQsaW5kZW50PTIpKydcbicsZW5jb2Rpbmc9J3V0Zi04JykKcHJpbnQoanNvbi5kdW1wcyhvdXQsaW5kZW50PTIpKQo="
    },
    {
      "path": "results/relay001/continuation_016_signed_transform/radial_head_check.py",
      "kind": "executable_source",
      "packet_source": "signed/source/radial_head_check.py",
      "bytes": 1282,
      "sha256": "cb0c9b775cc838263da8c16e697ba326edf0b84e7ce73c93499919988aae4285",
      "base64": "IiIiQ2VydGlmeSBhbGwgbG93LWRlZ3JlZSB5IGRlbm9taW5hdG9ycyBmb3IgdGhlIGV4YWN0IHJhZGlhbCBtdWx0aXBsaWVyLiIiIgppbXBvcnQgc3lzCnN5cy5kb250X3dyaXRlX2J5dGVjb2RlPVRydWUKZnJvbSBwYXRobGliIGltcG9ydCBQYXRoCmltcG9ydCBoYXNobGliLGpzb24KaW1wb3J0IGNlcnRpZnlfYmxvY2tzIGFzIGMKYSxzYT1jLnJvb3RfaW50ZXJ2YWwoJzQuNDkzNDA5NDU3OTA5MDY0MTc1MzA3ODgwOTI3MjgwMzIyMDgyMjE1NTgzODcyMjkwMDQwODAyODk1ODIzOTYxOTI2OTUwMycpCmIsc2I9Yy5yb290X2ludGVydmFsKCc3LjcyNTI1MTgzNjkzNzcwNzE2NDE5NTA2ODkzMzA2Mjk4NjYyNjM3ODE1OTMwNDYxMDc5MTE4NjY0OTMyODIxNjcyOTY0NTAnKQpfLHlhLF89Yy5iZXNzZWwoYSwxMjgpO18seWIsXz1jLmJlc3NlbChiLDEyOCkKcm93cz1bXQpmb3IgbCBpbiByYW5nZSgxLDEyOSk6CiAgICBhc3NlcnQgeWFbbF0ubG8+MCBvciB5YVtsXS5oaTwwCiAgICBxdW90aWVudD15YltsXS95YVtsXQogICAgcm93cy5hcHBlbmQoeydkZWdyZWUnOmwsJ3lfYSc6eWFbbF0ub3V0KCksJ3lfYic6eWJbbF0ub3V0KCksJ1EnOnF1b3RpZW50Lm91dCgpfSkKb3V0PXsna2luZCc6J0VYQUNUX0lOVEVHRVJfSU5URVJWQUxfUkFESUFMX0hFQUQnLCdzY2FsZSc6c3RyKGMuUSksJ2RlZ3JlZXMnOlsxLDEyOF0sCiAgICAgJ3Jvd3MnOnJvd3MsJ3Jvb3Rfc2lnbnMnOltzYSxzYl0sCiAgICAgJ3NvdXJjZV9zaGEyNTYnOmhhc2hsaWIuc2hhMjU2KFBhdGgoX19maWxlX18pLnJlYWRfYnl0ZXMoKSkuaGV4ZGlnZXN0KCksCiAgICAgJ2NlcnRpZmljYXRlX21vZHVsZV9zaGEyNTYnOmhhc2hsaWIuc2hhMjU2KFBhdGgoYy5fX2ZpbGVfXykucmVhZF9ieXRlcygpKS5oZXhkaWdlc3QoKSwKICAgICAnc2NvcGUnOidObyBsb3ctZGVncmVlIHlfYSB6ZXJvOyB0YWlsIG5vbnZhbmlzaGluZyBoYXMgYSBzZXBhcmF0ZSBhbmFseXRpYyBwcm9vZi4nfQpkZXN0PVBhdGgoX19maWxlX18pLnJlc29sdmUoKS5wYXJlbnRzWzNdLydsb2dzL3JlbGF5MDAxL2NvbnRpbnVhdGlvbl8wMTZfc2lnbmVkX3RyYW5zZm9ybS9yYWRpYWxfaGVhZF9jaGVjay5qc29uJwppZiBkZXN0LmV4aXN0cygpOnJhaXNlIEZpbGVFeGlzdHNFcnJvcihkZXN0KQpkZXN0LndyaXRlX3RleHQoanNvbi5kdW1wcyhvdXQsaW5kZW50PTIpKydcbicsZW5jb2Rpbmc9J3V0Zi04JykKcHJpbnQoanNvbi5kdW1wcyh7azp2IGZvciBrLHYgaW4gb3V0Lml0ZW1zKCkgaWYgayE9J3Jvd3MnfSxpbmRlbnQ9MikpCg=="
    },
    {
      "path": "results/relay001/continuation_016_signed_transform/transform_checks.py",
      "kind": "executable_source",
      "packet_source": "signed/source/transform_checks.py",
      "bytes": 4015,
      "sha256": "6811c482f5281afcb57fa08a521fc703dc3719d2a7c8bbdc0a848479d68d7fd8",
      "base64": "IiIiRXhhY3QgY2hlY2tzIG9mIHRoZSBmdWxsIGNvbmp1Z2F0ZSBwcm9kdWN0IGFuZCBOZXd0b24gcmFkaWFsIHRyYW5zZmVyLiIiIgppbXBvcnQgc3lzCnN5cy5kb250X3dyaXRlX2J5dGVjb2RlPVRydWUKZnJvbSBwYXRobGliIGltcG9ydCBQYXRoCmZyb20gZnJhY3Rpb25zIGltcG9ydCBGcmFjdGlvbiBhcyBGCmZyb20gbWF0aCBpbXBvcnQgZmFjdG9yaWFsCmltcG9ydCBqc29uLGhhc2hsaWIKaW1wb3J0IHF1YWRyYXRpY19iYXNlIGFzIHEKCmRlZiBhZGQoYSxiKToKICAgIHo9bGlzdChhKStbRigwKV0qbWF4KDAsbGVuKGIpLWxlbihhKSkKICAgIGZvciBpLHYgaW4gZW51bWVyYXRlKGIpOiB6W2ldKz12CiAgICByZXR1cm4gegpkZWYgbXVsKGEsYik6CiAgICB6PVtGKDApXSoobGVuKGEpK2xlbihiKS0xKQogICAgZm9yIGksdiBpbiBlbnVtZXJhdGUoYSk6CiAgICAgICAgZm9yIGosdyBpbiBlbnVtZXJhdGUoYik6IHpbaStqXSs9dip3CiAgICByZXR1cm4gegpkZWYgZGVyKGEpOiByZXR1cm4gW2kqYVtpXSBmb3IgaSBpbiByYW5nZSgxLGxlbihhKSldCmRlZiBtaW51cyhhKTogcmV0dXJuIFsoLTEpKippKnYgZm9yIGksdiBpbiBlbnVtZXJhdGUoYSldCmRlZiBjb21ibyhjb2VmLGJhc2lzKToKICAgIHo9W0YoMCldKm1heChtYXAobGVuLGJhc2lzKSkKICAgIGZvciB2LHAgaW4gemlwKGNvZWYsYmFzaXMpOgogICAgICAgIGZvciBpLHcgaW4gZW51bWVyYXRlKHApOiB6W2ldKz12KncKICAgIHJldHVybiB6CmRlZiB0cmltKHApOgogICAgcD1saXN0KHApCiAgICB3aGlsZSBsZW4ocCk+MSBhbmQgcFstMV09PTA6cC5wb3AoKQogICAgcmV0dXJuIHAKZGVmIHByb2plY3QocCxiYXNpcyk6CiAgICByZW09bGlzdChwKTsgb3V0PVtGKDApXSoobGVuKHApKzEpCiAgICBmb3IgbiBpbiByYW5nZShsZW4ocCktMSwtMSwtMSk6CiAgICAgICAgdj1yZW1bbl0vYmFzaXNbbisxXVtuXTtvdXRbbisxXT12CiAgICAgICAgZm9yIGssYyBpbiBlbnVtZXJhdGUoYmFzaXNbbisxXSk6cmVtW2tdLT12KmMKICAgIGFzc2VydCBhbGwodj09MCBmb3IgdiBpbiByZW0pCiAgICByZXR1cm4gb3V0CmRlZiBkZChucyxxcyk6CiAgICB2YWxzPVtxc1tuXSBmb3IgbiBpbiBuc10KICAgIHhzPVtuKihuKzEpIGZvciBuIGluIG5zXQogICAgZm9yIGogaW4gcmFuZ2UoMSxsZW4obnMpKToKICAgICAgICB2YWxzPVsodmFsc1tpKzFdLXZhbHNbaV0pLyh4c1tpK2pdLXhzW2ldKSBmb3IgaSBpbiByYW5nZShsZW4odmFscyktMSldCiAgICByZXR1cm4gdmFsc1swXQpkZWYgbmV3dG9uKHAscXMpOgogICAgej1bRigwKV0qbGVuKHApCiAgICBmb3Igbix2IGluIGVudW1lcmF0ZShwKToKICAgICAgICBmb3IgaiBpbiByYW5nZShuLy8yKzEpOgogICAgICAgICAgICBucz1saXN0KHJhbmdlKG4rMSxuLTIqaiwtMikpCiAgICAgICAgICAgIHpbbi0yKmpdKz12KkYoZmFjdG9yaWFsKG4pLGZhY3RvcmlhbChuLTIqaikpKmRkKG5zLHFzKQogICAgcmV0dXJuIHoKCmRlZiBtYWluKCk6CiAgICBOPTEwOyBwcz1xLnBvbHlfYmFzaXMoMipOKzQpCiAgICBzcz1bW2Ficyh2KSBmb3IgdiBpbiBwXSBmb3IgcCBpbiBwc10KICAgIGRlcml2cz1bZGVyKHApIGZvciBwIGluIHNzXQogICAgVT1bRigyKmwrMSxsKzEpIGZvciBsIGluIHJhbmdlKE4rMSldCiAgICBWPVtGKGwqbC0zLGwrMikgZm9yIGwgaW4gcmFuZ2UoTisxKV0KICAgIEREPVtGKDMqbC0yLGwrMykgZm9yIGwgaW4gcmFuZ2UoTisxKV0KICAgIFRUPVtGKGwqKjMtNSxsKzQpIGZvciBsIGluIHJhbmdlKE4rMSldCiAgICBVWzoyXT1WWzoyXT1bRigwKSxGKDApXQogICAgRnUsRnYsRmQsRnQ9W2NvbWJvKHYsc3NbOk4rMV0pIGZvciB2IGluIChVLFYsREQsVFQpXQogICAgZFUsZFY9ZGVyKGRlcihGdSkpLGRlcihkZXIoRnYpKQogICAgdHJhbnNmb3JtZWQ9YWRkKGFkZChtdWwobWludXMoZFYpLEZkKSxtdWwoZFYsbWludXMoRmQpKSksCiAgICAgICAgICAgICAgICAgICAgWy12IGZvciB2IGluIGFkZChtdWwobWludXMoZFUpLEZ0KSxtdWwoZFUsbWludXMoRnQpKSldKQogICAgIyBJbmRlcGVuZGVudGx5IGZvcm0gRSoodClCKHQpLCB0YWtlIDIgSW0sIHRoZW4gcm90YXRlIHQ9aXcgYW5kIGV2ZW5pemUuCiAgICBwaGFzZXM9WyhGKDEpLEYoMCkpLChGKDApLEYoLTEpKSwoRigtMSksRigwKSksKEYoMCksRigxKSldCiAgICBFcj1bRigwKV0qKE4rMSk7RWk9RXIuY29weSgpO0JyPUVyLmNvcHkoKTtCaT1Fci5jb3B5KCkKICAgIGZvciBsIGluIHJhbmdlKE4rMSk6CiAgICAgICAgcHIscGk9cGhhc2VzW2wlNF0KICAgICAgICB4cix4aT1wcipVW2xdLXBpKlZbbF0scHIqVltsXStwaSpVW2xdCiAgICAgICAgYnIsYmk9cHIqRERbbF0tcGkqVFRbbF0scHIqVFRbbF0rcGkqRERbbF0KICAgICAgICBmb3Igayx2IGluIGVudW1lcmF0ZShkZXIoZGVyKHBzW2xdKSkpOkVyW2tdKz14cip2O0VpW2tdKz14aSp2CiAgICAgICAgZm9yIGssdiBpbiBlbnVtZXJhdGUocHNbbF0pOkJyW2tdKz1icip2O0JpW2tdKz1iaSp2CiAgICBhY3R1YWw9YWRkKG11bChFcixCaSksWy12IGZvciB2IGluIG11bChFaSxCcildKQogICAgcm90YXRlZD1bMiooLTEpKiooay8vMikqdiBpZiBrJTI9PTAgZWxzZSBGKDApIGZvciBrLHYgaW4gZW51bWVyYXRlKGFjdHVhbCldCiAgICBhc3NlcnQgdHJpbShyb3RhdGVkKT09dHJpbSh0cmFuc2Zvcm1lZCkKICAgIHRlc3RzPVtdCiAgICBmb3Igc2VsZWN0b3IgaW4gcmFuZ2UoMyk6CiAgICAgICAgcXM9W0YoKGkrMikqKnNlbGVjdG9yLDMqKmkqKGkrMSkpIGZvciBpIGluIHJhbmdlKGxlbihwcykpXQogICAgICAgIGZvciBuIGluIHJhbmdlKDE5KToKICAgICAgICAgICAgcD1bRigwKV0qbitbRigxKV0KICAgICAgICAgICAgc3BlY3RyYWw9cHJvamVjdChwLGRlcml2cykKICAgICAgICAgICAgYmFjaz1jb21ibyhbdipxc1tsXSBmb3IgbCx2IGluIGVudW1lcmF0ZShzcGVjdHJhbCldLGRlcml2c1s6bGVuKHNwZWN0cmFsKV0pCiAgICAgICAgICAgIHJlc3VsdD1uZXd0b24ocCxxcykKICAgICAgICAgICAgYXNzZXJ0IHRyaW0oYmFjayk9PXRyaW0ocmVzdWx0KQogICAgICAgICAgICB0ZXN0cy5hcHBlbmQoW3NlbGVjdG9yLG5dKQogICAgIyBFeHBsaWNpdCBmYWlsdXJlIG9mIHRyZWF0aW5nIHRoZSBzcGVjdHJhbCBwb3dlciBtdWx0aXBsaWVyIGFzIGRpbGF0aW9uLgogICAgYWxwaGE9RigyLDMpO3FzPVthbHBoYSoqKGwrMSkgZm9yIGwgaW4gcmFuZ2UobGVuKHBzKSldCiAgICBleGFtcGxlPW5ld3RvbihbRigwKSxGKDApLEYoMSldLHFzKQogICAgYXNzZXJ0IGV4YW1wbGU9PVsoYWxwaGEqKjQtYWxwaGEqKjIpLzUsRigwKSxhbHBoYSoqNF0KICAgIG91dD17J2tpbmQnOidFWEFDVF9SQVRJT05BTF9JREVOVElUSUVTJywncHJvZHVjdF9kZWdyZWUnOk4sCiAgICAgICAgICdvZGRfcHJvZHVjdF9pZGVudGl0eSc6VHJ1ZSwnbmV3dG9uX2Nhc2VzJzp0ZXN0cywKICAgICAgICAgJ3Bvd2VyX211bHRpcGxpZXJfb25fd19zcXVhcmVkJzpbc3RyKHYpIGZvciB2IGluIGV4YW1wbGVdLAogICAgICAgICAnc2NvcGUnOidQb2x5bm9taWFsIGlkZW50aXR5IGNoZWNrcyBzdXBwb3J0aW5nIGFsbC1kZWdyZWUgcHJvb2ZzOyBub3QgYW4gYWN0dWFsIFFUQUlMIGNlcnRpZmljYXRlLicsCiAgICAgICAgICdzb3VyY2Vfc2hhMjU2JzpoYXNobGliLnNoYTI1NihQYXRoKF9fZmlsZV9fKS5yZWFkX2J5dGVzKCkpLmhleGRpZ2VzdCgpfQogICAgZGVzdD1QYXRoKF9fZmlsZV9fKS5yZXNvbHZlKCkucGFyZW50c1szXS8nbG9ncy9yZWxheTAwMS9jb250aW51YXRpb25fMDE2X3NpZ25lZF90cmFuc2Zvcm0vdHJhbnNmb3JtX2NoZWNrcy5qc29uJwogICAgaWYgZGVzdC5leGlzdHMoKTogcmFpc2UgRmlsZUV4aXN0c0Vycm9yKGRlc3QpCiAgICBkZXN0LndyaXRlX3RleHQoanNvbi5kdW1wcyhvdXQsaW5kZW50PTIpKydcbicsZW5jb2Rpbmc9J3V0Zi04JykKICAgIHByaW50KGpzb24uZHVtcHMob3V0LGluZGVudD0yKSkKaWYgX19uYW1lX189PSdfX21haW5fXyc6bWFpbigpCg=="
    },
    {
      "path": "results/relay001/continuation_016_signed_transform/reduction_checks.py",
      "kind": "executable_source",
      "packet_source": "signed/source/reduction_checks.py",
      "bytes": 2573,
      "sha256": "cc9d1d5467622f2357d79e4bfa67d30853f077c56d356b833f194fc89d6000cb",
      "base64": "IiIiRXhhY3QgcmF0aW9uYWwgY2hlY2sgb2YgY29tcGxldGUgVGF5bG9yIGNlbnRyYWwvb3ZlcmZsb3cgcmVpbmRleGluZy4iIiIKaW1wb3J0IHN5cwpzeXMuZG9udF93cml0ZV9ieXRlY29kZT1UcnVlCmZyb20gcGF0aGxpYiBpbXBvcnQgUGF0aApmcm9tIGZyYWN0aW9ucyBpbXBvcnQgRnJhY3Rpb24gYXMgRgpmcm9tIG1hdGggaW1wb3J0IGZhY3RvcmlhbAppbXBvcnQganNvbixoYXNobGliCmltcG9ydCB0cmFuc2Zvcm1fY2hlY2tzIGFzIHQKTj05O3BzPXQucS5wb2x5X2Jhc2lzKDIqTis0KTtzcz1bW2Ficyh2KSBmb3IgdiBpbiBwXSBmb3IgcCBpbiBwc10KZGVmIHZlY3Rvcl93YWxsKG9mZnNldCk6CiAgICBVPVtGKGwrb2Zmc2V0LGwrMSkgZm9yIGwgaW4gcmFuZ2UoTisxKV0KICAgIFY9W0YobCpsLW9mZnNldCxsKzIpIGZvciBsIGluIHJhbmdlKE4rMSldCiAgICBERD1bRigyKmwtb2Zmc2V0LGwrMykgZm9yIGwgaW4gcmFuZ2UoTisxKV0KICAgIFRUPVtGKGwqKjMrb2Zmc2V0LGwrNCkgZm9yIGwgaW4gcmFuZ2UoTisxKV0KICAgIFVbOjJdPVZbOjJdPVtGKDApLEYoMCldCiAgICByZXR1cm4gW3QuY29tYm8odixzc1s6TisxXSkgZm9yIHYgaW4gKFUsVixERCxUVCldCmRlZiBhdCh2LG4pOnJldHVybiB2W25dIGlmIDA8PW48bGVuKHYpIGVsc2UgRigwKQpkZWYgSih3LG0scSk6CiAgICB1LHYsZCx6PXcKICAgIHJldHVybiBtKihtLTEpKmF0KHYsbSkqYXQoZCxxKS0ocSsyKSoocSsxKSphdCh1LHErMikqYXQoeixtLTIpCmRlZiBzb3VyY2UodyxBKToKICAgIHUsdixkLHo9dzt1Mj10LmRlcih0LmRlcih1KSk7djI9dC5kZXIodC5kZXIodikpCiAgICBwPXQuYWRkKHQuYWRkKHQubXVsKHQubWludXModjIpLGQpLHQubXVsKHYyLHQubWludXMoZCkpKSwKICAgICAgICAgICAgWy14IGZvciB4IGluIHQuYWRkKHQubXVsKHQubWludXModTIpLHopLHQubXVsKHUyLHQubWludXMoeikpKV0pCiAgICByZXR1cm4gW3gvQSBmb3IgeCBpbiBwXQphLGI9dmVjdG9yX3dhbGwoMyksdmVjdG9yX3dhbGwoNyk7QWEsQWI9RigtMiwzKSxGKDUsNykKY2EsY2I9c291cmNlKGEsQWEpLHNvdXJjZShiLEFiKQpxcz1bRigobCszKSoqMiwyKipsKihsKzEpKSBmb3IgbCBpbiByYW5nZShsZW4ocHMpKV0KZGlyZWN0PXQuYWRkKGNiLFstdiBmb3IgdiBpbiB0Lm5ld3RvbihjYSxxcyldKQpyb3dzPVtdCmZvciBuIGluIHJhbmdlKDAsMipOLDIpOgogICAgY2VudHJhbD1vdmVyZmxvdz1GKDApCiAgICBmb3IgbSBpbiByYW5nZSgyLDIqTisyKToKICAgICAgICBhbXA9SihiLG0sbisyLW0pL0FiIGlmIG08PW4rMiBlbHNlIEYoMCkKICAgICAgICBqbWluPW1heCgwLChtLW4tMSkvLzIpCiAgICAgICAgZm9yIGogaW4gcmFuZ2Uoam1pbiwobGVuKGNhKS0xLW4pLy8yKzEpOgogICAgICAgICAgICBub2Rlcz1saXN0KHJhbmdlKG4rMSxuKzIqaisyLDIpKQogICAgICAgICAgICBhbXAtPUYoZmFjdG9yaWFsKG4rMipqKSxmYWN0b3JpYWwobikpKnQuZGQobm9kZXMscXMpKkooYSxtLG4rMipqKzItbSkvQWEKICAgICAgICBpZiBtPD1uKzI6Y2VudHJhbCs9MiooLTEpKiptKmFtcAogICAgICAgIGVsc2U6b3ZlcmZsb3crPTIqKC0xKSoqbSphbXAKICAgIGFzc2VydCBjZW50cmFsK292ZXJmbG93PT1hdChkaXJlY3QsbiksKG4sY2VudHJhbCxvdmVyZmxvdyxhdChkaXJlY3QsbikpCiAgICByb3dzLmFwcGVuZCh7J24nOm4sJ2NlbnRyYWwnOnN0cihjZW50cmFsKSwnb3ZlcmZsb3cnOnN0cihvdmVyZmxvdyksJ2RpcmVjdCc6c3RyKGF0KGRpcmVjdCxuKSl9KQpjb2VmZmljaWVudF9jaGVja3M9MApmb3IgbiBpbiByYW5nZSgxNCk6CiAgICByaXNpbmc9RigxKQogICAgZm9yIHMgaW4gcmFuZ2UoNik6CiAgICAgICAgaWYgczpyaXNpbmcqPUYoMipuKzIqcy0xLDIpCiAgICAgICAgbD1uKzIqcwogICAgICAgIGlmIGw+PWxlbihzcyk6Y29udGludWUKICAgICAgICBhc3NlcnQgc3NbbF1bbl0vc3Nbbl1bbl09PXJpc2luZy9mYWN0b3JpYWwocykKICAgICAgICBjb2VmZmljaWVudF9jaGVja3MrPTEKb3V0PXsna2luZCc6J0VYQUNUX1JBVElPTkFMX0NPTVBMRVRFX1JFRFVDVElPTl9DSEVDSycsJ3Jvd3MnOnJvd3MsCiAgICAgJ2FuZ3VsYXJfY29lZmZpY2llbnRfY2FzZXMnOmNvZWZmaWNpZW50X2NoZWNrcywKICAgICAnc2NvcGUnOidBbGdlYnJhaWMgaWRlbnRpdGllcyBmb3IgYXJiaXRyYXJ5IGZpbml0ZSB2ZWN0b3JzLCBub3QgcGh5c2ljYWwgb3IgUVRBSUwgZXZpZGVuY2UuJywKICAgICAnc291cmNlX3NoYTI1Nic6aGFzaGxpYi5zaGEyNTYoUGF0aChfX2ZpbGVfXykucmVhZF9ieXRlcygpKS5oZXhkaWdlc3QoKX0KZGVzdD1QYXRoKF9fZmlsZV9fKS5yZXNvbHZlKCkucGFyZW50c1szXS8nbG9ncy9yZWxheTAwMS9jb250aW51YXRpb25fMDE2X3NpZ25lZF90cmFuc2Zvcm0vcmVkdWN0aW9uX2NoZWNrcy5qc29uJwppZiBkZXN0LmV4aXN0cygpOnJhaXNlIEZpbGVFeGlzdHNFcnJvcihkZXN0KQpkZXN0LndyaXRlX3RleHQoanNvbi5kdW1wcyhvdXQsaW5kZW50PTIpKydcbicsZW5jb2Rpbmc9J3V0Zi04JykKcHJpbnQoanNvbi5kdW1wcyhvdXQsaW5kZW50PTIpKQo="
    },
    {
      "path": "root_multiplier/continuation_016/root_multiplier_crosscheck/exact_check.py",
      "kind": "executable_source",
      "packet_source": "root_multiplier/source/exact_check.py",
      "bytes": 5604,
      "sha256": "18d43a9d392761c537060022dd81bb4aeea0263c01d715f0d363c9f713e91aa7",
      "base64": "IiIiRXhhY3QgZmluaXRlIGRpYWdub3N0aWNzIGZvciB0aGUgcm9vdCBtdWx0aXBsaWVyIGNhbmRpZGF0ZTsgbm8gZmxvYXRzL21vZGVscy4KCkNvbnN0cnVjdGlvbiBBOiBidWlsZCBMZWdlbmRyZSBwb2x5bm9taWFscyBieSB0aGVpciB0aHJlZS10ZXJtIHJlY3VycmVuY2UsCnJvdGF0ZSBhbmQgZGlmZmVyZW50aWF0ZSB0aGVtLCB0aGVuIHRyaWFuZ3VsYXJseSBkaWFnb25hbGl6ZSBlYWNoIG1vbm9taWFsLgpDb25zdHJ1Y3Rpb24gQjogY29tcHV0ZSBkaXN0aW5jdC1ub2RlIGRpdmlkZWQgZGlmZmVyZW5jZXMgYnkgYmFyeWNlbnRyaWMKTGFncmFuZ2UgaW50ZXJwb2xhdGlvbi4gQ29tcGFyZSBldmVyeSByYXRpb25hbCBtb25vbWlhbCBjb2VmZmljaWVudC4KVGhlIGdlbmVyYWwgaW5maW5pdGUgYXNzZXJ0aW9ucyBhcmUgcHJvdmVkIHNlcGFyYXRlbHkgaW4gTk9URS5tZC4KIiIiCmZyb20gZnJhY3Rpb25zIGltcG9ydCBGcmFjdGlvbiBhcyBGCmZyb20gbWF0aCBpbXBvcnQgZmFjdG9yaWFsCmZyb20gcGF0aGxpYiBpbXBvcnQgUGF0aAppbXBvcnQgcmFuZG9tLGpzb24saGFzaGxpYgoKTUFYPTQwCmRlZiB0cmltKHApOgogd2hpbGUgbGVuKHApPjEgYW5kIG5vdCBwWy0xXTpwLnBvcCgpCiByZXR1cm4gcApkZWYgYWRkKGEsYik6CiBvdXQ9W0YoMCldKm1heChsZW4oYSksbGVuKGIpKQogZm9yIGkseCBpbiBlbnVtZXJhdGUoYSk6b3V0W2ldKz14CiBmb3IgaSx4IGluIGVudW1lcmF0ZShiKTpvdXRbaV0rPXgKIHJldHVybiB0cmltKG91dCkKZGVmIHNjYWxlKGEsYyk6cmV0dXJuIHRyaW0oW3gqYyBmb3IgeCBpbiBhXSkKZGVmIGRlcml2KGEpOnJldHVybiBbRigwKV0gaWYgbGVuKGEpPT0xIGVsc2UgW2kqYVtpXSBmb3IgaSBpbiByYW5nZSgxLGxlbihhKSldClA9W1tGKDEpXSxbRigwKSxGKDEpXV0KZm9yIGwgaW4gcmFuZ2UoMSxNQVgrMSk6UC5hcHBlbmQoc2NhbGUoYWRkKHNjYWxlKFtGKDApXStQW2xdLDIqbCsxKSxzY2FsZShQW2wtMV0sLWwpKSxGKDEsbCsxKSkpClM9W10KZm9yIGwscCBpbiBlbnVtZXJhdGUoUCk6CiByb3RhdGVkPVt4KigoLTEpKiooKGwtbikvLzIpKSBpZiB4IGVsc2UgRigwKSBmb3Igbix4IGluIGVudW1lcmF0ZShwKV0KIGFzc2VydCBhbGwoeD49MCBmb3IgeCBpbiByb3RhdGVkKTtTLmFwcGVuZChkZXJpdihyb3RhdGVkKSkKZGVmIEwocCk6CiBkcD1kZXJpdihwKTtkMj1kZXJpdihkcCkKIHJldHVybiBhZGQoYWRkKGFkZChkMixbRigwKSxGKDApXStkMiksc2NhbGUoW0YoMCldK2RwLDQpKSxzY2FsZShwLDIpKQpmb3IgbCBpbiByYW5nZSgxLE1BWCsyKTphc3NlcnQgTChTW2xdKT09c2NhbGUoU1tsXSxsKihsKzEpKQpkZWYgZGlhZ29uYWxfYmFzaXMobixxKToKIHJlc2lkdWFsPVtGKDApXSpuK1tGKDEpXTtvdXQ9W0YoMCldCiBmb3IgbSBpbiByYW5nZShuLC0xLC0yKToKICBjPXJlc2lkdWFsW21dL1NbbSsxXVttXQogIG91dD1hZGQob3V0LHNjYWxlKFNbbSsxXSxxW20rMV0qYykpCiAgcmVzaWR1YWw9YWRkKHJlc2lkdWFsLHNjYWxlKFNbbSsxXSwtYykpCiAgcmVzaWR1YWwrPShbRigwKV0qKG4rMS1sZW4ocmVzaWR1YWwpKSkKIGFzc2VydCBub3QgYW55KHJlc2lkdWFsKQogcmV0dXJuIHRyaW0ob3V0KQpkZWYgZGQoaW5kaWNlcyxxKToKIG5vZGVzPVtsKihsKzEpIGZvciBsIGluIGluZGljZXNdO2Fucz1GKDApCiBmb3IgaCxsIGluIGVudW1lcmF0ZShpbmRpY2VzKToKICBkZW49MQogIGZvciBrLHggaW4gZW51bWVyYXRlKG5vZGVzKToKICAgaWYgayE9aDpkZW4qPW5vZGVzW2hdLXgKICBhbnMrPXFbbF0vZGVuCiByZXR1cm4gYW5zCmRlZiBuZXd0b24obixxKToKIG91dD1bRigwKV0qKG4rMSkKIGZvciBqIGluIHJhbmdlKG4vLzIrMSk6CiAgaW5kaWNlcz1saXN0KHJhbmdlKG4rMSxuLTIqaiwtMikpO291dFtuLTIqal09RihmYWN0b3JpYWwobiksZmFjdG9yaWFsKG4tMipqKSkqZGQoaW5kaWNlcyxxKQogcmV0dXJuIHRyaW0ob3V0KQpybmc9cmFuZG9tLlJhbmRvbSgyMDI2MDkxMCkKY2FzZXM9eydjb25zdGFudF9vbmUnOntsOkYoMSkgZm9yIGwgaW4gcmFuZ2UoMSxNQVgrMil9LCdjb25zdGFudF96ZXJvJzp7bDpGKDApIGZvciBsIGluIHJhbmdlKDEsTUFYKzIpfSwKICdwYXJpdHknOntsOkYoKC0xKSoqbCkgZm9yIGwgaW4gcmFuZ2UoMSxNQVgrMil9LAogJ3dpdGhpbl9wYXJpdHlfYWx0ZXJuYXRpbmcnOntsOkYoKC0xKSoqKChsLTEpLy8yKSkgZm9yIGwgaW4gcmFuZ2UoMSxNQVgrMil9fQpmb3IgayBpbiByYW5nZSg1KTpjYXNlc1tmJ3JhdGlvbmFsX3trfSddPXtsOkYocm5nLnJhbmRpbnQoLTMxLDMxKSxybmcucmFuZGludCgxLDE5KSkgZm9yIGwgaW4gcmFuZ2UoMSxNQVgrMil9CmZvciBzcGlrZSBpbiAoMSwyLDMsOSwxNyxNQVgrMSk6Y2FzZXNbZidzcGlrZV97c3Bpa2V9J109e2w6RihpbnQobD09c3Bpa2UpKSBmb3IgbCBpbiByYW5nZSgxLE1BWCsyKX0KZGlhZ29uYWxfdGVzdHM9MDtkZF90ZXN0cz0wO25vcm1fdGVybV90ZXN0cz0wCmZvciBuYW1lLHEgaW4gY2FzZXMuaXRlbXMoKToKIE09bWF4KGFicyh6KSBmb3IgeiBpbiBxLnZhbHVlcygpKQogZm9yIG4gaW4gcmFuZ2UoTUFYKzEpOgogIGFjdHVhbD1kaWFnb25hbF9iYXNpcyhuLHEpO3ByZWQ9bmV3dG9uKG4scSk7YXNzZXJ0IGFjdHVhbD09cHJlZCwobmFtZSxuLGFjdHVhbCxwcmVkKTtkaWFnb25hbF90ZXN0cys9MQogIGZvciBqIGluIHJhbmdlKG4vLzIrMSk6CiAgIGQ9ZGQobGlzdChyYW5nZShuKzEsbi0yKmosLTIpKSxxKTthc3NlcnQgYWJzKGQpPD1NL0YoNSoqaipmYWN0b3JpYWwoaikpO2RkX3Rlc3RzKz0xCiAgIGZvciBzaWdtYSBpbiAoRigxLDMpLEYoMSksRigyKSxGKDUpLEYoMjMsMikpOgogICAgIyBPdXRwdXQgd2VpZ2h0ZWQgbW9ub21pYWwgY29udHJpYnV0aW9uIC8gaW5wdXQgbW9ub21pYWwgbm9ybS4KICAgIHJhdGlvPWFicyhkKSpzaWdtYSoqKDIqaikKICAgIGFzc2VydCByYXRpbzw9TSpzaWdtYSoqKDIqaikvRig1KipqKmZhY3RvcmlhbChqKSk7bm9ybV90ZXJtX3Rlc3RzKz0xCmRlZiBkb3VibGVmYWMobik6CiB2PTEKIGZvciBrIGluIHJhbmdlKG4sMCwtMik6dio9awogcmV0dXJuIHYKbGVnZW5kcmVfdGVybXM9MDtub3JtX2NoZWNrcz0wCmZvciBsIGluIHJhbmdlKDEsTUFYKzIpOgogZm9yIHNpZ21hIGluIChGKDEsMyksRigxKSxGKDIpLEYoNSksRigyMywyKSk6CiAgbGVhZGluZz1GKGRvdWJsZWZhYygyKmwtMSkpL3NpZ21hKioobC0xKQogIG5vcm1hbGl6ZWRfbm9ybT1zdW0oYWJzKGMpKmZhY3RvcmlhbChuKS9zaWdtYSoqbiBmb3IgbixjIGluIGVudW1lcmF0ZShTW2xdKSkvbGVhZGluZwogIGV4YWN0X3N1bT1GKDApO21ham9yYW50X3N1bT1GKDApCiAgZm9yIHMgaW4gcmFuZ2UoKGwtMSkvLzIrMSk6CiAgIG49bC0yKnMtMQogICByYXRpbz1hYnMoU1tsXVtuXSkqZmFjdG9yaWFsKG4pL3NpZ21hKipuL2xlYWRpbmcKICAgY2xvc2VkPXNpZ21hKiooMipzKSpGKGZhY3RvcmlhbChsKSpmYWN0b3JpYWwoMipsLTIqcyksZmFjdG9yaWFsKHMpKmZhY3RvcmlhbChsLXMpKmZhY3RvcmlhbCgyKmwpKQogICBwcm9kPXNpZ21hKiooMipzKS9mYWN0b3JpYWwocykKICAgZm9yIHYgaW4gcmFuZ2Uocyk6cHJvZC89MiooMipsLTIqdi0xKQogICBhc3NlcnQgcmF0aW89PWNsb3NlZD09cHJvZAogICBtYWpvcmFudD1zaWdtYSoqKDIqcykvRigyKipzKmZhY3RvcmlhbChzKSk7YXNzZXJ0IHJhdGlvPD1tYWpvcmFudAogICBleGFjdF9zdW0rPXJhdGlvO21ham9yYW50X3N1bSs9bWFqb3JhbnQ7bGVnZW5kcmVfdGVybXMrPTEKICBhc3NlcnQgbm9ybWFsaXplZF9ub3JtPT1leGFjdF9zdW08PW1ham9yYW50X3N1bTtub3JtX2NoZWNrcys9MQogYXNzZXJ0IGRvdWJsZWZhYygyKmwtMSk8PTIqKmwqZmFjdG9yaWFsKGwpCnE9e2w6RigxKSBmb3IgbCBpbiByYW5nZSgxLE1BWCsyKX07cVsxXT1GKC0xKQphc3NlcnQgZGQoWzMsMV0scSk9PUYoMSw1KSBhbmQgbmV3dG9uKDIscSk9PVtGKDIsNSksRigwKSxGKDEpXQpyb290PVBhdGgoX19maWxlX18pLnJlc29sdmUoKS5wYXJlbnQ7Qz1yb290LnBhcmVudDtCPUMucGFyZW50CnBhdGhzPXsnY2FuZGlkYXRlJzpDLydST09UX01VTFRJUExJRVJfQ09OVElOVUlUWV9DQU5ESURBVEUubWQnLCdvcmlnaW5hbF9wcm9ibGVtJzpDLydpbnB1dHMvT1JJR0lOQUxfUFJPQkxFTS5tZCcsCiAnY29tcGxldGVkX2FjdHVhbF9zb3VyY2VfY29udmVudGlvbnMnOkMvJ25hdGl2ZV9hY3R1YWxfc291cmNlL3Jlc2VhcmNoL1BST09GLm1kJ30Kc291cmNlcz17azp7J3BhdGgnOnN0cihwKSwnbGVuZ3RoJzpsZW4ocC5yZWFkX2J5dGVzKCkpLCdzaGEyNTYnOmhhc2hsaWIuc2hhMjU2KHAucmVhZF9ieXRlcygpKS5oZXhkaWdlc3QoKX0gZm9yIGsscCBpbiBwYXRocy5pdGVtcygpfQphc3NlcnQgc291cmNlc1snY2FuZGlkYXRlJ11bJ3NoYTI1NiddPT0nYTNhNDgwZDVmZmE5ZmQ4MmYwOWE3YmMyNGY2YjVmNWJkYjEwOWQxOTE2NWEwYTY1ODZkZDg0OGRkYmViYjk0YycKcmVzdWx0PXsnc3RhdHVzJzonRVhBQ1RfRklOSVRFX0RJQUdOT1NUSUNfQUxMX0FTU0VSVElPTlNfUEFTU0VEX05PVF9OQVRJVkVfVkVSSUZJQ0FUSU9OJywnbWF4X21vbm9taWFsX2RlZ3JlZSc6TUFYLCdiYXNpc19laWdlbnZlY3Rvcl9pZGVudGl0aWVzJzpNQVgrMSwKICdtdWx0aXBsaWVyX2Nhc2VzJzpsZW4oY2FzZXMpLCdkaWFnb25hbGl6YXRpb25fdnNfbmV3dG9uX2NvbXBhcmlzb25zJzpkaWFnb25hbF90ZXN0cywnZXhhY3RfZGl2aWRlZF9kaWZmZXJlbmNlX2JvdW5kcyc6ZGRfdGVzdHMsCiAnZXhhY3Rfb3BlcmF0b3Jfbm9ybV90ZXJtX2JvdW5kcyc6bm9ybV90ZXJtX3Rlc3RzLCdleGFjdF9MZWdlbmRyZV90ZXJtX3JhdGlvcyc6bGVnZW5kcmVfdGVybXMsJ2V4YWN0X0xlZ2VuZHJlX25vcm1fY2hlY2tzJzpub3JtX2NoZWNrcywKICdyYXRpb25hbF9zaWdtYV92YWx1ZXMnOlsnMS8zJywnMScsJzInLCc1JywnMjMvMiddLCdzaGFycF9qMV9leGFtcGxlJzp7J3ExJzonLTEnLCdxMyc6JzEnLCdkaXZpZGVkX2RpZmZlcmVuY2UnOicxLzUnLCdUX3cyX2NvZWZmaWNpZW50cyc6WycyLzUnLCcwJywnMSddfSwKICdzYW1wbGVfcmF0aW9uYWxfY2FzZV92YWx1ZXMnOntzdHIobCk6c3RyKGNhc2VzWydyYXRpb25hbF8wJ11bbF0pIGZvciBsIGluIHJhbmdlKDEsMTApfSwKICdzYW1wbGVfZXhhY3RfVF93OF9jb2VmZmljaWVudHMnOltzdHIodikgZm9yIHYgaW4gbmV3dG9uKDgsY2FzZXNbJ3JhdGlvbmFsXzAnXSldLAogJ3NvdXJjZV9iaW5kaW5ncyc6c291cmNlcywnc2NyaXB0X3NoYTI1Nic6aGFzaGxpYi5zaGEyNTYoUGF0aChfX2ZpbGVfXykucmVhZF9ieXRlcygpKS5oZXhkaWdlc3QoKSwKICdsaW1pdGF0aW9ucyc6J0Zpbml0ZSByYXRpb25hbCB0ZXN0cyBhcmUgZGlhZ25vc3RpY3MuIFRoZSBjb21wbGV0ZSBpbmRlcGVuZGVudCBwcm9vZiBpcyBpbiBOT1RFLm1kLiBObyBuYXRpdmUgdmVyaWZpZXIsIExlYW4sIHNoYXJwIHR5cGUgY29udHJhY3Rpb24sIG5vbmxpbmVhciBsb3dlciBib3VuZCwgUVRBSUwgb3Igb3JpZ2luYWwtb2JzdGFjbGUgY29uY2x1c2lvbiBpcyBjbGFpbWVkLid9CnByaW50KGpzb24uZHVtcHMocmVzdWx0LGluZGVudD0yKSkK"
    },
    {
      "path": "root_multiplier/continuation_016/root_multiplier_crosscheck/decay_check.py",
      "kind": "executable_source",
      "packet_source": "root_multiplier/source/decay_check.py",
      "bytes": 2644,
      "sha256": "63bae6462c8c0ff5e7cbe9586d28f65393a13f8e14fff2f844a824555d397ed3",
      "base64": "IiIiRXhhY3QgZmluaXRlIGRpYWdub3N0aWNzIGZvciB0aGUgc3Vic2VxdWVudCByb290LXByb3Bvc2VkIHR5cGUgZXh0ZW5zaW9uLgpUaGUgYWxsLWRlZ3JlZSBhbmQgZW50aXJlLWZ1bmN0aW9uIHByb29mIGlzIFNlY3Rpb24gNyBvZiBOT1RFLm1kLgoiIiIKZnJvbSBmcmFjdGlvbnMgaW1wb3J0IEZyYWN0aW9uIGFzIEYKZnJvbSBtYXRoIGltcG9ydCBmYWN0b3JpYWwKZnJvbSBwYXRobGliIGltcG9ydCBQYXRoCmltcG9ydCBoYXNobGliLGpzb24KCmRlZiBkZChscyxxKToKIG5vZGVzPVtsKihsKzEpIGZvciBsIGluIGxzXTt2PUYoMCkKIGZvciBoLGwgaW4gZW51bWVyYXRlKGxzKToKICBkPTEKICBmb3Igayx4IGluIGVudW1lcmF0ZShub2Rlcyk6CiAgIGlmIGshPWg6ZCo9bm9kZXNbaF0teAogIHYrPXFbbF0vZAogcmV0dXJuIHYKZGVmIFQobixxKToKIHJldHVybiB7bi0yKmo6RihmYWN0b3JpYWwobiksZmFjdG9yaWFsKG4tMipqKSkqZGQobGlzdChyYW5nZShuKzEsbi0yKmosLTIpKSxxKSBmb3IgaiBpbiByYW5nZShuLy8yKzEpfQpkZWYgY29tcG9zZShuLHEscik6CiB2PXt9CiBmb3IgaCxjIGluIFQobixxKS5pdGVtcygpOgogIGZvciBrLGQgaW4gVChoLHIpLml0ZW1zKCk6dltrXT12LmdldChrLEYoMCkpK2MqZAogcmV0dXJuIHtrOmMgZm9yIGssYyBpbiB2Lml0ZW1zKCkgaWYgY30KbWF4bj0yNDtib3VuZHM9MDtpbnZlcnNlX2JvdW5kcz0wO2NvbXBvc2l0aW9ucz0wCmZvciBhbHBoYSBpbiAoRigxLDMpLEYoMiwzKSxGKDQsNSkpOgogZm9yIG1vZGUgaW4gKCdwb3NpdGl2ZScsJ2FsdGVybmF0aW5nX3dpdGhpbl9wYXJpdHknLCdwZXJpb2RpY19yYXRpb25hbCcpOgogIGFtcGxpdHVkZT17bDooRigxKSBpZiBtb2RlPT0ncG9zaXRpdmUnIGVsc2UgRigoLTEpKiooKGwtMSkvLzIpKSBpZiBtb2RlPT0nYWx0ZXJuYXRpbmdfd2l0aGluX3Bhcml0eScgZWxzZSBGKCgtMSkqKmwqKDErbCU3KSwzKSkgZm9yIGwgaW4gcmFuZ2UoMSxtYXhuKzIpfQogIE09bWF4KGFicyh2KSBmb3IgdiBpbiBhbXBsaXR1ZGUudmFsdWVzKCkpO209bWluKGFicyh2KSBmb3IgdiBpbiBhbXBsaXR1ZGUudmFsdWVzKCkpCiAgcT17bDphbXBsaXR1ZGVbbF0qYWxwaGEqKihsKzEpIGZvciBsIGluIGFtcGxpdHVkZX07cj17bDoxL3FbbF0gZm9yIGwgaW4gcX0KICBmb3IgbiBpbiByYW5nZShtYXhuKzEpOgogICBhc3NlcnQgY29tcG9zZShuLHEscik9PXtuOkYoMSl9O2NvbXBvc2l0aW9ucys9MQogICBmb3IgaiBpbiByYW5nZShuLy8yKzEpOgogICAgaD1uLTIqajtscz1saXN0KHJhbmdlKG4rMSxoLC0yKSk7ZHE9YWJzKGRkKGxzLHEpKTtkcj1hYnMoZGQobHMscikpCiAgICBhc3NlcnQgZHE8PU0qYWxwaGEqKihoKzIpL0YoNSoqaipmYWN0b3JpYWwoaikpO2JvdW5kcys9MQogICAgYXNzZXJ0IGRyPD1hbHBoYSoqKC0obisyKSkvRihtKjUqKmoqZmFjdG9yaWFsKGopKTtpbnZlcnNlX2JvdW5kcys9MQogICAgZm9yIHNpZ21hIGluIChGKDEsMiksRigxKSxGKDUpKToKICAgICBhc3NlcnQgZHEqc2lnbWEqKm4vKGFscGhhKnNpZ21hKSoqaDw9TSphbHBoYSoqMipzaWdtYSoqKDIqaikvRig1KipqKmZhY3RvcmlhbChqKSkKICAgICBhc3NlcnQgZHIqc2lnbWEqKm4vKHNpZ21hL2FscGhhKSoqaDw9YWxwaGEqKigtMikqc2lnbWEqKigyKmopL0YobSphbHBoYSoqKDIqaikqNSoqaipmYWN0b3JpYWwoaikpCmFscGhhPUYoMiwzKTtxPXtsOmFscGhhKioobCsxKSBmb3IgbCBpbiByYW5nZSgxLG1heG4rMil9CnNhbXBsZT1UKDIscSk7YXNzZXJ0IHNhbXBsZT09ezI6YWxwaGEqKjQsMDotYWxwaGEqKjIqKDEtYWxwaGEqKjIpLzV9Cm91dD17J3N0YXR1cyc6J0VYQUNUX0RFQ0FZX0VYVEVOU0lPTl9GSU5JVEVfRElBR05PU1RJQ19QQVNTX05PVF9OQVRJVkVfVkVSSUZJQ0FUSU9OJywnc291cmNlJzonU3Vic2VxdWVudCByb290LXByb3Bvc2VkIGV4dGVuc2lvbjsgU2VjdGlvbiA3IG9mIE5PVEUubWQgaXMgdGhlIGluZGVwZW5kZW50IGdlbmVyYWwgcHJvb2YuJywKICdtYXhfZGVncmVlJzptYXhuLCdhbHBoYV92YWx1ZXMnOlsnMS8zJywnMi8zJywnNC81J10sJ211bHRpcGxpZXJfYW1wbGl0dWRlX3BhdHRlcm5zJzozLAogJ2V4YWN0X2RlY2F5X2RpdmlkZWRfZGlmZmVyZW5jZV9ib3VuZHMnOmJvdW5kcywnZXhhY3RfcmVjaXByb2NhbF9kaXZpZGVkX2RpZmZlcmVuY2VfYm91bmRzJzppbnZlcnNlX2JvdW5kcywKICdleGFjdF9pbnZlcnNlX2NvbXBvc2l0aW9ucyc6Y29tcG9zaXRpb25zLCdleGFjdF9jaGFuZ2VkX1RheWxvcl9ub3JtX3Rlcm1fYm91bmRzJzooYm91bmRzK2ludmVyc2VfYm91bmRzKSozLAogJ3NhbXBsZV9hbHBoYV8yX292ZXJfM19UX3cyJzp7c3RyKGspOnN0cih2KSBmb3Igayx2IGluIHNhbXBsZS5pdGVtcygpfSwKICdzY3JpcHRfc2hhMjU2JzpoYXNobGliLnNoYTI1NihQYXRoKF9fZmlsZV9fKS5yZWFkX2J5dGVzKCkpLmhleGRpZ2VzdCgpLAogJ3Njb3BlJzonRmluaXRlIHRlc3RzIHN1cHBvcnQgZm9ybXVsYSBib29ra2VlcGluZyBvbmx5OyBubyBuYXRpdmUgZnJlc2ggdmVyZGljdCwgbm9ubGluZWFyIG5vbmNhbmNlbGxhdGlvbiwgUVRBSUwgb3Igb3JpZ2luYWwtb2JzdGFjbGUgY29uY2x1c2lvbi4nfQpwcmludChqc29uLmR1bXBzKG91dCxpbmRlbnQ9MikpCg=="
    },
    {
      "path": "root_multiplier/continuation_016/ROOT_MULTIPLIER_CONTINUITY_CANDIDATE.md",
      "kind": "documentary_input",
      "packet_source": "root_multiplier/ROOT_MULTIPLIER_CONTINUITY_CANDIDATE.md",
      "bytes": 4967,
      "sha256": "a3a480d5ffa9fd82f09a7bc24f6b5f5bdb109d19165a0a6586dd848ddbebb94c",
      "base64": "IyBSb290IGNhbmRpZGF0ZTogY29udGludWl0eSBvZiB0aGUgZXhhY3QgZGlhZ29uYWwgbXVsdGlwbGllcgoKU3RhdHVzOiBuZXcgYXV0aG9yIGRlcml2YXRpb24sIE5PVF9GUkVTSF9WRVJJRklFRC4gVGhpcyBvbmx5IGp1c3RpZmllcyBhbgpvcGVyYXRvciByZWZvcm11bGF0aW9uOyBpdCBnaXZlcyBubyBub25saW5lYXIgbG93ZXIgYm91bmQgYW5kIG5vIFFUQUlMIHZlcmRpY3QuCkl0IGlzIGluZGVwZW5kZW50IG9mIGFueSBwcmlvciBzY29wZWQgUEFTUy4gVGhlIG5hdGl2ZSBzaWduZWQtdHJhbnNmb3JtCmxhbmUgc2VwYXJhdGVseSByZWNvcmRlZCBpdHMgb3duIHRyaWFuZ3VsYXIgZm9ybXVsYSBhdDEzOjUxOjE2Ljc0NzQyNFVUQy4KClB1dCBTX2wodyk9aV4oLWwpUF9sKGl3KSwgbD49MSwgYW5kIGxhbWJkYV9sPWwobCsxKS4KVGhlIHBvbHlub21pYWxzIFNfbCcgc2F0aXNmeQpMIFNfbCc9bGFtYmRhX2wgU19sJywgd2hlcmUgTD0oMSt3XjIpZF4yKzR3IGQrMi4KRm9yIGFueSBib3VuZGVkIHJlYWwgb3IgY29tcGxleCBzZXF1ZW5jZSBxX2wsIGRlZmluZSB0aGUgcG9seW5vbWlhbCBvcGVyYXRvcgpUX3EgU19sJz1xX2wgU19sJy4gTGV0IE09c3VwX2wgfHFfbHwuCgpGb3Igbj49MCB0aGUgZXhhY3QgZmluaXRlLWRpbWVuc2lvbmFsIHRyaWFuZ3VsYXIgZnVuY3Rpb25hbC1jYWxjdWx1cyBmb3JtdWxhIGlzCgogICAgVF9xIHdebiA9IHN1bV8oaj0wKV5mbG9vcihuLzIpCiAgICAgICBuIS8obi0yaikhIHFbbGFtYmRhXyhuKzEpLGxhbWJkYV8obi0xKSwuLi4sbGFtYmRhXyhuLTJqKzEpXQogICAgICAgICAgICAgICAgICAgICAgIHdeKG4tMmopLgoKSGVyZSBkaXZpZGVkIGRpZmZlcmVuY2VzIG1lYW4gdGhlIHVuaXF1ZSBwb2x5bm9taWFsIGludGVycG9sYXRpbmcgdGhlIGZpbml0ZQpub2RlIHZhbHVlcyBxX2wsIG5vdCBhbiBhc3N1bWVkIGFuYWx5dGljIGludGVycG9sYXRpb24gb2YgdGhlIGVudGlyZSBzZXF1ZW5jZS4KVG8gcHJvdmUgdGhlIGZvcm11bGEsIHJlc3RyaWN0IEwgdG8gbW9ub21pYWxzIHdebix3XihuLTIpLC4uLiAuIEl0cyBkaWFnb25hbAplbnRyaWVzIGFyZSB0aGUgZGlzdGluY3QgZGlzcGxheWVkIGxhbWJkYSB2YWx1ZXMgYW5kIGl0cyBvbmx5IGFkamFjZW50Cm9mZi1kaWFnb25hbCBlbnRyaWVzIGFyZSBtKG0tMSkuIEFwcGx5aW5nIGFuIGludGVycG9sYXRpbmcgcG9seW5vbWlhbCB0bwp0aGlzIGJpZGlhZ29uYWwgbWF0cml4IGdpdmVzIHRoZSBwYXRoIHByb2R1Y3QgbiEvKG4tMmopISB0aW1lcyB0aGUgbm9kZQpkaXZpZGVkIGRpZmZlcmVuY2UuIFRoZSBtYXRyaXggaWRlbnRpdHkgZm9sbG93cyBmaXJzdCBmb3IgbW9ub21pYWxzIGluIEwKYnkgaW5kdWN0aW9uLCBlcXVpdmFsZW50bHkgdGhlIHJlY3Vyc2l2ZSBkaXZpZGVkLWRpZmZlcmVuY2UgaWRlbnRpdHksIGFuZAp0aGVuIGJ5IGxpbmVhcml0eSBmb3IgdGhlIGludGVycG9sYXRpbmcgcG9seW5vbWlhbC4gSXRzIGVpZ2VudmVjdG9ycyBhcmUKdGhlIGNvcnJlc3BvbmRpbmcgU19sJywgc28gdGhpcyBpcyBleGFjdGx5IFRfcSBvbiB0aGlzIHBvbHlub21pYWwgc3BhY2UuCgpXaXRoaW4gb25lIHBhcml0eSwgY29uc2VjdXRpdmUgbm9kZXMgaGF2ZSBzZXBhcmF0aW9uCmxhbWJkYV8obCsyKS1sYW1iZGFfbD00bCs2Pj0xMC4gSW4gaisxIHN1Y2ggbm9kZXMgdGhlIExhZ3JhbmdlIGZvcm11bGEgZ2l2ZXMKCiAgICB8cVt4XzAsLi4uLHhfal18CiAgICAgICA8PSBNIHN1bV8oaD0wKV5qIDEvKDEwXmogaCEoai1oKSEpCiAgICAgICAgPSBNLyg1XmogaiEpLgoKVGhlcmVmb3JlLCBpZiBmKHcpPXN1bV9uIGFfbiB3Xm4gd2l0aCB8YV9ufDw9QyBzaWdtYV5uL24hLCBzaWdtYT4wLAp0aGVuIHRoZSBjb21wbGV0ZSBkb3VibGUgc2VyaWVzIGRlZmluaW5nIFRfcSBmIGlzIGFic29sdXRlbHkgY29udmVyZ2VudAphbmQgc2F0aXNmaWVzIGZvciBldmVyeSBjb21wbGV4IHcKCiAgICBzdW1fKG4saikgfGFfbnwgbiEvKG4tMmopISB8cVtub2Rlc118IHx3fF4obi0yaikKICAgICAgIDw9IENNIGV4cChzaWdtYSB8d3wrc2lnbWFeMi81KS4KClJlaW5kZXggbj1oKzJqIGFuZCBzdW0gdGhlIHR3byBvcmRpbmFyeSBleHBvbmVudGlhbCBzZXJpZXMgdG8gb2J0YWluIHRoZQpib3VuZC4gVGhlIFdlaWVyc3RyYXNzIHRoZW9yZW0gZ2l2ZXMgYW4gZW50aXJlIHJlc3VsdCBhbmQgdGVybXdpc2UKb3BlcmF0aW9ucyBvbiBjb21wYWN0IHNldHMuIEFueSBlbnRpcmUgZnVuY3Rpb24gb2YgZmluaXRlIGV4cG9uZW50aWFsIHR5cGUKaGFzIHN1Y2ggYSBjb2VmZmljaWVudCBib3VuZCBhZnRlciBjaG9vc2luZyBzaWdtYSBzdHJpY3RseSBsYXJnZXIgdGhhbiBpdHMKdHlwZTogQ2F1Y2h5J3MgZXN0aW1hdGUgb3B0aW1pemVkIGF0IHJhZGl1cyBuL3RhdSBnaXZlcyBhIGZhY3RvciBPKHNxcnQgbikKdGltZXMgdGF1Xm4vbiEsIGFic29yYmVkIGJ5IHNpZ21hXm4vbiEgd2hlbiB0eXBlPHRhdTxzaWdtYS4KClRoaXMgcHJvdmVzIGEgY29udGludW91cyBwb2x5bm9taWFsIGV4dGVuc2lvbiBvZiB0aGUgbXVsdGlwbGllciBvbiBlYWNoCnN1Y2ggY29lZmZpY2llbnQgY2xhc3M7IGl0IGRvZXMgTk9UIGJ5IGl0c2VsZiBpZGVudGlmeSB0aGUgZXh0ZW5zaW9uIHdpdGgKYSBkaWZmZXJlbnQgaW5maW5pdGUgc3BlY3RyYWwgcHJlc2NyaXB0aW9uLiBUaGF0IGlkZW50aWZpY2F0aW9uIHJlcXVpcmVzCnNob3dpbmcgdGhlIGFjdHVhbCBMZWdlbmRyZSBwYXJ0aWFsIHN1bXMgY29udmVyZ2UgaW4gYSBzdWl0YWJsZSBjb2VmZmljaWVudApjbGFzcywgb3IgZGlyZWN0bHkgcHJvdmluZyB0aGUganVzdGlmaWVkIGludGVyY2hhbmdlIG9mIHRoZWlyIGV4YWN0CmNvZWZmaWNpZW50IGV4cGFuc2lvbnMuIFRoZSBhY3R1YWwgZmFjdG9yaWFsIExlZ2VuZHJlIGVzdGltYXRlcyBzaG91bGQKbWFrZSB0aGlzIGNoZWNrIHBvc3NpYmxlLCBidXQgaXQgaXMgbm90IHNpbGVudGx5IGFzc3VtZWQgaGVyZS4KCkZvciB0aGUgYWN0dWFsIFFfbD15X2woYikveV9sKGEpLCBib3VuZGVkbmVzcyBhZGRpdGlvbmFsbHkgbmVlZHMgZXZlcnkKbG93LWRlZ3JlZSBkZW5vbWluYXRvciBkZWZpbmVkOyBNOTZSIGV4cGxpY2l0bHkgaWRlbnRpZmllZCB0aGlzIHByZXJlcXVpc2l0ZQphcyBtaXNzaW5nIGluIGl0cyBzdWJtaXR0ZWQgcHJvb2YsIGFuZCBNOTcgaXMgYWRkaW5nIGl0cyBlbGVtZW50YXJ5Cm5vbnZhbmlzaGluZyBwcm9vZi4gRXZlbiBvbmNlIHRoYXQgaXMgcmVwYWlyZWQsIHRoZSBlc3RpbWF0ZSBhYm92ZSBoYXMKdHlwZSBib3VuZCBzaWdtYSwgbm90IGFscGhhIHNpZ21hLiBUaHVzIGl0IG5laXRoZXIgY29tcHV0ZXMgdGhlIGV4YWN0CnJhZGlhbCB0eXBlIGNvbnRyYWN0aW9uIG5vciBleGNsdWRlcyBjYW5jZWxsYXRpb24gaW4gdGhlIGNvbXBsZXRlIGFjdHVhbAp0d28td2FsbCBtaXNtYXRjaC4gVGhvc2UgYXJlIHRoZSBpbXBvcnRhbnQgcmVtYWluaW5nIHN0ZXBzLgoKIyMgU3Vic2VxdWVudCBjb21wbGV0aW9uIG9mIHRoZSBzcGVjdHJhbCBpZGVudGlmaWNhdGlvbgoKVGhlIHByZWNlZGluZyBvcGVuIGlkZW50aWZpY2F0aW9uIGNhbiBiZSBjaGVja2VkIGZvciB0aGUgYWN0dWFsIGZhY3RvcmlhbApMZWdlbmRyZSBjbGFzcyBhcyBmb2xsb3dzLiBEZWZpbmUgdGhlIFRheWxvciBub3JtCnx8Znx8X3NpZ21hPXN1bV9uIHxhX258IG4hL3NpZ21hXm4uIFRoZSBwb2x5bm9taWFsIGNvZWZmaWNpZW50IGZvcm11bGEgZ2l2ZXMKCiAgICB8fFNfbCd8fF9zaWdtYSA8PSAoMmwtMSkhISBzaWdtYV4oLShsLTEpKSBleHAoc2lnbWFeMi8yKS4KCkluZGVlZCwgcmVsYXRpdmUgdG8gaXRzIGxlYWRpbmctZGVncmVlIGNvbnRyaWJ1dGlvbiwgdGhlIHRlcm0gb2YgZGVncmVlCmwtMnMtMSBjb250cmlidXRlcwoKICAgIHNpZ21hXigycykvcyEgKiBsIS8obC1zKSEgKiAoMmwtMnMpIS8oMmwpIQogICAgICAgPSBzaWdtYV4oMnMpL3MhIHByb2R1Y3RfKHY9MCleKHMtMSkgMS9bMigybC0ydi0xKV0KICAgICAgIDw9IChzaWdtYV4yLzIpXnMvcyEuCgpUaGUgYWxsb3dlZCBpbmRpY2VzIGhhdmUgbC0ycy0xPj0wOyBubyBuZWdhdGl2ZS1kZWdyZWUgZGVyaXZhdGl2ZSB0ZXJtIGlzCmluY2x1ZGVkLiBTdW1taW5nIHByb3ZlcyB0aGUgYm91bmQuIFNpbmNlICgybC0xKSEhIDw9IDJebCBsISwgYWN0dWFsCmNvZWZmaWNpZW50cyB8Z19sfDw9QyBLXmwvbCEgeWllbGQgY29udmVyZ2VuY2Ugb2Ygc3VtX2wgZ19sIFNfbCcgaW4gdGhpcwpub3JtIHdoZW5ldmVyIHNpZ21hPjJLLiBUaGUgc2FtZSBob2xkcyBmb3Igc3VtX2wgcV9sIGdfbCBTX2wnIHNpbmNlIHEgaXMKYm91bmRlZC4gVGhlIHByZXZpb3VzIGFic29sdXRlIFRheWxvciBib3VuZCwgYXBwbGllZCB0byBhbnkgaW5wdXQgd2l0aApUYXlsb3Igbm9ybSBldGEsIHlpZWxkcyBvdXRwdXQgYm91bmRlZCBieSBldGEgTSBleHAoc2lnbWEgfHd8K3NpZ21hXjIvNSkuCkl0IHRoZXJlZm9yZSBzZW5kcyBjb252ZXJnZW5jZSBpbiB0aGUgVGF5bG9yIG5vcm0gdG8gdW5pZm9ybSBjb252ZXJnZW5jZQpvbiBjb21wYWN0IHNldHMuIEFwcGx5aW5nIGl0IHRvIHRoZXNlIExlZ2VuZHJlIHBhcnRpYWwgc3VtcyBwcm92ZXMgdGhhdAppdHMgZW50aXJlIGV4dGVuc2lvbiBlcXVhbHMgdGhlIG9yaWdpbmFsIHNwZWN0cmFsIG11bHRpcGxpZXIgb24gdGhlIGFjdHVhbApmYWN0b3JpYWwgTGVnZW5kcmUgY2xhc3MuIFRoaXMgcmVzb2x2ZXMgdGhlIGVhcmxpZXIgaWRlbnRpZmljYXRpb24gcXVlc3Rpb24Kd2l0aGluIGV4YWN0bHkgdGhhdCBjbGFzcy4gSXQgc3RpbGwgcHJvdmVzIG5vIHNoYXJwIHR5cGUgY29udHJhY3Rpb24gb3IKbm9ubGluZWFyIGNhbmNlbGxhdGlvbiBsb3dlciBib3VuZC4gQWxsIG9mIHRoaXMgcmVtYWlucyBhbiB1bnZlcmlmaWVkCnJvb3QgY2FuZGlkYXRlLCBwZW5kaW5nIGluY2x1c2lvbiBpbiBhIGNvbXBsZXRlIGZyZXNoLWNoZWNrZWQgcHJvb2YgaWYgdXNlZC4="
    },
    {
      "path": "root_multiplier/continuation_016/inputs/ORIGINAL_PROBLEM.md",
      "kind": "documentary_input",
      "packet_source": "ORIGINAL_PROBLEM.md",
      "bytes": 3562,
      "sha256": "a3dce1f6ee5e58e2d8a39dfbe625f27e3612517e48ca055b517552fb403dcce3",
      "base64": "IyBBIGZpeGVkLWluY2lkZW5jZSBpbnZlcnNlIG9ic3RhY2xlIHByb2JsZW0KCkZpeCB0aGUgYWxyZWFkeSBzcGVjaWZpZWQgcmVhbCBudW1iZXIgayA+IDAgYW5kIGRpcmVjdGlvbiBkIGluIFNeMi4gV29yayBpbiBSXjMuCgpBbiBhZG1pc3NpYmxlIG9ic3RhY2xlIGlzIGEgYm91bmRlZCBvcGVuIHNldCBEIHdpdGggQy1pbmZpbml0eSBib3VuZGFyeSBhbmQgY29ubmVjdGVkIGV4dGVyaW9yIEdfRCA9IFJeMyBcIGNsb3N1cmUoRCkuIERvIG5vdCBhc3N1bWUgdGhhdCBEIGl0c2VsZiBvciBpdHMgYm91bmRhcnkgaXMgY29ubmVjdGVkLiBUaGVyZSBpcyBubyBjb252ZXhpdHksIGFuYWx5dGljaXR5LCBzdGFyLXNoYXBlZG5lc3MsIHN5bW1ldHJ5LCBuZXN0aW5nLCBkaWFtZXRlciwgc3BlY3RyYWwtbXVsdGlwbGljaXR5IG9yIGZpbml0ZS1wYXJhbWV0ZXIgcmVzdHJpY3Rpb24uCgpUaGUgaW5jaWRlbnQgZmllbGQgaXMgZXhhY3RseSBwX2QoeCkgPSBleHAoaSBrIHggZG90IGQpLCB3aXRoIGNvZWZmaWNpZW50IG9uZS4gRm9yIGVhY2ggYWRtaXNzaWJsZSBELCBsZXQgVV9EID0gcF9kICsgdV9EXnMgYmUgdGhlIHBoeXNpY2FsIHNvdW5kLXNvZnQgc29sdXRpb246IChEZWx0YSArIGteMil1X0RecyA9IDAgaW4gR19ELCBVX0QgPSAwIG9uIGJvdW5kYXJ5KEQpLCBhbmQgdV9EXnMgc2F0aXNmaWVzIHRoZSBvdXRnb2luZyBTb21tZXJmZWxkIHJhZGlhdGlvbiBjb25kaXRpb24uIFVzZSB0aGUgc2FtZSBmYXItZmllbGQgbm9ybWFsaXphdGlvbiBmb3IgZXZlcnkgb2JzdGFjbGUuIFRoZSBtZWFzdXJlZCBkYXRhIGFyZSB0aGUgZnVsbCBjb21wbGV4IGZ1bmN0aW9uIFVfRF5pbmZpbml0eShoYXRfeDsgZCwgaykgZm9yIGV2ZXJ5IG9ic2VydmF0aW9uIGRpcmVjdGlvbiBoYXRfeCBpbiBTXjIuCgpSZXNvbHZlIGVpdGhlciBvZiB0aGVzZSBleGFjdCBhbHRlcm5hdGl2ZXM6CgpBLiBGb3IgZXZlcnkgYWRtaXNzaWJsZSBEMSxEMiBhdCB0aGVzZSBmaXhlZCBrLGQsIGVxdWFsaXR5IG9mIHRoZWlyIGZ1bGwgY29tcGxleCBmYXItZmllbGQgZnVuY3Rpb25zIGltcGxpZXMgRDEgPSBEMi4KCkIuIENvbnN0cnVjdCB0d28gZGlzdGluY3QgYWRtaXNzaWJsZSBEMSxEMiBmb3IgdGhlc2Ugc2FtZSBmaXhlZCBrLGQgYW5kIHRoaXMgc2FtZSBjb2VmZmljaWVudC1vbmUgcGxhbmUgd2F2ZSB3aXRoIGV4YWN0bHkgaWRlbnRpY2FsIGZ1bGwgY29tcGxleCBmYXIgZmllbGRzLgoKQSByZWFsLWFuYWx5dGljIGNvdW50ZXJleGFtcGxlIGlzIGFjY2VwdGFibGUgYmVjYXVzZSBpdCBiZWxvbmdzIHRvIHRoZSBzdGF0ZWQgc21vb3RoIGNsYXNzLiBBIHRoZW9yZW0gcmVzdHJpY3RlZCB0byBhIHNwZWNpYWwgY2xhc3MgaXMgb25seSBhIHNjb3BlZCByZXN1bHQsIG5vdCBhbHRlcm5hdGl2ZSBBLiBDb29yZGluYXRlIHJvdGF0aW9ucyBvciBzY2FsaW5nIG1heSBiZSBhdXhpbGlhcnkgbm9ybWFsaXphdGlvbnMgb25seSBpZiB0aGVpciBleGFjdCB0cmFuc2Zvcm1hdGlvbiBiYWNrIHRvIHRoZSBmaXhlZCB0YXJnZXQsIGluY2x1ZGluZyBpbmNpZGVudCBhbXBsaXR1ZGUgYW5kIGZhci1maWVsZCBlcXVhbGl0eSwgaXMgcHJvdmVkLgoKTm8gcmVwbGFjZW1lbnQgYnkgYSBkaWZmZXJlbnQgaW5jaWRlbnQgZmllbGQsIHNldmVyYWwgaW5jaWRlbmNlcywgc2V2ZXJhbCBmcmVxdWVuY2llcywgYXJiaXRyYXJ5IGJvdW5kYXJ5IGRhdGEsIG5lYXItZmllbGQgbWVhc3VyZW1lbnRzLCBpbnRlbnNpdHktb25seSBkYXRhLCBhcHByb3hpbWF0ZSBlcXVhbGl0eSwgZmluaXRlLW1vZGUgbWF0Y2hpbmcgb3IgZmxvYXRpbmctcG9pbnQgcmVzaWR1YWwgaXMgYSB0ZXJtaW5hbCBzb2x1dGlvbi4gQXV4aWxpYXJ5IG1vZGVscyBtYXkgYmUgdXNlZCB0byB0ZXN0IGEgbWVjaGFuaXNtIGJ1dCBtdXN0IGJlIGxhYmVsZWQgYXMgYXV4aWxpYXJ5IGFuZCBub3Qgc3Vic3RpdHV0ZWQgZm9yIHRoZSBwaHlzaWNhbCBwcm9ibGVtLgoKIyMgSW5kZXBlbmRlbnQgcmVzZWFyY2ggcHJvdG9jb2wKClVzZSBvbmx5IHRoaXMgbWF0aGVtYXRpY2FsIHByb2JsZW0sIHRoZSBzZXBhcmF0ZWx5IHByb3ZpZGVkIGxhbmUgb2JqZWN0aXZlLCBwdWJsaWMgcHJpbWFyeSBsaXRlcmF0dXJlLCBhbmQgZnJlc2ggd29yayBnZW5lcmF0ZWQgaW4gdGhpcyBsYW5lLiBEbyBub3Qgc2VlayBwcml2YXRlIHByb2plY3QgaGlzdG9yeSBvciBhbm90aGVyIGxhbmUncyBvdXRwdXQuIFlvdSBtYXkgY2l0ZSBzdGFuZGFyZCBtYXRoZW1hdGljYWwgdGhlb3JlbXMgd2l0aCBleGFjdCBzdGF0ZW1lbnRzLCBoeXBvdGhlc2VzIGFuZCBqdXN0aWZpZWQgaW5zdGFudGlhdGlvbjsgeW91IG5lZWQgbm90IHJlY29uc3RydWN0IGVsZW1lbnRhcnkgZm91bmRhdGlvbnMuIFJldHJpZXZhbCBmYWlsdXJlIGlzIG1pc3NpbmcgZXZpZGVuY2UsIG5vdCBwcm9vZiB0aGF0IHRoZSByZWZlcmVuY2VkIHRoZW9yZW0gaXMgZmFsc2UuCgpJZGVudGlmeSB1cCB0byB0aHJlZSBnZW51aW5lbHkgZGlmZmVyZW50IG1lY2hhbmlzbXMsIG5vdCBtZXJlbHkgbmV3IG5hbWVzIGZvciBlcXVpdmFsZW50IGZvcm11bGF0aW9ucy4gU2VsZWN0IG9uZSBhbmQgbWFrZSBhIHN1YnN0YW50aXZlIHByb29mIG9yIGNvdW50ZXJleGFtcGxlIGF0dGVtcHQuIEZvciBpdHMgY3JpdGljYWwgaW1wbGljYXRpb24gSCA9PiBDLCBpbmRlcGVuZGVudGx5IHRyeSB0byBzYXRpc2Z5IEggd2hpbGUgdmlvbGF0aW5nIEMuIE1haW50YWluIGEgY2xlYXIgZGlzdGluY3Rpb24gYmV0d2VlbiBhIHByb3ZlZCBpbnRlcm1lZGlhdGUgbGVtbWEsIGEgY29uamVjdHVyYWwgYnJpZGdlLCBhIGhldXJpc3RpYyBhbmQgYSBudW1lcmljYWwgb2JzZXJ2YXRpb24uCgpBIHN1Y2Nlc3MgbXVzdCBwcm92aWRlIGFuIGVuZC10by1lbmQgZGVwZW5kZW5jeSBjaGFpbiBhbmQgYWxsIG9yaWdpbmFsIGFkbWlzc2liaWxpdHkgY2hlY2tzLiBPdGhlcndpc2UgcmVjb3JkIHRoZSBzdHJvbmdlc3QgZXhhY3QgcmVzdWx0IGFjdHVhbGx5IGp1c3RpZmllZCBhbmQgb25lIGV4cGxpY2l0IGZpcnN0IHVucmVzb2x2ZWQgaW1wbGljYXRpb24uIFNwZWNpZnkgd2hpY2ggdGVybWluYWwgYXNzdW1wdGlvbnMgdGhhdCByZXN1bHQgc3RpbGwgZG9lcyBub3QgYWRkcmVzcy4gRG8gbm90IHJlcGxhY2UgYW4gdW5yZXNvbHZlZCBicmlkZ2UgYnkgYW4gZXh0cmEgYXNzdW1wdGlvbiBhbmQgbGFiZWwgdGhlIHRlcm1pbmFsIHByb2JsZW0gc29sdmVkLgoKUnVuIGEgZnJlc2ggcHJvb2YgdmVyaWZpZXIgb24gdGhlIG5vcm1hbGl6ZWQgc3RhdGVtZW50IGFuZCBhY3R1YWwgcHJvb2YuIEl0cyBvdXRwdXQgaXMgYXV0aG9yLXNpZGUgZXZpZGVuY2UsIG5vdCBmaW5hbCBjZXJ0aWZpY2F0aW9uLiBGcmVlemUgdGhlIHByZS1yZXZlYWwgY2FuZGlkYXRlLCBwdWJsaWMtc291cmNlIGxpc3QsIHJlYWwgdmVyaWZpZXIgb3V0cHV0LCBhbmQgZXhlY3V0aW9uIHByb3ZlbmFuY2UuIE5ldmVyIGZhYnJpY2F0ZSBhIHZlcmlmaWVyIHJ1biwgdGhlb3JlbSBzb3VyY2UsIGludGVydmFsIGNlcnRpZmljYXRlLCBtb2RlbCBpZGVudGl0eSwgb3IgY29tcGxldGVkIGZvcm1hbGl6YXRpb24uCg=="
    },
    {
      "path": "root_multiplier/continuation_016/native_actual_source/research/PROOF.md",
      "kind": "documentary_input",
      "packet_source": "ACTUAL_SOURCE_COMPLETE_PROOF.md",
      "bytes": 24593,
      "sha256": "c213a94074a8c093dc21e8229d01bb2daa114e74a19a9b88906651c4f26c3a50",
      "base64": "IyBUaGUgYWN0dWFsIG1peGVkIHNvdXJjZTogcmVpbmRleGluZywgd2FsbCBjYW5jZWxsYXRpb24sIGFuZCBhIHN1cnZpdmluZyBzdW1tYW5kCgpBdXRob3IgbWF0aGVtYXRpY3MgZm9yIHRoZSByb290J3Mgc2VwYXJhdGUgYXVkaXQuIFJIX01PREU9UkVUSExBU19PTkxZLgpSZXF1aXJlZCBtYXRoZW1hdGljYWwgcm9sZTogZ3B0LTYtYXN0cmEvdWx0cmE7IGVmZmVjdGl2ZSBiYWNrZW5kIFVOVkVSSUZJRUQuCk5vIGhlbHBlciBvciB2ZXJpZmllciB3YXMgY2FsbGVkLiBUaGUgb3JpZ2luYWwgYWx0ZXJuYXRpdmVzIEEgYW5kIEIsIGFuZAp0aGUgYWN0dWFsIFFUQUlMIGNvbmRpdGlvbiwgcmVtYWluIHVucmVzb2x2ZWQuCgpUaGUgbmV3IHJlc3VsdCBpcyBUaGVvcmVtIDcuIEl0IHBlcmZvcm1zIGJvdGggY29uanVnYXRlIGNyb3NzIHRlcm1zIGFuZCB0aGUKdHdvLXJhZGl1cyBzdWJ0cmFjdGlvbiBvbiB0aGUgYWN0dWFsIGhpZ2hlc3QtZGVncmVlIHByb2R1Y3Qgc3VtbWFuZHMuIEl0cwpmaXJzdCBzdXJ2aXZpbmcgY29lZmZpY2llbnQgaXMgcG9zaXRpdmUsIHdpdGggYSB1bmlmb3JtIGVycm9yIGVzdGltYXRlLgpJdCBpcyAqKm5vdCoqIGEgbG93ZXIgYm91bmQgZm9yIHRoZWlyIGFsdGVybmF0aW5nIHN1bS4gTGVtbWEgNCByZXRhaW5zIGFsbApsb3dlciBMZWdlbmRyZSBkZWdyZWVzIGluIGFuIGV4YWN0IGFic29sdXRlbHkgY29udmVyZ2VudCBmb3JtdWxhLgoKIyMgRGVmaW5pdGlvbnMgYW5kIHByZWNpc2UgZGVwZW5kZW5jeSBib3VuZGFyeQoKVXNlIHI9a3x4fCwgdD14IGRvdCBkL3x4fCwgcmhvPXNxcnQoMS10XjIpIGluIHRoZSBmaXhlZCBwaHlzaWNhbCBmcmFtZS4KVGhlbiB0aGUgY29lZmZpY2llbnQtb25lIHBsYW5lIHdhdmUgaXMgcD1leHAoaXJ0KS4gTGV0IGE8YiBiZSB0aGUgZmlyc3QKdHdvIHBvc2l0aXZlIHplcm9zIG9mIGpfMSwgQV9yPWpfMScociksIGFscGhhPWEvYiwgYz1hbHBoYV4yLCBiZXRhPWJeMi9hLAphbmQgZ2FtbWFfcj1iXjIvci4gVGh1cyBBX2E8MDxBX2IuIFRoZXNlIGFyZSBhdXhpbGlhcnkgc3BoZXJlcyBmb3IgdGhlCnNlbGVjdGVkIGZpcnN0IHZhcmlhdGlvbiwgbm90IGEgcGh5c2ljYWwgY291bnRlcmV4YW1wbGUgcGFpci4KClVzZSBQX2woMSk9MSwgQl9sPSgybC0xKSEhLCBhbmQgdGhlIHJhZGlhbCBmdW5jdGlvbnMgZGVmaW5lZCBieQoKICAgIGpfbChyKT1yXmwgc3VtXyh2Pj0wKSAoLXJeMi8yKV52L1t2ISgybCsydisxKSEhXSwKICAgIHlfMD0tY29zKHIpL3IsIHlfMT0tY29zKHIpL3JeMi1zaW4ocikvciwKICAgIHlfKGwrMSk9KDJsKzEpeV9sL3IteV8obC0xKSwgaF9sPWpfbCtpIHlfbC4KClRoZSBhY3R1YWwgc2VsZWN0ZWQgTTAyIGZpZWxkIGlzCgogICAgdT1wK3N1bSBjX2wgaF9sIFBfbCwKICAgIHY9KDEtdF4yKUVfcih0KSwgRV9yKHQpPXN1bV8obD49MikgWF9sKHIpIFBfbCcnKHQpLAogICAgWF9sKHIpPWVfbCBoX2wociksIHhfbD1YX2woYSksIHhfMD14XzE9MC4gICAgICAgICAgICAgICAgICgxKQoKSXQgb2JleXMgdj11KiBhdCBib3RoIHdhbGxzOyBzdGFyIGNvbmp1Z2F0ZXMgVGF5bG9yIGNvZWZmaWNpZW50cy4gRGVmaW5lCgogICAgQl9yKHQpPXZfci11X3IqLAogICAgZ19yL3Jobz0oRV9yKiBCX3ItRV9yIEJfciopLyhpIEFfciksCiAgICBnX3IvcmhvPXN1bV8obD49MSkgZ18ocixsKSBQX2wnLiAgICAgICAgICAgICAgICAgICAgICAgICAoMikKClRoZSBzeW1ib2wgQl9yKHQpIGlzIGEgZnVuY3Rpb247IHRoZSBwcmV2aW91c2x5IGRlZmluZWQgQl9sIGlzIGEgZG91YmxlCmZhY3RvcmlhbC4gRm9yIHI9YSxiIHNldAoKICAgIGlebCBYX2wocik9VV9sKHIpK2kgVl9sKHIpLAogICAgaV5sIFtQX2xdQl9yPURfbChyKStpIFRfbChyKS4gICAgICAgICAgICAgICAgICAgICAgICAgICAgKDMpCgpBbGwgZm91ciBxdWFudGl0aWVzIGluICgzKSBhcmUgcmVhbC4gVGhleSBhcmUgcm90YXRlZCBjb2VmZmljaWVudApjb21wb25lbnRzLCBub3QgdGhlIHBoeXNpY2FsIHRvdGFsIGZpZWxkIFVfRC4gRm9yIGw+PTEyOCBsZXQKCiAgICBRX2w9eV9sKGIpL3lfbChhKSwgZGdhbW1hX2w9Z18oYixsKS1RX2wgZ18oYSxsKS4gICAgICAgICAgICg0KQoKQWxsIE8tZXN0aW1hdGVzIGJlbG93IGFyZSBpbmVxdWFsaXRpZXMgd2l0aCBjb25zdGFudHMgZGVwZW5kaW5nIG9ubHkgb24KYSxiLiBBIHVuaWZvcm0gTyhtXi0yK25eLTEpLCBmb3IgZXhhbXBsZSwgbWVhbnMgYSBzaW5nbGUgY29uc3RhbnQgYm91bmRzCnRoZSByZW1haW5kZXIgZm9yIGV2ZXJ5IHN1ZmZpY2llbnRseSBsYXJnZSBtIGFuZCBuIGluIHRoZSBzdGF0ZWQgcmFuZ2UuCgojIExlbW1hIDA6IHJlY29uc3RydWN0aW9uIG9mIHRoZSBhY3R1YWwgaW5maW5pdGUgaW5wdXQKCiMjIHN0YXRlbWVudAoKVGhlIGZvcmNlZCBNMDIgaW52ZXJzZSBkZWZpbmVzIGEgdW5pcXVlIGJvdW5kZWQgeCB3aXRoIGZhY3RvcmlhbCBkZWNheS4KSXQgYW5kIHRoZSByZWNvbnN0cnVjdGVkIGNfbCBzYXRpc2Z5ICgxKSBhdCBib3RoIHdhbGxzIGluIGV2ZXJ5IGRlZ3JlZS4KV2l0aCBDX3I9YiBhXjIvWzJyXjMoMS1jKV0sIG9uZSBoYXMsIGF0IHI9YSxiLAoKICAgIFVfbChyKT1DX3IgZ2FtbWFfcl4obC0yKS8oMmwtMykhIQogICAgICAgICAgICAgIFsxLSgyYl4yLXJeMikvKDRsKStPKGxeLTIpXS4gICAgICAgICAgICAgICAgICAoNSkKCkZvciB0aGV0YV9qPWpfaihhKS95X2ooYSktal9qKGIpL3lfaihiKSwga2FwcGFfaj1qKGotMSkvWzIoMmorMSldLAoKICAgIFZfKGorMikocik9KGEvcileMiAyIGthcHBhX2ogdGhldGFfaiBVX2oocikvKDEtYykKICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgIFsxK08oal4tMildLCAoNikKICAgIFZfKGwrMikocikvVl9sKHIpPWdhbW1hX3JeMiBiXjQvKDY0bF42KVsxK08obF4tMSldLiAgICAgKDcpCgpJbiBwYXJ0aWN1bGFyIFVfbCBhbmQgVl9sIGFyZSBzdHJpY3RseSBwb3NpdGl2ZSBpbiBldmVyeSBzdWZmaWNpZW50bHkKbGFyZ2UgZGVncmVlLiBUaGUgVl9sIGhhdmUgZmFjdG9yaWFsLWN1YmVkIHVwcGVyIGJvdW5kcy4gRnVydGhlciwKCiAgICBVX2woYik9UV9sIFVfbChhKVsxK08obF4tOCldLAogICAgVl9sKGIpPVFfbCBWX2woYSlbMStPKGxeLTcpXSwKICAgIFFfbD1hbHBoYV4obCsxKVsxKyhiXjItYV4yKS8oNGwpK08obF4tMildLiAgICAgICAgICAgICAgKDgpCgpUaGUgZXhwb25lbnQgOCBpbiB0aGUgZmlyc3QgcmVsYXRpb24gaXMgbWVyZWx5IGEgY29udmVuaWVudCB3ZWFrZW5pbmcgb2YKYSBib3VuZCBzbWFsbGVyIHRoYW4gZXZlcnkgaW52ZXJzZSBwb3dlci4KCiMjIGRlcGVuZGVuY2llcyBhbmQgcHJvb2YKClRoaXMgbGVtbWEgcmVjb25zdHJ1Y3RzIHRoZSBwYXJ0aWN1bGFyIGlucHV0IHVzZWQgaGVyZSBmcm9tIHRoZSBjb21wbGV0ZQpzdGFnZWQgUFJPT0YubWQsIExlbW1hcyAx4oCTMiBhbmQgUHJvcG9zaXRpb25zIDPigJM0LCBhbmQgaXRzIHN0YWdlZApwcmlvcl9QUk9PRi5tZCwgZ2VuZXJpYyBtPTAgaW52ZXJzZS4gTm8gaGlzdG9yaWNhbCB2ZXJpZmljYXRpb24gdmVyZGljdCBpcwphIHByZW1pc2UuIFRoZSBvbmx5IGNvbXB1dGF0aW9uYWwgcHJlbWlzZSBpcyB0aGUgbmV3bHkgcnVuIGludGVnZXIKaW50ZXJ2YWwgY2VydGlmaWNhdGUgaW4gZXZpZGVuY2UvYmxvY2tfMDJfY2VydGlmaWNhdGUuanNvbi4KCkZvciBjb21wbGV0ZW5lc3MsIHB1dCBxX2o9aF9qKGIpL2hfaihhKSwgZGVsdGFfaj1xX2otY29uaihxX2opLApkX2o9Y29uaihxXyhqKzIpKS1jb25qKHFfaiksIGFuZAoKICAgIHBfaj1rYXBwYV9qIGRlbHRhX2ovZF9qLAogICAgdF9qPS0oa2FwcGFfKGorMikrMSlkZWx0YV8oaisyKS9kX2osCiAgICBHX2o9KC1pKV5qW2pfaihiKS1jb25qKHFfailqX2ooYSldLzIsCiAgICBmX2o9KEdfai1HXyhqKzIpKS9kX2ouCgpUaGUgaW5maW5pdGUgcmVjdXJyZW5jZSBpcwoKICAgIC1wXyhsLTIpeF8obC0yKSsoMS10XyhsLTIpK3BfbCl4X2wrdF9sIHhfKGwrMikKICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICA9Zl8obC0yKS1mX2wuICAgICAoOSkKClRvIHNlZSBpdHMgb3JpZ2luLCB0aGUgTGVnZW5kcmUgZXF1YXRpb24gYW5kIGRpZmZlcmVudGlhdGVkIHJlY3VycmVuY2UgZ2l2ZQoKICAgICgxLXReMilQX2wnJz0tbChsLTEpUF9sCiAgICAgICAgICAgICAgICAgICAgICAgKzIgc3VtXyhqPD1sLTIsIHNhbWUgcGFyaXR5KSgyaisxKVBfai4KCkVsaW1pbmF0aW5nIHRoZSB6ZXJvLXNlY3RvciBvdXRnb2luZyBjb2VmZmljaWVudHMgZnJvbSB0aGUgdHdvIHdhbGwKZXF1YXRpb25zIHRoZXJlZm9yZSBnaXZlcwoKICAgIHN1bV8obD49aisyLCBzYW1lIHBhcml0eSkocV9sLWNvbmoocV9qKSl4X2wKICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICA9a2FwcGFfaiBkZWx0YV9qIHhfaitHX2ouCgpUd28gc3VjY2Vzc2l2ZSBzYW1lLXBhcml0eSBkaWZmZXJlbmNlcyBnaXZlICg5KS4gQ29udmVyc2VseSwgaWYKWV9qPXBfanhfait0X2p4XyhqKzIpK2ZfaiwgdGhlbiAoOSkgc2F5cyBZX2otWV8oaisyKT14XyhqKzIpLgpUaGUgZmFjdG9yaWFsIGVzdGltYXRlcyBiZWxvdyBpbXBseSBZX2ogdGVuZHMgdG8gemVybywgc28gc3VtbWF0aW9uCnJlY292ZXJzIHRoZSBnZW51aW5lIHBhcml0eSB0YWlsLCBpbmNsdWRpbmcgaj0wLDEuIFRoZSBlbGltaW5hdGVkIHJlc2lkdWFsCmlzIHRoZW4gY29uc3RhbnQgaW4gZWFjaCBwYXJpdHkgYW5kIGhhcyB6ZXJvIGxpbWl0LiBGaW5hbGx5CgogICAgY29uaihjX2opPVstaihqLTEpeF9qKzIoMmorMSlzdW1fKGw+PWorMixwYXJpdHkpeF9sCiAgICAgICAgICAgICAgICAgLSgyaisxKSgtaSleaiBqX2ooYSldL2NvbmooaF9qKGEpKQoKcmVjb3ZlcnMgYm90aCB3YWxscywgdGhlIGxvdyBkZWdyZWVzIGFuZCB0aGUgcG9sYXIgemVyby4gVGhpcyBwcm92ZXMgdGhhdAp0aGUgcmVjdXJyZW5jZSBoYXMgbm90IHN1YnN0aXR1dGVkIGEgZGlmZmVyZW50IGZvcmNpbmcuCgpIZXJlIGFyZSB0aGUgcXVhbnRpdGF0aXZlIGlucHV0IGVzdGltYXRlcy4gVGhlIGV4YWN0IGZpbml0ZSBIYW5rZWwgZm9ybXVsYQoKICAgIGhfbChyKT0oLWkpXihsKzEpZV4oaXIpL3IKICAgICAgICAgICAgIHN1bV8odj0wKV5sIChsK3YpIS9bdiEobC12KSFdKGkvKDJyKSledgoKZ2l2ZXMgYSBwb3NpdGl2ZSBwb2x5bm9taWFsIGZvciB8aF9sfF4yIHdpdGggdG9wIHRlcm0gQl9sXjIvcl4oMmwrMikuCkNvbXBhcmluZyBpdHMgZGVzY2VuZGluZyBjb2VmZmljaWVudHMsIGFuZCBib3VuZGluZyB0aGUgaiBzZXJpZXMsIGdpdmVzCgogICAgQl9sL3JeKGwrMSk8PXxoX2wocil8PD1CX2wvcl4obCsxKWV4cChyXjIvKGwrMSkpLAogICAgfGpfbChyKXw8PXJebC8oMmwrMSkhISBleHAocl4yL1syKDJsKzMpXSkuCgpGb3Igaj49MTI4IGxldCBlcHNfaj0yKjheKDJqKzEpL1soMmotMSkhISgyaisxKSEhXS4gVGhlc2UgYm91bmRzIGFuZAo0PGE8OS8yLCA3Ny8xMDxiPDggaW1wbHkKCiAgICB8cV8oaisyKS9xX2p8PDMvNCwgfGRfanw+fHFfanwvNCwKICAgIHxwX2p8PD00aiBlcHNfaiwgfHRfanw8PTQoais2KWVwc18oaisyKSwKICAgIGVwc18oaisxKS9lcHNfaj02NC9bKDJqKzEpKDJqKzMpXTwxLzEwMDAuCgpGb3IgdGhlIGZpcnN0IGJvdW5kIHVzZSBhbHBoYV4yIGV4cCgyLzMpPDE4LzI1PDMvNC4gVGhlIGhlYWQgMi4uMTI5IGhhcwpjb2VmZmljaWVudC1sMSBpbnZlcnNlIGJvdW5kIDwxMyBieSB0aGlzIGxhbmUncyBleGFjdCBjZXJ0aWZpY2F0ZTsgZWFjaApyb290IGVuY2xvc3VyZSwgaW50ZXJ2YWwgcGl2b3QgYW5kIHJvdyBib3VuZCBpcyBzdG9yZWQuIEl0IHVzZXMgZW5kcG9pbnRzCmluIGludGVnZXJzIGRpdmlkZWQgYnkgMTBeMTEwLCBvdXR3YXJkIHJvdW5kaW5nIGF0IGV2ZXJ5IG9wZXJhdGlvbiwgYW5kCjE4MSB0cmlnb25vbWV0cmljL0Jlc3NlbCBUYXlsb3IgdGVybXMgd2l0aCBhIHJpZ29yb3VzIHR3aWNlLW5leHQtdGVybQpyZW1haW5kZXIuIFRoZSByb290IGludGVydmFscyBoYXZlIHdpZHRoIDEwXi03MCwgb3Bwb3NpdGUgZW5kcG9pbnQgc2lnbnMKb2Ygc2luKHIpLXIgY29zKHIpLCBhbmQgbGllIG9uIHRoZSBmaXJzdCB0d28gcG9zaXRpdmUgdGFuZ2VudCBicmFuY2hlcy4KVGh1cyB0aGV5IGlzb2xhdGUgZXhhY3RseSB0aGUgZGVzaWduYXRlZCByb290cy4gVGhlIG9wZXJhdG9yIG9idGFpbmVkIGJ5CmFkZGluZyB0aGUgaWRlbnRpdHkgYWZ0ZXIgZGVncmVlIDEyOSBkaWZmZXJzIGZyb20gKDkpIGJ5IG5vcm0gYXQgbW9zdAoxMF41IGVwc18xMjg8MTBeLTEwMCwgYW4gZXhhY3QgcmF0aW9uYWwgaW5lcXVhbGl0eSBhbHNvIHJlY29tcHV0ZWQuClRoZSBjb252ZXJnZW50IGdlb21ldHJpYyBpbnZlcnNlIHNlcmllcyBub3cgcHJvdmVzIGJvdW5kZWQgaW52ZXJ0aWJpbGl0eQpvZiB0aGUgaW5maW5pdGUgb3BlcmF0b3IuIFJlYXJyYW5naW5nICg5KSBtYWtlcyBpdHMgYm91bmRlZCBzb2x1dGlvbgpmYWN0b3JpYWwgc2luY2UgZiBpcyBmYWN0b3JpYWwgYW5kIGVwcyBpcyBzbWFsbGVyIHN0aWxsLgoKVGhlIG5lZWRlZCBzaGFycCByZW1haW5kZXIgYm91bmRzIGNhbiBhbHNvIGJlIGNoZWNrZWQgZGlyZWN0bHkuIFVuaWZvcm1seQphdCByPWEsYiwgdGhlIGogc2VyaWVzIGFuZCB0aGUgcmV2ZXJzZWQgZmluaXRlIEhhbmtlbCBzdW0gZ2l2ZQoKICAgIGpfbD1yXmwvKDJsKzEpISFbMS1yXjIvKDRsKStPKGxeLTIpXSwKICAgIHlfbD0tQl9sL3JeKGwrMSlbMStyXjIvKDRsKStPKGxeLTIpXS4gICAgICAgICAgICAgICAgICAgKDEwKQoKSW4gdGhlIHJldmVyc2VkIHN1bSwgdGhlIGNvZWZmaWNpZW50IG9mICgtaXIpXnMvcyEgaXMKcHJvZF8odjxzKSgxLXYvbCkvKDEtdi8oMmwpKS4gSXRzIGVycm9yIGFmdGVyIDEtcyhzLTEpLyg0bCkgaXMgYm91bmRlZApieSAxMCgxK3MpXjQvbF4yLCBmb3IgMDw9czw9bC4gU3VtbWluZyB0aGUgZXhwb25lbnRpYWwgbW9tZW50cywgYW5kCmJvdW5kaW5nIHRoZSBvbWl0dGVkIHM+bCB0ZXJtcyB0aGUgc2FtZSB3YXksIHByb3ZlcyBhIHVuaWZvcm0gcmVtYWluZGVyLgpSYWRpYWwgZGlmZmVyZW50aWF0aW9uIG11bHRpcGxpZXMgdGhlIG1ham9yYW50IGJ5IGF0IG1vc3Qgcy9hLCBzbyB0aGUKY29ycmVzcG9uZGluZyBkZXJpdmF0aXZlIHJlbWFpbmRlciBpcyBqdXN0aWZpZWQgYXMgd2VsbC4gSW4gcGFydGljdWxhciwKCiAgICB6ZXRhX2wocik9UmUoaF9sJy9oX2wpPS0obCsxKS9yK3IvKDJsKStPKGxeLTIpLAogICAgemV0YV8obCsyKS16ZXRhX2w9LTIvcitPKGxeLTIpLiAgICAgICAgICAgICAgICAgICAgICAgICAoMTEpCgpEZWZpbmUgdGhlIGV4cGxpY2l0IHJlYWwtcmFkaWFsIGNvbXBhcmlzb24gaW4gaGlnaCBkZWdyZWVzIGJ5IHJlcGxhY2luZwpjb25qKHFfaikgaW4gR19qIGFuZCBkX2ogYnkgUV9qOgoKICAgIEcwX2o9KC1pKV5qW2pfaihiKS1RX2ogal9qKGEpXS8yLAogICAgZjBfaj0oRzBfai1HMF8oaisyKSkvKFFfKGorMiktUV9qKSwKICAgIHgwX2w9ZjBfKGwtMiktZjBfbCAobD49MTMwKSwgeDBfbD0wIChsPDEzMCkuCgpUaGUgZXhhY3QgaWRlbnRpdGllcywgd2l0aCBldGE9al9qKGEpL3lfaihhKSwgYXJlCgogICAgcV9qLVFfaj0tUV9qIHRoZXRhX2ovKGV0YStpKSwKICAgIGRlbHRhX2o9MmkgUV9qIHRoZXRhX2ovKDErZXRhXjIpLAogICAgcF9qPS0yaSBrYXBwYV9qIHRoZXRhX2ovKDEtYylbMStPKGpeLTIpXS4KClRoZXkgZ2l2ZSB8Zl9qLWYwX2p8PD1DIHRoZXRhX2p8ZjBfanwuIFN1YnRyYWN0aW5nIHRoZSBjb21wYXJpc29uIGZyb20KKDkpIGZpcnN0IHByb3ZlcyB8eF9sLXgwX2x8PD1DIEtebC8obCEpXjMsIHVzaW5nIHRoZSBib3VuZGVkIHNvbHV0aW9uJ3MKZmFjdG9yaWFsIGJvdW5kLiBUaGUgdW5pcXVlbHkgbGFyZ2VzdCB0ZXJtIGluIHRoaXMgZGlmZmVyZW5jZSBhdCBsPWorMiBpcwpwX2ogeF9qOiB8ZjBfai94MF9qfD1PKGpeLTIpLCB8eDBfKGorMikveDBfanw9TyhqXi0yKSwKdGhldGFfKGorMikvdGhldGFfaj1PKGpeLTQpLCBhbmQgfHRfanw9TyhqIHRoZXRhXyhqKzIpKS4gSGVuY2UKCiAgICB4XyhqKzIpLXgwXyhqKzIpCiAgICAgICAgICAgPS0yaSBrYXBwYV9qIHRoZXRhX2ogeDBfai8oMS1jKVsxK08oal4tMildLiAgICAgKDEyKQoKRXhwYW5kaW5nIGYwIHdpdGggKDEwKSBnaXZlcyAoNSkgYXQgYS4gTXVsdGlwbHlpbmcgYnkgaF9sKHIpL2hfbChhKQpnaXZlcyAoNSkgYXQgci4gUm90YXRpbmcgKDEyKSBnaXZlcyB0aGUgcG9zaXRpdmUgc2lnbiBpbiAoNik7IHRoZSByYXRpbwpvZiB0aGUgcmVhbC1yYWRpYWwgdHJhbnNwb3J0IGluIGRlZ3JlZXMgaisyIGFuZCBqIGlzIChhL3IpXjJbMStPKGpeLTIpXS4KVGhlIGRpZmZlcmVuY2UgYmV0d2VlbiBIYW5rZWwgYW5kIHJlYWwtcmFkaWFsIHRyYW5zcG9ydCBoYXMgcmVsYXRpdmUKc2l6ZSBPKGxeLTcpIGNvbXBhcmVkIHdpdGggdGhlIGNvcnJlY3Rpb24gaW4gKDEyKSwgYnkgdGhlIGV4YWN0IHF1b3RpZW50CmlkZW50aXR5IGFib3ZlLiBUaGlzIHByb3ZlcyAoNikuCgpNb3JlIGV4cGxpY2l0bHksIHdpdGggQ19hPWIvWzJhKDEtYyldLAoKICAgIFZfbChyKT0oYS9yKV4obCsxKSBIX2xbMStPKGxeLTEpXSwKICAgIEhfbD0yIGthcHBhXyhsLTIpIENfYSBiZXRhXihsLTQpYl4oMmwtMykKICAgICAgICAgICAgL1soMS1jKSgybC03KSEhKDJsLTUpISEoMmwtMykhIV0uICAgICAgICAgICAgICgxMykKClRoZSByYXRpbyBpbiAoNykgZm9sbG93cy4gRmluYWxseSByb3RhdGluZyBYX2woYik9cV9sIFhfbChhKSBnaXZlcwpVX2I9UmUocSlVX2EtSW0ocSlWX2EgYW5kIFZfYj1JbShxKVVfYStSZShxKVZfYS4KVXNlIEltKHEpPVEgdGhldGEvKDErZXRhXjIpLCBSZShxKS1RPS1RIHRoZXRhIGV0YS8oMStldGFeMiksIGFuZAp0aGV0YV9sIFVfbC9WX2w9TyhsXi03KSBmcm9tICg2KS4gVGhpcyBwcm92ZXMgKDgpLgoKQWxsIGNvbXBhcmlzb25zIHVzZSBkZW5vbWluYXRvcnMgYm91bmRlZCBhd2F5IGZyb20gemVybyBmb3Igc3VmZmljaWVudGx5CmxhcmdlIGRlZ3JlZTsgdGhlIGRpc3BsYXllZCBleHBvbmVudGlhbCBtYWpvcmFudHMgYW5kIGV4YWN0IGhlYWQgaW52ZXJzZQpnaXZlIHVuaWZvcm0gY29uc3RhbnRzLiBUaGUgbmV3IHJlc3VsdHMgZG8gbm90IGltcG9ydCB0aGUgcHJpb3IgcGFja2V0J3MKZW50aXJlIG9yZGVyL3R5cGUgdGhlb3JlbSwgaGlnaGVyIGpldHMsIG9yIHBlbmRpbmcgYXVkaXQgYWNjZXB0YW5jZS4KCiMgTGVtbWEgMTogdGhlIGV4YWN0IHNpZ25lZCBhbmd1bGFyIGtlcm5lbAoKIyMgc3RhdGVtZW50CgpGb3IgbD49MSwgbT49Miwgbj49MCwgZGVmaW5lCgogICAgSyhsLG0sbik9KDJsKzEpLygybChsKzEpKQogICAgICAgICAgICAgICAgICAgaW50ZWdyYWxfLTFeMSAoMS10XjIpUF9sJyBQX20nJyBQX24gZHQuICgxNCkKClRoZW4gUF9tJydQX249c3VtX2wgSyhsLG0sbilQX2wnLiBUaGUga2VybmVsIHZhbmlzaGVzIHVubGVzcwpsPD1tK24tMSBhbmQgbStuLWwgaXMgb2RkLiBXaXRoIEw9bChsKzEpIGFuZApHKGwsaixuKT0oMS8yKWludGVncmFsXy0xXjEgUF9sIFBfaiBQX24sCgogICAgSyhsLG0sbik9KDJsKzEpLygyTCkKICAgICAgc3VtXyhqPW0tMSxtLTMsLi4uPj0xKSgyaisxKVtMK2ooaisxKS1uKG4rMSldRyhsLGosbikuICgxNSkKCldyaXRpbmcgTF9sPSgybC0xKSEhL2whIGZvciB0aGUgbGVhZGluZyBjb2VmZmljaWVudCBvZiBQX2wsIHRoZSB0b3AgY2FzZSBpcwoKICAgIEsobStuLTEsbSxuKT1tKG0tMSlMX20gTF9uL1sobStuLTEpTF8obStuLTEpXS4gICAgICAgICAgKDE2KQoKSW4gcGFydGljdWxhciwgaWYgbD1tK24tMSwKCiAgICBLKGwsbisyLG0tMikvSyhsLG0sbikKICAgICAgICAgICAgICAgICAgICAgID0oMm4rMSkoMm4rMykvWygybS0xKSgybS0zKV0uICAgICAgICAoMTcpCgojIyBwcm9vZgoKSW50ZWdyYXRpb24gYnkgcGFydHMgYW5kIHRoZSBMZWdlbmRyZSBlcXVhdGlvbiBzaG93IHRoYXQgdGhlIFBfbCcgYXJlCm9ydGhvZ29uYWwgd2l0aCB3ZWlnaHQgMS10XjIgYW5kIG5vcm0gc3F1YXJlZCAybChsKzEpLygybCsxKSwgcHJvdmluZwooMTQpLiBQb2x5bm9taWFsIGRlZ3JlZSBhbmQgcGFyaXR5IHByb3ZlIHRoZSB2YW5pc2hpbmcgY29uZGl0aW9ucy4KRGlmZmVyZW50aWF0ZSBQX20nPXN1bV8oaj1tLTEsbS0zLC4uLj49MCkoMmorMSlQX2ouIEZvciBlYWNoIGogdGhlCnByb2R1Y3QgcnVsZSBmb3IgdGhlIHNlbGYtYWRqb2ludCBMZWdlbmRyZSBkaWZmZXJlbnRpYWwgb3BlcmF0b3IgZ2l2ZXMKCiAgICBpbnRlZ3JhbCAoMS10XjIpUF9sJyBQX2onIFBfbgogICAgICAgPVtsKGwrMSkraihqKzEpLW4obisxKV0gRyhsLGosbikuCgpPbmUgY2FuIG9idGFpbiB0aGlzIGlkZW50aXR5IGJ5IHdyaXRpbmcgdGhlIGVpZ2VudmFsdWUgZXF1YXRpb25zIGZvcgp0aGUgdGhyZWUgZmFjdG9ycywgaW50ZWdyYXRpbmcgYnkgcGFydHMsIGFuZCBhZGRpbmcgdGhlIGwgYW5kIGogZXF1YXRpb25zCm1pbnVzIHRoZSBuIGVxdWF0aW9uLiBFdmVyeSBib3VuZGFyeSB0ZXJtIHZhbmlzaGVzIHRocm91Z2ggMS10XjIuClRoaXMgcHJvdmVzICgxNSkuIEVxdWF0aW5nIGxlYWRpbmcgbW9ub21pYWxzIHByb3ZlcyAoMTYpLiBTaW5jZQpMXyhzKzEpL0xfcz0oMnMrMSkvKHMrMSksICgxNykgZm9sbG93cyBleGFjdGx5LgoKVGhlIGtlcm5lbCBpcyBub3QgcG9zaXRpdmU6IGZvciBuPj0yLAoKICAgIFBfMicnUF9uPTNbUCdfKG4rMSktUCdfKG4tMSldLygybisxKS4gICAgICAgICAgICAgICAgKDE4KQoKVGhlIGxvd2VyLWRlZ3JlZSB0ZXJtIGhhcyB0aGUgc2FtZSBtYWduaXR1ZGUgYXMgdGhlIHVwcGVyIHRlcm0uCgpGb3IgcHVibGljIGdyb3VuZGluZywgTklTVCBETE1GIDM0LjMuMTkgYW5kIDM0LjMuMjEgc3RhdGUsIGZvciBub25uZWdhdGl2ZQppbnRlZ2VyIGRlZ3JlZXMsIFBfaSBQX2o9c3VtX2woMmwrMSlHKGksaixsKVBfbCwgd2l0aCBHIGVxdWFsIHRvIHRoZQpzcXVhcmUgb2YgdGhlIFdpZ25lciAzaiBzeW1ib2wgd2l0aCBhbGwgbWFnbmV0aWMgaW5kaWNlcyB6ZXJvLiBIZXJlCnBhcGVyX2lkPU5JU1QtRExNRi1DaDM0LCB0aGVvcmVtX2lkPTM0LjMuMTkvMzQuMy4yMSwgYXJYaXYgaWQ9bm90IGFwcGxpY2FibGUuClRoZSBleGFjdCBkb3dubG9hZGVkIFRlWCBpcyBpbiB0aGUgbWF0Y2hpbmcgcmVmZXJlbmNlIGZvbGRlci4gT3VyIEcgaXMKZGVmaW5lZCBieSBpdHMgcG9seW5vbWlhbCBpbnRlZ3JhbCwgYW5kICgxNCnigJMoMTcpIHdlcmUgcHJvdmVkIGFib3ZlOwpubyBub3JtYWxpemF0aW9uIG9yIGV4dGVybmFsIHBhY2thZ2UgaXMgbGVmdCBpbXBsaWNpdC4KU291cmNlOiBodHRwczovL2RsbWYubmlzdC5nb3YvMzQuMyNFMTkgYW5kIGh0dHBzOi8vZGxtZi5uaXN0Lmdvdi8zNC4zI0UyMS4KCiMgTGVtbWEgMjogdGhlIGltYWdpbmFyeSBjb21tdXRhdG9yIHdpdGhvdXQgc3VidHJhY3RpdmUgcm91bmRvZmYKCiMjIHN0YXRlbWVudAoKUHV0IHNpZ21hX2w9MS8ocl4yfGhfbHxeMiksIHpldGFfbD1SZShoX2wnL2hfbCkuIEF0IGVpdGhlciB3YWxsLAoKICAgIFRfbj0tMm4obi0xKXNpZ21hX24gVV9uIC0oMm4rMSlqX24gc2lnbWFfbgogICAgICAgICsyKDJuKzEpc3VtXyhqPj1uKzIscGFyaXR5KSgtMSleKChqLW4pLzIpCiAgICAgICAgICAgICBbKHpldGFfai16ZXRhX24pVl9qKyhzaWdtYV9qK3NpZ21hX24pVV9qXS4gICAgKDE5KQoKVGhlIGNvcnJlc3BvbmRpbmcgcmVhbCBjb21wb25lbnQgaXMKCiAgICBEX249Mm4obi0xKXNpZ21hX24gVl9uICsoMm4rMSl5X24gc2lnbWFfbgogICAgICAgICsyKDJuKzEpc3VtXyhqPj1uKzIscGFyaXR5KSgtMSleKChqLW4pLzIpCiAgICAgICAgICAgICBbKHpldGFfai16ZXRhX24pVV9qLShzaWdtYV9qK3NpZ21hX24pVl9qXS4gICAgKDIwKQoKVGhlc2UgYXJlIGFjdHVhbCBpbmZpbml0ZSBpZGVudGl0aWVzLCB3aXRoIGFic29sdXRlbHkgY29udmVyZ2VudCBzdW1zLgoKIyMgcHJvb2YKCkF0IHRoZSB3YWxscyB2PXUqLCBidXQgcmFkaWFsIGRpZmZlcmVudGlhdGlvbiBpcyB0YWtlbiBiZWZvcmUgcmVzdHJpY3Rpb24uCkFwcGx5aW5nIHRoZSBhbmd1bGFyIGlkZW50aXR5IGZyb20gTGVtbWEgMCB0byB2X3IsIGFuZCB1c2luZyBvdXRnb2luZwpEdE4gbXVsdGlwbGllciBsYW1iZGFfbj1oX24nL2hfbiBmb3IgdGhlIG91dGdvaW5nIHBhcnQgb2YgdSwgZ2l2ZXMKCiAgICBbUF9uXUJfcj0tbihuLTEpKGxhbWJkYV9uLWNvbmoobGFtYmRhX24pKVhfbgogICAgICArMigybisxKXN1bV8oaj49bisyLHBhcml0eSkobGFtYmRhX2otY29uaihsYW1iZGFfbikpWF9qCiAgICAgIC1pKDJuKzEpKC1pKV5uL1tyXjIgY29uaihoX24pXS4gICAgICAgICAgICAgICAgICAgICAoMjEpCgpUaGUgbGFzdCB0ZXJtIGZvbGxvd3MgZnJvbSBqX24geV9uJy1qX24nIHlfbj0xL3JeMi4gVGhpcyBXcm9uc2tpYW4KZm9sbG93cyBmcm9tIHRoZSByYWRpYWwgZXF1YXRpb24gYW5kIHRoZSBuPTAgdmFsdWVzLCBwcm9wYWdhdGVkIGJ5IHRoZQpyZWN1cnJlbmNlLiBJdCBhbHNvIGdpdmVzIEltKGxhbWJkYV9uKT1zaWdtYV9uLiBOb3cgcm90YXRlICgyMSkgYnkgaV5uLAp1c2UgaV5uKC1pKV5qPSgtMSleKChqLW4pLzIpLCBhbmQKLWkvY29uaihoX24pPSh5X24taSBqX24pL3xoX258XjIuIFJlYWwgYW5kIGltYWdpbmFyeSBwYXJ0cyBhcmUgZXhhY3RseQooMTkp4oCTKDIwKS4gRmFjdG9yaWFsIGJvdW5kcyBqdXN0aWZ5IHRlcm13aXNlIG9wZXJhdGlvbnMuCgojIExlbW1hIDM6IGRpZmZlcmVudCBpbWFnaW5hcnkgbWVjaGFuaXNtcyBhdCB0aGUgdHdvIHJhZGlpCgojIyBzdGF0ZW1lbnQKClRoZSBhY3R1YWwgY29lZmZpY2llbnRzIHNhdGlzZnkKCiAgICBEX24oYSkvVV9uKGEpPTIgYmV0YV4yLyhhIG4pWzErTyhuXi0xKV0sCiAgICBEX24oYikvVV9uKGIpPS0yYigxLWMpL2MrTyhuXi0xKSwgICAgICAgICAgICAgICAgICAgICAoMjIpCiAgICBUX24oYSkvVl9uKGEpPWJldGFeMiBiXjQvKDhhIG5eNSlbMStPKG5eLTEpXSwKICAgIFRfbihiKS9WX24oYik9LSgxLWMpYl43Lyg4YV4yIG5eNClbMStPKG5eLTEpXS4gICAgICAgICgyMykKClRoZSBmb2xsb3dpbmcgc2hpZnRlZCBmb3JtcywgaW5jbHVkaW5nIHRoZSBzZWNvbmQgdGVybSBhdCBiLCBhcmUgbmVlZGVkCmZvciBjYW5jZWxsYXRpb24gaW4gVGhlb3JlbSA3OgoKICAgIFRfaihhKS9WXyhqKzIpKGEpPThqL2ErTygxKSwKICAgIFRfaihiKS9WXyhqKzIpKGIpCiAgICAgICAgICAgPS0yKDEtYykoMmorMSleMi8oYyBiKSs4ai9iK08oMSkuICAgICAgICAgICAgICAoMjQpCgojIyBwcm9vZgoKSW4gKDE5KSwgdGhlIGo9bisyIGNvbnRyaWJ1dGlvbiBjb250YWluaW5nIFYgaXMKMigybisxKSgyL3IrTyhuXi0yKSlWXyhuKzIpPSg4bi9yK08oMSkpVl8obisyKS4KVGhlIHJlc3Qgb2YgdGhpcyBWIHRhaWwgaXMgYm91bmRlZCBieSBDIG4gVl8obis0KTogdXNlICg3KSByZXBlYXRlZGx5CmFuZCB8emV0YV9qLXpldGFfbnw8PUMoai1uKzEpLiBIZW5jZSBpdHMgcmVsYXRpdmUgZXJyb3IgdGVuZHMgdG8gemVybwphdCBsZWFzdCBhcyBmYXN0IGFzIG5eLTYuIEluICgyMCkgdGhlIGFuYWxvZ291cyBVIHRhaWwgaGFzIGxlYWRpbmcKdGVybSAoOG4vcilVXyhuKzIpLCB3aGljaCBkaXZpZGVkIGJ5IFVfbiBpcyAyIGdhbW1hX3JeMi8ocm4pLgoKQXQgYSwgYWxsIHRlcm1zIGluICgxOSkgY29udGFpbmluZyBzaWdtYSBhcmUgZXhwb25lbnRpYWxseSBzbWFsbGVyIHRoYW4KbiBWXyhuKzIpLiBJbmRlZWQgc2lnbWFfbihhKSBVX24oYSkvVl8obisyKShhKSBpcyBib3VuZGVkIGJ5IGEgZml4ZWQKcG9seW5vbWlhbCB0aW1lcyBhbHBoYV4oMm4pLCBieSAoNiksICgxMCksIGFuZCB0aGUgZm9ybXVsYSBmb3IgdGhldGEuClRoZSBzaWdtYSBwYXJpdHkgdGFpbCBpcyBjb250cm9sbGVkIGJ5IHRoZSBVIHJhdGlvIE8obl4tMikgYW5kIHRoZQpzaWdtYSByYXRpbyBPKG5eLTIpOyB0aGUgcGxhbmUgdGVybSBpcyBzbWFsbGVyIHRvby4gVGhpcyBwcm92ZXMgdGhlCmZpcnN0IGZvcm11bGEgaW4gKDI0KSwgYW5kICg3KSBnaXZlcyB0aGUgZmlyc3QgZm9ybXVsYSBpbiAoMjMpLgpJbiAoMjApIHRoZSBwbGFuZSB0ZXJtIGF0IGEgaGFzIGJhc2UgYTxiZXRhLCBzbyB0aGUgVSB0YWlsIGdpdmVzICgyMikuCgpBdCBiIHRoZSBkaWFnb25hbCByYWRpYXRpb24gdGVybSAtMm4obi0xKXNpZ21hX24gVV9uIGRvbWluYXRlcyB0aGUgVgp0YWlsIGJ5IG9uZSBwb3dlciBvZiBuLiBUaGUgb3RoZXIgc2lnbWEgdGFpbCBpcyBzbWFsbGVyIHRoYW4gdGhpcwpkaWFnb25hbCBieSBPKG5eLTMpOiBzdW0gVV8obisycyk9TyhVX24vbl4yKSwgc2lnbWFfajw9QyBzaWdtYV9uCnRoZXJlLCBhbmQgaXRzIG91dHNpZGUgZmFjdG9yIGlzIE8obikgaW5zdGVhZCBvZiBPKG5eMikuIFRoZSBwbGFuZQp0ZXJtIGlzIGFsc28gc21hbGxlciBieSBPKG5eLTMpLCBzaW5jZSBqX24oYikvVV9uKGIpPU8obl4tMikuCgpGb3IgYSBtb3JlIGFjY3VyYXRlIGxvY2FsIGNvbXBhcmlzb24sICg2KSBnaXZlcwoKICAgIFZfKGorMikoYik9YyoyIGthcHBhX2ogdGhldGFfaiBVX2ooYikvKDEtYylbMStPKGpeLTIpXSwKICAgIHNpZ21hX2ooYikvdGhldGFfaj0oMmorMSkvYlsxK08oal4tMildLiAgICAgICAgICAgICAgICAoMjUpCgpUaGUgc2Vjb25kIHJlbGF0aW9uIGZvbGxvd3MgZnJvbQpqX2ooYil5X2ooYik9LTEvW2IoMmorMSldIFsxK08oal4tMildOyB0aGUgMS9qIGNvcnJlY3Rpb25zIGluICgxMCkKY2FuY2VsLiBUaGUgYSBjb250cmlidXRpb24gdG8gdGhldGEgaXMgZXhwb25lbnRpYWxseSBzbWFsbGVyIGFuZAp8aHxeMi95XjItMSBpcyBzbWFsbGVyIHN0aWxsLiBUaHVzIHRoZSBkaWFnb25hbCB0ZXJtLCBkaXZpZGVkIGJ5ClZfKGorMikoYiksIGlzIC0yKDEtYykoMmorMSleMi8oYyBiKStPKDEpLiBBZGRpbmcgdGhlIFYgdGFpbCBnaXZlcwp0aGUgc2Vjb25kIGZvcm11bGEgaW4gKDI0KS4gRXF1YXRpb25zICg3KSBhbmQgKDI0KSBnaXZlICgyMykuCkZpbmFsbHkgdGhlIGxlYWRpbmcgcmVhbCBwbGFuZSB0ZXJtIGF0IGIgaXMKKDJuKzEpeV9uIHNpZ21hX249LWJeKG4tMSkvKDJuLTMpISFbMStPKG5eLTEpXS4gVGhlIFUgdGFpbCBpcwpzbWFsbGVyIGJ5IDEvbi4gRGl2aXNpb24gYnkgKDUpIGdpdmVzICgyMikuCgpUaGUgZ2VvbWV0cmljIHRhaWwgYm91bmRzIGp1c3QgdXNlZCBob2xkIHVuaWZvcm1seSBiZXlvbmQgb25lIGZpeGVkCmRlZ3JlZS4gSW4gcGFydGljdWxhciAoMjQpJ3MgTygxKSBpcyBhIHVuaWZvcm0gYm91bmRlZCBlcnJvciwgbm90IGEKZm9ybWFsIGNvZWZmaWNpZW50IGV4dHJhY3RlZCBmcm9tIGEgZmluaXRlIGNvbXB1dGF0aW9uLgoKIyBMZW1tYSA0OiBib3RoIGNyb3NzIHRlcm1zIGFuZCBldmVyeSBsb3dlciBhbmd1bGFyIHNoZWxsCgojIyBzdGF0ZW1lbnQKCkZvciBvZGQgbD49MTI5LCBkZWZpbmUsIGZvciBtPj0yLG4+PTAsCgogICAgSF9yKGw7bSxuKT1LKGwsbisyLG0tMikgVV8obisyKShyKVRfKG0tMikocikKICAgICAgICAgICAgICAgICAgICAgICAgIC1LKGwsbSxuKVZfbShyKURfbihyKSwKICAgIE1fbChtLG4pPUhfYihsO20sbikvQV9iLVFfbCBIX2EobDttLG4pL0FfYS4gICAgICAgICAgICAoMjYpCgpUaGUgZXhhY3QgYWN0dWFsIG1pc21hdGNoIGlzCgogICAgZGdhbW1hX2w9MigtMSleKChsKzEpLzIpCiAgICAgIHN1bV8ocz49MCkoLTEpXnMKICAgICAgICBzdW1fKG0rbj1sKzErMnMsIG0+PTIsbj49MCkoLTEpXm0gTV9sKG0sbikuICAgICAgICgyNykKClRoZSBlbnRpcmUgc3VtIGlzIGFic29sdXRlbHkgY29udmVyZ2VudCBiZWZvcmUgc2lnbnMgYXJlIHRha2VuLiBUaHVzCnJlaW5kZXhpbmcgaXQgZG9lcyBub3QgZGlzY2FyZCBhbnkgY3Jvc3MgdGVybSwgbG93IGNvZWZmaWNpZW50IG9yIGxvd2VyCkxlZ2VuZHJlIGRlZ3JlZS4gVGhlIHNoZWxsIHM9MCBpcyBvbmx5IG9uZSBwYXJ0IG9mICgyNykuCgojIyBwcm9vZgoKRnJvbSAoMiksICgzKSwgYW5kIHRoZSByZWFsIGtlcm5lbCwgYSBwcm9kdWN0IGNvbnRyaWJ1dGVzCksobCxtLG4pKGNvbmooWF9tKUJfbi1YX20gY29uaihCX24pKS8oaSBBX3IpLgpXaGVuIGwgaXMgb2RkLCB0aGUgcGFyaXR5IGNvbmRpdGlvbiBmb3JjZXMgbStuIGV2ZW4uIFRoZSBudW1lcmF0b3IgaXMKCiAgICAyaSgtaSleKG0rbikoLTEpXm1bVV9tIFRfbi1WX20gRF9uXS4gICAgICAgICAgICAgICAgICAoMjgpCgpIZW5jZSBib3RoIHRoZSByZWFsLXJlYWwgYW5kIGltYWdpbmFyeS1pbWFnaW5hcnkgcHJvZHVjdHMgdmFuaXNoCmlkZW50aWNhbGx5IGluIG9kZCBvdXRwdXQgZGVncmVlcy4gVGhpcyBpcyBhbiBleGFjdCBwaGFzZS1jb21wb25lbnQKc3RhdGVtZW50IGFuZCBkb2VzIG5vdCByZXBsYWNlIHRoZSBhY3R1YWwgZmllbGQgYnkgeDAuCgpJbiB0aGUgVV9tIFRfbiB0ZXJtIHJlaW5kZXggaXRzIG9yaWdpbmFsIGluZGljZXMgdG8gKG4rMixtLTIpLgpBbiBvcmlnaW5hbCBFIGluZGV4ID49MiBiZWNvbWVzIG4+PTAgYW5kIGFuIG9yaWdpbmFsIEIgaW5kZXggPj0wIGJlY29tZXMKbT49MiwgZXhhY3RseSB0aGUgcmFuZ2Ugb2YgdGhlIG90aGVyIHRlcm0uIFRoZSBwYXJpdHkgZmFjdG9yIGNoYW5nZXMgYnkKYW4gZXZlbiBpbnRlZ2VyLCBzbyBpdCBpcyB1bmNoYW5nZWQuIFRoZXJlIGFyZSBubyBib3VuZGFyeSB0ZXJtcy4KVGhlIGRlZ3JlZSBjb25kaXRpb24gZnJvbSBMZW1tYSAxIHdyaXRlcyBtK249bCsxKzJzLiBFcXVhdGlvbiAoMjgpCnRoZW4geWllbGRzICgyNinigJMoMjcpLgoKRm9yIGZpeGVkIGwsIHRoZSBpbnRlZ3JhbCAoMTQpIGJvdW5kcyB8SyhsLG0sbil8IGJ5IGEgY29uc3RhbnQgZGVwZW5kaW5nCm9uIGwgdGltZXMgYSBwb2x5bm9taWFsIGluIG06IFBfbiBpcyBib3VuZGVkIGJ5IG9uZSBvbiBbLTEsMV0sIGFuZApQX20nJyBoYXMgYSBwb2x5bm9taWFsIGJvdW5kIHRoZXJlLCBvYnRhaW5hYmxlIGJ5IHR3aWNlIGRpZmZlcmVudGlhdGluZwp0aGUgZmluaXRlIGRlcml2YXRpdmUgZXhwYW5zaW9uLiBBbGwgVSxWLEQsVCBoYXZlIGZhY3RvcmlhbCBib3VuZHMuClRoZSBkb3VibGUgc3VtIGlzIHRoZXJlZm9yZSBhYnNvbHV0ZWx5IGNvbnZlcmdlbnQuIFRoaXMgYWxzbyBqdXN0aWZpZXMKZ3JvdXBpbmcgYnkgcyBhbmQgZXhhY3QgcGFzc2FnZSBmcm9tIHBvbHlub21pYWwgcHJvZHVjdHMgdG8gKDI3KS4KCiMgTGVtbWEgNTogYW4gZXF1aXZhbGVudCB2b2x1bWUgaW50ZWdyYWwgYWxyZWFkeSBpbmNsdWRlcyB0aGUgc3VidHJhY3Rpb24KCiMjIHN0YXRlbWVudAoKRXh0ZW5kIHUgYW5kIEUgZnJvbSAoMSkgdGhyb3VnaG91dCBhPD1yPD1iIHVzaW5nIHRoZWlyIGFjdHVhbCByYWRpYWwKc2VyaWVzLCBhbmQgc2V0IFcocix0KT0yIHJobyBJbSh1RSkuIERlZmluZQoKICAgIEY9LXVFKzJ1X3IgRV9yK3JeLTJbMigxLXReMil1X3QgRV90CiAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgKzJ0KHVFX3QtdV90IEUpKzR1RV0sCiAgICAycmhvIEltIEY9c3VtXyhsPj0xKSBTX2wocilyaG8gUF9sJyh0KS4gICAgICAgICAgICAgICAoMjkpCgpMZXQgel9sIHNvbHZlIHRoZSBzY2FsYXIgaG9tb2dlbmVvdXMgcmFkaWFsIGVxdWF0aW9uCnpfbCcnKzJ6X2wnL3IrWzEtbChsKzEpL3JeMl16X2w9MCB3aXRoCgogICAgel9sKGEpPVFfbC8oYV4yIEFfYSksIHpfbChiKT0xLyhiXjIgQV9iKS4gICAgICAgICAgICAgKDMwKQoKRm9yIGw+PTEyOCB0aGUgc29sdXRpb24gZXhpc3RzIHVuaXF1ZWx5IGFuZAoKICAgIGRnYW1tYV9sPWludGVncmFsX2FeYiByXjIgel9sKHIpU19sKHIpZHIuICAgICAgICAgICAgICgzMSkKCiMjIHByb29mCgpPbiB0aGUgd2FsbHMgdT1yaG9eMiBFKiwgc28gVyB2YW5pc2hlcyBhbmQgV19yPUFfciBnX3IgYnkgKDIpLgpGb3IgYW4gYW1wbGl0dWRlIHJob15tIGYodClleHAoaSBtIHBoaSksIHRoZSBzcGhlcmljYWwgTGFwbGFjaWFuIGlzCgogICAgcmhvXm0gZXhwKGkgbSBwaGkpWygxLXReMilmJyctMihtKzEpdCBmJy1tKG0rMSlmXS4KClRoZSBtPTAgZXF1YXRpb24gZm9yIHUsIHRoZSBtPTIgZXF1YXRpb24gZm9yIEUsIGFuZCB0aGUgcHJvZHVjdCBydWxlCnRoZXJlZm9yZSBnaXZlIChEZWx0YSsxKShyaG8gdUUgZXhwKGkgcGhpKSk9cmhvIEYgZXhwKGkgcGhpKSwgd2l0aCBGCmV4YWN0bHkgKDI5KS4gVGh1cyBXX2wsIHRoZSByaG8gUF9sJyBjb2VmZmljaWVudCBvZiBXLCBzb2x2ZXMgdGhlIHJhZGlhbAplcXVhdGlvbiB3aXRoIGZvcmNpbmcgU19sIGFuZCB6ZXJvIHZhbHVlcyBhdCBhLGIuCgpOb252YW5pc2hpbmcgb2YgdGhlIERpcmljaGxldCBkZXRlcm1pbmFudCBmb3IgbD49MiBjYW4gYmUgY2hlY2tlZCB3aXRob3V0CmFzc3VtaW5nIGEgbnVtZXJpY2FsIHNwZWN0cmFsIGdhcC4gVGhlIHBvc2l0aXZlIGZpcnN0IHJhZGlhbCBtb2RlCnIgal8xKHIpLCB1cCB0byBzaWduLCBoYXMgbm8gemVybyBpbiAoYSxiKSBhbmQgdmFuaXNoZXMgYXQgaXRzIGVuZHBvaW50cy4KSW50ZWdyYXRpb24gb2YgaXRzIHNxdWFyZWQgbG9nYXJpdGhtaWMtZGVyaXZhdGl2ZSBmYWN0b3JpemF0aW9uIGdpdmVzCm5vbm5lZ2F0aXZpdHkgb2YgaW50ZWdyYWwgKHxmJ3xeMisoMi9yXjItMSl8ZnxeMikgb24gSF8wXjEoYSxiKS4KUmFpc2luZyAyIHRvIGwobCsxKT4yIGdpdmVzIHN0cmljdCBwb3NpdGl2aXR5IGZvciBub256ZXJvIGYuIEEgemVybwpkZXRlcm1pbmFudCB3b3VsZCBjb250cmFkaWN0IHRoaXMgdXNpbmcgYSByYWRpYWwgRGlyaWNobGV0IHNvbHV0aW9uLgoKSWYgRGVsdGFfbD15X2woYSlqX2woYikteV9sKGIpal9sKGEpLCB0aGUgZXhwbGljaXQgdGVzdCBmdW5jdGlvbiBpcwoKICAgIHpfbChyKT1beV9sKGEpLyhiXjIgQV9iKS1RX2wgeV9sKGIpLyhhXjIgQV9hKV1qX2wocikvRGVsdGFfbAogICAgICAgICAgICtbUV9sIGpfbChiKS8oYV4yIEFfYSktal9sKGEpLyhiXjIgQV9iKV15X2wocikvRGVsdGFfbC4KCk11bHRpcGx5IHRoZSBXX2wgZXF1YXRpb24gYnkgcl4yIHpfbCBhbmQgaW50ZWdyYXRlLiBJdHMgV3JvbnNraWFuCmJvdW5kYXJ5IHRlcm0gaXMgW3JeMih6X2wgV19sJy16X2wnV19sKV1fYV5iLiBTaW5jZSBXX2w9MCBhbmQKV19sJz1BX3IgZ18ocixsKSwgKDMwKSBtYWtlcyB0aGF0IHRlcm0gcHJlY2lzZWx5ICg0KS4gVGhpcyBwcm92ZXMgKDMxKS4KQWxsIGRpZmZlcmVudGlhdGlvbnMgYW5kIHByb2plY3Rpb25zIGFyZSB2YWxpZCBieSBmYWN0b3JpYWwgY29udmVyZ2VuY2UKb24gdGhlIGNvbXBhY3Qgc2hlbGwuIFRoZSBrZXJuZWwgY2hhbmdlcyBzaWduIGJldHdlZW4gaXRzIGVuZHBvaW50cywKc2luY2UgUV9sPjAgYW5kIEFfYTwwPEFfYjsgKDMxKSBpcyBub3QgYSBwb3NpdGl2aXR5IGFyZ3VtZW50LgoKIyBMZW1tYSA2OiB0aGUgcHJvcG9zZWQgc3VibGluZWFyIHNjYWxlIGZvciBhY3R1YWwgdW5zaWduZWQgdG9wIHRlcm1zCgojIyBzdGF0ZW1lbnQKCkZvciBsPW0rbi0xIHB1dCB3X2wobSk9SyhsLG0sbilWX20oYSlVX24oYSkuIEluIHRoZSByZWdpbWUgbSxuLT5pbmZpbml0eSwKCiAgICB3X2wobSsxKS93X2wobSk9Yl4yIG4vKDRtXjMpWzErTyhtXi0xK25eLTEpXS4gICAgICAgICgzMikKCkNvbnNlcXVlbnRseSBpdHMgbG9jYWwgbWF4aW1hbC10ZXJtIHNjYWxlIGluIHdpbmRvd3MgbSBjb21wYXJhYmxlIHRvCmxeKDEvMykgaXMgbX4oYl4yIGwvNCleKDEvMykuIFRoaXMgaXMgYW4gdW5zaWduZWQgc2NhbGUsIG5vdCBhIGNvbXBsZXgKc2FkZGxlIGV4cGFuc2lvbiBvciBhIGxvd2VyIGJvdW5kIGZvciAoMjcpLgoKIyMgcHJvb2YKCkZyb20gKDEzKSwgVl8obSsxKS9WX209Z2FtbWFfYSBiXjIvKDhtXjMpWzErTyhtXi0xKV0uIEZyb20gKDUpLApVXyhuLTEpL1Vfbj0oMm4tMykvZ2FtbWFfYVsxK08obl4tMSldLiBUaGUgZXhhY3QgdG9wIGtlcm5lbCByYXRpbwphcyBtIGluY3JlYXNlcyBieSBvbmUgYW5kIG4gZGVjcmVhc2VzIGJ5IG9uZSBpcwooMm0rMSluL1sobS0xKSgybi0xKV09MStPKG1eLTErbl4tMSkuIFRoaXMgcHJvdmVzICgzMikuCkluIGEgZml4ZWQgd2luZG93IGRlbHRhIGxeKDEvMyk8PW08PUMgbF4oMS8zKSwgKDMyKSB0ZW5kcyB1bmlmb3JtbHkgdG8KYl4yIGwvKDRtXjMpLiBPbiB0aGUgdHdvIHNpZGVzIG9mIGFueSBmaXhlZCByZWxhdGl2ZSBuZWlnaGJvcmhvb2Qgb2YKKGJeMiBsLzQpXigxLzMpLCB0aGUgcmF0aW8gaXMgdW5pZm9ybWx5IGFib3ZlIG9yIGJlbG93IG9uZS4gVGhpcwplc3RhYmxpc2hlcyB0aGUgYXNzZXJ0ZWQgbG9jYWwgc2NhbGUgZm9yIHRoZSBhY3R1YWwgcG9zaXRpdmUgd2VpZ2h0cy4KCiMgVGhlb3JlbSA3OiB0aGUgZmlyc3Qgc3Vydml2aW5nIG1hdGNoZWQgdG9wLXNoZWxsIGFtcGxpdHVkZQoKIyMgc3RhdGVtZW50CgpVc2UgdGhlIGFjdHVhbCBmaWVsZCAoMSksIHRoZSBleGFjdCBrZXJuZWwgKDE0KSwgYW5kIE1fbCBpbiAoMjYpLgpMZXQgbCBiZSBvZGQsIGw9bStuLTEsIHdpdGggbSxuIHRlbmRpbmcgdG8gaW5maW5pdHkgYW5kIG0vbiB0ZW5kaW5nIHRvCnplcm8uIFRoZW4KCiAgICBNX2wobSxuKT1RX2wgSyhsLG0sbilWX20oYSlVX24oYSkKICAgICAgICAgICAgICAgICAgICBbTGFtYmRhL20rTyhtXi0yK25eLTEpXSwgICAgICAgICAgICAgKDMzKQogICAgTGFtYmRhPTJbYi9BX2ItYl40LyhhXjMgQV9hKV0+MC4gICAgICAgICAgICAgICAgICAgICAoMzQpCgpUaGUgTy1ib3VuZCBpbiAoMzMpIGlzIHVuaWZvcm0gZm9yIGFsbCBzdWZmaWNpZW50bHkgbGFyZ2UgbSxuLiBJbgpwYXJ0aWN1bGFyLCBvbiBhbnkgd2luZG93IGRlbHRhIGxeKDEvMyk8PW08PUMgbF4oMS8zKSwgd2l0aCBmaXhlZAowPGRlbHRhPEM8aW5maW5pdHksIHRoZSByZWxhdGl2ZSBlcnJvciBpcyBPKGxeLTEvMykgYW5kIE1fbChtLG4pPjAKZm9yIGV2ZXJ5IHN1ZmZpY2llbnRseSBsYXJnZSBvZGQgbCBhbmQgZXZlcnkgaW50ZWdlciBtIGluIHRoYXQgd2luZG93LgpUaGlzIGluY2x1ZGVzIGJvdGggY29uanVnYXRlIGNyb3NzIHRlcm1zIGFuZCBib3RoIHdhbGwgcmFkaWkuIEl0IGRvZXMKbm90IGFzc2VydCB0aGF0IGRnYW1tYV9sIGhhcyBvbmUgc2lnbiBvciBpcyBub256ZXJvLgoKIyMgcHJvb2YKClVzZSAoMTcpIGFuZCB0aGUgYWRqYWNlbnQtZGVncmVlIHJhdGlvIGZyb20gKDUpLiBJZiB3X3I9SyhsLG0sbilWX20ocilVX24ociksCnRoZW4gdGhlIGZpcnN0IHRlcm0gb2YgSF9yIGRpdmlkZWQgYnkgd19yIGlzIGV4YWN0bHkKCiAgICAoMm4rMSkoMm4rMykvWygybS0xKSgybS0zKV0KICAgICAgICAgICogVV8obisyKShyKS9VX24ocikgKiBUXyhtLTIpKHIpL1ZfbShyKSwKCmFuZAoKICAgIFVfKG4rMikocikvVV9uKHIpCiAgICAgICAgID1nYW1tYV9yXjIvWygybi0xKSgybisxKV1bMStPKG5eLTIpXS4gICAgICAgICAgICAoMzUpCgpBdCBhLCBpbnNlcnQgKDI0KS4gVGhlIHByb2R1Y3QgaXMgMiBiZXRhXjIvKGEgbSkrTyhtXi0yK25eLTEpLgpTdWJ0cmFjdGluZyBEX24oYSkvVV9uKGEpPU8obl4tMSkgZ2l2ZXMKCiAgICBIX2Evd19hPTIgYmV0YV4yLyhhIG0pK08obV4tMituXi0xKS4gICAgICAgICAgICAgICAgICAoMzYpCgpBdCBiIHdyaXRlIGo9bS0yIGluICgyNCkuIEl0cyBzZWNvbmQgZm9ybXVsYSBiZWNvbWVzCgogICAgVF8obS0yKShiKS9WX20oYikKICAgICAgICA9LTIoMS1jKSgybS0zKV4yLyhjIGIpKzhtL2IrTygxKS4gICAgICAgICAgICAgICAgKDM3KQoKTXVsdGlwbHlpbmcgKDM3KSBieSB0aGUga2VybmVsIGFuZCAoMzUpIGdpdmVzCgogICAgLTJiKDEtYykvYyAqICgybiszKS8oMm4tMSkgKiAoMm0tMykvKDJtLTEpCiAgICAgICs4YiBtL1soMm0tMSkoMm0tMyldICogKDJuKzMpLygybi0xKQogICAgICArTyhtXi0yK25eLTEpCiAgICA9LTJiKDEtYykvYyArIDJiLyhjIG0pK08obV4tMituXi0xKS4KClRoZSBjb25zdGFudCB0ZXJtIGNhbmNlbHMgdGhlIHNlY29uZCB0ZXJtIG9mIEhfYiwgYmVjYXVzZQpEX24oYikvVV9uKGIpPS0yYigxLWMpL2MrTyhuXi0xKS4gVGhlcmVmb3JlCgogICAgSF9iL3dfYj0yYi8oYyBtKStPKG1eLTIrbl4tMSkuICAgICAgICAgICAgICAgICAgICAgICAoMzgpCgpUaGlzIGNhbmNlbGxhdGlvbiBvY2N1cnMgdGVybSBieSB0ZXJtIGFmdGVyIHRoZSBleGFjdCB0d28tc3RlcCBzaGlmdDsKbm8gc2FkZGxlIGFwcHJveGltYXRpb24gb3Igb21pc3Npb24gb2YgdGhlIG90aGVyIGNyb3NzIHRlcm0gd2FzIHVzZWQuCgpGaW5hbGx5ICg4KSBnaXZlcwoKICAgIHdfYi8oUV9sIHdfYSk9UV9tIFFfbi9RX2wgWzErTyhtXi03K25eLTgpXQogICAgICAgICAgICAgICAgICAgPWFscGhhXjJbMStPKG1eLTErbl4tMSldLiAgICAgICAgICAgICAoMzkpCgpIZXJlIG0rbj1sKzEsIHNvIHRoZSBsZWFkaW5nIHBvd2VyIGlzIGFscGhhXjIsIG5vdCBvbmUuIFN1YnN0aXR1dGluZwooMzYpLCgzOCksKDM5KSBpbnRvIE1fbD1IX2IvQV9iLVFfbCBIX2EvQV9hIHByb3ZlcyAoMzMpLCBzaW5jZQphbHBoYV4yKjJiL2M9MmIgYW5kIGJldGFeMi9hPWJeNC9hXjMuIFRoZSBjb2VmZmljaWVudCBpcyBzdHJpY3RseQpwb3NpdGl2ZSBiZWNhdXNlIEFfYTwwPEFfYi4gRGl2aWRpbmcgdGhlIGVycm9yIGJ5IExhbWJkYS9tIGdpdmVzCk8obV4tMSttL24pLCB3aGljaCBpcyBPKGxeLTEvMykgb24gdGhlIHN0YXRlZCB3aW5kb3dzLiBQb3NpdGl2aXR5IG9mClFfbCwgdGhlIHRvcCBrZXJuZWwsIFZfbSBhbmQgVV9uIGZvbGxvd3MgZnJvbSBMZW1tYXMgMOKAkzEuCgojIyBTY29wZSBhbmQgdGhlIGZpcnN0IHVuc3VwcG9ydGVkIGltcGxpY2F0aW9uCgpUaGUgc3RhdGVtZW50cyBhYm92ZSBhcmUgYXV0aG9yIGRlcml2YXRpb25zIGFib3V0IHRoZSBhY3R1YWwgaW5maW5pdGUKZmlyc3QgZmllbGQgYW5kIGl0cyBhY3R1YWwgc291cmNlLiBUaGUgZXhhY3Qgc291cmNlIHN0aWxsIGNvbnRhaW5zIHRoZQphbHRlcm5hdGluZyBzdW0gb3ZlciBtIGFuZCBldmVyeSBsb3dlciBzaGVsbCBzPj0xIGluICgyNykuCgpUaGUgZmlyc3Qgb3BlbiBhcnJvdyBpczoKCj4gRXN0YWJsaXNoIGEgbm9uemVybyBsb3dlciBib3VuZCBvbiBhbiB1bmJvdW5kZWQgc2VxdWVuY2Ugb2YgdGhlIGV4YWN0Cj4gb2RkLWRlZ3JlZSBzdW1zICgyNyksIGluY2x1ZGluZyBhbGwgbG93ZXIgc2hlbGxzLCB0aGF0IHZpb2xhdGVzIHRoZQo+IFFUQUlMIHdlaWdodGVkIGVzdGltYXRlICg0MCkgYmVsb3cuCgpUaGUgdW5zdXBwb3J0ZWQgaW1wbGljYXRpb24gd291bGQgYmUgdG8gcGFzcyBmcm9tIHBvc2l0aXZpdHkgb2YgKDMzKSB0bwphIGxvd2VyIGJvdW5kIGZvciAoMjcpLiBJdCBpcyBub3QgbWFkZS4gRm9yIGFuIGV4cGxpY2l0IGRpYWdub3N0aWMgb2YKdGhpcyBsb2dpY2FsIGlzc3VlLCBmb3IgYW55IHg+MCwKCiAgICBzdW1fKG0+PTApKC0xKV5tKG1eMyt4KXhebS8obSEpXjM9MC4KCkluZGVlZCBzaGlmdCB0aGUgbV4zIHRlcm0gYnkgb25lLiBFdmVyeSB1bnNpZ25lZCBhbXBsaXR1ZGUgaXMgcG9zaXRpdmUsCmFuZCBpdCBoYXMgdGhlIHNhbWUgY3ViaWMgbWF4aW1hbC10ZXJtIHNjYWxlLiBUaGlzIGlzIGFuIGF1eGlsaWFyeQpjb3VudGVyZXhhbXBsZSB0byBhbiBpbmZlcmVuY2UsIG5vdCBhIHN1YnN0aXR1dGUgZm9yIHRoZSBwaHlzaWNhbCBzb3VyY2UuCgpGb3IgcmVmZXJlbmNlIHRoZSBleGFjdCBzY2FsYXIgY29lZmZpY2llbnQgaXMKc19sPWRnYW1tYV9sL1tqX2woYiktUV9sIGpfbChhKV0uIElmIFFUQUlMIGhvbGRzLCB0aGVuIGZvciBldmVyeSBOCgogICAgfGRnYW1tYV9sfDw9Q19OIGxeLU4gYV4obCsxKWJebAogICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgL1soMmwtMSkhISgybCsxKSEhXS4gICAgICAoNDApCgpUaGlzIGZvbGxvd3MgZGlyZWN0bHkgZnJvbSByYXBpZGl0eSBvZiBzX2wgaF9sKGEpLCB0aGUgSGFua2VsIGxvd2VyCmJvdW5kLCBhbmQgfGpfbChiKS1RX2wgal9sKGEpfDw9QyBqX2woYikuIEEgbG93ZXIgYm91bmQgZm9yIGEgc2luZ2xlCnN1bW1hbmQgaXMgbm90IGEgdmlvbGF0aW9uIG9mICg0MCkuIE5vIGJvdW5kIG9mIHRoZSByZXF1aXJlZCBraW5kLCBhbmQKbm8gcG9zaXRpdmUgUVRBSUwgd2VpZ2h0ZWQgZXN0aW1hdGUsIGhhcyBiZWVuIGVzdGFibGlzaGVkIGhlcmUuCgpFdmVuIGEgZnV0dXJlIGZhaWx1cmUgb2YgUVRBSUwgd291bGQgZXhjbHVkZSBvbmx5IHRoaXMgc2VsZWN0ZWQgYWZmaW5lCmF1eGlsaWFyeSBjb25zdHJ1Y3Rpb24uIEl0IHdvdWxkIG5laXRoZXIgcHJvdmUgb3JpZ2luYWwgYWx0ZXJuYXRpdmUgQQpub3IgY29uc3RydWN0IGEgY29lZmZpY2llbnQtb25lIHBsYW5lLXdhdmUgcGFpciBmb3IgYWx0ZXJuYXRpdmUgQi4KTm8gbm9uemVyby1wYXJhbWV0ZXIgemVyby13YWxsIGZhbWlseSwgZW5kcG9pbnQgcGFpciwgb3IgdmVyaWZpZWQgcHJvb2YKb2YgdGhlIG9yaWdpbmFsIHByb2JsZW0gaXMgY2xhaW1lZC4gUmVwcm9kdWN0aW9uIGFuZCByYXcgZXZpZGVuY2UgYXJlCnNwZWNpZmllZCBpbiBSRVNVTUUubWQ7IE1FVEhPRC5tZCByZWNvcmRzIGZhaWx1cmVzIGFuZCB0aGUgbmV4dCB0ZXN0Lgo="
    }
  ]
}

```


# Complete accompanying file: decode_reproduction_v3.py

```python
"""Strict binary recovery of the complete M97 V3 sources; never executes them."""
from pathlib import Path,PurePosixPath
import argparse,base64,hashlib,json
EXPECTED={'results/relay001/continuation_016_actual_source/certify_blocks.py': {'bytes': 8670, 'sha256': '417fee98d818877f0c29f28317ec2c8a7371141d87c72cf4ff8c592fd870a5b1', 'kind': 'executable_source'}, 'results/relay001/continuation_016_actual_source/matched_source.py': {'bytes': 6721, 'sha256': '21e0ffa74e38bb83b52cd2bb703f5f778f1352553dd978e5574a7af69783c52e', 'kind': 'executable_source'}, 'results/relay001/continuation_016_actual_source/quadratic_base.py': {'bytes': 9179, 'sha256': '356bdb22c5fe642296754a433d07d9f3fd53338b4316cf41446a7fecad4eb853', 'kind': 'executable_source'}, 'results/relay001/continuation_016_actual_source/algebra_checks.py': {'bytes': 2384, 'sha256': '1bf4432a8264617248d49d5648e0f428e24ea513df7ff676d5cdf55aafbdb354', 'kind': 'executable_source'}, 'results/relay001/continuation_016_signed_transform/certify_blocks.py': {'bytes': 8673, 'sha256': '1e610f184a32b7c0f21cd182fd8f328497c191baa6f9c24cc68e56e9b208ee35', 'kind': 'executable_source'}, 'results/relay001/continuation_016_signed_transform/matched_source.py': {'bytes': 6724, 'sha256': '331e9ac8b35348929201ddbf823c6679b8d93bd995e4697b9b9d989c03adcf64', 'kind': 'executable_source'}, 'results/relay001/continuation_016_signed_transform/quadratic_base.py': {'bytes': 9182, 'sha256': '3fca0829018ee351e4a3636bea9e76d3194be02d445f0a49f55a66135082342a', 'kind': 'executable_source'}, 'results/relay001/continuation_016_signed_transform/algebra_checks.py': {'bytes': 2387, 'sha256': 'b0129564e53a026c9da234cdd8a708203b23ddfc63f06c602ed4dd264a143510', 'kind': 'executable_source'}, 'results/relay001/continuation_016_signed_transform/radial_head_check.py': {'bytes': 1282, 'sha256': 'cb0c9b775cc838263da8c16e697ba326edf0b84e7ce73c93499919988aae4285', 'kind': 'executable_source'}, 'results/relay001/continuation_016_signed_transform/transform_checks.py': {'bytes': 4015, 'sha256': '6811c482f5281afcb57fa08a521fc703dc3719d2a7c8bbdc0a848479d68d7fd8', 'kind': 'executable_source'}, 'results/relay001/continuation_016_signed_transform/reduction_checks.py': {'bytes': 2573, 'sha256': 'cc9d1d5467622f2357d79e4bfa67d30853f077c56d356b833f194fc89d6000cb', 'kind': 'executable_source'}, 'root_multiplier/continuation_016/root_multiplier_crosscheck/exact_check.py': {'bytes': 5604, 'sha256': '18d43a9d392761c537060022dd81bb4aeea0263c01d715f0d363c9f713e91aa7', 'kind': 'executable_source'}, 'root_multiplier/continuation_016/root_multiplier_crosscheck/decay_check.py': {'bytes': 2644, 'sha256': '63bae6462c8c0ff5e7cbe9586d28f65393a13f8e14fff2f844a824555d397ed3', 'kind': 'executable_source'}, 'root_multiplier/continuation_016/ROOT_MULTIPLIER_CONTINUITY_CANDIDATE.md': {'bytes': 4967, 'sha256': 'a3a480d5ffa9fd82f09a7bc24f6b5f5bdb109d19165a0a6586dd848ddbebb94c', 'kind': 'documentary_input'}, 'root_multiplier/continuation_016/inputs/ORIGINAL_PROBLEM.md': {'bytes': 3562, 'sha256': 'a3dce1f6ee5e58e2d8a39dfbe625f27e3612517e48ca055b517552fb403dcce3', 'kind': 'documentary_input'}, 'root_multiplier/continuation_016/native_actual_source/research/PROOF.md': {'bytes': 24593, 'sha256': 'c213a94074a8c093dc21e8229d01bb2daa114e74a19a9b88906651c4f26c3a50', 'kind': 'documentary_input'}}
def unique(pairs):
    out={}
    for k,v in pairs:
        if k in out:raise ValueError('Duplicate JSON key: '+k)
        out[k]=v
    return out
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('--bundle',type=Path,required=True);p.add_argument('--new-root',type=Path,required=True)
a=p.parse_args();v=json.loads(a.bundle.read_bytes().decode('utf-8-sig'),object_pairs_hook=unique)
assert v['format']=='M97_COMPLETE_BINARY_REPRODUCTION_V3'
assert len(v['files'])==len(EXPECTED) and {x['path'] for x in v['files']}==set(EXPECTED)
raws={}
for x in v['files']:
    path=PurePosixPath(x['path']);assert not path.is_absolute() and '..' not in path.parts and ':' not in str(path)
    assert {k:x[k] for k in ('bytes','sha256','kind')}==EXPECTED[x['path']]
    raw=base64.b64decode(x['base64'],validate=True)
    assert base64.b64encode(raw).decode('ascii')==x['base64']
    assert len(raw)==x['bytes'] and hashlib.sha256(raw).hexdigest()==x['sha256']
    raws[x['path']]=raw
root=a.new_root.resolve();assert not root.exists(),'Never reuse or overwrite any original/reproduction root'
root.mkdir(parents=True)
for name,raw in raws.items():
    dest=(root/name).resolve();assert dest.is_relative_to(root)
    dest.parent.mkdir(parents=True,exist_ok=True)
    with dest.open('xb') as f:f.write(raw)
    assert dest.read_bytes()==raw
for lane in ('continuation_016_actual_source','continuation_016_signed_transform'):
    (root/'logs/relay001'/lane).mkdir(parents=True,exist_ok=True)
print(json.dumps({'status':'COMPLETE_BINARY_RECOVERY_ONLY','decoded':[{'path':name,'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()} for name,raw in raws.items()],'source_executed':False,'root':str(root)},indent=2))

```


# Complete accompanying file: COMBINED_COMPUTATIONAL_GROUNDING.md

```text
# New exact cross-lane grounding and complete reproduction map

This new packet includes every complete old M97/002 mathematical dependency
and adds the actual terminal signed-transform proofs and root multiplier
Sections1--7 as NEW AUTHOR statements, not as old-PASS premises. Original
sources and failed M96/M96R submissions remain unchanged. The signed lane
actually terminated outer20750, root677892, exit0, from
2026-09-10T13:46:41.3539516Z to2026-09-10T14:20:42.2180827Z.

There are two separate live-source histories in this combined packet:
the actual-source 8670-byte certificate code and its 125460-byte original
raw output, and the signed-transform 8673-byte certificate code and its
own 125460-byte original raw output. The old actual-source code hashes and
outputs are not silently reassigned to the signed lane. All four copied
signed source modules differ byte-exactly from their archived actual-source
inputs by EXACTLY ONE occurrence of the lane-name string. Their complete
text diffs follow. ASTs match after only that name is restored. Every parsed
M02 value except source_sha256 agrees across these two current lanes, and
both complete actual raw certificates are supplied separately. The new
radial head report retains ALL128 exact interval rows, both radii and all
quotients, the root signs and source/module hashes; the analytical tail
nonvanishing is separately proved. It is not replaced by the new elementary
S3 argument, although both are available to this complete audit.

Important staged-name mapping: signed-transform's reference named
M02_COMPLETE_PROOF.md is the 23238-byte complete generic coupled proof,
SHA4ec547ece586acdea47deccafe3b60599b8668f4eb35208b5780f0ac1f9b2232,
supplied here as dependencies/GENERIC_COUPLED_COMPLETE_PROOF.md. It is NOT
the different 19886-byte older m0-only proof, which is ALSO supplied in full
as dependencies/M02_COMPLETE_PROOF.md with SHA03b9a01eaf1ee0f3d65c785cb70e3f734e37a461715c706847ff32fceeb262fd.
Signed ACTUAL_SOURCE_PROOF is the unchanged24593-byte current proof;
TAIL_PROOF is the unchanged23765-byte tail proof. Their full statement,
proof and used finite premises are all present. Unrelated higher paired
blocks in the generic historical source remain context, not new premises.

FULL_REPRODUCTION_BYTES_V3.json contains complete canonical base64 for all
13 executable sources and the three exact documentary input files needed
by root exact_check.py. Its strict decoder creates a NEW isolated root.
The actual-source and signed-transform modules inhabit different sibling
results/relay001 directories, with separate matching logs destinations.
Root checks inhabit root_multiplier/continuation_016/root_multiplier_crosscheck
with their three byte-exact adjacent documentary inputs. Never run a script
in its frozen original directory or reuse a destination with old outputs.
The old four-source bundle and decoder remain unchanged as complete legacy
appendices; V3 is the normative combined reproduction procedure. Do not run
both decoders onto the same root or assume plain code fences preserve EOL.

Run unchanged actual-source certify_blocks.py02, exact_checks() by import,
and algebra_checks.py as already specified by the full old packet. In the
separate signed directory run unchanged certify_blocks.py02,
radial_head_check.py, transform_checks.py and reduction_checks.py. These
scripts require only the complete bundled standard-library modules and the
existing interpreter. Compare the whole actual raw signed M02/head/transform/
reduction outputs and every parsed field; do not edit embedded source hashes.
Their root reproduction is already an actual separate computation, preserved
as signed/ROOT_EXACT_REPRODUCTION.json, not a fresh mathematics premise.

Run unchanged root exact_check.py and decay_check.py, capturing stdout.
Compare every mathematical value, script SHA and documentary source lengths/
hashes to their whole original raw outputs. The absolute source_bindings
path strings in exact_output necessarily name the new isolated location;
report those expected metadata differences explicitly instead of claiming
whole raw equality or editing the original output. Decay output has no such
path metadata. Its complete output belongs to the subsequent Section7 test;
the older exact_output no-sharp-type label remains its actual historical scope.

All large Decimal full-source diagnostics stay complete in the separate
native export and are NOT inlined into this fresh proof as a computational
premise. Their millions of bytes of rounded coefficients cannot justify the
infinite inequalities. This packet retains both full METHOD texts, including
the actual N180 sign failure, inherited stopping thresholds, and finite
N300/N500 comparisons. The complete all-degree transform/reindexing/overflow/
matched-amplitude proofs and exact finite certificates ARE fully supplied.
Do not use root-specialized numerical j1=0 routines at interior radii.

## Exact source adaptation diffs

```diff
--- actual_source/quadratic_base.py
+++ signed_transform/quadratic_base.py
@@ -212,7 +212,7 @@
     for n in ns:
         r=run(n); reports.append(r)
         print(json.dumps({k:r[k] for k in ['status','N_first','N_coupled','linear_e2','first_wall_mismatch','coupled_eliminated_residual_normalized','M13_selected']},indent=2),flush=True)
-    out=Path(__file__).resolve().parents[3]/'logs/relay001/continuation_016_actual_source/quadratic_diagnostics.json'
+    out=Path(__file__).resolve().parents[3]/'logs/relay001/continuation_016_signed_transform/quadratic_diagnostics.json'
     out.write_text(json.dumps(reports,indent=2)+'\n',encoding='utf-8')
     print(str(out),flush=True)
 

```

```diff
--- actual_source/matched_source.py
+++ signed_transform/matched_source.py
@@ -145,7 +145,7 @@
     prec=int(sys.argv[2]) if len(sys.argv)>2 else 400
     full='full' in sys.argv
     ans={'angular':exact_checks(),'actual':run(N,prec,full)}
-    dest=Path(__file__).resolve().parents[3]/f'logs/relay001/continuation_016_actual_source/matched_N{N}_P{prec}_{"full" if full else "top"}.json'
+    dest=Path(__file__).resolve().parents[3]/f'logs/relay001/continuation_016_signed_transform/matched_N{N}_P{prec}_{"full" if full else "top"}.json'
     if dest.exists(): raise FileExistsError(dest)
     dest.write_text(json.dumps(ans,indent=2)+'\n',encoding='utf-8')
     print(json.dumps(ans,indent=2),flush=True)

```

```diff
--- actual_source/certify_blocks.py
+++ signed_transform/certify_blocks.py
@@ -178,7 +178,7 @@
             'tail_exact_rational':[str(tail_bound.numerator),str(tail_bound.denominator)],
             'blocks':certificates,
             'scope':'Exact finite inequalities for M02, M13, M24 or M35; uniform infinite-tail argument is separate proof text. No nonlinear pair, original alternative, or verifier acceptance.'}
-    dest=Path(__file__).resolve().parents[3]/('logs/relay001/continuation_016_actual_source/block_'+mode+'_certificate.json')
+    dest=Path(__file__).resolve().parents[3]/('logs/relay001/continuation_016_signed_transform/block_'+mode+'_certificate.json')
     dest.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
     print(json.dumps({k:v for k,v in report.items() if k not in ('blocks','tail_exact_rational')},indent=2))
 

```

```diff
--- actual_source/algebra_checks.py
+++ signed_transform/algebra_checks.py
@@ -48,7 +48,7 @@
 out={'kind':'EXACT_RATIONAL_ALGEBRA_TEST','N':N,'checks':checks,
      'scope':'Independent polynomial complex product vs signed shifted kernel; arbitrary vectors, not an infinite-tail certificate.',
      'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
-dest=Path(__file__).resolve().parents[3]/'logs/relay001/continuation_016_actual_source/algebra_checks.json'
+dest=Path(__file__).resolve().parents[3]/'logs/relay001/continuation_016_signed_transform/algebra_checks.json'
 if dest.exists(): raise FileExistsError(dest)
 dest.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
 print(json.dumps(out,indent=2))

```


```


# Complete accompanying file: SOURCE_BYTES.json

```text
{
  "format": "COMPLETE_RAW_SOURCE_BASE64_V1",
  "byte_scope": "Every executable source used by the supplied M02 certificate and exact angular/algebra checks; no source byte omitted.",
  "files": [
    {
      "name": "certify_blocks.py",
      "bytes": 8670,
      "sha256": "417fee98d818877f0c29f28317ec2c8a7371141d87c72cf4ff8c592fd870a5b1",
      "base64": "IiIiRXhhY3QtaW50ZWdlciBpbnRlcnZhbCBjZXJ0aWZpY2F0ZXMgZm9yIE0wMiwgTTEzLCBNMjQsIGFuZCBNMzUuCgpFbmRwb2ludHMgYXJlIGludGVnZXJzIGRpdmlkZWQgYnkgUT0xMCoqMTEwLiBBcml0aG1ldGljIHVzZXMgaW50ZWdlciBmbG9vci9jZWlsOwp0aGVyZSBpcyBubyBiaW5hcnkgb3IgRGVjaW1hbCBmbG9hdGluZy1wb2ludCBhcml0aG1ldGljIGluIHRoaXMgY2VydGlmaWNhdGUuClRoZSBpbmZpbml0ZSB0YWlsIGlzIGJvdW5kZWQgYnkgZXhwbGljaXQgcmF0aW9uYWwgaW5lcXVhbGl0aWVzIGFsc28gY2hlY2tlZCBoZXJlLgoiIiIKZnJvbSBwYXRobGliIGltcG9ydCBQYXRoCmZyb20gbWF0aCBpbXBvcnQgZmFjdG9yaWFsCmZyb20gZnJhY3Rpb25zIGltcG9ydCBGcmFjdGlvbgppbXBvcnQganNvbgppbXBvcnQgaGFzaGxpYgppbXBvcnQgc3lzCnN5cy5kb250X3dyaXRlX2J5dGVjb2RlID0gVHJ1ZQoKUT0xMCoqMTEwCmRlZiBjZWlsZGl2KGEsYik6IHJldHVybiAtKCgtYSkvL2IpCgpjbGFzcyBJOgogICAgZGVmIF9faW5pdF9fKHNlbGYsYT0wLGI9Tm9uZSxyYXc9RmFsc2UpOgogICAgICAgIGlmIGlzaW5zdGFuY2UoYSxJKTogc2VsZi5sbyxzZWxmLmhpPWEubG8sYS5oaTsgcmV0dXJuCiAgICAgICAgaWYgcmF3OiBzZWxmLmxvLHNlbGYuaGk9aW50KGEpLGludChiKTsgcmV0dXJuCiAgICAgICAgZj1GcmFjdGlvbihhKTsgc2VsZi5sbz0oZi5udW1lcmF0b3IqUSkvL2YuZGVub21pbmF0b3I7IHNlbGYuaGk9Y2VpbGRpdihmLm51bWVyYXRvcipRLGYuZGVub21pbmF0b3IpCiAgICBkZWYgX19hZGRfXyhzZWxmLHYpOgogICAgICAgIHY9SSh2KTsgcmV0dXJuIEkoc2VsZi5sbyt2LmxvLHNlbGYuaGkrdi5oaSxUcnVlKQogICAgX19yYWRkX189X19hZGRfXwogICAgZGVmIF9fbmVnX18oc2VsZik6IHJldHVybiBJKC1zZWxmLmhpLC1zZWxmLmxvLFRydWUpCiAgICBkZWYgX19zdWJfXyhzZWxmLHYpOiByZXR1cm4gc2VsZistSSh2KQogICAgZGVmIF9fcnN1Yl9fKHNlbGYsdik6IHJldHVybiBJKHYpKy1zZWxmCiAgICBkZWYgX19tdWxfXyhzZWxmLHYpOgogICAgICAgIHY9SSh2KTsgdD1bYSpiIGZvciBhIGluIChzZWxmLmxvLHNlbGYuaGkpIGZvciBiIGluICh2LmxvLHYuaGkpXQogICAgICAgIHJldHVybiBJKG1pbih0KS8vUSxjZWlsZGl2KG1heCh0KSxRKSxUcnVlKQogICAgX19ybXVsX189X19tdWxfXwogICAgZGVmIF9fdHJ1ZWRpdl9fKHNlbGYsdik6CiAgICAgICAgdj1JKHYpCiAgICAgICAgaWYgdi5sbzw9MDw9di5oaTogcmFpc2UgQXJpdGhtZXRpY0Vycm9yKCdJbnRlcnZhbCBkaXZpc29yIGNvbnRhaW5zIHplcm8nKQogICAgICAgIGlmIHYuaGk8MDogcmV0dXJuICgtc2VsZikvKC12KQogICAgICAgIGxvd3M9WyhhKlEpLy9iIGZvciBhIGluIChzZWxmLmxvLHNlbGYuaGkpIGZvciBiIGluICh2LmxvLHYuaGkpXQogICAgICAgIGhpZ2hzPVtjZWlsZGl2KGEqUSxiKSBmb3IgYSBpbiAoc2VsZi5sbyxzZWxmLmhpKSBmb3IgYiBpbiAodi5sbyx2LmhpKV0KICAgICAgICByZXR1cm4gSShtaW4obG93cyksbWF4KGhpZ2hzKSxUcnVlKQogICAgZGVmIF9fcnRydWVkaXZfXyhzZWxmLHYpOiByZXR1cm4gSSh2KS9zZWxmCiAgICBkZWYgX19wb3dfXyhzZWxmLG4pOgogICAgICAgIGlmIG48MDogcmV0dXJuIEkoMSkvKHNlbGYqKigtbikpCiAgICAgICAgYW5zPUkoMSk7IGI9c2VsZgogICAgICAgIHdoaWxlIG46CiAgICAgICAgICAgIGlmIG4mMTogYW5zPWFucypiCiAgICAgICAgICAgIGI9YipiOyBuLy89MgogICAgICAgIHJldHVybiBhbnMKICAgIGRlZiBtYWcoc2VsZik6IHJldHVybiBJKG1heChhYnMoc2VsZi5sbyksYWJzKHNlbGYuaGkpKSxtYXgoYWJzKHNlbGYubG8pLGFicyhzZWxmLmhpKSksVHJ1ZSkKICAgIGRlZiBvdXQoc2VsZik6IHJldHVybiBbc3RyKHNlbGYubG8pLHN0cihzZWxmLmhpKV0KCmNsYXNzIFo6CiAgICBkZWYgX19pbml0X18oc2VsZixyPTAsaT0wKToKICAgICAgICBpZiBpc2luc3RhbmNlKHIsWik6IHNlbGYucixzZWxmLmk9ci5yLHIuaQogICAgICAgIGVsc2U6IHNlbGYucixzZWxmLmk9SShyKSxJKGkpCiAgICBkZWYgX19hZGRfXyhzZWxmLHYpOgogICAgICAgIHY9Wih2KTsgcmV0dXJuIFooc2VsZi5yK3YucixzZWxmLmkrdi5pKQogICAgX19yYWRkX189X19hZGRfXwogICAgZGVmIF9fbmVnX18oc2VsZik6IHJldHVybiBaKC1zZWxmLnIsLXNlbGYuaSkKICAgIGRlZiBfX3N1Yl9fKHNlbGYsdik6IHJldHVybiBzZWxmKy1aKHYpCiAgICBkZWYgX19yc3ViX18oc2VsZix2KTogcmV0dXJuIFoodikrLXNlbGYKICAgIGRlZiBfX211bF9fKHNlbGYsdik6CiAgICAgICAgdj1aKHYpOyByZXR1cm4gWihzZWxmLnIqdi5yLXNlbGYuaSp2Lmksc2VsZi5yKnYuaStzZWxmLmkqdi5yKQogICAgX19ybXVsX189X19tdWxfXwogICAgZGVmIGNvbmooc2VsZik6IHJldHVybiBaKHNlbGYuciwtc2VsZi5pKQogICAgZGVmIF9fdHJ1ZWRpdl9fKHNlbGYsdik6CiAgICAgICAgdj1aKHYpOyBkPXYucip2LnIrdi5pKnYuaQogICAgICAgICMgQ29tcG9uZW50IHNxdWFyaW5nIGJ5IGludGVydmFsIG11bHRpcGxpY2F0aW9uIGNhbiBvdmVyZXN0aW1hdGUgYXQgemVybywKICAgICAgICAjIGJ1dCB0aGlzIGlzIGEgdmFsaWQgZW5jbG9zdXJlLiBSZXF1aXJlIHN0cmljdGx5IHBvc2l0aXZlIGxvd2VyIGJvdW5kLgogICAgICAgIGlmIGQubG88PTA6IHJhaXNlIEFyaXRobWV0aWNFcnJvcignQ29tcGxleCBkZW5vbWluYXRvciBub3QgY2VydGlmaWVkIG5vbnplcm8nKQogICAgICAgIG49c2VsZip2LmNvbmooKTsgcmV0dXJuIFoobi5yL2Qsbi5pL2QpCiAgICBkZWYgbm9ybTEoc2VsZik6IHJldHVybiBzZWxmLnIubWFnKCkrc2VsZi5pLm1hZygpCiAgICBkZWYgb3V0KHNlbGYpOiByZXR1cm4gW3NlbGYuci5vdXQoKSxzZWxmLmkub3V0KCldCgpkZWYgd2lkZW4oeCxib3VuZCk6CiAgICByZXR1cm4geCtJKC1ib3VuZC5oaSxib3VuZC5oaSxUcnVlKQoKZGVmIHNpbmNvcyh4KToKICAgIHNzPXN0PXg7IGNjPWN0PUkoMSkKICAgIGZvciBuIGluIHJhbmdlKDEsMTgxKToKICAgICAgICBzdD1zdCooLXgqeCkvSSgoMipuKSooMipuKzEpKQogICAgICAgIGN0PWN0KigteCp4KS9JKCgyKm4tMSkqKDIqbikpCiAgICAgICAgc3M9c3Mrc3Q7IGNjPWNjK2N0CiAgICAjIEZvciB8eHw8PTggdGhlIHVucmV0YWluZWQgYWJzb2x1dGUgdGVybXMgaGF2ZSByYXRpbyA8MS8yLgogICAgYXNzZXJ0IHgubWFnKCkuaGk8PTgqUQogICAgc3I9SSgyKSpzdC5tYWcoKSpJKDY0KS9JKDM2MiozNjMpCiAgICBjcj1JKDIpKmN0Lm1hZygpKkkoNjQpL0koMzYxKjM2MikKICAgIHJldHVybiB3aWRlbihzcyxzciksd2lkZW4oY2MsY3IpCgpkZWYgcm9vdF9pbnRlcnZhbChwcmVmaXgpOgogICAgbG89RnJhY3Rpb24ocHJlZml4KTsgc3RlcD1GcmFjdGlvbigxLDEwKipsZW4ocHJlZml4LnNwbGl0KCcuJylbMV0pKTsgaGk9bG8rc3RlcAogICAgZmw9W10KICAgIGZvciB4IGluIChsbyxoaSk6CiAgICAgICAgcyxjPXNpbmNvcyhJKHgpKTsgZmwuYXBwZW5kKHMtSSh4KSpjKQogICAgYXNzZXJ0IGZsWzBdLmhpPDA8ZmxbMV0ubG8gb3IgZmxbMV0uaGk8MDxmbFswXS5sbwogICAgcmV0dXJuIEkoSShsbykubG8sSShoaSkuaGksVHJ1ZSksW3Yub3V0KCkgZm9yIHYgaW4gZmxdCgpkZWYgYmVzc2VsKHgsbm1heCk6CiAgICBzLGM9c2luY29zKHgpCiAgICB5eT1bLWMveCwtYy8oeCp4KS1zL3hdCiAgICBmb3IgbCBpbiByYW5nZSgxLG5tYXgpOiB5eS5hcHBlbmQoSSgyKmwrMSkqeXlbLTFdL3gteXlbLTJdKQogICAgamo9W107IGxlYWQ9SSgxKQogICAgZm9yIGwgaW4gcmFuZ2Uobm1heCsxKToKICAgICAgICBpZiBsOiBsZWFkPWxlYWQqeC9JKDIqbCsxKQogICAgICAgIHRlcm09dG90YWw9bGVhZAogICAgICAgIGZvciBtIGluIHJhbmdlKDEsMTgxKToKICAgICAgICAgICAgdGVybT10ZXJtKigteCp4KS9JKDIqbSooMipsKzIqbSsxKSk7IHRvdGFsPXRvdGFsK3Rlcm0KICAgICAgICByZW09SSgyKSp0ZXJtLm1hZygpKkkoNjQpL0koMzYyKigyKmwrMzYzKSkKICAgICAgICBqai5hcHBlbmQod2lkZW4odG90YWwscmVtKSkKICAgIGpqWzFdPUkoMCkgICMgRXhhY3RseSB0aGUgZGVmaW5pbmcgZXF1YXRpb24gb2YgZWFjaCBpc29sYXRlZCByb290LgogICAgcmV0dXJuIGpqLHl5LFtaKGoseSkgZm9yIGoseSBpbiB6aXAoamoseXkpXQoKZGVmIGRvdWJsZWZhY3Qobik6CiAgICBwPTEKICAgIGZvciBqIGluIHJhbmdlKG4sMCwtMik6IHAqPWoKICAgIHJldHVybiBwCgpkZWYgbWFpbigpOgogICAgYSxzYT1yb290X2ludGVydmFsKCc0LjQ5MzQwOTQ1NzkwOTA2NDE3NTMwNzg4MDkyNzI4MDMyMjA4MjIxNTU4Mzg3MjI5MDA0MDgwMjg5NTgyMzk2MTkyNjk1MDMnKQogICAgYixzYj1yb290X2ludGVydmFsKCc3LjcyNTI1MTgzNjkzNzcwNzE2NDE5NTA2ODkzMzA2Mjk4NjYyNjM3ODE1OTMwNDYxMDc5MTE4NjY0OTMyODIxNjcyOTY0NTAnKQogICAgYXNzZXJ0IGEubG8+NCpRIGFuZCBhLmhpPEZyYWN0aW9uKDksMikqUSBhbmQgYi5sbz5GcmFjdGlvbig3NywxMCkqUSBhbmQgYi5oaTw4KlEKICAgIGphLHlhLGhhPWJlc3NlbChhLDEzMyk7IGpiLHliLGhiPWJlc3NlbChiLDEzMykKICAgIHE9W2hiW2pdL2hhW2pdIGZvciBqIGluIHJhbmdlKDEzNCldCiAgICBkZWx0YT1bWigwLEkoMikqKHliW2pdKmphW2pdLWpiW2pdKnlhW2pdKS8oamFbal0qamFbal0reWFbal0qeWFbal0pKSBmb3IgaiBpbiByYW5nZSgxMzQpXQogICAgbW9kZSA9IHN5cy5hcmd2WzFdIGlmIGxlbihzeXMuYXJndik+MSBlbHNlICcxMycKICAgIGFzc2VydCBtb2RlIGluICgnMDInLCcxMycsJzI0JywnMzUnKQogICAgb3JkZXIgPSBpbnQobW9kZVswXSkKICAgIHN0YXJ0ID0gb3JkZXIrMgogICAga2FwPVtJKEZyYWN0aW9uKChqLW9yZGVyKSooai1vcmRlci0xKSwyKihvcmRlcisxKSooMipqKzEpKSkgZm9yIGogaW4gcmFuZ2UoMTM0KV0KICAgIGRzPVtxW2orMl0uY29uaigpLXFbal0uY29uaigpIGZvciBqIGluIHJhbmdlKDEzMildCiAgICBwPVtkZWx0YVtqXSprYXBbal0vZHNbal0gZm9yIGogaW4gcmFuZ2UoMTMyKV0KICAgIHQ9Wy1kZWx0YVtqKzJdKihrYXBbaisyXStJKDEpKS9kc1tqXSBmb3IgaiBpbiByYW5nZSgxMzIpXQogICAgIyBIZWFkIHN0YXJ0Li4xMjk7IHR3byBwYXJpdHkgdHJpZGlhZ29uYWwgYmxvY2tzLiBWZXJpZmllZCBpbnRlcnZhbCBMVS4KICAgIGNlcnRpZmljYXRlcz1bXTsgaW52X2JvdW5kPUkoMCkKICAgIGZvciBwYXJpdHkgaW4gKDAsMSk6CiAgICAgICAgbnM9bGlzdChyYW5nZShzdGFydCtwYXJpdHksMTMwLDIpKTsgcGl2PVtdOyBtdWx0PVtdOyB1cHBlcj1bXQogICAgICAgIGZvciBpLG4gaW4gZW51bWVyYXRlKG5zKToKICAgICAgICAgICAgZGlhZz1aKDEpLXRbbi0yXStwW25dCiAgICAgICAgICAgIHU9dFtuXSBpZiBpKzE8bGVuKG5zKSBlbHNlIFooMCkKICAgICAgICAgICAgbT0oLXBbbi0yXSkvcGl2Wy0xXSBpZiBpIGVsc2UgWigwKQogICAgICAgICAgICBwdj1kaWFnLW0qdXBwZXJbLTFdIGlmIGkgZWxzZSBkaWFnCiAgICAgICAgICAgICMgQWN0dWFsbHkgZXhlY3V0ZSByZWNpcHJvY2FsIHRlc3QgZm9yIGV2ZXJ5IHBpdm90LCBpbmNsdWRpbmcgbGFzdC4KICAgICAgICAgICAgXz1aKDEpL3B2CiAgICAgICAgICAgIHBpdi5hcHBlbmQocHYpO211bHQuYXBwZW5kKG0pO3VwcGVyLmFwcGVuZCh1KQogICAgICAgIHlib3VuZD1bXQogICAgICAgIGZvciBpLG0gaW4gZW51bWVyYXRlKG11bHQpOiB5Ym91bmQuYXBwZW5kKEkoMSkrKG0ubm9ybTEoKSp5Ym91bmRbLTFdIGlmIGkgZWxzZSBJKDApKSkKICAgICAgICB4Ym91bmQ9W0koMCkgZm9yIF8gaW4gbnNdCiAgICAgICAgZm9yIGkgaW4gcmFuZ2UobGVuKG5zKS0xLC0xLC0xKToKICAgICAgICAgICAgbnh0PXVwcGVyW2ldLm5vcm0xKCkqeGJvdW5kW2krMV0gaWYgaSsxPGxlbihucykgZWxzZSBJKDApCiAgICAgICAgICAgIHhib3VuZFtpXT0oWigxKS9waXZbaV0pLm5vcm0xKCkqKHlib3VuZFtpXStueHQpCiAgICAgICAgdG9wPW1heCh2LmhpIGZvciB2IGluIHhib3VuZCkKICAgICAgICBpbnZfYm91bmQ9SShtYXgoaW52X2JvdW5kLmhpLHRvcCksbWF4KGludl9ib3VuZC5oaSx0b3ApLFRydWUpCiAgICAgICAgY2VydGlmaWNhdGVzLmFwcGVuZCh7J3Bhcml0eSc6cGFyaXR5LCdkZWdyZWVzJzpucywncGl2b3RzJzpbdi5vdXQoKSBmb3IgdiBpbiBwaXZdLCdtdWx0aXBsaWVycyc6W3Yub3V0KCkgZm9yIHYgaW4gbXVsdF0sJ2ludmVyc2Vfcm93X2JvdW5kX251bWVyYXRvcnMnOltzdHIodi5oaSkgZm9yIHYgaW4geGJvdW5kXX0pCiAgICBhc3NlcnQgaW52X2JvdW5kLmhpPDEwKio2KlEKICAgIHNoYXJwX2JvdW5kPXsnMDInOkZyYWN0aW9uKDEzKSwnMTMnOkZyYWN0aW9uKDQxODQsMTAwMCksCiAgICAgICAgICAgICAgICAgJzI0JzpGcmFjdGlvbigxNzUwLDEwMDApLCczNSc6RnJhY3Rpb24oMTE3MywxMDAwKX1bbW9kZV0KICAgIGFzc2VydCBpbnZfYm91bmQuaGk8c2hhcnBfYm91bmQqUQogICAgIyBJbmZpbml0ZS10YWlsIHByb29mIHVzZXMgRV9qLCBub3QgbnVtZXJpY2FsbHkgc2FtcGxlZCBkZWdyZWVzLgogICAgRTEyOD1GcmFjdGlvbigyKjgqKjI1Nyxkb3VibGVmYWN0KDI1NSkqZG91YmxlZmFjdCgyNTcpKQogICAgdGFpbF9ib3VuZD0xMCoqNSpFMTI4ICAjIEluY2x1ZGVzIGNvbnZlcnNpb24gZnJvbSBjb21wbGV4IG1vZHVsdXMgdG8gbDEgbm9ybS4KICAgIGFzc2VydCB0YWlsX2JvdW5kPEZyYWN0aW9uKDEsMTAqKjEwMCkKICAgICMgfHFfKGorMikvcV9qfCA8IDMvNCBmb3IgYWxsIGo+PTEyOCB2aWEgYW5hbHl0aWMgcHJvb2YuCiAgICBhc3NlcnQgRnJhY3Rpb24oNjQsMTMwKStGcmFjdGlvbig4MSw1MTIpPEZyYWN0aW9uKDIsMykKICAgIGFzc2VydCBGcmFjdGlvbigxOCwyNSk8RnJhY3Rpb24oMyw0KQogICAgIyBFXyhqKzEpL0VfaiBkZWNyZWFzZXMgYW5kIGlzIDwxLzEwMDAgc3RhcnRpbmcgYXQgaj0xMjguCiAgICBhc3NlcnQgRnJhY3Rpb24oNjQsMjU3KjI1OSk8RnJhY3Rpb24oMSwxMDAwKQogICAgIyBUaGUgdHdvIGZpbml0ZS10by1pbmZpbml0ZSBjb3VwbGluZ3MgYXJlIGFsc28gY292ZXJlZCBhbmFseXRpY2FsbHkuCiAgICBhc3NlcnQgNCoxMzQqRTEyODxGcmFjdGlvbigxLDEwKioxMDApCiAgICByZXBvcnQ9eydjZXJ0aWZpY2F0ZV9raW5kJzonRVhBQ1RfSU5URUdFUl9JTlRFUlZBTF9GSU5JVEVfQkxPQ0tfUExVU19SQVRJT05BTF9UQUlMJywKICAgICAgICAgICAgJ3NvdXJjZV9zaGEyNTYnOmhhc2hsaWIuc2hhMjU2KFBhdGgoX19maWxlX18pLnJlYWRfYnl0ZXMoKSkuaGV4ZGlnZXN0KCksCiAgICAgICAgICAgICdibG9jayc6bW9kZSwKICAgICAgICAgICAgJ2FyaXRobWV0aWNfc2NhbGUnOnN0cihRKSwnZW5kcG9pbnRfaW50ZXJwcmV0YXRpb24nOidlYWNoIHN0b3JlZCBlbmRwb2ludCBpbnRlZ2VyIGlzIGRpdmlkZWQgYnkgYXJpdGhtZXRpY19zY2FsZScsCiAgICAgICAgICAgICdweXRob24nOnN5cy52ZXJzaW9uLCdyb290X2ludGVydmFscyc6W2Eub3V0KCksYi5vdXQoKV0sJ3Jvb3RfZW5kcG9pbnRfZnVuY3Rpb25faW50ZXJ2YWxzJzpbc2Esc2JdLAogICAgICAgICAgICAnYWxsX2RfMF90aHJvdWdoXzEzMV9jZXJ0aWZpZWRfbm9uemVybyc6VHJ1ZSwnZmluaXRlX2hlYWRfZGVncmVlcyc6W3N0YXJ0LDEyOV0sCiAgICAgICAgICAgICdmaW5pdGVfaW52ZXJzZV9ub3JtX2JvdW5kJzonMTAwMDAwMCAoY29tcGxleCBsMSBjb2VmZmljaWVudCBub3JtKScsCiAgICAgICAgICAgICdzaGFycGVyX2ludmVyc2VfYm91bmRfcmF0aW9uYWwnOnN0cihzaGFycF9ib3VuZCksCiAgICAgICAgICAgICdjb21wdXRlZF9pbnZlcnNlX2JvdW5kX251bWVyYXRvcic6c3RyKGludl9ib3VuZC5oaSksCiAgICAgICAgICAgICd0YWlsX29wZXJhdG9yX2JvdW5kJzonMWUtMTAwJywnbmV1bWFubl9wcm9kdWN0X2JvdW5kJzonMWUtOTQnLAogICAgICAgICAgICAndGFpbF9leGFjdF9yYXRpb25hbCc6W3N0cih0YWlsX2JvdW5kLm51bWVyYXRvciksc3RyKHRhaWxfYm91bmQuZGVub21pbmF0b3IpXSwKICAgICAgICAgICAgJ2Jsb2Nrcyc6Y2VydGlmaWNhdGVzLAogICAgICAgICAgICAnc2NvcGUnOidFeGFjdCBmaW5pdGUgaW5lcXVhbGl0aWVzIGZvciBNMDIsIE0xMywgTTI0IG9yIE0zNTsgdW5pZm9ybSBpbmZpbml0ZS10YWlsIGFyZ3VtZW50IGlzIHNlcGFyYXRlIHByb29mIHRleHQuIE5vIG5vbmxpbmVhciBwYWlyLCBvcmlnaW5hbCBhbHRlcm5hdGl2ZSwgb3IgdmVyaWZpZXIgYWNjZXB0YW5jZS4nfQogICAgZGVzdD1QYXRoKF9fZmlsZV9fKS5yZXNvbHZlKCkucGFyZW50c1szXS8oJ2xvZ3MvcmVsYXkwMDEvY29udGludWF0aW9uXzAxNl9hY3R1YWxfc291cmNlL2Jsb2NrXycrbW9kZSsnX2NlcnRpZmljYXRlLmpzb24nKQogICAgZGVzdC53cml0ZV90ZXh0KGpzb24uZHVtcHMocmVwb3J0LGluZGVudD0yKSsnXG4nLGVuY29kaW5nPSd1dGYtOCcpCiAgICBwcmludChqc29uLmR1bXBzKHtrOnYgZm9yIGssdiBpbiByZXBvcnQuaXRlbXMoKSBpZiBrIG5vdCBpbiAoJ2Jsb2NrcycsJ3RhaWxfZXhhY3RfcmF0aW9uYWwnKX0saW5kZW50PTIpKQoKaWYgX19uYW1lX189PSdfX21haW5fXyc6IG1haW4oKQoNCg0K"
    },
    {
      "name": "matched_source.py",
      "bytes": 6721,
      "sha256": "21e0ffa74e38bb83b52cd2bb703f5f778f1352553dd978e5574a7af69783c52e",
      "base64": "IiIiQWN0dWFsIE0wMiBzb3VyY2UsIHN0YWJsZSBwaGFzZSBzcGxpdCwgZXhhY3QgYW5ndWxhciBjaGVja3M7IG5vIHRhaWwgY2VydGlmaWNhdGUuCk9ubHkgZXhpc3Rpbmcgc3RhbmRhcmQgbGlicmFyeS4gTm8gaGVscGVyLCB2ZXJpZmllciwgb3IgcnVudGltZSBjaGFuZ2VzLgoiIiIKaW1wb3J0IHN5cwpzeXMuZG9udF93cml0ZV9ieXRlY29kZSA9IFRydWUKZnJvbSBwYXRobGliIGltcG9ydCBQYXRoCmZyb20gZnJhY3Rpb25zIGltcG9ydCBGcmFjdGlvbiBhcyBGCmZyb20gbWF0aCBpbXBvcnQgZmFjdG9yaWFsCmltcG9ydCBqc29uLCBoYXNobGliCmltcG9ydCBxdWFkcmF0aWNfYmFzZSBhcyBxCkQsIEMgPSBxLkQsIHEuQwoKZGVmIG1vbWVudChwKToKICAgIHJldHVybiBzdW0oKDIqdi9GKGkrMSkgZm9yIGksdiBpbiBlbnVtZXJhdGUocCkgaWYgaSUyPT0wKSwgRigwKSkKCmRlZiBwcm9kdWN0KHAsdCk6CiAgICBhbnM9W0YoMCldKihsZW4ocCkrbGVuKHQpLTEpCiAgICBmb3IgaSx2IGluIGVudW1lcmF0ZShwKToKICAgICAgICBmb3Igaix3IGluIGVudW1lcmF0ZSh0KTogYW5zW2kral0rPXYqdwogICAgcmV0dXJuIGFucwoKZGVmIGRlcml2KHApOiByZXR1cm4gW2kqcFtpXSBmb3IgaSBpbiByYW5nZSgxLGxlbihwKSldCgpkZWYga2VybmVsX2ludGVncmFsKGwsbSxuLHBzKToKICAgIHA9cHJvZHVjdChwcm9kdWN0KGRlcml2KHBzW2xdKSxkZXJpdihkZXJpdihwc1ttXSkpKSxwc1tuXSkKICAgIHJldHVybiBGKDIqbCsxLDIqbCoobCsxKSkqbW9tZW50KHByb2R1Y3QocCxbRigxKSxGKDApLEYoLTEpXSkpCgpkZWYga2VybmVsX2dhdW50KGwsbSxuLHBzKToKICAgICMgR2F1bnQgZGVmaW5lZCBieSBleGFjdCBpbnRlZ3JhbCwgc28gbm8gZXh0ZXJuYWwgM2ogbGlicmFyeSBpcyB1c2VkLgogICAgTD1sKihsKzEpCiAgICByZXR1cm4gRigyKmwrMSwyKkwpKnN1bSgoRigyKmorMSkqKEwraiooaisxKS1uKihuKzEpKSptb21lbnQocHJvZHVjdChwcm9kdWN0KHBzW2xdLHBzW2pdKSxwc1tuXSkpLzIgZm9yIGogaW4gcmFuZ2UobS0xLDAsLTIpKSxGKDApKQoKZGVmIGxjKGwpOiByZXR1cm4gRihmYWN0b3JpYWwoMipsKSwyKipsKmZhY3RvcmlhbChsKSoqMikKCmRlZiB0b3AobCxtLG4pOgogICAgYXNzZXJ0IGw9PW0rbi0xIGFuZCBtPj0yCiAgICByZXR1cm4gRihtKihtLTEpLGwpKmxjKG0pKmxjKG4pL2xjKGwpCgpkZWYgZXhhY3RfY2hlY2tzKCk6CiAgICBwcz1xLnBvbHlfYmFzaXMoMjQpOyBjb3VudD0wOyBsb3dlcj1bXQogICAgZm9yIG0gaW4gcmFuZ2UoMiwxMCk6CiAgICAgICAgZm9yIG4gaW4gcmFuZ2UoMCwxMCk6CiAgICAgICAgICAgIGZvciBsIGluIHJhbmdlKDEsbStuKzIpOgogICAgICAgICAgICAgICAgaz1rZXJuZWxfaW50ZWdyYWwobCxtLG4scHMpCiAgICAgICAgICAgICAgICBhc3NlcnQgaz09a2VybmVsX2dhdW50KGwsbSxuLHBzKQogICAgICAgICAgICAgICAgaWYgKG0rbi1sKSUyPT0wIG9yIGw+bStuLTE6IGFzc2VydCBrPT0wCiAgICAgICAgICAgICAgICBpZiBsPT1tK24tMTogYXNzZXJ0IGs9PXRvcChsLG0sbikKICAgICAgICAgICAgICAgIGNvdW50Kz0xCiAgICBmb3IgbiBpbiAoMiw1LDkpOgogICAgICAgIGxvd2VyLmFwcGVuZCh7J20nOjIsJ24nOm4sJ3VwcGVyJzpzdHIoa2VybmVsX2ludGVncmFsKG4rMSwyLG4scHMpKSwnbG93ZXInOnN0cihrZXJuZWxfaW50ZWdyYWwobi0xLDIsbixwcykpfSkKICAgIHJldHVybiB7J2V4YWN0X3JhdGlvbmFsX2lkZW50aXR5X2Nhc2VzJzpjb3VudCwnc2lnbmVkX2xvd2VyX3NoZWxsX2V4YW1wbGVzJzpsb3dlcn0KCmRlZiB3YWxsKHIsZSk6CiAgICBOPWxlbihlKS0xCiAgICBqLHksaCxkaixkaD1xLmJlc3NlbChyLE4pCiAgICBYPVtlW25dKmhbbl0gZm9yIG4gaW4gcmFuZ2UoTisxKV0KICAgIFo9W3EucGhhc2UobikqWFtuXSBmb3IgbiBpbiByYW5nZShOKzEpXQogICAgVT1bei5yIGZvciB6IGluIFpdOyBWPVt6LmkgZm9yIHogaW4gWl0KICAgIHNpZ21hPVsxLyhyKnIqKGpbbl0qaltuXSt5W25dKnlbbl0pKSBmb3IgbiBpbiByYW5nZShOKzEpXQogICAgemV0YT1bKGRoW25dKmhbbl0uY29uaigpKS5yLyhqW25dKmpbbl0reVtuXSp5W25dKSBmb3IgbiBpbiByYW5nZShOKzEpXQogICAgREQ9W107IFRUPVtdCiAgICBmb3IgbiBpbiByYW5nZShOKzEpOgogICAgICAgIGRkPTIqbioobi0xKSpzaWdtYVtuXSpWW25dKygyKm4rMSkqeVtuXSpzaWdtYVtuXQogICAgICAgIHR0PS0yKm4qKG4tMSkqc2lnbWFbbl0qVVtuXS0oMipuKzEpKmpbbl0qc2lnbWFbbl0KICAgICAgICBmb3IgbSBpbiByYW5nZShuKzIsTisxLDIpOgogICAgICAgICAgICBzaWduPSgtMSkqKigobS1uKS8vMik7IGR6PXpldGFbbV0temV0YVtuXTsgc3M9c2lnbWFbbV0rc2lnbWFbbl0KICAgICAgICAgICAgZGQrPTIqKDIqbisxKSpzaWduKihkeipVW21dLXNzKlZbbV0pCiAgICAgICAgICAgIHR0Kz0yKigyKm4rMSkqc2lnbiooZHoqVlttXStzcypVW21dKQogICAgICAgIERELmFwcGVuZChkZCk7IFRULmFwcGVuZCh0dCkKICAgIEI9W3EucGhhc2UobikuY29uaigpKkMoRERbbl0sVFRbbl0pIGZvciBuIGluIHJhbmdlKE4rMSldCiAgICByZXR1cm4geydyJzpyLCdBJzpqWzBdLCdqJzpqLCd5Jzp5LCdoJzpoLCdYJzpYLCdVJzpVLCdWJzpWLCdEJzpERCwnVCc6VFQsJ0InOkJ9CgpkZWYgdG9wX29kZCh3LGwpOgogICAgVSxWLERELFRUPSh3W2tdIGZvciBrIGluICgnVScsJ1YnLCdEJywnVCcpKQogICAgTj1sZW4oVSktMTsgcD0wOyB6PTA7IG1hZ3M9W10KICAgIGZvciBtIGluIHJhbmdlKG1heCgyLGwrMS1OKSxtaW4oTixsKzEpKzEpOgogICAgICAgIG49bCsxLW0KICAgICAgICBmYWM9cS5mZCh0b3AobCxtLG4pKSooLTEpKiptCiAgICAgICAgYWE9ZmFjKlVbbV0qVFRbbl07IGJiPS1mYWMqVlttXSpERFtuXQogICAgICAgIHArPWFhOyB6Kz1iYgogICAgICAgIG1hZ3MuYXBwZW5kKChhYnMoYWEpK2FicyhiYiksbSxuKSkKICAgIHNjYWxlPUQoMikqKC0xKSoqKChsKzEpLy8yKS93WydBJ10KICAgIHJldHVybiB7J1VUJzpzY2FsZSpwLCdWRCc6c2NhbGUqeiwndG90YWwnOnNjYWxlKihwK3opLCdhYnNvbHV0ZV9zdW0nOmFicyhzY2FsZSkqc3VtKHZbMF0gZm9yIHYgaW4gbWFncyksJ21heF9tX24nOmxpc3QobWF4KG1hZ3MpWzE6XSl9CgpkZWYgZnVsbF9vZGQodyxwcyk6CiAgICBFPXEuYW5ndWxhcih3WydYJ10scHMsMik7IEI9cS5hbmd1bGFyKHdbJ0InXSxwcykKICAgIHByb2Q9cS5tdWwoW3YuY29uaigpIGZvciB2IGluIEVdLEIpCiAgICByZXR1cm4gW3YuciBmb3IgdiBpbiBxLlJfcHJvamVjdGlvbihbQygyKnYuaS93WydBJ10pIGZvciB2IGluIHByb2RdLHBzKV0KCmRlZiBwYWlyZWRfYW1wbGl0dWRlKHcsbCxtLG4pOgogICAgIyBFeGFjdCBzaGlmdCBvZiB0aGUgVSpUIHRlcm0gYnkgdHdvLCBiZWZvcmUgYWx0ZXJuYXRpbmcgc3VtbWF0aW9uLgogICAgcmV0dXJuIChxLmZkKHRvcChsLG4rMixtLTIpKSp3WydVJ11bbisyXSp3WydUJ11bbS0yXQogICAgICAgICAgICAtcS5mZCh0b3AobCxtLG4pKSp3WydWJ11bbV0qd1snRCddW25dKQoKZGVmIHJ1bihOLHByZWMsZnVsbCk6CiAgICBxLmdldGNvbnRleHQoKS5wcmVjPXByZWMKICAgIGEsYj1xLnJvb3QoJzQuNScpLHEucm9vdCgnNy43Jyk7IGFscGhhPWEvYjsgYz1hbHBoYSphbHBoYTsgYmV0YT1iKmIvYQogICAgZSxjYyx4PXEuZmlyc3QoTixhLGIpCiAgICB3YSx3Yj13YWxsKGEsZSksd2FsbChiLGUpCiAgICBzaGFycD1bXQogICAgZm9yIG4gaW4gKDIwLDQwLDYwLDgwLDEwMCwxNjAsMjQwLDQwMCk6CiAgICAgICAgaWYgbisxMD5OOiBjb250aW51ZQogICAgICAgIHJhPWJldGEqYmV0YSpiKio0Lyg4KmEqRChuKSoqNSkKICAgICAgICByYj0tKDEtYykqYioqNy8oOCphKmEqRChuKSoqNCkKICAgICAgICBzaGFycC5hcHBlbmQoeydkZWdyZWUnOm4sJ1RfYV9vdmVyX25ld19sZWFkJzpzdHIod2FbJ1QnXVtuXS8ocmEqd2FbJ1YnXVtuXSkpLAogICAgICAgICAgICAgICAgICAgICAgJ1RfYl9vdmVyX25ld19sZWFkJzpzdHIod2JbJ1QnXVtuXS8ocmIqd2JbJ1YnXVtuXSkpfSkKICAgIHJvd3M9W107IHBhaXJlZD1bXQogICAgcHM9cS5wb2x5X2Jhc2lzKDIqTisyKSBpZiBmdWxsIGVsc2UgTm9uZQogICAgZ2EsZ2I9KGZ1bGxfb2RkKHdhLHBzKSxmdWxsX29kZCh3YixwcykpIGlmIGZ1bGwgZWxzZSAoTm9uZSxOb25lKQogICAgc2VsZWN0ZWQ9KDIxLDQxLDYxLDgxKSBpZiBmdWxsIGVsc2UgKDEwMSwyMDEsNDAxLDgwMSkKICAgIGZvciBsIGluIHNlbGVjdGVkOgogICAgICAgIGlmIGwrND5OOiBjb250aW51ZQogICAgICAgIHRhLHRiPXRvcF9vZGQod2EsbCksdG9wX29kZCh3YixsKTsgUWw9d2JbJ3knXVtsXS93YVsneSddW2xdCiAgICAgICAgZGVub209d2JbJ2onXVtsXS1RbCp3YVsnaiddW2xdCiAgICAgICAgcm93PXsnZGVncmVlJzpsLCd0b3BfaW5uZXInOntrOnN0cih2KSBmb3Igayx2IGluIHRhLml0ZW1zKCl9LCd0b3Bfb3V0ZXInOntrOnN0cih2KSBmb3Igayx2IGluIHRiLml0ZW1zKCl9LAogICAgICAgICAgICAgJ3RvcF9taXNtYXRjaCc6c3RyKHRiWyd0b3RhbCddLVFsKnRhWyd0b3RhbCddKSwKICAgICAgICAgICAgICd0b3BfcmVxdWlyZWRfcyc6c3RyKCh0YlsndG90YWwnXS1RbCp0YVsndG90YWwnXSkvZGVub20pLAogICAgICAgICAgICAgJ21vZGVsX3NhZGRsZSc6c3RyKChiKmIqRChsKS80KSoqKEQoMSkvMykpfQogICAgICAgIGlmIGZ1bGw6CiAgICAgICAgICAgIGRnPWdiW2xdLVFsKmdhW2xdCiAgICAgICAgICAgIHJvdy51cGRhdGUoeydmdWxsX21pc21hdGNoJzpzdHIoZGcpLCdmdWxsX3JlcXVpcmVkX3MnOnN0cihkZy9kZW5vbSksCiAgICAgICAgICAgICAgICAgICAgICAgICdsb3dlcl9zaGVsbF9vdmVyX2Z1bGwnOnN0cigoZGctdGJbJ3RvdGFsJ10rUWwqdGFbJ3RvdGFsJ10pL2RnKX0pCiAgICAgICAgcm93cy5hcHBlbmQocm93KQogICAgICAgIGlmIG5vdCBmdWxsOgogICAgICAgICAgICBMYW1iZGE9MiooYi93YlsnQSddLWIqKjQvKGEqKjMqd2FbJ0EnXSkpCiAgICAgICAgICAgIGZvciBtIGluICgxMiwxOCwyNCwzNiw0OCk6CiAgICAgICAgICAgICAgICBuPWwrMS1tCiAgICAgICAgICAgICAgICBpZiBuPDIgb3IgbisyPk46IGNvbnRpbnVlCiAgICAgICAgICAgICAgICBhYT1wYWlyZWRfYW1wbGl0dWRlKHdhLGwsbSxuKQogICAgICAgICAgICAgICAgYmI9cGFpcmVkX2FtcGxpdHVkZSh3YixsLG0sbikKICAgICAgICAgICAgICAgIFc9cS5mZCh0b3AobCxtLG4pKSp3YVsnViddW21dKndhWydVJ11bbl0KICAgICAgICAgICAgICAgIGxlYWQ9UWwqVypMYW1iZGEvbQogICAgICAgICAgICAgICAgcGFpcmVkLmFwcGVuZCh7J2RlZ3JlZSc6bCwncmFkaWF0aW9uX2luZGV4JzptLCdsYXJnZV9pbmRleCc6biwKICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICdhY3R1YWxfcmVpbmRleGVkX2FtcGxpdHVkZV9vdmVyX2xlYWQnOnN0cigoYmIvd2JbJ0EnXS1RbCphYS93YVsnQSddKS9sZWFkKX0pCiAgICByZXR1cm4geydraW5kJzonUk9VTkRFRF9BQ1RVQUxfRklOSVRFX0RJQUdOT1NUSUNfTk9UX0lORklOSVRFX0NFUlRJRklDQVRFJywnTic6TiwncHJlY2lzaW9uJzpwcmVjLAogICAgICAgICAgICAnZWxlbWVudGFyeV9zZXJpZXNfcmVsYXRpdmVfc3RvcCc6JzFlLTIyNScsJ3Jvb3RfaXRlcmF0aW9uX3N0b3AnOicxZS0yMTAnLAogICAgICAgICAgICAncm9vdHMnOltzdHIoYSksc3RyKGIpXSwnc2hhcnBfaW1hZ2luYXJ5X2NvbW11dGF0b3JfcmF0aW9zJzpzaGFycCwnc291cmNlX3Jvd3MnOnJvd3MsCiAgICAgICAgICAgICdyZWluZGV4ZWRfbWF0Y2hlZF9hbXBsaXR1ZGVzJzpwYWlyZWQsCiAgICAgICAgICAgICdzY29wZSc6J0Z1bGwgbWVhbnMgdGhlIGZ1bGwgcG9seW5vbWlhbCBwcm9kdWN0IG9mIHRoZSBmaW5pdGUgZmlyc3QgZmllbGQ7IHRvcCBtZWFucyBvbmx5IG0rbj1sKzEuIE5laXRoZXIgZGVjaWRlcyBhY3R1YWwgaW5maW5pdGUgUVRBSUwuJywKICAgICAgICAgICAgJ2NvZGVfc2hhMjU2JzpoYXNobGliLnNoYTI1NihQYXRoKF9fZmlsZV9fKS5yZWFkX2J5dGVzKCkpLmhleGRpZ2VzdCgpLAogICAgICAgICAgICAnYmFzZV9zaGEyNTYnOmhhc2hsaWIuc2hhMjU2KFBhdGgocS5fX2ZpbGVfXykucmVhZF9ieXRlcygpKS5oZXhkaWdlc3QoKX0KCmlmIF9fbmFtZV9fPT0nX19tYWluX18nOgogICAgTj1pbnQoc3lzLmFyZ3ZbMV0pIGlmIGxlbihzeXMuYXJndik+MSBlbHNlIDEwMAogICAgcHJlYz1pbnQoc3lzLmFyZ3ZbMl0pIGlmIGxlbihzeXMuYXJndik+MiBlbHNlIDQwMAogICAgZnVsbD0nZnVsbCcgaW4gc3lzLmFyZ3YKICAgIGFucz17J2FuZ3VsYXInOmV4YWN0X2NoZWNrcygpLCdhY3R1YWwnOnJ1bihOLHByZWMsZnVsbCl9CiAgICBkZXN0PVBhdGgoX19maWxlX18pLnJlc29sdmUoKS5wYXJlbnRzWzNdL2YnbG9ncy9yZWxheTAwMS9jb250aW51YXRpb25fMDE2X2FjdHVhbF9zb3VyY2UvbWF0Y2hlZF9Oe059X1B7cHJlY31feyJmdWxsIiBpZiBmdWxsIGVsc2UgInRvcCJ9Lmpzb24nCiAgICBpZiBkZXN0LmV4aXN0cygpOiByYWlzZSBGaWxlRXhpc3RzRXJyb3IoZGVzdCkKICAgIGRlc3Qud3JpdGVfdGV4dChqc29uLmR1bXBzKGFucyxpbmRlbnQ9MikrJ1xuJyxlbmNvZGluZz0ndXRmLTgnKQogICAgcHJpbnQoanNvbi5kdW1wcyhhbnMsaW5kZW50PTIpLGZsdXNoPVRydWUpCg=="
    },
    {
      "name": "quadratic_base.py",
      "bytes": 9179,
      "sha256": "356bdb22c5fe642296754a433d07d9f3fd53338b4316cf41446a7fecad4eb853",
      "base64": "IiIiRmluaXRlIERlY2ltYWwgTTAyIC0+IGFjdHVhbCBxdWFkcmF0aWMgc291cmNlcyAtPiBNMTMgZGlhZ25vc3RpY3MuCgpUaGlzIGlzIE5PVCBhbiBpbnRlcnZhbCBvciBpbmZpbml0ZS10YWlsIGNlcnRpZmljYXRlLiBTdGFuZGFyZCBsaWJyYXJ5IG9ubHkuClRoZSBzZXBhcmF0ZSBjZXJ0aWZ5X2Jsb2Nrcy5weSBhbmQgYW5hbHl0aWMgcHJvb2YgZXN0YWJsaXNoIG9wZXJhdG9yIGludmVyc2lvbi4KTm8gaW1wb3J0cyBmcm9tIG90aGVyIGxhbmVzLCBubyBydW50aW1lIGNoYW5nZXMsIG5vIGJ5dGVjb2RlIHdyaXRlcy4KIiIiCmltcG9ydCBzeXMKc3lzLmRvbnRfd3JpdGVfYnl0ZWNvZGUgPSBUcnVlCmZyb20gZGVjaW1hbCBpbXBvcnQgRGVjaW1hbCBhcyBELCBnZXRjb250ZXh0CmZyb20gZnJhY3Rpb25zIGltcG9ydCBGcmFjdGlvbiBhcyBRCmZyb20gcGF0aGxpYiBpbXBvcnQgUGF0aAppbXBvcnQganNvbgpnZXRjb250ZXh0KCkucHJlYyA9IDIyMAoKY2xhc3MgQzoKICAgIGRlZiBfX2luaXRfXyhzZWxmLCByPTAsIGk9MCk6CiAgICAgICAgaWYgaXNpbnN0YW5jZShyLEMpOiBzZWxmLnIsc2VsZi5pPXIucixyLmkKICAgICAgICBlbHNlOiBzZWxmLnIsc2VsZi5pPUQociksRChpKQogICAgZGVmIF9fYWRkX18oc2VsZix6KToKICAgICAgICB6PUMoeik7IHJldHVybiBDKHNlbGYucit6LnIsc2VsZi5pK3ouaSkKICAgIF9fcmFkZF9fPV9fYWRkX18KICAgIGRlZiBfX25lZ19fKHNlbGYpOiByZXR1cm4gQygtc2VsZi5yLC1zZWxmLmkpCiAgICBkZWYgX19zdWJfXyhzZWxmLHopOiByZXR1cm4gc2VsZistQyh6KQogICAgZGVmIF9fcnN1Yl9fKHNlbGYseik6IHJldHVybiBDKHopKy1zZWxmCiAgICBkZWYgX19tdWxfXyhzZWxmLHopOgogICAgICAgIHo9Qyh6KTsgcmV0dXJuIEMoc2VsZi5yKnouci1zZWxmLmkqei5pLHNlbGYucip6Lmkrc2VsZi5pKnoucikKICAgIF9fcm11bF9fPV9fbXVsX18KICAgIGRlZiBjb25qKHNlbGYpOiByZXR1cm4gQyhzZWxmLnIsLXNlbGYuaSkKICAgIGRlZiBfX3RydWVkaXZfXyhzZWxmLHopOgogICAgICAgIHo9Qyh6KTsgbj1zZWxmKnouY29uaigpOyBkPXoucip6LnIrei5pKnouaQogICAgICAgIHJldHVybiBDKG4uci9kLG4uaS9kKQogICAgZGVmIG1hZyhzZWxmKTogcmV0dXJuIChzZWxmLnIqc2VsZi5yK3NlbGYuaSpzZWxmLmkpLnNxcnQoKQogICAgZGVmIG91dChzZWxmKTogcmV0dXJuIFtmb3JtYXQoc2VsZi5yLCcuNjVFJyksZm9ybWF0KHNlbGYuaSwnLjY1RScpXQoKZGVmIHNjKHgpOgogICAgc3M9c3Q9eDsgY2M9Y3Q9RCgxKQogICAgZm9yIG4gaW4gcmFuZ2UoMSw0MDApOgogICAgICAgIHN0ICo9IC14KngvRCgyKm4qKDIqbisxKSk7IGN0ICo9IC14KngvRCgoMipuLTEpKjIqbikKICAgICAgICBzcys9c3Q7IGNjKz1jdAogICAgICAgIGlmIGFicyhzdCkrYWJzKGN0KTxEKCcxZS0yMjUnKTogYnJlYWsKICAgIHJldHVybiBzcyxjYwoKZGVmIHJvb3Qocyk6CiAgICB4PUQocykKICAgIGZvciBfIGluIHJhbmdlKDIwKToKICAgICAgICBzbixjcz1zYyh4KTsgZHg9KHNuLXgqY3MpLyh4KnNuKTsgeC09ZHgKICAgICAgICBpZiBhYnMoZHgpPEQoJzFlLTIxMCcpOiBicmVhawogICAgcmV0dXJuIHgKCmRlZiBiZXNzZWwocixuKToKICAgIHNuLGNzPXNjKHIpOyB5PVstY3MvciwtY3MvcioqMi1zbi9yXQogICAgZm9yIGwgaW4gcmFuZ2UoMSxuKTogeS5hcHBlbmQoRCgyKmwrMSkqeVstMV0vci15Wy0yXSkKICAgIGo9W107IGxlYWQ9RCgxKQogICAgZm9yIGwgaW4gcmFuZ2UobisxKToKICAgICAgICBpZiBsOiBsZWFkKj1yL0QoMipsKzEpCiAgICAgICAgdGVybT10b3RhbD1sZWFkCiAgICAgICAgZm9yIG0gaW4gcmFuZ2UoMSw0MDApOgogICAgICAgICAgICB0ZXJtICo9IC1yKnIvRCgyKm0qKDIqbCsyKm0rMSkpOyB0b3RhbCs9dGVybQogICAgICAgICAgICBpZiBhYnModGVybSk8YWJzKGxlYWQpKkQoJzFlLTIyNScpOiBicmVhawogICAgICAgIGouYXBwZW5kKHRvdGFsKQogICAgalsxXT1EKDApCiAgICBoPVtDKHUsdikgZm9yIHUsdiBpbiB6aXAoaix5KV0KICAgIGRoPVstaFsxXV0rW2hbbC0xXS1EKGwrMSkvcipoW2xdIGZvciBsIGluIHJhbmdlKDEsbisxKV0KICAgIGRqPVstalsxXV0rW2pbbC0xXS1EKGwrMSkvcipqW2xdIGZvciBsIGluIHJhbmdlKDEsbisxKV0KICAgIHJldHVybiBqLHksaCxkaixkaAoKZGVmIHBoYXNlKGwpOiByZXR1cm4gW0MoMSksQygwLDEpLEMoLTEpLEMoMCwtMSldW2wlNF0KCmRlZiBvcGVyYXRvcihtb2RlLG4sYSxiKToKICAgIGphLHlhLGhhLF8sXz1iZXNzZWwoYSxuKzMpOyBqYix5YixoYixfLF89YmVzc2VsKGIsbiszKQogICAgcT1baGJbbF0vaGFbbF0gZm9yIGwgaW4gcmFuZ2Uobis0KV0KICAgIGRlPVtDKDAsMiooeWJbbF0qamFbbF0tamJbbF0qeWFbbF0pLyhqYVtsXSoqMit5YVtsXSoqMikpIGZvciBsIGluIHJhbmdlKG4rNCldCiAgICBrYXA9W0QobCoobC0xKSkvRCgyKigyKmwrMSkpIGlmIG1vZGU9PScwMicgZWxzZSBEKChsLTEpKihsLTIpKS9EKDQqKDIqbCsxKSkgZm9yIGwgaW4gcmFuZ2Uobis0KV0KICAgIGQ9W3FbbCsyXS5jb25qKCktcVtsXS5jb25qKCkgZm9yIGwgaW4gcmFuZ2UobisyKV0KICAgIHA9W2thcFtsXSpkZVtsXS9kW2xdIGZvciBsIGluIHJhbmdlKG4rMildCiAgICB0PVstKGthcFtsKzJdKzEpKmRlW2wrMl0vZFtsXSBmb3IgbCBpbiByYW5nZShuKzIpXQogICAgcmV0dXJuIGphLGhhLHEsZGUsZCxwLHQKCmRlZiBpbnZlcnNlKHN0YXJ0LG4scCx0LGYpOgogICAgeD1bQygpIGZvciBfIGluIHJhbmdlKG4rMSldCiAgICBmb3IgcGFyaXR5IGluICgwLDEpOgogICAgICAgIG5zPWxpc3QocmFuZ2Uoc3RhcnQrcGFyaXR5LG4rMSwyKSk7IHB2PVtdOyB1cD1bXTsgcmhzPVtdCiAgICAgICAgZm9yIGksbCBpbiBlbnVtZXJhdGUobnMpOgogICAgICAgICAgICBkaWFnPUMoMSktdFtsLTJdK3BbbF07IHZhbHVlPWZbbC0yXS1mW2xdCiAgICAgICAgICAgIGlmIGk6CiAgICAgICAgICAgICAgICBtdWx0PS1wW2wtMl0vcHZbLTFdOyBkaWFnLT1tdWx0KnVwWy0xXTsgdmFsdWUtPW11bHQqcmhzWy0xXQogICAgICAgICAgICBwdi5hcHBlbmQoZGlhZyk7IHVwLmFwcGVuZCh0W2xdKTsgcmhzLmFwcGVuZCh2YWx1ZSkKICAgICAgICBmb3IgaSBpbiByYW5nZShsZW4obnMpLTEsLTEsLTEpOgogICAgICAgICAgICB4W25zW2ldXT0ocmhzW2ldLSh1cFtpXSp4W25zW2krMV1dIGlmIGkrMTxsZW4obnMpIGVsc2UgQygpKSkvcHZbaV0KICAgIHJldHVybiB4CgpkZWYgZmlyc3QobixhLGIpOgogICAgamEsaGEscSxkZSxkLHAsdD1vcGVyYXRvcignMDInLG4sYSxiKQogICAgZz1bcGhhc2UobCkuY29uaigpKmhhW2xdKmRlW2xdLzQgZm9yIGwgaW4gcmFuZ2Uobis0KV0KICAgIGY9WyhnW2xdLWdbbCsyXSkvZFtsXSBmb3IgbCBpbiByYW5nZShuKzIpXQogICAgeD1pbnZlcnNlKDIsbixwLHQsZik7IGM9W10KICAgIGZvciBsIGluIHJhbmdlKG4rMSk6CiAgICAgICAgdj0oLWwqKGwtMSkqeFtsXSsyKigyKmwrMSkqc3VtKHhbbCsyOjoyXSxDKCkpLSgyKmwrMSkqcGhhc2UobCkuY29uaigpKmphW2xdKS9oYVtsXS5jb25qKCkKICAgICAgICBjLmFwcGVuZCh2LmNvbmooKSkKICAgIHJldHVybiBbeFtsXS9oYVtsXSBmb3IgbCBpbiByYW5nZShuKzEpXSxjLHgKCmRlZiBwb2x5X2Jhc2lzKG4pOgogICAgcHM9W1tRKDEpXSxbUSgwKSxRKDEpXV0KICAgIGZvciBsIGluIHJhbmdlKDEsbik6CiAgICAgICAgcD1bUSgwKV0qKGwrMikKICAgICAgICBmb3IgaSx2IGluIGVudW1lcmF0ZShwc1tsXSk6IHBbaSsxXSs9USgyKmwrMSxsKzEpKnYKICAgICAgICBmb3IgaSx2IGluIGVudW1lcmF0ZShwc1tsLTFdKTogcFtpXS09UShsLGwrMSkqdgogICAgICAgIHBzLmFwcGVuZChwKQogICAgcmV0dXJuIHBzCgpkZWYgYWRkKGEsYik6CiAgICBjPWxpc3QoYSkrW0MoKV0gKiBtYXgoMCxsZW4oYiktbGVuKGEpKQogICAgZm9yIGksdiBpbiBlbnVtZXJhdGUoYik6IGNbaV09Y1tpXSt2CiAgICByZXR1cm4gYwpkZWYgbXVsKGEsYik6CiAgICBjPVtDKCkgZm9yIF8gaW4gcmFuZ2UobGVuKGEpK2xlbihiKS0xKV0KICAgIGZvciBpLHYgaW4gZW51bWVyYXRlKGEpOgogICAgICAgIGZvciBqLHcgaW4gZW51bWVyYXRlKGIpOiBjW2kral09Y1tpK2pdK3YqdwogICAgcmV0dXJuIGMKZGVmIG9tdChhKTogcmV0dXJuIGFkZChhLFtDKCksQygpXStbLXYgZm9yIHYgaW4gYV0pCmRlZiBmZCh2KTogcmV0dXJuIEQodi5udW1lcmF0b3IpL0Qodi5kZW5vbWluYXRvcikKZGVmIGFuZ3VsYXIoY29lZixwcyxkZXJpdj0wKToKICAgIG91dD1bQygpIGZvciBfIGluIGNvZWZdCiAgICBmb3IgbCx2IGluIGVudW1lcmF0ZShjb2VmKToKICAgICAgICBmb3IgaSBpbiByYW5nZShkZXJpdixsZW4ocHNbbF0pKToKICAgICAgICAgICAgdz1wc1tsXVtpXQogICAgICAgICAgICBmb3IgeiBpbiByYW5nZShkZXJpdik6IHcqPWktegogICAgICAgICAgICBvdXRbaS1kZXJpdl09b3V0W2ktZGVyaXZdK3YqZmQodykKICAgIHJldHVybiBvdXQKZGVmIGRlcml2YXRpdmUocCk6IHJldHVybiBbaSpwW2ldIGZvciBpIGluIHJhbmdlKDEsbGVuKHApKV0KZGVmIGxlZ2VuZHJlKHAscHMpOgogICAgcmVtPWxpc3QocCk7IG91dD1bQygpIGZvciBfIGluIHBdCiAgICBmb3IgbCBpbiByYW5nZShsZW4ocCktMSwtMSwtMSk6CiAgICAgICAgdj1yZW1bbF0vZmQocHNbbF1bbF0pOyBvdXRbbF09dgogICAgICAgIGZvciBpLHcgaW4gZW51bWVyYXRlKHBzW2xdKTogcmVtW2ldPXJlbVtpXS12KmZkKHcpCiAgICByZXR1cm4gb3V0CmRlZiBSX3Byb2plY3Rpb24oQixwcyk6CiAgICAjIEFudGlkZXJpdmF0aXZlIGFuZCBvcmRpbmFyeSBMZWdlbmRyZSBleHBhbnNpb246IEI9c3VtIFNfbCBQX2wnLgogICAgcmV0dXJuIGxlZ2VuZHJlKFtDKCldK1t2LyhpKzEpIGZvciBpLHYgaW4gZW51bWVyYXRlKEIpXSxwcykKCmRlZiBzb3VyY2VzKHIsZSxjLHBzKToKICAgIG49bGVuKGUpLTE7IGoseSxoLGRqLGRoPWJlc3NlbChyLG4pCiAgICBFPWFuZ3VsYXIoW2VbbF0qaFtsXSBmb3IgbCBpbiByYW5nZShuKzEpXSxwcywyKQogICAgRXI9YW5ndWxhcihbZVtsXSpkaFtsXSBmb3IgbCBpbiByYW5nZShuKzEpXSxwcywyKQogICAgVT1hbmd1bGFyKFsoMipsKzEpKnBoYXNlKGwpKmRqW2xdK2NbbF0qZGhbbF0gZm9yIGwgaW4gcmFuZ2UobisxKV0scHMpCiAgICBBPWpbMF0KICAgICMgUy9yaG89IC0yIEUgKGNvbmooVSktKDEtdF4yKUVyKS9BLgogICAgU2Jhc2U9Wy0yKnYvQSBmb3IgdiBpbiBtdWwoRSxhZGQoW3YuY29uaigpIGZvciB2IGluIFVdLFstdiBmb3IgdiBpbiBvbXQoRXIpXSkpXQogICAgIyBnL3Jobz0gMiBJbShFIFUrKDEtdF4yKWNvbmooRSlFcikvQS4KICAgIEdiYXNlPVtDKDIqdi5pL0EpIGZvciB2IGluIGFkZChtdWwoRSxVKSxvbXQobXVsKFt2LmNvbmooKSBmb3IgdiBpbiBFXSxFcikpKV0KICAgIFM9Ul9wcm9qZWN0aW9uKFNiYXNlLHBzKTsgZz1SX3Byb2plY3Rpb24oR2Jhc2UscHMpCiAgICBtaXNtYXRjaD1bXQogICAgZm9yIGwgaW4gcmFuZ2UobisxKToKICAgICAgICB2PS1sKihsLTEpKmVbbF0qaFtsXSsyKigyKmwrMSkqc3VtKChlW21dKmhbbV0gZm9yIG0gaW4gcmFuZ2UobCsyLG4rMSwyKSksQygpKQogICAgICAgIHU9KDIqbCsxKSpwaGFzZShsKSpqW2xdK2NbbF0qaFtsXQogICAgICAgIG1pc21hdGNoLmFwcGVuZCgodi11LmNvbmooKSkubWFnKCkpCiAgICByZXR1cm4gUyxbdi5yIGZvciB2IGluIGddLG1heChtaXNtYXRjaCkKCmRlZiBjb3VwbGVkKG4sYSxiLHNhLHNiKToKICAgIGphLGhhLHEsZGUsZCxwLHQ9b3BlcmF0b3IoJzEzJyxuLGEsYikKICAgIHNhPXNhK1tDKCldKihuKzQtbGVuKHNhKSk7IHNiPXNiK1tDKCldKihuKzQtbGVuKHNiKSkKICAgIGc9WyhzYltsXS1xW2xdLmNvbmooKSpzYVtsXSkvKDQqKDIqbCsxKSkgZm9yIGwgaW4gcmFuZ2Uobis0KV0KICAgIGY9WyhnW2xdLWdbbCsyXSkvZFtsXSBmb3IgbCBpbiByYW5nZShuKzIpXQogICAgeD1pbnZlcnNlKDMsbixwLHQsZik7IGRvdXQ9W107IHJlc2lkdWFsPVtdCiAgICBmb3IgbCBpbiByYW5nZSgxLG4rMSk6CiAgICAgICAgZGM9KC0obC0xKSoobC0yKSp4W2xdKzQqKDIqbCsxKSpzdW0oeFtsKzI6OjJdLEMoKSktc2FbbF0pL2hhW2xdLmNvbmooKQogICAgICAgIGRvdXQuYXBwZW5kKGRjLmNvbmooKSpoYVtsXSkKICAgICAgICBsaHM9c3VtKCgocVttXS1xW2xdLmNvbmooKSkqeFttXSBmb3IgbSBpbiByYW5nZShsKzIsbisxLDIpKSxDKCkpCiAgICAgICAgcmhzPUQoKGwtMSkqKGwtMikpL0QoNCooMipsKzEpKSpkZVtsXSp4W2xdK2dbbF0KICAgICAgICByZXNpZHVhbC5hcHBlbmQoKGxocy1yaHMpLm1hZygpL3FbbF0ubWFnKCkpCiAgICByZXR1cm4geCxbQygpXStkb3V0LG1heChyZXNpZHVhbCkKCmRlZiBydW4obik6CiAgICBhLGI9cm9vdCgnNC41Jykscm9vdCgnNy43Jyk7IGUsYyx4PWZpcnN0KG4sYSxiKQogICAgcHM9cG9seV9iYXNpcygyKm4rNSkKICAgICMgRXhhY3QgTTAyL00xMy9NMjQgYW5ndWxhciBpZGVudGl0aWVzIHdpdGggcmF0aW9uYWwtb25seSBhcml0aG1ldGljLgogICAgY2hlY2tzPVtdCiAgICBkZWYgZGVyaXYocCxvcmRlcik6CiAgICAgICAgZm9yIF8gaW4gcmFuZ2Uob3JkZXIpOiBwPWRlcml2YXRpdmUocCkKICAgICAgICByZXR1cm4gcAogICAgZm9yIG9yZGVyIGluICgwLDEsMik6CiAgICAgICAgZm9yIGwgaW4gcmFuZ2Uob3JkZXIrMiw0MSk6CiAgICAgICAgICAgIGhpZ2g9ZGVyaXYocHNbbF0sb3JkZXIrMikKICAgICAgICAgICAgbGVmdD1oaWdoK1tRKDApXSoyCiAgICAgICAgICAgIGZvciBpLHYgaW4gZW51bWVyYXRlKGhpZ2gpOiBsZWZ0W2krMl0tPXYKICAgICAgICAgICAgcmlnaHQ9Wy0obC1vcmRlcikqKGwtb3JkZXItMSkqdiBmb3IgdiBpbiBkZXJpdihwc1tsXSxvcmRlcildCiAgICAgICAgICAgIGZvciBqIGluIHJhbmdlKG9yZGVyLGwtMSk6CiAgICAgICAgICAgICAgICBpZiAobC1qKSUyPT0wOgogICAgICAgICAgICAgICAgICAgIGZvciBpLHYgaW4gZW51bWVyYXRlKGRlcml2KHBzW2pdLG9yZGVyKSk6IHJpZ2h0W2ldKz0yKihvcmRlcisxKSooMipqKzEpKnYKICAgICAgICAgICAgYXNzZXJ0IGxlZnQ9PXJpZ2h0CiAgICAgICAgICAgIGNoZWNrcy5hcHBlbmQoW29yZGVyLGxdKQogICAgc2EsZ2EsbWE9c291cmNlcyhhLGUsYyxwcyk7IHNiLGdiLG1iPXNvdXJjZXMoYixlLGMscHMpCiAgICBubj0yKm4rMTI7IHh4LGRkLHJlcz1jb3VwbGVkKG5uLGEsYixzYSxzYikKICAgIGphLHlhLGhhLF8sXz1iZXNzZWwoYSxubik7IGpiLHliLGhiLF8sXz1iZXNzZWwoYixubikKICAgIHNjYWxhcj1bXQogICAgZm9yIGwgaW4gKDIsMyw0LDgsMTIsMjAsMzAsNDApOgogICAgICAgIGRldD15YVtsXSpqYltsXS15YltsXSpqYVtsXQogICAgICAgIHJyPShnYVtsXSpqYltsXS1nYltsXSpqYVtsXSkvZGV0CiAgICAgICAgc3M9KHlhW2xdKmdiW2xdLXliW2xdKmdhW2xdKS9kZXQKICAgICAgICBzY2FsYXIuYXBwZW5kKHsnZGVncmVlJzpsLCdyJzpzdHIocnIpLCdzJzpzdHIoc3MpLCdKX3JlZ3VsYXJfY29lZmZpY2llbnQnOkMoMCxzcykub3V0KCksJ3F1YWRyYXRpY19vdXRnb2luZ19yZXBhaXJlZF90cmFjZSc6KEMocnIpKmhhW2xdKS5vdXQoKSwnY3ViaWNfcmVxdWlyZWRfb3V0Z29pbmdfdHJhY2UnOihDKDMqcnIsNipzcykqaGFbbF0pLm91dCgpfSkKICAgIHJldHVybiB7J3N0YXR1cyc6J0RJQUdOT1NUSUNfT05MWV9OT1RfQ0VSVElGSUVEX05VTUVSSUMnLCdwcmVjaXNpb24nOmdldGNvbnRleHQoKS5wcmVjLCdOX2ZpcnN0JzpuLCdOX2NvdXBsZWQnOm5uLAogICAgICAgICdyb290cyc6W3N0cihhKSxzdHIoYildLCdsaW5lYXJfZTInOmVbMl0ub3V0KCksJ2ZpcnN0X3dhbGxfbWlzbWF0Y2gnOltzdHIobWEpLHN0cihtYildLAogICAgICAgICdjb3VwbGVkX2VsaW1pbmF0ZWRfcmVzaWR1YWxfbm9ybWFsaXplZCc6c3RyKHJlcyksJ2V4YWN0X0wxM19pZGVudGl0eV9kZWdyZWVzJzpjaGVja3MsCiAgICAgICAgJ00xM19zZWxlY3RlZCc6W3snZGVncmVlJzpsLCdFX2hfaW5uZXInOnh4W2xdLm91dCgpLCdEX2hfaW5uZXInOmRkW2xdLm91dCgpfSBmb3IgbCBpbiAoMSwyLDMsNCw4LDEyLDIwLDMwLDQwLDYwKSBpZiBsPD1ubl0sCiAgICAgICAgJ00xM19hbGxfRV9oX2lubmVyJzpbdi5vdXQoKSBmb3IgdiBpbiB4eF0sJ00xM19hbGxfRF9oX2lubmVyJzpbdi5vdXQoKSBmb3IgdiBpbiBkZF0sCiAgICAgICAgJ3NjYWxhcl9zZWxlY3RlZCc6c2NhbGFyLCdzb3VyY2VfaW5uZXInOlt2Lm91dCgpIGZvciB2IGluIHNhXSwnc291cmNlX291dGVyJzpbdi5vdXQoKSBmb3IgdiBpbiBzYl0sCiAgICAgICAgJ2xpbWl0YXRpb25zJzpbJ0Zpbml0ZSBmaXJzdC1vcmRlciBwbGFuZSBleHBhbnNpb24gYW5kIGZpbml0ZSBzZWNvbmQgY291cGxlZCBzb2x2ZS4nLCdSb3VuZGVkIERlY2ltYWwgZGF0YTsgbm8gZW5jbG9zdXJlIGFuZCBubyBpbmZpbml0ZS1zb3VyY2UgbG93ZXIgYm91bmQuJywnTm8gY29uY2x1c2lvbiBhYm91dCBRVEFJTCBvciBleGFjdCBwaHlzaWNhbCBmYXItZmllbGQgZXF1YWxpdHkuJ119CgppZiBfX25hbWVfXz09J19fbWFpbl9fJzoKICAgIG5zPVtpbnQodikgZm9yIHYgaW4gKHN5cy5hcmd2WzFdIGlmIGxlbihzeXMuYXJndik+MSBlbHNlICc0MCw2MCcpLnNwbGl0KCcsJyldCiAgICByZXBvcnRzPVtdCiAgICBmb3IgbiBpbiBuczoKICAgICAgICByPXJ1bihuKTsgcmVwb3J0cy5hcHBlbmQocikKICAgICAgICBwcmludChqc29uLmR1bXBzKHtrOnJba10gZm9yIGsgaW4gWydzdGF0dXMnLCdOX2ZpcnN0JywnTl9jb3VwbGVkJywnbGluZWFyX2UyJywnZmlyc3Rfd2FsbF9taXNtYXRjaCcsJ2NvdXBsZWRfZWxpbWluYXRlZF9yZXNpZHVhbF9ub3JtYWxpemVkJywnTTEzX3NlbGVjdGVkJ119LGluZGVudD0yKSxmbHVzaD1UcnVlKQogICAgb3V0PVBhdGgoX19maWxlX18pLnJlc29sdmUoKS5wYXJlbnRzWzNdLydsb2dzL3JlbGF5MDAxL2NvbnRpbnVhdGlvbl8wMTZfYWN0dWFsX3NvdXJjZS9xdWFkcmF0aWNfZGlhZ25vc3RpY3MuanNvbicKICAgIG91dC53cml0ZV90ZXh0KGpzb24uZHVtcHMocmVwb3J0cyxpbmRlbnQ9MikrJ1xuJyxlbmNvZGluZz0ndXRmLTgnKQogICAgcHJpbnQoc3RyKG91dCksZmx1c2g9VHJ1ZSkKDQo="
    },
    {
      "name": "algebra_checks.py",
      "bytes": 2384,
      "sha256": "1bf4432a8264617248d49d5648e0f428e24ea513df7ff676d5cdf55aafbdb354",
      "base64": "IiIiRXhhY3QgcmF0aW9uYWwgY2hlY2sgb2YgZGlyZWN0IGNvbXBsZXggbXVsdGlwbGljYXRpb24gdnMgYWxsLXNoZWxsIHJlaW5kZXhpbmcuCkFyYml0cmFyeSByYXRpb25hbCB0ZXN0IHZlY3RvcnMgY2hlY2sgYWxnZWJyYSBvbmx5LCBub3QgcGh5c2ljYWwgc29sdmFiaWxpdHkuCiIiIgppbXBvcnQgc3lzCnN5cy5kb250X3dyaXRlX2J5dGVjb2RlPVRydWUKZnJvbSBmcmFjdGlvbnMgaW1wb3J0IEZyYWN0aW9uIGFzIEYKZnJvbSBwYXRobGliIGltcG9ydCBQYXRoCmltcG9ydCBqc29uLGhhc2hsaWIKaW1wb3J0IG1hdGNoZWRfc291cmNlIGFzIG0KCmRlZiBhZGQoYSxiKTogcmV0dXJuIChhWzBdK2JbMF0sYVsxXStiWzFdKQpkZWYgbXVsKGEsYik6IHJldHVybiAoYVswXSpiWzBdLWFbMV0qYlsxXSxhWzBdKmJbMV0rYVsxXSpiWzBdKQpkZWYgY29uaihhKTogcmV0dXJuIChhWzBdLC1hWzFdKQpkZWYgc2NhbGUoYSxiKTogcmV0dXJuIChhWzBdKmIsYVsxXSpiKQpwaD1bKEYoMSksRigwKSksKEYoMCksRigtMSkpLChGKC0xKSxGKDApKSwoRigwKSxGKDEpKV0KTj05CnBzPW0ucS5wb2x5X2Jhc2lzKDIqTis0KQpVPVtGKDIqaSsxLGkrMSkgZm9yIGkgaW4gcmFuZ2UoTisxKV0KVj1bRihpKmktMyxpKzIpIGZvciBpIGluIHJhbmdlKE4rMSldCkQ9W0YoMyppLTIsaSszKSBmb3IgaSBpbiByYW5nZShOKzEpXQpUPVtGKGkqKjMtNSxpKzQpIGZvciBpIGluIHJhbmdlKE4rMSldClVbMF09VVsxXT1WWzBdPVZbMV09RigwKQpFPVsoRigwKSxGKDApKSBmb3IgXyBpbiByYW5nZShOKzEpXQpCPVsoRigwKSxGKDApKSBmb3IgXyBpbiByYW5nZShOKzEpXQpmb3IgaSBpbiByYW5nZShOKzEpOgogICAgeD1tdWwocGhbaSU0XSwoVVtpXSxWW2ldKSk7IHo9bXVsKHBoW2klNF0sKERbaV0sVFtpXSkpCiAgICBmb3Igayx2IGluIGVudW1lcmF0ZShtLmRlcml2KG0uZGVyaXYocHNbaV0pKSk6IEVba109YWRkKEVba10sc2NhbGUoeCx2KSkKICAgIGZvciBrLHYgaW4gZW51bWVyYXRlKHBzW2ldKTogQltrXT1hZGQoQltrXSxzY2FsZSh6LHYpKQpwb2w9W0YoMCldKigyKk4rMSkKZm9yIGkseCBpbiBlbnVtZXJhdGUoRSk6CiAgICBmb3Igaix5IGluIGVudW1lcmF0ZShCKTogcG9sW2kral0rPTIqbXVsKGNvbmooeCkseSlbMV0KZGVmIGdldCh2LGkpOiByZXR1cm4gdltpXSBpZiAwPD1pPD1OIGVsc2UgRigwKQpjaGVja3M9W10KZm9yIGwgaW4gcmFuZ2UoMSwyKk4sMik6CiAgICBkaXJlY3Q9RigyKmwrMSwyKmwqKGwrMSkpKm0ubW9tZW50KG0ucHJvZHVjdChtLnByb2R1Y3QocG9sLFtGKDEpLEYoMCksRigtMSldKSxtLmRlcml2KHBzW2xdKSkpCiAgICBwYWlyZWQ9RigwKQogICAgZm9yIHMgaW4gcmFuZ2UoTisxKToKICAgICAgICB0b3RhbD1sKzErMipzCiAgICAgICAgZm9yIGogaW4gcmFuZ2UoMix0b3RhbCsxKToKICAgICAgICAgICAgbj10b3RhbC1qCiAgICAgICAgICAgIGE9KG0ua2VybmVsX2ludGVncmFsKGwsbisyLGotMixwcykqZ2V0KFUsbisyKSpnZXQoVCxqLTIpCiAgICAgICAgICAgICAgIGlmIG4rMjw9TiBhbmQgai0yPD1OIGVsc2UgRigwKSkKICAgICAgICAgICAgYj0obS5rZXJuZWxfaW50ZWdyYWwobCxqLG4scHMpKmdldChWLGopKmdldChELG4pCiAgICAgICAgICAgICAgIGlmIGo8PU4gYW5kIG48PU4gZWxzZSBGKDApKQogICAgICAgICAgICBwYWlyZWQrPTIqKC0xKSoqKChsKzEpLy8yK3MraikqKGEtYikKICAgIGFzc2VydCBkaXJlY3Q9PXBhaXJlZCwobCxkaXJlY3QscGFpcmVkKQogICAgY2hlY2tzLmFwcGVuZCh7J29kZF9kZWdyZWUnOmwsJ2RpcmVjdF9leGFjdCc6c3RyKGRpcmVjdCksJ2FsbF9zaGVsbF9yZWluZGV4ZWRfZXhhY3QnOnN0cihwYWlyZWQpfSkKb3V0PXsna2luZCc6J0VYQUNUX1JBVElPTkFMX0FMR0VCUkFfVEVTVCcsJ04nOk4sJ2NoZWNrcyc6Y2hlY2tzLAogICAgICdzY29wZSc6J0luZGVwZW5kZW50IHBvbHlub21pYWwgY29tcGxleCBwcm9kdWN0IHZzIHNpZ25lZCBzaGlmdGVkIGtlcm5lbDsgYXJiaXRyYXJ5IHZlY3RvcnMsIG5vdCBhbiBpbmZpbml0ZS10YWlsIGNlcnRpZmljYXRlLicsCiAgICAgJ3NvdXJjZV9zaGEyNTYnOmhhc2hsaWIuc2hhMjU2KFBhdGgoX19maWxlX18pLnJlYWRfYnl0ZXMoKSkuaGV4ZGlnZXN0KCl9CmRlc3Q9UGF0aChfX2ZpbGVfXykucmVzb2x2ZSgpLnBhcmVudHNbM10vJ2xvZ3MvcmVsYXkwMDEvY29udGludWF0aW9uXzAxNl9hY3R1YWxfc291cmNlL2FsZ2VicmFfY2hlY2tzLmpzb24nCmlmIGRlc3QuZXhpc3RzKCk6IHJhaXNlIEZpbGVFeGlzdHNFcnJvcihkZXN0KQpkZXN0LndyaXRlX3RleHQoanNvbi5kdW1wcyhvdXQsaW5kZW50PTIpKydcbicsZW5jb2Rpbmc9J3V0Zi04JykKcHJpbnQoanNvbi5kdW1wcyhvdXQsaW5kZW50PTIpKQo="
    }
  ]
}

```


# Complete accompanying file: decode_sources.py

```python
"""Decode every complete M97 source byte into a NEW reproduction tree; do not execute."""
from pathlib import Path
import argparse,base64,hashlib,json

def unique(pairs):
    out={}
    for k,v in pairs:
        if k in out: raise ValueError('Duplicate JSON key: '+k)
        out[k]=v
    return out
ap=argparse.ArgumentParser(description=__doc__)
ap.add_argument('--bundle',type=Path,required=True)
ap.add_argument('--new-root',type=Path,required=True)
a=ap.parse_args()
v=json.loads(a.bundle.read_bytes().decode('utf-8-sig'),object_pairs_hook=unique)
assert v['format']=='COMPLETE_RAW_SOURCE_BASE64_V1'
required={"certify_blocks.py","matched_source.py","quadratic_base.py","algebra_checks.py"}
assert {x['name'] for x in v['files']}==required and len(v['files'])==4
raws={}
for x in v['files']:
    b=base64.b64decode(x['base64'],validate=True)
    assert base64.b64encode(b).decode('ascii')==x['base64']
    assert len(b)==x['bytes'] and hashlib.sha256(b).hexdigest()==x['sha256']
    raws[x['name']]=b
root=a.new_root.resolve()
assert not root.exists(), 'Never overwrite an author directory, existing output or previous attempt'
dst=root/'results/relay001/continuation_016_actual_source'
logs=root/'logs/relay001/continuation_016_actual_source'
dst.mkdir(parents=True);logs.mkdir(parents=True)
for name,b in raws.items():
    with (dst/name).open('xb') as f:f.write(b)
    assert (dst/name).read_bytes()==b
print(json.dumps({'decoded':[{'name':k,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()} for k,b in raws.items()],'new_root':str(root),'source_executed':False},indent=2))

```


# Complete accompanying file: COMPUTATIONAL_GROUNDING.md

```text
# Explicit current computational grounding for all complete inherited proofs

This is a new author rebinding, not a claim of historical byte identity.
The normative current executable is the full 8670-byte certify_blocks.py,
SHA 417fee98d818877f0c29f28317ec2c8a7371141d87c72cf4ff8c592fd870a5b1.
The complete actual current M02 output is 125460 bytes,
SHA 7dfe6350e70cb77a6b6d0450755a66b6291be9cba954c2651d1c0f53f1445472.
All source bytes are supplied in SOURCE_BYTES.json; decode by binary writes.
The old tail 8666-byte code SHA is
6b87f6a3826d6c89ca4783126378da1800156d758f099dda9c1921a654f0cf94;
its old raw output SHA is
c5de86f8fd92cb81f6098a220d0b34c9ee13ebd0ea9713f9cb53aa033e55da8f.
Those historical files and both failed audits remain unchanged. No previous
mathematical acceptance or verifier reconstruction is a premise.

The only source differences between the tail implementation, generic staged
implementation and current certify_blocks.py are the destination log-path
constant and blank-line layout. The exact text diffs follow; an independent
AST comparison with only that destination string canonicalized is equal.
All current M02 raw JSON values except source_sha256 exactly equal the old
tail M02 values. The full current raw certificate is supplied, not a hash
substitution or selected subset. Its source hash must reproduce as written.

For the full tail proof and the m=0 specialization of the full generic
proof, every reference to finite roots, interval pivots, row bounds and the
tail rational inequality is grounded in THIS current program in mode 02
and THIS raw output. Its precision, exact interval rounding, root isolation,
finite dimensions, coefficients, LU recurrence, inverse norms and rational
tail computation are the same mathematical algorithm; the full source and
proof explain each required inequality and must be independently checked.
For the older m0-only proof's historical certify_linear.py/linear_certificate
names, use the same stated m0 finite inequalities, checked anew by the
current mode-02 implementation and raw block rows. This does NOT claim that
certify_linear.py has identical source bytes or metadata to certify_blocks.
The full old proof remains intact to supply its infinite-tail, head joining,
first-wall reconstruction and outgoing convergence derivations. The current
tail Lemma1 and actual-source Lemma0 also reconstruct their M02 use fully.
No missing old numerical output is substituted as an asserted premise.

The generic source document also contains m=1,2,3 paired-block assertions,
changed incidences and higher jets. They are included as intact historical
context, but neither those assertions nor their M13/M24/M35 computations are
premises or newly submitted claims in this M02/actual-quadratic packet. In
contrast EVERY mathematical statement in the full current tail proof and
METHOD, including exact entire order 1/3 and type, and EVERY mathematical
statement in the full current actual-source proof and METHOD are in scope.
The three original scalar-source bridges are now proved explicitly in the
NEW AUTHOR_BRIDGE_REPAIR, before any appeal to those consequences.

## Exact tail-to-current text diff (newline normalization only for display)

```diff
--- historical_tail/certify_blocks.py
+++ current_actual_source/certify_blocks.py
@@ -178,9 +178,10 @@
             'tail_exact_rational':[str(tail_bound.numerator),str(tail_bound.denominator)],
             'blocks':certificates,
             'scope':'Exact finite inequalities for M02, M13, M24 or M35; uniform infinite-tail argument is separate proof text. No nonlinear pair, original alternative, or verifier acceptance.'}
-    dest=Path(__file__).resolve().parents[3]/('logs/relay001/continuation_016_tail_attack/block_'+mode+'_certificate.json')
+    dest=Path(__file__).resolve().parents[3]/('logs/relay001/continuation_016_actual_source/block_'+mode+'_certificate.json')
     dest.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
     print(json.dumps({k:v for k,v in report.items() if k not in ('blocks','tail_exact_rational')},indent=2))
 
 if __name__=='__main__': main()
 
+

```

## Exact generic-to-current text diff

```diff
--- historical_generic/certify_blocks.py
+++ current_actual_source/certify_blocks.py
@@ -178,8 +178,10 @@
             'tail_exact_rational':[str(tail_bound.numerator),str(tail_bound.denominator)],
             'blocks':certificates,
             'scope':'Exact finite inequalities for M02, M13, M24 or M35; uniform infinite-tail argument is separate proof text. No nonlinear pair, original alternative, or verifier acceptance.'}
-    dest=Path(__file__).resolve().parents[3]/('logs/relay001/continuation_016_quadratic_continue/block_'+mode+'_certificate.json')
+    dest=Path(__file__).resolve().parents[3]/('logs/relay001/continuation_016_actual_source/block_'+mode+'_certificate.json')
     dest.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
     print(json.dumps({k:v for k,v in report.items() if k not in ('blocks','tail_exact_rational')},indent=2))
 
 if __name__=='__main__': main()
+
+

```

```


# Complete accompanying file: TAIL_COMPLETE_PROOF.md

```text
# Sharp radiation remainder and the actual quadratic obstruction

Author candidate for separate root audit. No helper or verifier was called.
RH_MODE=RETHLAS_ONLY; DEVICE=A; required model policy gpt-6-astra/ultra;
effective backend identity remains UNVERIFIED. History visibility: original
target first, independent native-memory assessment second, matching selected
references third, then public retrieval and this lane's work.

This is an infinite-degree attack on the original actual quadratic QTAIL.
It constructs no higher wall jet and changes no incident path. The original
fixed-plane alternatives are not resolved. The new positive results below
concern the actual selected first derivative, its sharp radiation remainder,
and necessary conditions for its actual nonlinear source. In particular,
the nonzero remainder theorem is NOT a nonrapid-tail theorem for QTAIL.

# Definitions

Use the fixed physical frame (e1,e2,d), r=k|x|, t=x dot d/|x| and
rho=sqrt(1-t^2). Thus p=exp(irt) is precisely the coefficient-one prescribed
plane wave. Let a<b be the first two positive zeros of j1 and A_r=j1'(r).
The seed j1(r)rho exp(i phi) is auxiliary. No physical normalization changes.

The radial normalization, Legendre polynomials P_l(1)=1, and associated
functions R_l^(m)=rho^m P_l^(m) are as in the matching PROOF.md. Explicitly,

    j_l(r)=r^l sum_{v>=0}(-r^2/2)^v/[v!(2l+2v+1)!!],
    y_0=-cos(r)/r, y_1=-cos(r)/r^2-sin(r)/r,
    y_(l+1)=(2l+1)y_l/r-y_(l-1), h_l=j_l+i y_l.

Set B_l=(2l-1)!!, alpha=a/b, c=alpha^2, beta=b^2/a and
C_a=(b/a)/[2(1-c)]. Throughout, l tending to infinity means every integer
degree, not a fitted or selected finite subsequence. O-constants depend only
on the fixed a,b (and, when indicated, a fixed radius). The proofs give
uniform remainder inequalities, not merely a formal asymptotic expansion.

Write q_l=h_l(b)/h_l(a), delta_l=q_l-conjugate(q_l),
d_l=conjugate(q_(l+2))-conjugate(q_l), and

    kappa_l=l(l-1)/[2(2l+1)],
    p_l=kappa_l delta_l/d_l,
    t_l=-(kappa_(l+2)+1)delta_(l+2)/d_l,
    G_l=(-i)^l [j_l(b)-conjugate(q_l)j_l(a)]/2,
    f_l=(G_l-G_(l+2))/d_l.                         (1)

The actual selected outgoing first field is

    F=u+v exp(2i phi),
    u=p+sum c_l h_l P_l,
    v=sum_(l>=2) e_l h_l rho^2 P_l'',
    x_l=e_l h_l(a), x_0=x_1=0.                    (2)

Here the c_l are scattering coefficients, distinct from the constant c.
At r=a,b, v=conjugate(u). Put X_l(r)=e_l h_l(r) and
E_r(t)=sum X_l(r)P_l''(t), so v=rho^2 E_r.

# Lemma 1: the actual infinite M02 solution is well defined

## statement

Equations (1)--(2) determine one bounded x, and it is factorial:
|x_l|<=C K^l/l!. It obeys, in every degree l>=2,

    -p_(l-2)x_(l-2)+(1-t_(l-2)+p_l)x_l+t_l x_(l+2)
                                      =f_(l-2)-f_l.       (3)

The reconstructed c_l h_l(a) are also factorial. Both walls satisfy the
full equation v=conjugate(u), including degrees zero and one and both poles.

## dependencies and proof

Here is the part of the matching author argument actually used, reconstructed
with this lane's freshly executed exact M02 arithmetic. The Legendre equation
and tP_l'=lP_l+sum_(j<=l-2, parity)(2j+1)P_j give

    rho^2 P_l''=-l(l-1)P_l
                       +2 sum_(j<=l-2, parity)(2j+1)P_j.  (4)

Project the two wall equations and eliminate conjugate(c_j). The result is

    sum_(l>=j+2, parity)(q_l-conjugate(q_j))x_l
                                  =kappa_j delta_j x_j+G_j. (5)

The incident plane coefficients are (2j+1)i^j j_j(r), obtained by Rodrigues'
formula and j integrations by parts. The identity
j_j(b)-conjugate(q_j)j_j(a)=delta_j h_j(a)/2 checks (1)'s normalization.
Subtract adjacent parity equations twice to obtain (3).

The following radial estimates follow by multiplying the finite h formula
in Lemma 2 and using the displayed j series:

    |h_l(r)|^2=r^-2 sum_(v=0)^l (l+v)!/(l-v)!
                                  * (2v)!/[v!^2(2r)^(2v)],
    B_l/r^(l+1)<=|h_l(r)|<=B_l/r^(l+1) exp(r^2/(l+1)),
    |j_l(r)|<=r^l/(2l+1)!! exp(r^2/[2(2l+3)]).             (6)

For example, the positive coefficients in the first formula satisfy
C_0=1 and C_(v+1)=(2v+1)[l(l+1)-v(v+1)]C_v/[2(v+1)].
Comparison of terms descending from C_l=B_l^2 gives (6).
For j>=128 define

    eps_j=2*8^(2j+1)/[(2j-1)!!(2j+1)!!].

The bounds 4<a<9/2, 77/10<b<8, alpha<3/5 and (6) imply

    |q_(j+2)/q_j|<3/4, |d_j|>|q_j|/4,
    |delta_j/q_j|<=4 eps_j,
    |p_j|<=4j eps_j, |t_j|<=4(j+6)eps_(j+2),
    eps_(j+1)/eps_j=64/[(2j+1)(2j+3)]<1/1000.           (7)

The first ratio follows from (9/25) exp(2/3)<18/25; the other inequalities
are direct quotient and reverse-triangle estimates. The actual forcing f
is factorial since |q_j|^-1<=C(b/a)^(j+1). All quantities in the head
2..129 and d_0..d_131 were evaluated with integer interval arithmetic in
this lane's certify_blocks.py 02. The root enclosures, every interval LU
pivot, and row bounds are preserved in evidence/block_02_certificate.json.
The complex coefficient-l1 inverse bound is strictly less than 13.

For completeness the computational rules are endpoints in Z/10^110,
integer floor/ceiling on every multiplication and division, complex division
through a strictly positive enclosed squared modulus, and 181 Taylor terms
for sin/cos and j with a twice-next-term remainder. Roots are isolated by
opposite signs of sin r-r cos r, and uniqueness on their tangent branches.
There is no floating-point premise in this head certificate.

Let A0 be that principal block plus the identity on degrees >=130. On
bounded complex sequences, with coefficient norm |Re|+|Im|, (7) gives
||A-A0||<=10^5 eps_128<10^-100, including both joining directions.
The exact rational inequality was recomputed. Thus
||A0^-1(A-A0)||<10^-94, using the weaker certified bound 10^6, and the
geometric inverse series converges. Rearranging (3) bounds x_l by its
factorial forcing plus a constant times (l+6)eps_(l-2); hence x is factorial.

No integration constants at infinity are dropped: put
Y_j=p_j x_j+t_j x_(j+2)+f_j. Equation (3) gives
Y_j-Y_(j+2)=x_(j+2); Y_j tends to zero. Summing proves
Y_j=sum_(l>=j+2, parity)x_l, including j=0,1. The residual of (5) is then
constant in each parity and tends to zero. Finally

    conjugate(c_j)=[-j(j-1)x_j
                +2(2j+1)sum_(l>=j+2, parity)x_l
                -(2j+1)(-i)^j j_j(a)]/conjugate(h_j(a))    (8)

restores both walls. Factorial tails remain factorial. Equations (4),(8)
give v=conjugate(u) on the whole sphere. In particular u has the same
rho^2 polar factor as v. This checks the dependency actually used below;
M13, M24, M35 and the third/fourth jets are not premises of this paper.

# Lemma 2: radial asymptotics with uniform remainders

## statement

For fixed r in [a,b], uniformly as l tends to infinity,

    j_l(r)=r^l/(2l+1)!! [1-r^2/(4l)+O(l^-2)],
    h_l(r)=-i B_l/r^(l+1) [1+r^2/(4l)+O(l^-2)],
    y_l(r)=-B_l/r^(l+1) [1+r^2/(4l)+O(l^-2)].           (9)

Define Q_l=y_l(b)/y_l(a) and eta_l(r)=j_l(r)/y_l(r). For all l>=128
these are defined, Q_l>0 and Q_(l+2)/Q_l<3/4. In addition

    Q_l=alpha^(l+1)[1+(b^2-a^2)/(4l)+O(l^-2)],
    Q_(l+2)/Q_l=c[1+O(l^-2)],
    theta_l=eta_l(a)-eta_l(b)
      =b^(2l+1)/[(2l-1)!!(2l+1)!!] [1+O(l^-1)]>0       (10)

for sufficiently large l. The final positivity claim is asymptotic; it is
not needed in low degrees.

## proof and quantitative meaning of the remainder

The j estimate follows from its first two terms. If
w=r^2/[2(2l+3)], the absolute normalized remainder after these terms is
at most w^2 exp(w)/2. Replacing 2(2l+3) by 4l adds an explicit O(l^-2).

For h, induction on the radial recurrence gives the exact finite formula

    h_l(r)=(-i)^(l+1)e^(ir)/r
                    sum_(v=0)^l (l+v)!/[v!(l-v)!](i/(2r))^v.

Reverse the index, s=l-v, to obtain

    h_l(r)=-i B_l r^(-l-1) e^(ir)
           sum_(s=0)^l a_(l,s)(-ir)^s/s!,
    a_(l,s)=prod_(v=0)^(s-1) (1-v/l)/(1-v/(2l)).         (11)

For 0<=s<=l, direct product estimates give

    |a_(l,s)-1+s(s-1)/(4l)|<=10(1+s)^4/l^2.             (12)

One way to check the constant is to separate s^2<=l and s^2>l. In the
first range expand prod(1-u_v), u_v=v/(2l-v); sum u_v is bounded, the
quadratic product error is bounded by (sum u_v)^2 exp(sum u_v)/2, and
sum u_v-s(s-1)/(4l) is bounded by s^3/(2l^2). The finitely small l obey
(12) directly or the second estimate. In the second range 0<=a<=1 and
1+s^2/(4l)<=2(1+s)^4/l^2 suffice. The omitted terms s>l of the exponential
and its second derivative obey the same bound when a is replaced by zero.
Thus the error in the sum in (11) is at most

    10 e^r(r^4+10r^3+25r^2+15r+1)/l^2.                (13)

Summing 1-s(s-1)/(4l) exactly gives e^(-ir)(1+r^2/(4l)). This proves (9),
including a concrete, deliberately generous bound uniform for r<=8.
Take imaginary parts for y. For l>=128, (6) gives |j_l/h_l|<eps_l<1 on
0<r<=8. Consequently y_l has no zero there; its negative sign at small r
fixes its sign throughout. Bounds (6) with
|y_l|=|h_l| sqrt(1-|j_l/h_l|^2) give the strict Q ratio bound, with the
margin in 18/25<3/4 absorbing eps_128. Quotients of (9) prove (10);
the a-radius term in theta is smaller by O(alpha^(2l+1)).

# Proposition 3: a sharp actual first-derivative tail

## statement

For every sufficiently large integer l,

    x_l=(-i)^l C_a beta^(l-2)/(2l-3)!!
              [1-(2b^2-a^2)/(4l)+O(l^-2)].             (14)

For r=a,b (also for any fixed r in [a,b]), put gamma_r=b^2/r and
C_r=b a^2/[2r^3(1-c)]. Then

    X_l(r)=(-i)^l C_r gamma_r^(l-2)/(2l-3)!!
              [1-(2b^2-r^2)/(4l)+O(l^-2)].             (15)

These are statements about the infinite solution, independent of any
diagnostic cutoff. They provide nonzero lower bounds in all sufficiently
large degrees for this first derivative only.

## proof

From (3),(7), with M=sup_l(|Re x_l|+|Im x_l|),

    |x_l-f_(l-2)+f_l|<=C M(l+6)eps_(l-2).             (16)

The right side divided by the leading term in (14) decreases faster than
every power of 1/l. This follows directly from the explicit double
factorials and does not require a value of M.

Using (9),(10) and the exact quotient q_l=Q_l(eta_l(b)+i)/(eta_l(a)+i)
in (1) yields

    f_l=-(-i)^l C_a beta^l/(2l+1)!!
              [1-(2b^2-a^2)/(4l)+O(l^-2)].             (17)

Indeed the term Q_l j_l(a) relative to j_l(b) is O(alpha^(2l+1));
G_(l+2)/G_l=O(l^-2); d_l=-(1-c)Q_l[1+O(l^-2)] up to a
double-factorial-small relative error. The order 1/l term in j_l(b)/Q_l
is -(2b^2-a^2)/(4l). Also f_l/f_(l-2)=O(l^-2).
Substitute (17) in (16), taking account of (-i)^(l-2)=-(-i)^l, to get
(14). Multiply by h_l(r)/h_l(a) from (9) to obtain (15).

The O-bounds here and below mean inequalities valid uniformly beyond a
finite threshold; they follow by addition, multiplication and division of
(7),(13),(16), with denominators bounded away from zero by 1-c>16/25.
Thus all constants and thresholds can in principle be made explicit from
these formulas. No numerical threshold for the asymptotic lower bound is
claimed by the rounded diagnostic tables.

# Proposition 4: explicit comparison and sharp radiation remainder

## statement

For j>=128 define the real-radial comparison

    G0_j=(-i)^j [j_j(b)-Q_j j_j(a)]/2,
    f0_j=(G0_j-G0_(j+2))/(Q_(j+2)-Q_j),
    x0_l=f0_(l-2)-f0_l, l>=130; x0_l=0 for l<130.     (18)

The low-degree choice is explicit; replacing it by any finite polynomial
does not change the conclusions about order and type. This comparison is
not substituted for the outgoing field (2). Let R_l=x_l-x0_l. Then

    |R_l|<=C K^l/(l!)^3,                              (19)
    R_l= -2i kappa_(l-2) theta_(l-2) x0_(l-2)/(1-c)
                                            [1+O(l^-2)]. (20)

In particular, writing

    H_l= [2 kappa_(l-2) C_a/(1-c)]
          * beta^(l-4)b^(2l-3)
          /[(2l-7)!!(2l-5)!!(2l-3)!!],

one has H_l>0 and

    R_l=i(-i)^l H_l [1+O(l^-1)].                      (21)

For a fixed r in [a,b], compare X_l(r) with
X0_l(r)=y_l(r)x0_l/y_l(a). Its difference satisfies (19) with adjusted
constants and has the leading term (21) multiplied by (a/r)^(l+1).

Consequently the actual angular correction

    R_r(z)=sum_(l>=2) [X_l(r)-X0_l(r)] P_l''(z)         (22)

is a nonpolynomial entire function of exact order 1/3 and type

    tau_r=3 [b^4/(4r)]^(1/3).                         (23)

Here order and type use M(R)=max_(|z|=R)|R_r(z)|:
limsup log log M(R)/log R=1/3 and
limsup log M(R)/R^(1/3)=tau_r. In fact the latter limit holds on z=iR.

## proof of the coefficient remainder

The numbers in (18) are explicit. Formula (17) and (14), with the same
uniform radial estimates, hold for f0 and x0 respectively. Put eta=eta_j(a).
The following identities avoid subtraction of nearly equal complex numbers:

    q_j=Q_j(eta_j(b)+i)/(eta+i),
    q_j-Q_j=-Q_j theta_j/(eta+i),
    delta_j=2i Q_j theta_j/(1+eta^2).                  (24)

In high degrees they show |q-Q|<=C Q theta,
|d-(Q_(j+2)-Q_j)|<=C Q_j theta_j, and

    |f_j-f0_j|<=C theta_j |f0_j|,
    p_j=-2i kappa_j theta_j/(1-c)[1+O(j^-2)].          (25)

For the first inequality, write the two quotients defining f,f0 over a
common denominator; use |G0_j| comparable to j_j(b),
|G0_(j+2)/G0_j|<=C/j^2 and theta_(j+2)/theta_j<=C/j^4.
These estimates also exclude a cancellation in G0 at large j.

Subtract (18) from the exact equation (3):

    R_l=(f_(l-2)-f0_(l-2))-(f_l-f0_l)
          +p_(l-2)x_(l-2)+(t_(l-2)-p_l)x_l-t_l x_(l+2). (26)

All terms on the right are bounded by C K^l/(l!)^3: theta has a
double-factorial-square bound, f0 and x are factorial, and fixed index
shifts and powers of l can be absorbed in K. This proves (19) before
any leading-term assertion. In particular x_l/x0_l tends to one with
an error smaller than every inverse power of l.

Let j=l-2. The term p_j x_j in (26) is now the unique largest term.
For clarity the uniform comparisons are

    |f0_j/x0_j|<=C/j^2,
    |x0_(j+2)/x0_j|<=C/j^2,
    theta_(j+2)/theta_j<=C/j^4,
    |p_j| comparable to j theta_j,
    |t_j|<=C j theta_(j+2).                            (27)

It follows that the first error in (26), divided by |p_j x0_j|, is
O(j^-3); the next error is still smaller. Terms involving x_(j+2) have
relative size O(j^-6), and the last term is smaller again. Replacing
x_j by x0_j makes a superpolynomially small relative error by (19).
Equations (25)--(27) prove (20), including a uniform relative O(l^-2),
rather than just an upper bound. Substitution of (10),(14) gives (21)
with the displayed positive leading coefficient.

For r in [a,b], the exact analogue of (24) gives

    h_l(r)/h_l(a)-y_l(r)/y_l(a)
       =-[y_l(r)/y_l(a)]
           [eta_l(a)-eta_l(r)]/[eta_l(a)+i].           (28)

Multiply (28) by x0_l and add (h_l(r)/h_l(a))R_l. The first term is
smaller than the leading second term by O(l^-7), uniformly on [a,b],
using (27) and |eta_l(a)-eta_l(r)|<=C theta_l. The ordinary radial
ratio contributes (a/r)^(l+1)[1+O(l^-1)]. This proves the radius statement.

## proof of exact order and type

Elementary factorial estimates, for example obtained by bounding
sum_(j=1)^n log j by integrals, give log(n!)=n log n-n+O(log n).
The positive coefficients in (21) satisfy

    log H_l=l log(beta b^2/8)-3 log(l!)+O(log l).      (29)

Multiplication by (a/r)^(l+1) replaces beta by gamma_r. The leading
coefficient of P_l'' is (2l-1)!!/(l-2)!. For y>0,
(-i)^l P_l''(iy) is negative real: all terms have that sign because
the alternating signs in the Legendre polynomial cancel the powers
of i. In particular no cancellation of leading imaginary parts of
(21) occurs for l beyond a fixed threshold. The finite head is a polynomial.

The Legendre integral formula (obtained by expanding the integrand and
checking the Legendre recurrence) gives
|P_l(z)|<= [|z|+sqrt(1+|z|^2)]^l. Cauchy's derivative bound on a circle
of radius one gives the same exponential base with a harmless shift in
|z| for P_l''. Combining it with (29), the log of the l-th majorant is

    l log((gamma_r b^2/4)R)-3l log l+3l+O(log l)+o(l)

at large |z|=R. Its maximum occurs at
l=((gamma_r b^2/4)R)^(1/3)(1+o(1)). Sum the majorant by splitting
l into a fixed relative neighborhood of this value and its two tails;
successive term ratios there are bounded away from one in the tails.
The result is log M(R)<=3((gamma_r b^2/4)R)^(1/3)+o(R^(1/3)).

For the reverse bound choose this single saddle degree on z=iR.
The leading monomial of P_l'' supplies the same logarithm. All sufficiently
large terms have imaginary parts of one sign by (21); the relative
O(1/l) cannot change it. The finitely many remaining terms grow only
polynomially, so cannot cancel this bound. Hence the matching lower
bound holds, which proves (23) and the asserted directional limit.

# Proposition 5: an exact commutator for the actual nonlinear source

## statement

At either wall define lambda_l(r)=h_l'(r)/h_l(r), and let the linear
angular map L from order two to order zero be

    (LZ)_n=-n(n-1)Z_n+2(2n+1)sum_(l>=n+2, parity)Z_l.

Then the entire function B_r(t)=v'(r,t)-conjugate(u'(r,t)) has its
ordinary Legendre coefficients given exactly by

    B_(r,n)=-n(n-1)(lambda_n-conjugate(lambda_n))X_n(r)
       +2(2n+1)sum_(l>=n+2, parity)
                        (lambda_l-conjugate(lambda_n))X_l(r)
       -i(2n+1)(-i)^n/[r^2 conjugate(h_n(r))].         (30)

The actual quadratic source is

    g_r(t)/rho = [E_r^*(t)B_r(t)-E_r(t)B_r^*(t)]/(i A_r), (31)

where V^*(z)=conjugate(V(conjugate(z))). Formula (31) is an entire
identity, including t=+/-1. No approximate radial replacement is used.

For additional comparison, the actual B coefficients have the high-degree
asymptotics

    B_(a,n)=[2 beta^2/(a n)]x_n[1+O(n^-1)],
    B_(b,n)=-(-i)^n b^(n-1)/(2n-3)!![1+O(n^-1)].      (32)

## proof

Equation (4) gives v=LX, while at the walls u=conjugate(v). Radial
differentiation must occur before restriction. The outgoing part of u
has derivative multiplier lambda_n, and the remaining incident forcing is

    (2n+1)i^n[j_n'-lambda_n j_n]
                             =-i(2n+1)i^n/(r^2 h_n),

by j_n y_n'-j_n' y_n=1/r^2. Conjugate this identity and subtract it from
v'=L(lambda X) to get (30). All series converge with their derivatives
by factorial bounds, so this is an exact operator calculation.

The source from the actual wall equation is
g=2 Im(vu'+uv')/(A rho). Since v=rho^2 E and u=rho^2 E^*,
Im(Eu'+E^*v')=Im(E^*(v'-(u')^*)). This proves (31).
In particular it exposes the polar factor rho instead of dividing by an
uncontrolled zero. Also Im lambda_n=1/(r^2|h_n|^2); this checks the sign
of the radiation term in (30).

To check (32), first differentiate the normalized finite sum in (11).
Estimate (12) still gives a uniform O(l^-2) derivative remainder on
[a,b]: differentiating (-ir)^s multiplies its absolute majorant by at
most s/a, and the resulting exponential moment is finite. Consequently
the logarithmic radial derivative of (9) is justified with its remainder,
and gives
lambda_n=-(n+1)/r+r/(2n)+O(n^-2), and for adjacent degrees
lambda_(n+2)-conjugate(lambda_n)=-2/r+O(n^-2).
In (30) the parity tail is led by l=n+2 because
X_(n+2)/X_n=-gamma_r^2/[(2n-1)(2n+1)] [1+O(n^-1)].
The diagonal radiation term and higher parity terms are smaller. Thus
the tail's leading term is 2 gamma_r^2 X_n/(rn).
At a the incident forcing has exponentially smaller base a<beta.
At b it instead dominates that tail by a factor comparable to n, and
1/conjugate(h_n(b))=-i b^(n+1)/B_n[1+O(n^-1)].
Its sign in (30) is therefore negative, proving the second formula.

Notice that the leading E and B phases in these formulas are the same;
conjugation in (31) can remove their combined exponential growth. No
nonlinear lower bound follows from (14),(21), or (32) alone.

# Proposition 6: a necessary order-1/2 bound for the actual mismatch

## statement

Expand the actual real source in g_r=sum_(l>=1) g_(r,l)rho P_l'.
For l>=128 put

    dgamma_l=g_(b,l)-Q_l g_(a,l),
    Phi(z)=sum_(l>=128) dgamma_l P_l'(z).              (33)

This is an entire function of finite exponential type. If the original
actual QTAIL holds, then Phi has order at most 1/2, with

    limsup_(R->infinity) log max_(|z|=R)|Phi(z)|/sqrt(R)
                                                <=sqrt(2ab). (34)

Polynomials and the identically zero function are allowed in this bound.
Equivalently (34) is a necessary bound, not a sufficiency statement.
In particular a proved order greater than 1/2, or a violation of (34),
would exclude QTAIL for this actual selected first derivative.

## hypotheses, proof and resonance check

The first derivative and actual g are exactly (2),(31). Their normalized
amplitudes are entire of finite exponential type by the factorial estimates;
products and conjugation of Taylor coefficients preserve that class.
Rodrigues' formula applied to an antiderivative gives factorial Legendre
derivative coefficients. Thus (33) is entire, since Q_l decays geometrically.

For l>=2 the exact outgoing scalar equations would give

    s_l=[g_(b,l)-Q_l g_(a,l)]/[j_l(b)-Q_l j_l(a)].     (35)

The denominators do not vanish. Indeed z=rj1(r) is nonzero inside (a,b),
zero at its endpoints, and solves -z''+2z/r^2=z. Integration of
z^2|(f/z)'|^2 gives nonnegativity of
int(|f'|^2+(2/r^2-1)|f|^2) for f in H1_0(a,b).
Replacing 2 by l(l+1)>2 makes this quadratic form strictly positive.
A zero determinant y_l(a)j_l(b)-y_l(b)j_l(a) would give a nonzero
radial Dirichlet solution with this eigenvalue, a contradiction.

The l=1 resonance is separate and compatible: the divergence-free current
Im(conjugate(F) grad F) on the shell has zero total flux. At a,b,
F=-A_r rho exp(i phi)H_r with a smooth real first height, using (8).
Azimuthal integration and int_(−1)^1 rho^2 dt=4/3 yield
b^2 A_b g_(b,1)=a^2 A_a g_(a,1). This does not constrain the high tail.

QTAIL means (s_l h_l(a)) is rapid. Therefore for every integer N there
is C_N such that, in all sufficiently large degrees,

    |dgamma_l|<=C_N l^-N
        * a^(l+1)b^l/[(2l-1)!!(2l+1)!!].             (36)

Here (9),(10) bound the denominator in (35) by a constant times j_l(b),
and (6) supplies 1/|h_l(a)|. The double-factorial expression in (36)
is (ab/4)^l/(l!)^2 times a factor polynomial in l, by factorial identities.
The Legendre integral bound used above, with Cauchy's first derivative
estimate, makes (36) summable by

    sum_(l>=0) T^l/(l!)^2 <= exp(2 sqrt(T)).

This inequality follows from (2l)!/(l!)^2<=4^l and the even exponential
series. Since |z|+1+sqrt(1+(|z|+1)^2)=2|z|+O(1), polynomial factors
do not change the limsup divided by sqrt(R). Equation (34) follows.
This proof preserves the exact weighted requirement; it does not replace
it by the weaker entire growth condition.

# The first unproved implication and exact scope

The first open arrow in this lane is:

> Prove a lower bound on an unbounded sequence of the actual dgamma_l in
> (33), after the exact cancellations in (30)--(31), that violates (36)
> (or prove a corresponding violation of (34)).

No such lower bound has been established here. Nor has (36), with all
rapid weights, been proved. QTAIL and QTAIL4 both remain undecided.
The proved sharp remainder (21) is a remainder in a first field, not in
the nonlinear mismatch. Auxiliary entire functions with nonzero sharp
remainders can nevertheless have Im(E^*B)=0; METHOD.md records the concrete
counterexample and the next necessary cancellation analysis.

Even an eventual exclusion of QTAIL would only exclude the chosen affine
two-sphere jet (and its previously derived reappearance on I2). It would
not establish uniqueness for arbitrary smooth obstacles, exclude all paths,
decide QTAIL4 on I3, or solve the original endpoint. No verified blueprint
is asserted. Reproducibility and raw evidence are in RESUME.md and evidence/.

```


# Complete accompanying file: TAIL_COMPLETE_METHOD.md

```text
# Actual-tail method, failures, and next proof input

This document distinguishes established author derivations in PROOF.md from
tested hypotheses and failed implications. All independent verification is
reserved to the root. The original endpoint has not changed.

The method change is to analyze the fixed first field and the actual quadratic
source in complex angle. No automatic fourth/fifth jet was generated. The
entire incidence was not corrected again.

## What the new asymptotic does establish

The exact infinite M02 inverse yields an explicit comparison x0 built from
y_l(b)/y_l(a). Its difference from the actual outgoing trace is not an
uncontrolled small error: it has the nonzero leading coefficient (20)--(21),
a relative O(l^-2) error in its local-radial form, and angular order exactly
1/3. The proof includes an unbounded set of actual coefficients (indeed all
sufficiently large degrees). The angular types are approximately 17.49012
at a and 14.59981 at b, but their exact values are (23).

This identifies a term that any cancellation proof for the nonlinear source
must retain. It does not identify that term with the incoming coefficient
s_l of QTAIL. In particular, order 1/3 is below the order-1/2 necessary
class in Proposition 6; the remainder alone cannot violate that class.
Its products with the main exponential-type field can have larger order.

## An explicit failed inference

For a fixed c>0 take

    T(z)=sum_(n>=0)(-ic z)^n/(n!)^3,
    E(z)=exp(-ic z)+i T(z), B(z)=E(z).

The correction T is nonzero and has order 1/3, yet on every real t,
Im(conjugate(E(t))B(t))=0. Even the simpler choice E=B=exp(-ic z)
annuls the quadratic expression despite both factors having type c.
These are auxiliary counterexamples to an inference, not solutions of the
actual DtN equations and not physical obstacle pairs.

Thus neither a sharp leading factorial tail, a nonzero radiative correction,
nor separate exponential types of factors implies a nonlinear lower bound.
The exact commutator (30) is needed. Its two different wall asymptotics (32)
are useful data, but their multiplication with E and E* still needs proof.

## Direct screening of the two approaches

The coefficient approach now has sharp all-degree first-field and commutator
asymptotics. It fails at replacing the full convolution in (31) by its
largest separate terms. Opposite phases can remove an exponential contribution,
and unequal cutoffs create spurious convolution tails.

The complex-growth approach now has an exact order/type result for the
radiation remainder and the necessary bound (34). It fails at controlling
the comparison field in the opposite complex-angular direction and the
cross-products of that field with the small remainder, at both radii.
No one-sided indicator bound for that comparison field is presumed.

Both failures locate the same missing implication: a lower bound for the
actual nonlinear two-wall mismatch, rather than its separate factors.

## A new screened route for the same open arrow

Keep the explicitly fixed decomposition (18),(22) and the actual B in (30).
Freeze the object to be estimated as the high-degree function Phi in (33).
The proposed next route is a Borel-transform or complex-direction analysis
of the explicit comparison coefficients, followed by the full commutator
product. Its necessary substeps are:

1. Prove directional bounds for the explicit comparison E0 and for its
   commutator counterpart in the direction opposite their dominant phase.
   Large-degree asymptotics alone do not supply these bounds.
2. Combine those bounds with the sharp radiation term, keeping both
   conjugate cross-products in (31). Obtain a lower bound on an unbounded
   complex-direction sequence or on an unbounded coefficient sequence.
3. Perform the actual two-radius subtraction in (33), including the exact
   multiplier Q_l, before comparing with (34) or (36).

Direct screening gets through definition and entire convergence of these
objects but does not complete substep 1. A tempting assertion that a single
dominant phase in the coefficients forces zero opposite-direction indicator
is false without extra information: adding exp(+id z), 0<d<c, to exp(-ic z)
does not change the leading coefficient asymptotic, but gives a positive
opposite-direction indicator. This is another auxiliary inference test;
the explicit comparison coefficients, not just their asymptotic series,
must be used.

This is a substantive unresolved proof input for the same quadratic source,
not a claim that the open scalar condition was solved or moved to higher order.

## Diagnostic evidence and its limits

The N100 and N160 computations evaluate finite approximations to the original
quadratic source. They suggest large outgoing requirements, but supply no
interval enclosure or lower bound on an unbounded set of actual coefficients.
Representative values are:

| degree | s_l, N160 (rounded) | relative N100/N160 discrepancy |
|---:|---:|---:|
| 40 | 1.58634938e9 | 1.29e-65 |
| 80 | 4.51985391e13 | 1.23e-31 |
| 100 | 9.28846856e14 | 1.77e-10 |
| 120 | 1.00499458e16 | 3.98e10 |
| 160 | 3.82031293e17 | 6.89e31 |

The last rows invalidate interpreting a finite-source tail beyond the cutoff
as the actual infinite tail. Both raw reports are retained. No extrapolated
value or plot is used in PROOF.md.

For the radiation correction, the ratio to the local leading expression
in (20) has real parts approximately 0.994805 at l=40, 0.999053 at l=100,
and 0.999829 at l=240. These support the derivation but do not prove it.
The proof is (24)--(29). Real-part differences below working precision can
round to zero in this diagnostic; the stable rotated imaginary component
is stored separately and zero output is not an exact vanishing claim.

The commutator script independently evaluates v'-conjugate(u') and (30)
for the same finite field. The maximum differences are about 1.68e-228
at a and 6.99e-100 at b. The latter includes the finite outer-wall mismatch.
These are normalization diagnostics only. The analytical identity uses
the exact all-degree wall relation in Lemma 1.

The Decimal context varies from 400 to 600 digits. The inherited elementary
series stop at relative 1e-225, and root iteration at 1e-210; the extra
context digits reduce subsequent cancellation but do not upgrade those
input accuracies. Only the separate integer-interval M02 certificate is
an exact computational premise.

## Scope and first open arrow

The one first open arrow remains an unbounded-sequence lower bound for
the actual dgamma_l violating (36), after all cancellations in (30)--(33).
There is no proof that this lower bound holds and no proof of QTAIL.
The native task allows a substantive unresolved checkpoint; it does not
allow promoting these local results to the original alternatives A or B.

```


# Complete accompanying file: ACTUAL_SOURCE_COMPLETE_PROOF.md

```text
# The actual mixed source: reindexing, wall cancellation, and a surviving summand

Author mathematics for the root's separate audit. RH_MODE=RETHLAS_ONLY.
Required mathematical role: gpt-6-astra/ultra; effective backend UNVERIFIED.
No helper or verifier was called. The original alternatives A and B, and
the actual QTAIL condition, remain unresolved.

The new result is Theorem 7. It performs both conjugate cross terms and the
two-radius subtraction on the actual highest-degree product summands. Its
first surviving coefficient is positive, with a uniform error estimate.
It is **not** a lower bound for their alternating sum. Lemma 4 retains all
lower Legendre degrees in an exact absolutely convergent formula.

## Definitions and precise dependency boundary

Use r=k|x|, t=x dot d/|x|, rho=sqrt(1-t^2) in the fixed physical frame.
Then the coefficient-one plane wave is p=exp(irt). Let a<b be the first
two positive zeros of j_1, A_r=j_1'(r), alpha=a/b, c=alpha^2, beta=b^2/a,
and gamma_r=b^2/r. Thus A_a<0<A_b. These are auxiliary spheres for the
selected first variation, not a physical counterexample pair.

Use P_l(1)=1, B_l=(2l-1)!!, and the radial functions defined by

    j_l(r)=r^l sum_(v>=0) (-r^2/2)^v/[v!(2l+2v+1)!!],
    y_0=-cos(r)/r, y_1=-cos(r)/r^2-sin(r)/r,
    y_(l+1)=(2l+1)y_l/r-y_(l-1), h_l=j_l+i y_l.

The actual selected M02 field is

    u=p+sum c_l h_l P_l,
    v=(1-t^2)E_r(t), E_r(t)=sum_(l>=2) X_l(r) P_l''(t),
    X_l(r)=e_l h_l(r), x_l=X_l(a), x_0=x_1=0.                 (1)

It obeys v=u* at both walls; star conjugates Taylor coefficients. Define

    B_r(t)=v_r-u_r*,
    g_r/rho=(E_r* B_r-E_r B_r*)/(i A_r),
    g_r/rho=sum_(l>=1) g_(r,l) P_l'.                         (2)

The symbol B_r(t) is a function; the previously defined B_l is a double
factorial. For r=a,b set

    i^l X_l(r)=U_l(r)+i V_l(r),
    i^l [P_l]B_r=D_l(r)+i T_l(r).                            (3)

All four quantities in (3) are real. They are rotated coefficient
components, not the physical total field U_D. For l>=128 let

    Q_l=y_l(b)/y_l(a), dgamma_l=g_(b,l)-Q_l g_(a,l).           (4)

All O-estimates below are inequalities with constants depending only on
a,b. A uniform O(m^-2+n^-1), for example, means a single constant bounds
the remainder for every sufficiently large m and n in the stated range.

# Lemma 0: reconstruction of the actual infinite input

## statement

The forced M02 inverse defines a unique bounded x with factorial decay.
It and the reconstructed c_l satisfy (1) at both walls in every degree.
With C_r=b a^2/[2r^3(1-c)], one has, at r=a,b,

    U_l(r)=C_r gamma_r^(l-2)/(2l-3)!!
              [1-(2b^2-r^2)/(4l)+O(l^-2)].                  (5)

For theta_j=j_j(a)/y_j(a)-j_j(b)/y_j(b), kappa_j=j(j-1)/[2(2j+1)],

    V_(j+2)(r)=(a/r)^2 2 kappa_j theta_j U_j(r)/(1-c)
                                                    [1+O(j^-2)], (6)
    V_(l+2)(r)/V_l(r)=gamma_r^2 b^4/(64l^6)[1+O(l^-1)].     (7)

In particular U_l and V_l are strictly positive in every sufficiently
large degree. The V_l have factorial-cubed upper bounds. Further,

    U_l(b)=Q_l U_l(a)[1+O(l^-8)],
    V_l(b)=Q_l V_l(a)[1+O(l^-7)],
    Q_l=alpha^(l+1)[1+(b^2-a^2)/(4l)+O(l^-2)].              (8)

The exponent 8 in the first relation is merely a convenient weakening of
a bound smaller than every inverse power.

## dependencies and proof

This lemma reconstructs the particular input used here from the complete
staged PROOF.md, Lemmas 1–2 and Propositions 3–4, and its staged
prior_PROOF.md, generic m=0 inverse. No historical verification verdict is
a premise. The only computational premise is the newly run integer
interval certificate in evidence/block_02_certificate.json.

For completeness, put q_j=h_j(b)/h_j(a), delta_j=q_j-conj(q_j),
d_j=conj(q_(j+2))-conj(q_j), and

    p_j=kappa_j delta_j/d_j,
    t_j=-(kappa_(j+2)+1)delta_(j+2)/d_j,
    G_j=(-i)^j[j_j(b)-conj(q_j)j_j(a)]/2,
    f_j=(G_j-G_(j+2))/d_j.

The infinite recurrence is

    -p_(l-2)x_(l-2)+(1-t_(l-2)+p_l)x_l+t_l x_(l+2)
                                         =f_(l-2)-f_l.     (9)

To see its origin, the Legendre equation and differentiated recurrence give

    (1-t^2)P_l''=-l(l-1)P_l
                       +2 sum_(j<=l-2, same parity)(2j+1)P_j.

Eliminating the zero-sector outgoing coefficients from the two wall
equations therefore gives

    sum_(l>=j+2, same parity)(q_l-conj(q_j))x_l
                                         =kappa_j delta_j x_j+G_j.

Two successive same-parity differences give (9). Conversely, if
Y_j=p_jx_j+t_jx_(j+2)+f_j, then (9) says Y_j-Y_(j+2)=x_(j+2).
The factorial estimates below imply Y_j tends to zero, so summation
recovers the genuine parity tail, including j=0,1. The eliminated residual
is then constant in each parity and has zero limit. Finally

    conj(c_j)=[-j(j-1)x_j+2(2j+1)sum_(l>=j+2,parity)x_l
                 -(2j+1)(-i)^j j_j(a)]/conj(h_j(a))

recovers both walls, the low degrees and the polar zero. This proves that
the recurrence has not substituted a different forcing.

Here are the quantitative input estimates. The exact finite Hankel formula

    h_l(r)=(-i)^(l+1)e^(ir)/r
             sum_(v=0)^l (l+v)!/[v!(l-v)!](i/(2r))^v

gives a positive polynomial for |h_l|^2 with top term B_l^2/r^(2l+2).
Comparing its descending coefficients, and bounding the j series, gives

    B_l/r^(l+1)<=|h_l(r)|<=B_l/r^(l+1)exp(r^2/(l+1)),
    |j_l(r)|<=r^l/(2l+1)!! exp(r^2/[2(2l+3)]).

For j>=128 let eps_j=2*8^(2j+1)/[(2j-1)!!(2j+1)!!]. These bounds and
4<a<9/2, 77/10<b<8 imply

    |q_(j+2)/q_j|<3/4, |d_j|>|q_j|/4,
    |p_j|<=4j eps_j, |t_j|<=4(j+6)eps_(j+2),
    eps_(j+1)/eps_j=64/[(2j+1)(2j+3)]<1/1000.

For the first bound use alpha^2 exp(2/3)<18/25<3/4. The head 2..129 has
coefficient-l1 inverse bound <13 by this lane's exact certificate; each
root enclosure, interval pivot and row bound is stored. It uses endpoints
in integers divided by 10^110, outward rounding at every operation, and
181 trigonometric/Bessel Taylor terms with a rigorous twice-next-term
remainder. The root intervals have width 10^-70, opposite endpoint signs
of sin(r)-r cos(r), and lie on the first two positive tangent branches.
Thus they isolate exactly the designated roots. The operator obtained by
adding the identity after degree 129 differs from (9) by norm at most
10^5 eps_128<10^-100, an exact rational inequality also recomputed.
The convergent geometric inverse series now proves bounded invertibility
of the infinite operator. Rearranging (9) makes its bounded solution
factorial since f is factorial and eps is smaller still.

The needed sharp remainder bounds can also be checked directly. Uniformly
at r=a,b, the j series and the reversed finite Hankel sum give

    j_l=r^l/(2l+1)!![1-r^2/(4l)+O(l^-2)],
    y_l=-B_l/r^(l+1)[1+r^2/(4l)+O(l^-2)].                   (10)

In the reversed sum, the coefficient of (-ir)^s/s! is
prod_(v<s)(1-v/l)/(1-v/(2l)). Its error after 1-s(s-1)/(4l) is bounded
by 10(1+s)^4/l^2, for 0<=s<=l. Summing the exponential moments, and
bounding the omitted s>l terms the same way, proves a uniform remainder.
Radial differentiation multiplies the majorant by at most s/a, so the
corresponding derivative remainder is justified as well. In particular,

    zeta_l(r)=Re(h_l'/h_l)=-(l+1)/r+r/(2l)+O(l^-2),
    zeta_(l+2)-zeta_l=-2/r+O(l^-2).                         (11)

Define the explicit real-radial comparison in high degrees by replacing
conj(q_j) in G_j and d_j by Q_j:

    G0_j=(-i)^j[j_j(b)-Q_j j_j(a)]/2,
    f0_j=(G0_j-G0_(j+2))/(Q_(j+2)-Q_j),
    x0_l=f0_(l-2)-f0_l (l>=130), x0_l=0 (l<130).

The exact identities, with eta=j_j(a)/y_j(a), are

    q_j-Q_j=-Q_j theta_j/(eta+i),
    delta_j=2i Q_j theta_j/(1+eta^2),
    p_j=-2i kappa_j theta_j/(1-c)[1+O(j^-2)].

They give |f_j-f0_j|<=C theta_j|f0_j|. Subtracting the comparison from
(9) first proves |x_l-x0_l|<=C K^l/(l!)^3, using the bounded solution's
factorial bound. The uniquely largest term in this difference at l=j+2 is
p_j x_j: |f0_j/x0_j|=O(j^-2), |x0_(j+2)/x0_j|=O(j^-2),
theta_(j+2)/theta_j=O(j^-4), and |t_j|=O(j theta_(j+2)). Hence

    x_(j+2)-x0_(j+2)
           =-2i kappa_j theta_j x0_j/(1-c)[1+O(j^-2)].     (12)

Expanding f0 with (10) gives (5) at a. Multiplying by h_l(r)/h_l(a)
gives (5) at r. Rotating (12) gives the positive sign in (6); the ratio
of the real-radial transport in degrees j+2 and j is (a/r)^2[1+O(j^-2)].
The difference between Hankel and real-radial transport has relative
size O(l^-7) compared with the correction in (12), by the exact quotient
identity above. This proves (6).

More explicitly, with C_a=b/[2a(1-c)],

    V_l(r)=(a/r)^(l+1) H_l[1+O(l^-1)],
    H_l=2 kappa_(l-2) C_a beta^(l-4)b^(2l-3)
            /[(1-c)(2l-7)!!(2l-5)!!(2l-3)!!].             (13)

The ratio in (7) follows. Finally rotating X_l(b)=q_l X_l(a) gives
U_b=Re(q)U_a-Im(q)V_a and V_b=Im(q)U_a+Re(q)V_a.
Use Im(q)=Q theta/(1+eta^2), Re(q)-Q=-Q theta eta/(1+eta^2), and
theta_l U_l/V_l=O(l^-7) from (6). This proves (8).

All comparisons use denominators bounded away from zero for sufficiently
large degree; the displayed exponential majorants and exact head inverse
give uniform constants. The new results do not import the prior packet's
entire order/type theorem, higher jets, or pending audit acceptance.

# Lemma 1: the exact signed angular kernel

## statement

For l>=1, m>=2, n>=0, define

    K(l,m,n)=(2l+1)/(2l(l+1))
                   integral_-1^1 (1-t^2)P_l' P_m'' P_n dt. (14)

Then P_m''P_n=sum_l K(l,m,n)P_l'. The kernel vanishes unless
l<=m+n-1 and m+n-l is odd. With L=l(l+1) and
G(l,j,n)=(1/2)integral_-1^1 P_l P_j P_n,

    K(l,m,n)=(2l+1)/(2L)
      sum_(j=m-1,m-3,...>=1)(2j+1)[L+j(j+1)-n(n+1)]G(l,j,n). (15)

Writing L_l=(2l-1)!!/l! for the leading coefficient of P_l, the top case is

    K(m+n-1,m,n)=m(m-1)L_m L_n/[(m+n-1)L_(m+n-1)].          (16)

In particular, if l=m+n-1,

    K(l,n+2,m-2)/K(l,m,n)
                      =(2n+1)(2n+3)/[(2m-1)(2m-3)].        (17)

## proof

Integration by parts and the Legendre equation show that the P_l' are
orthogonal with weight 1-t^2 and norm squared 2l(l+1)/(2l+1), proving
(14). Polynomial degree and parity prove the vanishing conditions.
Differentiate P_m'=sum_(j=m-1,m-3,...>=0)(2j+1)P_j. For each j the
product rule for the self-adjoint Legendre differential operator gives

    integral (1-t^2)P_l' P_j' P_n
       =[l(l+1)+j(j+1)-n(n+1)] G(l,j,n).

One can obtain this identity by writing the eigenvalue equations for
the three factors, integrating by parts, and adding the l and j equations
minus the n equation. Every boundary term vanishes through 1-t^2.
This proves (15). Equating leading monomials proves (16). Since
L_(s+1)/L_s=(2s+1)/(s+1), (17) follows exactly.

The kernel is not positive: for n>=2,

    P_2''P_n=3[P'_(n+1)-P'_(n-1)]/(2n+1).                (18)

The lower-degree term has the same magnitude as the upper term.

For public grounding, NIST DLMF 34.3.19 and 34.3.21 state, for nonnegative
integer degrees, P_i P_j=sum_l(2l+1)G(i,j,l)P_l, with G equal to the
square of the Wigner 3j symbol with all magnetic indices zero. Here
paper_id=NIST-DLMF-Ch34, theorem_id=34.3.19/34.3.21, arXiv id=not applicable.
The exact downloaded TeX is in the matching reference folder. Our G is
defined by its polynomial integral, and (14)–(17) were proved above;
no normalization or external package is left implicit.
Source: https://dlmf.nist.gov/34.3#E19 and https://dlmf.nist.gov/34.3#E21.

# Lemma 2: the imaginary commutator without subtractive roundoff

## statement

Put sigma_l=1/(r^2|h_l|^2), zeta_l=Re(h_l'/h_l). At either wall,

    T_n=-2n(n-1)sigma_n U_n -(2n+1)j_n sigma_n
        +2(2n+1)sum_(j>=n+2,parity)(-1)^((j-n)/2)
             [(zeta_j-zeta_n)V_j+(sigma_j+sigma_n)U_j].    (19)

The corresponding real component is

    D_n=2n(n-1)sigma_n V_n +(2n+1)y_n sigma_n
        +2(2n+1)sum_(j>=n+2,parity)(-1)^((j-n)/2)
             [(zeta_j-zeta_n)U_j-(sigma_j+sigma_n)V_j].    (20)

These are actual infinite identities, with absolutely convergent sums.

## proof

At the walls v=u*, but radial differentiation is taken before restriction.
Applying the angular identity from Lemma 0 to v_r, and using outgoing
DtN multiplier lambda_n=h_n'/h_n for the outgoing part of u, gives

    [P_n]B_r=-n(n-1)(lambda_n-conj(lambda_n))X_n
      +2(2n+1)sum_(j>=n+2,parity)(lambda_j-conj(lambda_n))X_j
      -i(2n+1)(-i)^n/[r^2 conj(h_n)].                     (21)

The last term follows from j_n y_n'-j_n' y_n=1/r^2. This Wronskian
follows from the radial equation and the n=0 values, propagated by the
recurrence. It also gives Im(lambda_n)=sigma_n. Now rotate (21) by i^n,
use i^n(-i)^j=(-1)^((j-n)/2), and
-i/conj(h_n)=(y_n-i j_n)/|h_n|^2. Real and imaginary parts are exactly
(19)–(20). Factorial bounds justify termwise operations.

# Lemma 3: different imaginary mechanisms at the two radii

## statement

The actual coefficients satisfy

    D_n(a)/U_n(a)=2 beta^2/(a n)[1+O(n^-1)],
    D_n(b)/U_n(b)=-2b(1-c)/c+O(n^-1),                     (22)
    T_n(a)/V_n(a)=beta^2 b^4/(8a n^5)[1+O(n^-1)],
    T_n(b)/V_n(b)=-(1-c)b^7/(8a^2 n^4)[1+O(n^-1)].        (23)

The following shifted forms, including the second term at b, are needed
for cancellation in Theorem 7:

    T_j(a)/V_(j+2)(a)=8j/a+O(1),
    T_j(b)/V_(j+2)(b)
           =-2(1-c)(2j+1)^2/(c b)+8j/b+O(1).              (24)

## proof

In (19), the j=n+2 contribution containing V is
2(2n+1)(2/r+O(n^-2))V_(n+2)=(8n/r+O(1))V_(n+2).
The rest of this V tail is bounded by C n V_(n+4): use (7) repeatedly
and |zeta_j-zeta_n|<=C(j-n+1). Hence its relative error tends to zero
at least as fast as n^-6. In (20) the analogous U tail has leading
term (8n/r)U_(n+2), which divided by U_n is 2 gamma_r^2/(rn).

At a, all terms in (19) containing sigma are exponentially smaller than
n V_(n+2). Indeed sigma_n(a) U_n(a)/V_(n+2)(a) is bounded by a fixed
polynomial times alpha^(2n), by (6), (10), and the formula for theta.
The sigma parity tail is controlled by the U ratio O(n^-2) and the
sigma ratio O(n^-2); the plane term is smaller too. This proves the
first formula in (24), and (7) gives the first formula in (23).
In (20) the plane term at a has base a<beta, so the U tail gives (22).

At b the diagonal radiation term -2n(n-1)sigma_n U_n dominates the V
tail by one power of n. The other sigma tail is smaller than this
diagonal by O(n^-3): sum U_(n+2s)=O(U_n/n^2), sigma_j<=C sigma_n
there, and its outside factor is O(n) instead of O(n^2). The plane
term is also smaller by O(n^-3), since j_n(b)/U_n(b)=O(n^-2).

For a more accurate local comparison, (6) gives

    V_(j+2)(b)=c*2 kappa_j theta_j U_j(b)/(1-c)[1+O(j^-2)],
    sigma_j(b)/theta_j=(2j+1)/b[1+O(j^-2)].                (25)

The second relation follows from
j_j(b)y_j(b)=-1/[b(2j+1)] [1+O(j^-2)]; the 1/j corrections in (10)
cancel. The a contribution to theta is exponentially smaller and
|h|^2/y^2-1 is smaller still. Thus the diagonal term, divided by
V_(j+2)(b), is -2(1-c)(2j+1)^2/(c b)+O(1). Adding the V tail gives
the second formula in (24). Equations (7) and (24) give (23).
Finally the leading real plane term at b is
(2n+1)y_n sigma_n=-b^(n-1)/(2n-3)!![1+O(n^-1)]. The U tail is
smaller by 1/n. Division by (5) gives (22).

The geometric tail bounds just used hold uniformly beyond one fixed
degree. In particular (24)'s O(1) is a uniform bounded error, not a
formal coefficient extracted from a finite computation.

# Lemma 4: both cross terms and every lower angular shell

## statement

For odd l>=129, define, for m>=2,n>=0,

    H_r(l;m,n)=K(l,n+2,m-2) U_(n+2)(r)T_(m-2)(r)
                         -K(l,m,n)V_m(r)D_n(r),
    M_l(m,n)=H_b(l;m,n)/A_b-Q_l H_a(l;m,n)/A_a.            (26)

The exact actual mismatch is

    dgamma_l=2(-1)^((l+1)/2)
      sum_(s>=0)(-1)^s
        sum_(m+n=l+1+2s, m>=2,n>=0)(-1)^m M_l(m,n).       (27)

The entire sum is absolutely convergent before signs are taken. Thus
reindexing it does not discard any cross term, low coefficient or lower
Legendre degree. The shell s=0 is only one part of (27).

## proof

From (2), (3), and the real kernel, a product contributes
K(l,m,n)(conj(X_m)B_n-X_m conj(B_n))/(i A_r).
When l is odd, the parity condition forces m+n even. The numerator is

    2i(-i)^(m+n)(-1)^m[U_m T_n-V_m D_n].                  (28)

Hence both the real-real and imaginary-imaginary products vanish
identically in odd output degrees. This is an exact phase-component
statement and does not replace the actual field by x0.

In the U_m T_n term reindex its original indices to (n+2,m-2).
An original E index >=2 becomes n>=0 and an original B index >=0 becomes
m>=2, exactly the range of the other term. The parity factor changes by
an even integer, so it is unchanged. There are no boundary terms.
The degree condition from Lemma 1 writes m+n=l+1+2s. Equation (28)
then yields (26)–(27).

For fixed l, the integral (14) bounds |K(l,m,n)| by a constant depending
on l times a polynomial in m: P_n is bounded by one on [-1,1], and
P_m'' has a polynomial bound there, obtainable by twice differentiating
the finite derivative expansion. All U,V,D,T have factorial bounds.
The double sum is therefore absolutely convergent. This also justifies
grouping by s and exact passage from polynomial products to (27).

# Lemma 5: an equivalent volume integral already includes the subtraction

## statement

Extend u and E from (1) throughout a<=r<=b using their actual radial
series, and set W(r,t)=2 rho Im(uE). Define

    F=-uE+2u_r E_r+r^-2[2(1-t^2)u_t E_t
                                +2t(uE_t-u_t E)+4uE],
    2rho Im F=sum_(l>=1) S_l(r)rho P_l'(t).               (29)

Let z_l solve the scalar homogeneous radial equation
z_l''+2z_l'/r+[1-l(l+1)/r^2]z_l=0 with

    z_l(a)=Q_l/(a^2 A_a), z_l(b)=1/(b^2 A_b).             (30)

For l>=128 the solution exists uniquely and

    dgamma_l=integral_a^b r^2 z_l(r)S_l(r)dr.             (31)

## proof

On the walls u=rho^2 E*, so W vanishes and W_r=A_r g_r by (2).
For an amplitude rho^m f(t)exp(i m phi), the spherical Laplacian is

    rho^m exp(i m phi)[(1-t^2)f''-2(m+1)t f'-m(m+1)f].

The m=0 equation for u, the m=2 equation for E, and the product rule
therefore give (Delta+1)(rho uE exp(i phi))=rho F exp(i phi), with F
exactly (29). Thus W_l, the rho P_l' coefficient of W, solves the radial
equation with forcing S_l and zero values at a,b.

Nonvanishing of the Dirichlet determinant for l>=2 can be checked without
assuming a numerical spectral gap. The positive first radial mode
r j_1(r), up to sign, has no zero in (a,b) and vanishes at its endpoints.
Integration of its squared logarithmic-derivative factorization gives
nonnegativity of integral (|f'|^2+(2/r^2-1)|f|^2) on H_0^1(a,b).
Raising 2 to l(l+1)>2 gives strict positivity for nonzero f. A zero
determinant would contradict this using a radial Dirichlet solution.

If Delta_l=y_l(a)j_l(b)-y_l(b)j_l(a), the explicit test function is

    z_l(r)=[y_l(a)/(b^2 A_b)-Q_l y_l(b)/(a^2 A_a)]j_l(r)/Delta_l
           +[Q_l j_l(b)/(a^2 A_a)-j_l(a)/(b^2 A_b)]y_l(r)/Delta_l.

Multiply the W_l equation by r^2 z_l and integrate. Its Wronskian
boundary term is [r^2(z_l W_l'-z_l'W_l)]_a^b. Since W_l=0 and
W_l'=A_r g_(r,l), (30) makes that term precisely (4). This proves (31).
All differentiations and projections are valid by factorial convergence
on the compact shell. The kernel changes sign between its endpoints,
since Q_l>0 and A_a<0<A_b; (31) is not a positivity argument.

# Lemma 6: the proposed sublinear scale for actual unsigned top terms

## statement

For l=m+n-1 put w_l(m)=K(l,m,n)V_m(a)U_n(a). In the regime m,n->infinity,

    w_l(m+1)/w_l(m)=b^2 n/(4m^3)[1+O(m^-1+n^-1)].        (32)

Consequently its local maximal-term scale in windows m comparable to
l^(1/3) is m~(b^2 l/4)^(1/3). This is an unsigned scale, not a complex
saddle expansion or a lower bound for (27).

## proof

From (13), V_(m+1)/V_m=gamma_a b^2/(8m^3)[1+O(m^-1)]. From (5),
U_(n-1)/U_n=(2n-3)/gamma_a[1+O(n^-1)]. The exact top kernel ratio
as m increases by one and n decreases by one is
(2m+1)n/[(m-1)(2n-1)]=1+O(m^-1+n^-1). This proves (32).
In a fixed window delta l^(1/3)<=m<=C l^(1/3), (32) tends uniformly to
b^2 l/(4m^3). On the two sides of any fixed relative neighborhood of
(b^2 l/4)^(1/3), the ratio is uniformly above or below one. This
establishes the asserted local scale for the actual positive weights.

# Theorem 7: the first surviving matched top-shell amplitude

## statement

Use the actual field (1), the exact kernel (14), and M_l in (26).
Let l be odd, l=m+n-1, with m,n tending to infinity and m/n tending to
zero. Then

    M_l(m,n)=Q_l K(l,m,n)V_m(a)U_n(a)
                    [Lambda/m+O(m^-2+n^-1)],             (33)
    Lambda=2[b/A_b-b^4/(a^3 A_a)]>0.                     (34)

The O-bound in (33) is uniform for all sufficiently large m,n. In
particular, on any window delta l^(1/3)<=m<=C l^(1/3), with fixed
0<delta<C<infinity, the relative error is O(l^-1/3) and M_l(m,n)>0
for every sufficiently large odd l and every integer m in that window.
This includes both conjugate cross terms and both wall radii. It does
not assert that dgamma_l has one sign or is nonzero.

## proof

Use (17) and the adjacent-degree ratio from (5). If w_r=K(l,m,n)V_m(r)U_n(r),
then the first term of H_r divided by w_r is exactly

    (2n+1)(2n+3)/[(2m-1)(2m-3)]
          * U_(n+2)(r)/U_n(r) * T_(m-2)(r)/V_m(r),

and

    U_(n+2)(r)/U_n(r)
         =gamma_r^2/[(2n-1)(2n+1)][1+O(n^-2)].            (35)

At a, insert (24). The product is 2 beta^2/(a m)+O(m^-2+n^-1).
Subtracting D_n(a)/U_n(a)=O(n^-1) gives

    H_a/w_a=2 beta^2/(a m)+O(m^-2+n^-1).                  (36)

At b write j=m-2 in (24). Its second formula becomes

    T_(m-2)(b)/V_m(b)
        =-2(1-c)(2m-3)^2/(c b)+8m/b+O(1).                (37)

Multiplying (37) by the kernel and (35) gives

    -2b(1-c)/c * (2n+3)/(2n-1) * (2m-3)/(2m-1)
      +8b m/[(2m-1)(2m-3)] * (2n+3)/(2n-1)
      +O(m^-2+n^-1)
    =-2b(1-c)/c + 2b/(c m)+O(m^-2+n^-1).

The constant term cancels the second term of H_b, because
D_n(b)/U_n(b)=-2b(1-c)/c+O(n^-1). Therefore

    H_b/w_b=2b/(c m)+O(m^-2+n^-1).                       (38)

This cancellation occurs term by term after the exact two-step shift;
no saddle approximation or omission of the other cross term was used.

Finally (8) gives

    w_b/(Q_l w_a)=Q_m Q_n/Q_l [1+O(m^-7+n^-8)]
                   =alpha^2[1+O(m^-1+n^-1)].             (39)

Here m+n=l+1, so the leading power is alpha^2, not one. Substituting
(36),(38),(39) into M_l=H_b/A_b-Q_l H_a/A_a proves (33), since
alpha^2*2b/c=2b and beta^2/a=b^4/a^3. The coefficient is strictly
positive because A_a<0<A_b. Dividing the error by Lambda/m gives
O(m^-1+m/n), which is O(l^-1/3) on the stated windows. Positivity of
Q_l, the top kernel, V_m and U_n follows from Lemmas 0–1.

## Scope and the first unsupported implication

The statements above are author derivations about the actual infinite
first field and its actual source. The exact source still contains the
alternating sum over m and every lower shell s>=1 in (27).

The first open arrow is:

> Establish a nonzero lower bound on an unbounded sequence of the exact
> odd-degree sums (27), including all lower shells, that violates the
> QTAIL weighted estimate (40) below.

The unsupported implication would be to pass from positivity of (33) to
a lower bound for (27). It is not made. For an explicit diagnostic of
this logical issue, for any x>0,

    sum_(m>=0)(-1)^m(m^3+x)x^m/(m!)^3=0.

Indeed shift the m^3 term by one. Every unsigned amplitude is positive,
and it has the same cubic maximal-term scale. This is an auxiliary
counterexample to an inference, not a substitute for the physical source.

For reference the exact scalar coefficient is
s_l=dgamma_l/[j_l(b)-Q_l j_l(a)]. If QTAIL holds, then for every N

    |dgamma_l|<=C_N l^-N a^(l+1)b^l
                               /[(2l-1)!!(2l+1)!!].      (40)

This follows directly from rapidity of s_l h_l(a), the Hankel lower
bound, and |j_l(b)-Q_l j_l(a)|<=C j_l(b). A lower bound for a single
summand is not a violation of (40). No bound of the required kind, and
no positive QTAIL weighted estimate, has been established here.

Even a future failure of QTAIL would exclude only this selected affine
auxiliary construction. It would neither prove original alternative A
nor construct a coefficient-one plane-wave pair for alternative B.
No nonzero-parameter zero-wall family, endpoint pair, or verified proof
of the original problem is claimed. Reproduction and raw evidence are
specified in RESUME.md; METHOD.md records failures and the next test.

```


# Complete accompanying file: ACTUAL_SOURCE_COMPLETE_METHOD.md

```text
# Method and failure record

Verdict: CHECKPOINT. The original coefficient-one obstacle problem is open
in this lane; so is the actual QTAIL condition. No new wall jet or incident
path was introduced.

## What changed mathematically

The old separate entire-growth approach cannot perform the wall
subtraction. This lane instead expands the exact source into its rotated
real and imaginary components and separates odd output degrees. In that
sector both conjugate cross terms remain, while the other two products
vanish by parity. An exact two-step index shift then aligns the radiation
part of one cross term with the other. The leading outer-wall terms cancel
term by term. The next term survives after the inner-wall multiplier is
included:

    M_l(m,n)=Q_l K(l,m,n)V_m(a)U_n(a)
          * {2[b/A_b-b^4/(a^3 A_a)]/m+O(m^-2+n^-1)},
    m+n=l+1, m,n -> infinity, m/n -> 0.

The bracket's coefficient is strictly positive. PROOF.md proves the
uniform estimate for the actual infinite M02 solution. This is a new
matched summand calculation, not a claim that the nonlinear mismatch has
the same asymptotic. Every lower-degree Legendre product is explicitly
present in PROOF.md (27).

The heuristic index m~l^(1/3) was also tested analytically: the ratio of
the actual unsigned top weights is b^2 n/(4m^3)(1+O(1/m+1/n)). This
proves the scale for local maximal terms. It does not prove a complex
saddle expansion for the alternating sum.

A second direct route gives the exact volume expression

    dgamma_l=integral_a^b r^2 z_l(r) S_l(r)dr.

Both z_l and the actual source S_l are specified explicitly in PROOF.md.
This is a method change for the same source: the subtraction is performed
by a Green identity before estimation. The kernel changes sign and there
is no positivity theorem for its integrand.

## Checks on the newly supplied observation

The scale identities gamma_a alpha=gamma_b and tau_a alpha^(1/3)=tau_b
are algebraically correct using the supplied definitions. The order/type
claim itself is not needed as an imported premise here. Products add
radial powers: on the top shell m+n=l+1,

    Q_m Q_n/Q_l=alpha^2(1+O(1/m+1/n)).

The factor alpha^2 matters in the surviving coefficient. Treating the
multiplier as exactly a rescaling with no amplitude factor would give the
wrong coefficient in PROOF.md (34).

Even the first polynomial orders of the unshifted cross terms are
misleading. At the outer radius, before shifting, their leading bracket
is proportional to 2-b^4 n^2/(8m^6). This vanishes on the unsigned saddle
relation m^3=b^2 n/4. After the exact shift, the constant terms cancel for
all large m,n, not only at the saddle, and the 1/m term is obtained with a
controlled error. Thus the shifted calculation is the useful object.

## Direct screening and concrete failures

P1, the signed coefficient route, now establishes its exact product
kernel, imaginary commutator tails, a uniform matched first surviving
summand, and the actual unsigned scale. It does not establish a lower
bound for the sum. Its first unsupported line would be replacing that
alternating sum by the unsigned saddle or by a single positive term.

Two exact inference tests explain why this is a substantive gap:

- P_2''P_n=3(P'_(n+1)-P'_(n-1))/(2n+1) has a negative lower-degree
  contribution just as large as the top contribution.
- For every x>0, sum_m(-1)^m(m^3+x)x^m/(m!)^3=0. All amplitudes are
  positive with a cubic maximal-term scale. Positivity plus that scale
  cannot exclude exact alternating cancellation.

These are tests of inferences. They are not alternative choices for the
actual nonlinear source or physical counterexamples.

P2, the volume route, reaches an exact bulk formula for the same mismatch.
It fails to supply a signed high-degree integral estimate. Neither the
reality of W=0 at the walls nor the scalar Green identity forces positivity
of its forcing. The endpoint signs z_l(a)<0<z_l(b) directly rule out a
positive-kernel shortcut.

The common obstruction is control after signed summation, not absence of
a nonzero first-field tail or an uncomputed finite matrix. A bound of
O(1/m) on summands cannot automatically become a relative bound on an
alternating sum. It may be much larger than that sum after cancellation.

## Necessary computation and its exact scope

The exact M02 integer-interval head certificate was rerun with the
permitted installed Python. It again proves inverse bound <13 and the
rational all-degree perturbation majorant <10^-100. The infinite inverse
argument is reconstructed in PROOF.md, not inferred from exit status.

The exact rational angular tests cover 880 triples and compare weighted
integrals with the Gaunt expansion and the leading-coefficient formula.
The separate algebra check compares direct rational complex polynomial
multiplication with the complete signed, shifted, all-shell formula.

The rounded diagnostics use the actual forced finite M02 solution, not
fabricated factorial sequences. Stable formulas (19)–(20) retain imaginary
radiation terms without obtaining them by subtracting nearly equal complex
commutators. Representative T/leading-term ratios are:

| degree | inner radius | outer radius |
|---:|---:|---:|
| 40 | 1.34617 | 1.32077 |
| 100 | 1.10315 | 1.09975 |
| 240 | 1.03840 | 1.03782 |
| 400 | 1.02231 | 1.02209 |

The actual reindexed matched amplitude divided by (33)'s leading expression
is about 1.003529 at l=401,m=36,n=366. At l=101,m=48,n=54 it is negative;
the latter is not in the m/n->0 regime and is retained rather than hidden.
The formulas claim an asymptotic regime, not correctness at every finite
index. These numbers are rounded diagnostic evidence only.

For a full polynomial product at N=100, the contribution from lower
Legendre shells divided by the full finite mismatch is about -0.28729,
-0.02610, -0.00843 and -0.01614 at degrees 21,41,61,81 respectively.
Thus they cannot simply be set to zero. The corresponding finite s_l
values, including their large magnitudes and sign changes, are not used
as evidence of a theorem about the infinite tail.

The Decimal precision is 400 or 500 digits, but the inherited elementary
series stop at relative 10^-225 and root iteration at 10^-210. More context
digits do not remove those input limitations. The exact certificate is a
separate integer computation. N450 and N452 top-shell diagnostics are not
full-source calculations. N100 full means all polynomial product terms
of its finite first field, not the original infinite source.

## Next method, screened to its actual limit

The next candidate is a signed generating-function or Borel analysis of
the already shifted amplitudes M_l(m,n), with the lower-shell kernel (15)
carried along. The exact top ratio and positive Lambda provide its
starting data. Direct screening identifies a precise requirement: bounds
for analytic transforms of the **exact** coefficient sequences, strong
enough to control the alternating sum and its remainders. An asymptotic
coefficient expansion alone does not yet give these bounds.

The volume identity offers the same open arrow expressed as an exact
integral; it is not a separate endpoint claim. The one active first open
arrow is a nonzero lower bound on an unbounded sequence of the exact
odd-degree sums (27), including all lower shells, that violates (40).

This checkpoint uses the input's explicit permission to save substantive
mathematics with an exact next arrow. It does not claim a solved QTAIL,
a nonzero-parameter family, or either original alternative.

```


# Complete accompanying file: GENERIC_COUPLED_COMPLETE_PROOF.md

```text
# All-degree coupled inversion and the full quadratic wall jet

RH_MODE=RETHLAS_ONLY. Native author continuation on Device A. Allowed history:
the original problem was read and assessed in MCP memory before the selected
matching references. One bounded gpt-6-astra/ultra helper produced the geometric
reconstruction and cubic continuation in GEOMETRY.md. Effective backend identity
is not independently verified. No controller verification is represented here.

The statements below concern the actual infinite quadratic sources of the
selected first derivative. Finite Decimal tables are not premises. The only
computational premises are exact integer interval inequalities in
`certify_blocks.py`, executed separately for blocks 02, 13, 24 and 35. The global
fixed-plane inverse problem is not resolved.

# Definitions

Use an orthonormal frame (e1,e2,d), dimensionless r=k|x|,
t=x·d/|x|, rho=sqrt(1-t²), and q=rho exp(i phi). Thus p=exp(irt)
is exactly the original coefficient-one plane wave, without changing k or d.
Physical radial displacements are dimensionless displacements divided by k.
Let a<b be the first two positive zeros of j1, and A_r=j1'(r), r=a,b.
The auxiliary entire seed U0=j1(r)q vanishes on both spheres; it is not p.

Define P_l by the Legendre recurrence and P_l(1)=1. Write

    R_l^(m)(t)=rho^m (d/dt)^m P_l(t), l>=m.

The superscript here is an order, with no Condon sign. Put R_l=R_l^(1),
T_l=R_l^(3). All coefficient conjugations below are taken at real t and r.
Entire continuation of a conjugate means conjugation of its Taylor coefficients.

The radial functions are fixed by

    j_l(r)=r^l sum_{v>=0}(-r²/2)^v/[v!(2l+2v+1)!!],
    y0=-cos(r)/r, y1=-cos(r)/r²-sin(r)/r,
    y_(l+1)=(2l+1)y_l/r-y_(l-1), h_l=j_l+i y_l.

These solve the spherical radial Helmholtz equation. The three-term recurrence
and the l=0,1 values give

    h_l(r)=(-i)^(l+1)e^(ir)/r
            sum_{v=0}^l (l+v)!/[v!(l-v)!] (i/(2r))^v.       (H)

The Wronskian j_l y_l'-j_l' y_l=1/r² follows from the radial equation and
the l=0 normalization, propagated by the recurrence. Therefore h_l never
vanishes for positive real r. At a root of j1,

    A_r=j0(r)=cos(r) !=0, y1(r)=-1/(r² A_r), j1''(r)=-2A_r/r.

A sequence is factorial if |v_l|<=C K^l/l! for some finite C,K>0, and rapid
if sum_l(1+l)^M |v_l|<infinity for every integer M>=0. Factorial implies rapid.

# Lemma 1: estimates for every sufficiently large degree

## statement

For l>=1 and r>0, with B_l=(2l-1)!!,

    |h_l(r)|²=r^-2 sum_{v=0}^l
       (l+v)!/(l-v)! * (2v)!/[v!²(2r)^(2v)],              (HP)
    B_l/r^(l+1)<=|h_l(r)|<=B_l/r^(l+1) exp(r²/(l+1)),
    |j_l(r)|<=r^l/(2l+1)!! exp(r²/[2(2l+3)]).            (B)

Set q_j=h_j(b)/h_j(a), b_j=conjugate(q_j), delta_j=q_j-b_j,
d_j=b_(j+2)-b_j, and

    E_j=2*8^(2j+1)/[(2j-1)!!(2j+1)!!].

For j>=128,

    |q_(j+2)/q_j|<3/4, |d_j|>|q_j|/4,
    |delta_j|/|q_j|<=4E_j,
    E_(j+1)/E_j=64/[(2j+1)(2j+3)]<1/1000.              (Btail)

Also |q_j|^-1<=C(b/a)^(j+1), with a fixed C, for all j.

## proof

For z=rh_l, its equation is z''+(1-l(l+1)/r²)z=0. The real function
K=|z|² satisfies K'''+4(1-l(l+1)/r²)K'+4l(l+1)K/r³=0.
Formula (H) makes K a finite polynomial in r^-2 with constant term 1.
If K=sum C_v r^-2v, the last equation gives

    C_0=1, C_(v+1)=(2v+1)[l(l+1)-v(v+1)]C_v/[2(v+1)].

This proves (HP), including positivity and C_l=B_l². Descending from the
top power, the next-term ratio is bounded by
2r²/[(l+1)(l-v+1)]. Summation bounds K by its top term times
exp(2r²/(l+1)); taking square roots proves the two Hankel estimates.
The j series, with all new odd denominators bounded below by 2l+3,
proves its bound in (B).

The exact root isolations in Lemma 3 give 4<a<9/2, 77/10<b<8 and a/b<3/5.
Consequently for j>=128,

    |q_(j+2)/q_j|
      <=(a/b)² exp(b²/(j+3)+a²/(j+1))
      <(9/25) exp(2/3)<18/25<3/4.

Here 64/130+81/512<2/3; exp(2/3)<2 follows by summing terms through
degree three and bounding the rest by a geometric series of ratio 2/15.
The reverse triangle inequality proves the bound on d_j. Directly expanding
the quotient q_j gives

    |delta_j|/|q_j|
       <=2(|j_j(a)|/|h_j(a)|+|j_j(b)|/|h_j(b)|)<=4E_j.

The ratio formula for E_j is exact. Finally (B) gives
|h_j(a)|/|h_j(b)|<=(b/a)^(j+1)exp(a²/(j+1)); enlarge a constant for
the finitely many small degrees. No numerically sampled tail is used.

# Lemma 2: four complete coupled operators

## statement

Fix m in {0,1,2,3}. Let S_a(t),S_b(t) have factorial coefficients S_(r,j)
in the basis R_j^(m), j>=m. There exists exactly one pair of outgoing
fields

    z_(m+2)=sum_{l>=m+2}e_l h_l R_l^(m+2),
    z_(-m)=sum_{l>=m}c_l h_l R_l^(m)

with rapid inner traces, satisfying at both r=a,b

    z_(m+2)-conjugate(z_(-m))=S_r.                       (Cm)

Both inner trace sequences e_l h_l(a) and c_l h_l(a) are factorial.
There is no extra low-degree compatibility for these four operators.
The assertion concerns these paired sectors, not the separate scalar m=1
phase equation.

## proof of the angular identity and reduction

Telescoping P'_(s+1)-P'_(s-1)=(2s+1)P_s, or the differentiated Legendre
recurrence, gives

    tP_l'=lP_l+sum_{j<=l-2, l-j even}(2j+1)P_j.

Differentiate this m times and also differentiate the Legendre equation
m times. The resulting equations are

    tP_l^(m+1)=(l-m)P_l^(m)+sum(2j+1)P_j^(m),
    (1-t²)P_l^(m+2)-2(m+1)tP_l^(m+1)
                 +[l(l+1)-m(m+1)]P_l^(m)=0.

Elimination and multiplication by rho^m prove

    R_l^(m+2)=-(l-m)(l-m-1)R_l^(m)
       +2(m+1)sum_{m<=j<=l-2, l-j even}(2j+1)R_j^(m).  (Lm)

The finite rational checks in the diagnostic source test this identity for
m=0,1,2 through l=40; its proof above covers every l.

Put x_j=e_j h_j(a), x_m=x_(m+1)=0, and

    kappa_j=(j-m)(j-m-1)/[2(m+1)(2j+1)],
    G_j=[S_(b,j)-b_j S_(a,j)]/[2(m+1)(2j+1)].

Equation (Cm), projected with (Lm) and eliminating conjugate(c_j), becomes

    sum_{l>=j+2, parity}(q_l-b_j)x_l
                   =kappa_j delta_j x_j+G_j, j>=m.     (Bm)

Define

    p_j=kappa_j delta_j/d_j,
    t_j=-(kappa_(j+2)+1)delta_(j+2)/d_j,
    f_j=(G_j-G_(j+2))/d_j.

Subtract (Bm) in adjacent same-parity degrees. For the genuine parity tail
X_j=sum_{l>=j, parity}x_l this gives

    X_(j+2)=p_j x_j+t_j x_(j+2)+f_j.                    (Sm)

Subtract again to obtain the tridiagonal equations

    -p_(n-2)x_(n-2)+(1-t_(n-2)+p_n)x_n+t_n x_(n+2)
                         =f_(n-2)-f_n, n>=m+2.         (Am)

All d_j are nonzero by Lemmas 1 and 3. Since kappa_j<=j/4 in the relevant
range, Lemma 1 implies

    |p_j|<=4jE_j, |t_j|<=4(j+6)E_(j+2), j>=128.         (PT)

The constants are deliberately common to all four values of m.

For the forcing, factorial S and the last assertion of Lemma 1 imply
|G_j|/|q_j|<=C K^j/j!, after increasing C,K. Apply |d_j|>|q_j|/4 and
|q_(j+2)/q_j|<3/4 to both terms defining f_j. Thus f_j and f_(n-2)-f_n
are factorial. Shifts and polynomial factors can always be absorbed by
increasing K. In particular they are bounded and tend to zero.

## proof of the infinite inverse and reconstruction

Use the Banach space of bounded complex sequences indexed by n>=m+2,
with norm sup_n(|Re x_n|+|Im x_n|). Let A be (Am) and A0 its principal
block m+2..129 direct summed with the identity at n>=130.
Lemma 3 proves ||A0^-1||<10^6. From (PT), each tail row of A-I has complex
coefficient l1 row sum at most 64(n+6)E_(n-2), n>=130. This accounts for
conversion from complex modulus to the coefficient l1 norm. The last two
head rows have omitted upper couplings t128,t129. Including these and the
tail-to-head couplings gives

    ||A-A0||<=10^5 E128<10^-100.

Hence ||A0^-1(A-A0)||<10^-94. The operator series
sum_{v>=0}[-A0^-1(A-A0)]^v converges: multiplying its partial sums by
I+A0^-1(A-A0) leaves a remainder tending to zero geometrically.
It supplies a bounded inverse for A on the whole infinite space.

For its bounded solution x, rearranging (Am) yields

    |x_n|<=|f_(n-2)-f_n|+C||x||_∞
                  (|p_(n-2)|+|t_(n-2)|+|p_n|+|t_n|).

The right side is factorial: the forcing was just bounded, and E_j is
bounded by C K^j/j! (indeed much smaller) using its explicit double
factorials. Thus x is factorial.

No constants at infinity may be discarded without checking. Set
Y_j=p_jx_j+t_jx_(j+2)+f_j. Equation (Am) says
Y_j-Y_(j+2)=x_(j+2), and Y_j tends to zero. Sum to infinity to prove
(Sm), including j=m,m+1. The difference of the two sides of (Bm) is then
constant in each parity and has zero limit, so (Bm) holds in every degree.
Finally define

    conjugate(c_j)=
      [-(j-m)(j-m-1)x_j+2(m+1)(2j+1)X_(j+2)-S_(a,j)]
                                         /conjugate(h_j(a)).   (Rc)

This restores both wall equations, including the two lowest ones. Parity
tails of factorial sequences are factorial (beyond j>2K use a geometric
majorant, then enlarge C for the head), so c_j h_j(a) is factorial.
Conversely rapid traces satisfying (Cm) give a bounded solution of (Am);
the infinite inverse proves uniqueness. This also proves explicitly the
absence of an omitted low-mode condition.

# Lemma 3: exact computational premises and their meaning

## statement

The d_j for 0<=j<=131 are nonzero. The finite principal matrices of (Am)
for m=0,1,2,3 are invertible, with coefficient l1 sup inverse bounds less
than 13, 4.184, 1.750, and 1.173 respectively. All four therefore satisfy the
weaker common bound 10^6. The root isolations and 10^5 E128<10^-100 are
also exact computational conclusions.

## computation and justification

`certify_blocks.py` is a lane-local adaptation of the staged exact arithmetic
source. It has no dependency on another lane at execution. Run arguments
02,13,24,35 select kappa and starting index m+2; all other proof premises
are computed anew. Raw JSON files are
`logs/relay001/continuation_016_quadratic_continue/block_XX_certificate.json`.
Each contains the source SHA256, interpreter version, all interval LU pivots
and multipliers, row inverse bounds, root intervals and signs, and rational
tail comparison. Stdout and stderr are retained alongside them.

Every real interval endpoint is an integer divided by Q=10^110. Addition
and negation are exact. Multiplication uses the minimum and maximum of all
endpoint products, rounded by integer floor and ceiling. Division does the
same for endpoint quotients and refuses a denominator containing zero.
Complex rectangles use conjugate(z)/(Re(z)²+Im(z)²), with a strictly positive
enclosed lower bound required for the denominator. Possible overestimation
in component squares is harmless because all enclosures remain inclusive.

Root left endpoints are

    4.4934094579090641753078809272803220822155838722900408028958239619269503
    7.7252518369377071641950689330629866263781593046107911866493282167296450

and each right endpoint is larger by 10^-70. Sine and cosine Taylor sums
through term 180, widened by twice the first omitted absolute term, certify
opposite strict signs of sin(r)-r cos(r) at both pairs of endpoints.
These intervals lie in (pi,3pi/2) and (2pi,5pi/2), respectively. In each
such tangent branch tan(r)-r increases strictly from a negative value to
infinity, so the roots are exactly the designated first two positive ones.
There are no positive roots in the intervening branches where tan is
negative, and tan(r)>r on (0,pi/2).

The j series uses the same rigorous omitted-term majorant for r<=8;
y uses its exact recurrence. At these isolated roots j1=0 is imposed as
its exact defining equality; all other quantities keep their root intervals.
The code evaluates every d_j and refuses any unverified complex division.
Each finite block splits by parity. Interval LU uses

    pivot_0=diagonal_0,
    multiplier_i=lower_i/pivot_(i-1),
    pivot_i=diagonal_i-multiplier_i*upper_(i-1).

Every pivot reciprocal is certified. For RHS norm at most one,
forward-elimination bounds are Y_0=1, Y_i=1+|multiplier_i|_1 Y_(i-1).
Backward bounds are
X_i=|1/pivot_i|_1(Y_i+|upper_i|_1 X_(i+1)).
These use submultiplicativity of the complex coefficient l1 norm. Maximum
stored bounds are approximately 12.90896, 4.18345, 1.74953, and 1.17201, with the
strict rational bounds in the statement checkable from the stored integers.
The tail rational is computed from E128 exactly. Thus the certificate
proves precisely these finite inequalities, while Lemmas 1 and 2 supply
the unsampled infinite argument. A process exit is not used in place of it.

# Lemma 4: reconstruction of the actual first derivative and its sources

## statement

There are factorial trace sequences c_l h_l(a), e_l h_l(a), e0=e1=0,
such that, for

    u=p+sum c_l h_l P_l, v=sum_{l>=2}e_l h_l R_l^(2),
    F=u+v exp(2i phi), W=F-U0,

one has v=conjugate(u) at both walls. These sequences are unique within
the forced 0,2 sector with rapid traces. With

    u=(1-t²)conjugate(E), v=(1-t²)E on each wall,
    h=-rho conjugate(E)/A_r,
    H=h exp(-i phi)+conjugate(h)exp(i phi),

the height H is real and smooth and W=-A_r q H at the walls. All these
fields extend smoothly across either base sphere, indeed to every compact
annulus with r>0. Their outgoing parts satisfy Sommerfeld radiation.

For U=partial_r u and V=partial_r v, differentiated before restricting
to the walls, the actual quadratic sources

    g_r=2 Im(vU+uV)/(A_r rho),
    S_r=2 conjugate(h)(conjugate(U)-V)                   (sources)

have factorial coefficients in R_l. The functions g_r/rho and S_r/rho
are entire functions of t of finite exponential type.

## proof

The plane expansion
p=sum(2l+1)i^l j_l(r)P_l follows by Rodrigues' formula and integration
by parts in its Legendre coefficients. The j series proves convergence
with all derivatives on bounded r sets. Apply Lemma 2 with m=0 and
S_(r,l)=(2l+1)(-i)^l j_l(r). This is factorial by (B). Its paired
equation for the outgoing parts is exactly v-conjugate(u-p)=conjugate(p),
so v=conjugate(u). This derives the needed first-order solution without
promoting a prior author claim. Its low coefficient diagnostics reproduce
e2 approximately 0.4734368352+0.1171464738i; that approximation is not used.

The series E=sum e_l h_l P_l'' converges smoothly. The displayed H uses
rho exp(±i phi), which are smooth Cartesian coordinate functions on S²,
and directly gives -A_r q H=u+v exp(2i phi).

On any compact annulus r0<=r<=r1, (B) bounds
|h_l(r)/h_l(a)|<=C(r0,r1)(a/r0)^(l+1). Repeated radial differentiation
adds polynomial factors in l, by h_l'=l h_l/r-h_(l+1), (B), and the ODE.
Angular derivatives of the harmonics have polynomial bounds. Factorial
traces therefore give convergence with every derivative on the annulus.
The functions are real analytic there: the finite formula (H) gives the
same locally uniform convergence in complex coordinate neighborhoods
away from the origin, or the factorial angular and radial power series
give that extension directly.

For radiation, positivity in (HP) gives r|h_l(r)|<=a|h_l(a)| for r>=a.
The recurrence similarly bounds r|h_l'-i h_l| by a polynomial in l times
|h_l(a)| uniformly on r>=a. For each fixed l the latter Sommerfeld
remainder tends to zero by (H). Dominated summation proves radiation for
the infinite field, not only termwise radiation.

The elementary Legendre recurrence implies
|P_l(z)|<=[2(1+|z|)]^l; Cauchy's estimate on a circle of radius one bounds
each fixed derivative similarly. Factorial trace bounds thus make E,u,U,
and V/(1-t²) entire of finite exponential type as functions of t on each
wall. The formulas (sources), using u=rho² conjugate(E), give the same
property for g/rho and S/rho, including all polar divisions.

For precision about coefficients, if B(t) is entire with |B(z)|<=C exp(T|z|),
an entire antiderivative (or m-fold antiderivative) has the same property
after increasing constants. Cauchy's estimate on radius l/max(T,1) gives
|B^(l)(t)|<=C K^l for t in [-1,1]. Rodrigues' formula then bounds its
Legendre coefficient by C(2l+1)K^l/(2^l l!). Differentiating the convergent
series recovers the R_l^(m) coefficients. This proves their factorial
bound, and also applies to the cubic sources used in GEOMETRY.md.

# Lemma 5: exact scalar resonance, tail criterion, and explicit entire repair

## statement

Expand the real scalar source g_r=sum_{l>=1}g_(r,l)R_l. It satisfies

    b² A_b g_(b,1)=a² A_a g_(a,1).                      (COMP)

For l>=2 put

    D_l=y_l(a)j_l(b)-y_l(b)j_l(a),
    r_l=[g_(a,l)j_l(b)-g_(b,l)j_l(a)]/D_l,
    s_l=[y_l(a)g_(b,l)-y_l(b)g_(a,l)]/D_l.              (RS)

Every D_l is nonzero. The sequences r_l h_l(a) are factorial and
|s_l|<=C K^l. Define r1=-a² A_a g_(a,1), s1=0. The regular field

    J=i sum_{l>=2}s_l j_l(r)R_l(t)exp(i phi)             (J)

is entire on physical R³ and solves Helmholtz. Then

    Z1=J+sum_{l>=1}r_l h_l(r)R_l(t)exp(i phi)            (Z1)

satisfies Im(z1)=g at both walls and has a smooth outgoing scattered part.
For an entirely outgoing scalar second derivative, the necessary and
sufficient condition instead is

    sum_{l>=2}(1+l)^M |s_l h_l(a)|<infinity
                for every integer M>=0.               (QTAIL)

No assertion that the actual source satisfies or violates QTAIL is made.

## proof

At real radii Im[(r_l+i s_l)h_l]=r_l y_l+s_l j_l. For l=1 the two j1
values vanish; the Wronskian gives the stated compatibility and r1.
For l>=2, z=rj1 has no zero inside (a,b), vanishes at its endpoints and
solves -z''+2z/r²=z. Integration by parts for compactly supported f gives

    integral_a^b (|f'|²+(2/r²-1)|f|²)
             =integral_a^b z² |(f/z)'|²>=0.

Density extends the left inequality to H1_0(a,b). Increasing the potential
to l(l+1)/r² makes the form strictly positive for nonzero f, so no such
radial Dirichlet solution can exist at eigenvalue one. D_l=0 would produce
one by a linear combination of rj_l and ry_l, contradicting the Wronskian
and this positivity. This proves nonvanishing and hence (RS).

Compatibility (COMP) follows from a genuine shell flux identity. Since F
solves Helmholtz and F=-A_r q H on both walls,

    0=sum_{r=a,b}sigma_r r² Im integral_S² conjugate(F)F_r,
       sigma_b=1, sigma_a=-1.

The azimuthal average of Im(conjugate(q)H F_r) is -rho g_r/2, by
(sources), whereas conjugate(F)=-A_r conjugate(q)H. Orthogonality with
R1=rho and integral rho² dt=4/3 now gives (COMP), including its sign.

For large l the j series gives
j_l(r)>=(1/2)r^l/(2l+1)!! at r=a,b, and |j_l(a)/j_l(b)|<=4(a/b)^l.
Also (B) gives |y_l| comparable to |h_l|. Thus
|y_l(b)j_l(a)/(y_l(a)j_l(b))| tends geometrically to zero and
|D_l|>=(1/4)|h_l(a)j_l(b)| for all sufficiently large l.
Substituting in (RS) yields

    |r_l h_l(a)|<=4|g_(a,l)|+16(a/b)^l|g_(b,l)|,
    |s_l|<=C[|g_(b,l)|+(a/b)^(l+1)|g_(a,l)|]/|j_l(b)|.

The first is factorial; for the second use
(2l+1)!!/l!<=(2l+1)2^l to obtain |s_l|<=C K^l.
The j series and the fact that r^l R_l exp(i phi) is a homogeneous
harmonic polynomial prove locally uniform convergence of J and every
derivative, including at the origin. Its remaining series is in r²,
so there is no hidden singularity at r=0. This proves the entire repair.

For the purely outgoing equation the coefficients are uniquely r_l+i s_l
in l>=2. Since r_l,s_l are real, |r_l+i s_l|²=r_l²+s_l²: there is no
complex cancellation in this coefficient norm. Polynomial harmonic norm
factors do not change rapidity. This proves the QTAIL equivalence, without
deciding QTAIL for the actual data.

# Proposition 6: the previously unclosed M13 is fully solvable

## statement

For the actual source S in Lemma 4, the equations

    -(j-1)(j-2)e_j^(2)h_j(r)
       +4(2j+1)sum_{l>=j+2, parity}e_l^(2)h_l(r)
       -conjugate(c_j^(2))conjugate(h_j(r))=S_(r,j),
       j>=1, r=a,b, e1^(2)=e2^(2)=0                   (M13)

have exactly one solution with rapid inner traces. These traces are
factorial; the corresponding fields z3 and z_minus1 are smooth outgoing
Helmholtz fields on r>0, in particular across both base spheres. There is
no independent degree-one or degree-two compatibility in M13.

## proof

Apply Lemma 2 with m=1 and the actual factorial source S of Lemma 4.
This is an all-degree conclusion for that source. Lemma 3 checks a finite
matrix of the operator, not a truncation of its forcing. The reconstruction
(Sm),(Bm),(Rc) restores j=1,2 exactly. The scalar degree-one resonance of
Lemma 5 is a different equation and was handled by flux, not by this inverse.

Combine z_minus1 exp(-i phi), (Z1), and z3 exp(3i phi) into Z. On the
explicit path

    I2(eps)=(1-eps)U0+eps p+eps²(1-eps)J/2,             (I2)

one has I2''(0)=J, I2(0)=U0, I2'(0)=p-U0, I2(1)=p. GEOMETRY.md gives
the full real K at both walls and proves the second-order boundary identity,
including the poles. Thus the full second-order real-wall jet exists for
this path. An affine-path second derivative is not inferred.

# Computational diagnostics and source scope

The self-contained standard-library script `quadratic_diagnostics.py` uses
220-digit Decimal arithmetic and exact rational Legendre polynomials. Runs
N=40,60 reconstruct the finite first derivative, form both actual quadratic
expressions, and solve finite M13 systems of sizes reaching degree 92,132.
It stores every computed M13 trace and source coefficient, selected scalar
J coefficients, and the required cubic scalar traces. The normalized finite
M13 eliminated residual is about 3.6e-217 for N60; the first-order outer
coefficient mismatch is about 1.7e-32. Both describe rounded finite equations.
The finite inner first-order mismatch excludes omitted plane degrees and
must not be reported as a norm of the full plane-wave boundary defect.

For example N60 gives e3^(2)h3(a) approximately -38.06024-21.01069i and
c3^(2)h3(a) approximately -2.45368+19.98094i. These numbers are diagnostic
only. The exact infinite-source theorem is established by the source bounds
and infinite inverse above, independently of these finite values.

All mathematical sources read before public retrieval were in the matching
reference directory. Its author arguments were reconstructed; their separate
M94 audit is not assumed accepted. The staged diagnostic scripts point to
older paths, so they were not executed. This lane's scripts do not import
those paths. NIST recurrence pages and a downloaded, extracted primary
paper were inspected for grounding; SOURCE_SCOPE.md records applicability.
No external paper theorem is a black-box dependency of Lemmas 1–6.

# Scope, limitations, and continuation

GEOMETRY.md proves two distinct next statements: on fixed I2, cubic scalar
solvability brings back exactly QTAIL; on the further explicit endpoint-
preserving path I3=I2+eps³(1-eps)J, M02 and M24 give a complete cubic jet.
This further construction retains the original plane-wave endpoint, but
does not establish any nonzero-eps exact zero-wall pair or reach eps=1.
FOURTH_ORDER.md reduces that next trace-jet equation to the exact scalar
condition QTAIL4 for its actual source, solving all four coupled blocks and
proving that its degree-one compatibility is automatic. See RESULT.md and
RESUME.md for the single active next arrow and reproducible
commands. No field with a merely small boundary residual is promoted to a
physical sound-soft scattering solution.

```


# Complete accompanying file: M02_COMPLETE_PROOF.md

```text
# An all-degree linear solution at the degree-one double-sphere seed

RH_MODE=RETHLAS_ONLY. Allowed history: original task read and assessed before
the matching staged predecessor references; then this lane and public primary
references. Mathematical roles requested: gpt-6-astra / ultra; backend identity
not independently verified. This is an author proof with an exact computation,
prepared for the controller's separate verification. No verifier acceptance,
nonlinear obstacle pair, or resolution of either original alternative is claimed.

The computation below concerns a finite matrix, but the conclusion of the
linear theorem concerns every degree and the full smooth outgoing fields.
The infinite-tail estimate is part of the proof, not a numerical extrapolation.

# Definitions

Keep the prescribed k>0 and d. Choose an orthonormal frame (e1,e2,d), and put
r=k|x|, t=x·d/|x|, rho=sqrt(1-t^2), and q(theta,phi)=rho exp(i phi).
Let a,b be the first two positive zeros of j1, respectively in
(pi,3pi/2) and (2pi,5pi/2). Equivalently sin r-r cos r=0 there.
Write A_r=j1'(r). A dimensionless wall height H means physical height H/k.

We use the following explicit definitions, so no special-function oracle
or imported asymptotic theorem is a dependency:

    j_l(r)=r^l sum_{m>=0} (-r^2/2)^m/[m!(2l+2m+1)!!],
    y_0(r)=-cos(r)/r,   y_1(r)=-cos(r)/r^2-sin(r)/r,
    y_(l+1)(r)=(2l+1)y_l(r)/r-y_(l-1)(r),
    h_l(r)=j_l(r)+i y_l(r).

They solve the spherical radial Helmholtz equation, and

    h_l(r)=(-i)^(l+1) exp(ir)/r
       sum_{m=0}^l (l+m)!/[m!(l-m)!] (i/(2r))^m.           (H)

For completeness, substitution of the j series in the radial ODE gives
the adjacent-term recursion used in its definition. The finite formula (H)
has the same three-term recursion and l=0,1 values as j+i y; this verifies
the equality. The Wronskian j_l y_l'-j_l' y_l=1/r^2 follows by the ODE and
the l=0 normalization, or the adjacent-degree recursion. Hence h_l(r) is
never zero for positive real r. Only h, and never conjugate(h), is outgoing.

P_l are the Legendre polynomials, normalized by P_l(1)=1. Associated order
two means P_l^2=(1-t^2)P_l'', not the square of P_l. The plane wave has
the smoothly convergent expansion

    exp(irt)=sum_{l>=0}(2l+1)i^l j_l(r)P_l(t).              (PW)

Indeed, Rodrigues' formula and l integrations by parts give its Legendre
integral 2 i^l j_l(r); orthogonality gives (PW). Uniform convergence with
all derivatives on bounded r intervals follows from the displayed j series.

The auxiliary seed is U0=j1(r)q. It is entire because
U0=-k^-1(partial_e1+i partial_e2)j0(k|x|). It vanishes on both spheres
r=a,b and has zero scattered field for that auxiliary incidence.
The two physical balls have smooth connected exteriors. At a root,
j1'=cos r is nonzero. These facts do not change its incident field to a plane
wave. For I_epsilon=(1-epsilon)U0+epsilon exp(ik x·d), only epsilon=1
is the original illumination.

# Lemma 1: exact linear boundary equations

## statement

For a differentiable equal-data deformation of the seed with real smooth
radial wall heights, a common outgoing first derivative s1 must make
W=exp(irt)-U0+s1 satisfy

    W(r,theta,phi)=-A_r q(theta,phi)H_r(theta,phi), r=a,b.  (T)

In the forced azimuthal modes 0 and 2, write

    W0(r,t)=exp(irt)+sum_{l>=0} c_l h_l(r)P_l(t),
    W2(r,t)=sum_{l>=2} e_l h_l(r)P_l^2(t).

The m=2 component of W is W2 exp(2i phi). The necessary relation is
W2=conjugate(W0) at a,b. It is equivalent, under the rapidity condition

    for every M>=0,
    sum_l (1+l)^M (|e_l h_l(a)|+|c_l h_l(a)|)<infinity,    (R)

to the following equations at both radii, for all j>=0, with e0=e1=0:

    -j(j-1)e_j h_j(r)
       +2(2j+1)sum_{l>=j+2, l-j even}e_l h_l(r)
     =(2j+1)(-i)^j j_j(r)+conjugate(c_j)conjugate(h_j(r)). (M)

## proof

Taylor differentiation of the zero wall trace gives (T). Equality of the
two scattered derivatives outside the outer base sphere follows by expansion
in outgoing spherical harmonics: zero far field makes each coefficient zero.
Continuation, or the same expansion on the base spherical exterior, gives
the common derivative. The reality of H pairs its m=-1 and m=1 components;
multiplication by q shifts them to m=0 and m=2, yielding W2=conjugate(W0).
The forcing -U0 lies in m=1 and vanishes on the base walls.

The polynomial identity

    P_l^2=-l(l-1)P_l+2 sum_{j<=l-2, l-j even}(2j+1)P_j     (L)

follows as follows. Telescoping P'_(s+1)-P'_(s-1)=(2s+1)P_s gives
tP_l'=lP_l+sum_{j<=l-2}(2j+1)P_j. Substitute this into the Legendre ODE
(1-t^2)P_l''=2tP_l'-l(l+1)P_l. Now insert (L) and (PW) into the boundary
relation. Condition (R), polynomial derivative bounds for P_l, and the
Hankel bounds below justify every sum and coefficient extraction.

Dividing (M) by 2j+1 and subtracting degree j+2 verifies the predecessor's
recurrence, including its phases:

    -j(j-1)/(2j+1) e_j h_j(r)
       +(j+3)(j+4)/(2j+5)e_(j+2)h_(j+2)(r)
     =(-i)^j(2j+3)j_(j+1)(r)/r
       +z_j conjugate(h_j(r))-z_(j+2)conjugate(h_(j+2)(r)),
    z_j=conjugate(c_j)/(2j+1).

Here j_j+j_(j+2)=(2j+3)j_(j+1)/r. No terminal cutoff has been imposed.

# Lemma 2: a positive exact formula and bounds at every large degree

## statement

For l>=1 and r>0, let D_l=(2l-1)!!. Then

    |h_l(r)|^2=r^-2 sum_{m=0}^l
        (l+m)!/(l-m)! * (2m)!/[m!^2 (2r)^(2m)],           (HP)
    D_l/r^(l+1) <= |h_l(r)|
        <= D_l/r^(l+1) exp(r^2/(l+1)),                   (HB)
    |j_l(r)| <= r^l/(2l+1)!! * exp(r^2/[2(2l+3)]).        (JB)

In particular for 0<r<=8 and l>=128,

    |j_l(r)|/|h_l(r)| <= E_l,
    E_l=2*8^(2l+1)/[(2l-1)!!(2l+1)!!],
    E_(l+1)/E_l=64/[(2l+1)(2l+3)]<1/1000.               (E)

## proof

Put z=r h_l and L=l(l+1). Then z''+(1-L/r^2)z=0.
For K=|z|^2, direct differentiation gives

    K'''+4(1-L/r^2)K'+4L K/r^3=0.

Formula (H) says K is a polynomial in r^-2 with constant term one: odd
powers vanish on taking the real modulus square. If K=sum A_m r^-2m,
the last ODE forces

    A_0=1,
    A_(m+1)=(2m+1)[L-m(m+1)]A_m/[2(m+1)].

This gives precisely (HP), all its coefficients are positive, and
A_l=D_l^2. The ratio of consecutive terms, descending from the top term,
is

    (A_(m-1)r^(-2m+2))/(A_m r^(-2m))
      =2m r^2/[(2m-1)(l+m)(l-m+1)]
      <=2r^2/[(l+1)(l-m+1)].

Thus the sum divided by its top term is at most exp(2r^2/(l+1)).
Taking square roots proves (HB). Taking absolute values in the j series
and bounding each new odd denominator below by 2l+3 proves (JB).
For the asserted range the exponential in (JB) is less than 2;
(HB) then gives (E). The ratio in (E) is exact and decreases with l.

# Lemma 3: the infinite tridiagonal reduction

## statement

Define, for j>=0,

    x_j=e_j h_j(a),  x0=x1=0,
    q_j=h_j(b)/h_j(a),  b_j=conjugate(q_j),
    delta_j=q_j-b_j,
    kappa_j=j(j-1)/[2(2j+1)],
    g_j=(-i)^j h_j(a)delta_j/4,
    d_j=b_(j+2)-b_j.

Whenever d_j is nonzero, put

    p_j=kappa_j delta_j/d_j,
    t_j=-(kappa_(j+2)+1)delta_(j+2)/d_j,
    f_j=(g_j-g_(j+2))/d_j.

The rapidly decreasing solutions of (M) are in bijection with the rapidly
decreasing solutions of

    -p_(n-2)x_(n-2)+(1-t_(n-2)+p_n)x_n+t_n x_(n+2)
      =f_(n-2)-f_n,  n>=2.                              (A)

## proof

Subtract conjugate(q_j) times the inner equation (M) from the outer one,
and divide by 2(2j+1). Since j_j=(h_j+conjugate(h_j))/2, the result is

    sum_{l>=j+2, l-j even}(q_l-b_j)x_l
      =kappa_j delta_j x_j+g_j.                          (B)

Set S_j=sum_{l>=j, same parity}x_l and T_j=sum_{l>=j}q_l x_l.
Subtract (B) at j+2 from (B) at j. This gives exactly

    S_(j+2)=p_j x_j+t_j x_(j+2)+f_j.                     (S)

Subtracting (S) at j+2 from (S) at j gives (A).

The converse retains the infinity conditions. For a rapid solution of (A),
write Y_j=p_j x_j+t_j x_(j+2)+f_j. Bounds in the next lemma give Y_j→0.
Equation (A) says Y_j-Y_(j+2)=x_(j+2); summing to infinity proves (S).
The difference between the two sides of (B) is then constant along each
parity. Its limit is zero, so (B) holds including j=0,1. Finally set

    conjugate(c_j)=
     [-j(j-1)x_j+2(2j+1)S_(j+2)-(2j+1)(-i)^j j_j(a)]
       /conjugate(h_j(a)).                               (C)

This recovers (M) at a, and (B) recovers it at b. In particular no lost
low-mode compatibility or arbitrary integration constant survives.

# Lemma 4: analytic control of the infinite tail

## statement

For every j>=128, d_j is nonzero and

    |q_(j+2)/q_j|<3/4,   |d_j|>|q_j|/4,
    |p_j|<=4j E_j,   |t_j|<=4(j+6)E_(j+2).               (TAIL)

The sequence F_n=f_(n-2)-f_n is rapidly decreasing. On the complex
coefficient norm |Re z|+|Im z|, the part of the operator (A) outside its
finite principal block n=2,...,129 differs from the identity, including
both couplings across the block boundary, by an operator of norm at most

    10^5 E_128 < 10^-100.                                (SMALL)

## proof

The exact root certificate in Lemma 5 places 4<a<9/2 and 77/10<b<8;
in particular a/b<3/5. Applying (HB) to the four factors in the q ratio
gives

    |q_(j+2)/q_j|
      <=(a/b)^2 exp(b^2/(j+3)+a^2/(j+1))
      <(9/25)exp(2/3)<18/25<3/4.

The exponent estimate follows even with the larger rational bound
64/130+81/512<2/3. To verify exp(2/3)<2 directly, sum its terms through
degree three and bound the remaining geometric majorant by first omitted
term divided by 1-2/15. Thus |d_j|>=|q_j|-|q_(j+2)|>|q_j|/4.

Writing q explicitly as a quotient of j+i y gives

    |delta_j|/|q_j|
      <=2(|j_j(a)|/|h_j(a)|+|j_j(b)|/|h_j(b)|)<=4E_j.

Since kappa_j<=j/4, these inequalities give (TAIL); for t, use additionally
|q_(j+2)/q_j|<3/4, and weaken the resulting constant if necessary.

To check the forcing rather than assume it, note

    |g_j|/|q_j|
      <=[|j_j(a)|+|h_j(a)||j_j(b)|/|h_j(b)|]/2.

Equations (HB),(JB) bound the right side, for j>=128, by
C R^j/(2j+1)!! with fixed C and R=16, because b^2/a<16.
The same bound with shifted indices, and |d_j|>|q_j|/4, makes f_j and
F_j rapidly decreasing. A fixed finite set of degrees does not affect this.

For row n>=130, the sum of moduli of the coefficients of A-I is at most
32(n+6)E_(n-2). Passing from complex modulus to the coefficient l1 norm
costs at most a factor two. The sequence (n+6)E_(n-2) decreases here by
(E), so all these row sums are at most 64*136*E128. The last two head rows
have only the omitted upper entries t128,t129, and these obey the same
larger bound 10^5 E128. These observations prove the operator bound in
(SMALL), including the tail-to-head lower entries. Its numerical inequality
is an exact rational comparison in the certificate, with no sampled tail.

# Lemma 5: reproducible exact finite certificate

## statement

All d_j for 0<=j<=131 are nonzero. The finite principal matrix of (A) on
n=2,...,129 is invertible. In the norm sup_n(|Re x_n|+|Im x_n|), its inverse
has norm less than 10^6. These statements, the two root isolations, and
the rational comparison in (SMALL) are certified by `certify_linear.py`.

## computation and proof of the certificate's meaning

The complete source is an accompanying immutable proof artifact. The raw
executed output is `logs/relay001/continuation_016_all_mode/linear_certificate.json`;
an immutable byte copy accompanies this proof as `linear_certificate.json`.
The stdout and interpreter version are also preserved. No runtime or package
was installed. Every arithmetic endpoint in this certificate is an integer
divided by Q=10^110. Addition and negation are exact; multiplication rounds
the minimum endpoint product down by integer floor division and the maximum
up by integer ceiling division. Division does the same for all endpoint
quotients and rejects an interval containing zero. Consequently these are
enclosures of exact real operations, not Decimal error estimates.

Complex numbers are rectangles of two such real intervals. The reciprocal
formula conjugate(z)/(Re(z)^2+Im(z)^2) is used only if the computed lower
bound for its denominator is positive. Component-square overestimation is
allowed and cannot invalidate an enclosure.

The two root intervals have the respective left endpoints

    4.4934094579090641753078809272803220822155838722900408028958239619269503
    7.7252518369377071641950689330629866263781593046107911866493282167296450

and each right endpoint is the left endpoint plus 10^-70. Interval Taylor
evaluation certifies opposite strict signs of sin r-r cos r at the endpoints.
The intervals lie in the designated tangent branches, where tan r-r has
strictly positive derivative except at irrelevant integer multiples of pi;
thus they contain exactly the specified first and second positive roots.

Sine and cosine are evaluated through term index 180. For |r|<=8, all
unretained absolute Taylor-term ratios are less than 1/2. Twice the first
omitted absolute term is therefore a rigorous remainder bound. The j_l
series is treated in the same way; its omitted terms have an even smaller
ratio in this range. y_l uses the exact three-term recurrence. After root
isolation, setting j1(a)=j1(b)=0 uses an exact defining equality. All other
dependencies on the root intervals are retained by interval arithmetic.

The source computes q,d,p,t and checks all required complex divisions. The
finite matrix splits into two parity tridiagonal blocks. For each it computes
the interval LU pivots v_i and multipliers m_i by

    v_0=D_0,   m_i=L_i/v_(i-1),   v_i=D_i-m_i U_(i-1).

Every pivot is checked nonzero, proving nonsingularity of the exact matrix.
For a right side with sup coefficient l1 norm at most one, forward elimination
is bounded by Y_0=1 and Y_i=1+|m_i|_1 Y_(i-1). Back substitution is bounded by

    X_i=|1/v_i|_1 [Y_i+|U_i|_1 X_(i+1)],

with zero omitted final term. These are valid because the complex l1 norm
is submultiplicative. The stored bounds are all below 10^6; the largest
computed upper bound is less than 13. The deliberately weaker 10^6 bound
is sufficient for (SMALL). The final rational checks compute E128 from
integer double factorials and prove 10^5 E128<10^-100 exactly.

The assertions in the executable all passed. This is proof by explicit
integer computation of the finite inequalities stated here. It is not a
claim that an uninspected subprocess exit proves the rest of the argument;
the analytic reduction, all-tail bound, and reconstruction are separate lemmas.

# Theorem 6: an actual smooth solution of the full all-degree linear problem

## statement

At the exact degree-one seed and the prescribed plane-wave direction and
frequency, equations (M) have exactly one pair of coefficient sequences
(c_l,e_l), with e0=e1=0, satisfying (R). They define smooth outgoing fields
on r>=a and smooth real dimensionless wall heights H_a,H_b satisfying (T).
This is a solution of the full linearized two-wall problem in the forced
m=0,2 sector, not a finite-mode matching statement.

## proof

Let X be the Banach space of bounded sequences indexed by n>=2 with the
coefficient l1 sup norm. Let A denote (A), and let A0 be its finite principal
block on 2,...,129 direct summed with the identity on all higher indices.
Lemma 5 gives ||A0^-1||<10^6. Lemma 4 gives ||A-A0||<10^-100.
Set K=A0^-1(A-A0). Then ||K||<10^-94<1, so the series
sum_{m>=0}(-K)^m converges in operator norm. Multiplying its partial sums
by I+K leaves a remainder of norm at most ||K||^(m+1), which tends to zero.
Thus A^-1=(sum(-K)^m)A0^-1 exists and is bounded. This supplies the complete
Neumann-series argument here, without importing a result from a paper.

The right side F belongs to X by Lemma 4, so x=A^-1F exists uniquely as a
bounded sequence. Its own recurrence gives

    |x_n| <= |F_n|+||x||_infinity
       (|p_(n-2)|+|t_(n-2)|+|p_n|+|t_n|).

Both sequences on the right are rapidly decreasing. Therefore x is rapidly
decreasing: for each integer M, sum(1+n)^M|x_n| is finite. Lemma 3 now
recovers all of (M), including the equations at j=0,1 and both radii.
In formula (C), multiplication of |conjugate(c_j)| by |h_j(a)| cancels
the denominator's modulus. Polynomial factors times x, its parity tail S,
and the regular plane coefficient are all rapid. This proves (R).
Conversely (R) would give a bounded x solving (A), so uniqueness follows.

We also verify that the coefficient construction produces actual exterior
fields. Positivity of (HP) gives |h_l(r)|<=a|h_l(a)|/r for every r>=a.
Repeated radial differentiation, using the radial ODE or adjacent-degree
recursions and (HB), introduces at most polynomial factors in l on each
bounded radial interval. Angular derivatives of P_l and P_l^2 have polynomial
growth in l. Therefore (R) gives uniform convergence with every spatial
derivative down to r=a. The solutions satisfy Helmholtz termwise.
Their radiation condition is also genuine: for each fixed l it follows
from (H); dominated summation is valid because r|h_l(r)|<=a|h_l(a)| and
the corresponding derivative bound for r(h_l'-i h_l) is at most a polynomial
factor times |h_l(a)| on r>=a. For example use h_l'=l h_l/r-h_(l+1)
and apply the same positive-polynomial bound to each term. The fixed-l
Sommerfeld remainder tends to zero, so the summed remainder does too.
No incoming conjugate(h) term is present in the constructed scattered fields;
conjugate(h) appeared solely from conjugating the m=0 boundary equation.

At either sphere, W2=(1-t^2)psi_r(t) for a smooth function psi_r on [-1,1],
as follows directly from its P_l'' series. Equation (M) makes
W0=(1-t^2)conjugate(psi_r). Define

    h_r(t)=-W0(r,t)/(A_r rho),
    H_r=h_r exp(-i phi)+conjugate(h_r)exp(i phi).

Here h_r=-rho conjugate(psi_r)/A_r, so the apparent division at a pole
is removable in Cartesian angular coordinates: rho exp(±i phi) are smooth
coordinate functions on the sphere. H_r is smooth and real, and
-A_r q H_r=W0+W2 exp(2i phi). Taking W=W0+W2 exp(2i phi)-U0 gives (T).
In particular the polar degeneracy has not been ignored. Dimensionless
heights correspond to H_r/k in the original coordinates and fixed k,d.

## scope and first unsupported implication

This theorem supplies the previously missing all-degree linear arrow.
Its proof does not supply second or higher derivatives of real zero walls,
nor any nonzero-epsilon exact pair, nor continuation to epsilon=1.
The first nonlinear equations and their countertests are developed in the
companion `NONLINEAR.md`. The original alternatives remain unresolved.

# Reproducibility and source scope

From the current generation workspace run the permitted installed interpreter:

    & 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' results/relay001/continuation_016_all_mode/certify_linear.py
    & 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' results/relay001/continuation_016_all_mode/normalized_diagnostics.py 32

The first script is the exact interval/rational certificate. The second
is an exploratory 480-digit Decimal comparison, reproducing the predecessor's
low coefficients by the new recurrence. Its N32 result has e2 approximately
0.4734368352062741446+0.1171464738477140559i. That decimal is not an enclosure
used in the theorem. The raw finite residual in this diagnostic is nonzero.

The matching staged PROOF.md supplied the seed, (M),(REC),(R); their needed
equations were derived again above. The staged source and results were read
and are treated as historical author material. The theorem retrieval service
returned unrelated inverse-scattering theorems and a generic Neumann-series
statement; none is used as an imported theorem. DLMF 10.19 was consulted for
large-order background, but (HP),(HB),(JB) and every bound used here are proved
from explicit formulas. There is thus no external paper theorem used as a
black box in Theorem 6. The elementary geometric-series inverse proof is
included. The controller retains responsibility for independent verification.

```


# Complete accompanying file: block_02_certificate.json

```text
{
  "certificate_kind": "EXACT_INTEGER_INTERVAL_FINITE_BLOCK_PLUS_RATIONAL_TAIL",
  "source_sha256": "417fee98d818877f0c29f28317ec2c8a7371141d87c72cf4ff8c592fd870a5b1",
  "block": "02",
  "arithmetic_scale": "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
  "endpoint_interpretation": "each stored endpoint integer is divided by arithmetic_scale",
  "python": "3.12.14 (main, Aug 25 2026, 14:01:42) [MSC v.1944 64 bit (AMD64)]",
  "root_intervals": [
    [
      "449340945790906417530788092728032208221558387229004080289582396192695030000000000000000000000000000000000000000",
      "449340945790906417530788092728032208221558387229004080289582396192695040000000000000000000000000000000000000000"
    ],
    [
      "772525183693770716419506893306298662637815930461079118664932821672964500000000000000000000000000000000000000000",
      "772525183693770716419506893306298662637815930461079118664932821672964510000000000000000000000000000000000000000"
    ]
  ],
  "root_endpoint_function_intervals": [
    [
      [
        "6402443449220833959996122159981419537112",
        "6402443449220833959996122159981419538163"
      ],
      [
        "-37458608756183952991486904875424038251328",
        "-37458608756183952991486904875424038250298"
      ]
    ],
    [
      [
        "-1289163635082723307363767905641444430450",
        "-1289163635082723307363767905641444428045"
      ],
      [
        "75324148504585532144072906534568343844948",
        "75324148504585532144072906534568343847394"
      ]
    ]
  ],
  "all_d_0_through_131_certified_nonzero": true,
  "finite_head_degrees": [
    2,
    129
  ],
  "finite_inverse_norm_bound": "1000000 (complex l1 coefficient norm)",
  "sharper_inverse_bound_rational": "13",
  "computed_inverse_bound_numerator": "1290895963803409619158796325908867589164476620047623324326475672206560275204328465338342487524576939611858352622",
  "tail_operator_bound": "1e-100",
  "neumann_product_bound": "1e-94",
  "tail_exact_rational": [
    "794889263257962974796277498092801308291525640763748664903194643469338087775424965801409745320266996710649718116931109481559848982586784968419475084821084743272680947722675151641735826243378403750534655587182832000457137589153821622272",
    "3514585452841575965578719126610068618549265292574966641316004750110362768790613952744233512424024411717780616544156370509443814653452620333154914294028579501772865073101919559631976574152351323891282805435585522750476786279280066769180463127102042557822810216394057312743326360623977853818927585731874666848771980514850198899030789292632074371876000672207271562226517797609586622870859236610405943871027280343853435663168945545887297108218525823709971724715127017364679762323476097662933170795440673828125"
  ],
  "blocks": [
    {
      "parity": 0,
      "degrees": [
        2,
        4,
        6,
        8,
        10,
        12,
        14,
        16,
        18,
        20,
        22,
        24,
        26,
        28,
        30,
        32,
        34,
        36,
        38,
        40,
        42,
        44,
        46,
        48,
        50,
        52,
        54,
        56,
        58,
        60,
        62,
        64,
        66,
        68,
        70,
        72,
        74,
        76,
        78,
        80,
        82,
        84,
        86,
        88,
        90,
        92,
        94,
        96,
        98,
        100,
        102,
        104,
        106,
        108,
        110,
        112,
        114,
        116,
        118,
        120,
        122,
        124,
        126,
        128
      ],
      "pivots": [
        [
          [
            "-57667185478986515966572213730224928506090996161186453379729207723785351485227214902980840512556573473539512239",
            "-57667185478986515966572213730224928506090996161186453379729207723036432223882503147964733423786635903713473603"
          ],
          [
            "44432570744766753350222207148059299907597920940676089573024033088128151396944119111238904428497024025733617372",
            "44432570744766753350222207148059299907597920940676089573024033088441412059627264893595578480742615939598081592"
          ]
        ],
        [
          [
            "-42780094363947218406514750838194306063916132758164679310426639761140349738311745966684242727948504470000949986",
            "-42780094363947218406514750838194306063916132758164679310426639758439899240536622370899270413064115476554959897"
          ],
          [
            "299587224391236763987691887360950728701198808503070053774821152614415063938898014769451113005272395151066013263",
            "299587224391236763987691887360950728701198808503070053774821152617444899544343049544711895311676372521354376169"
          ]
        ],
        [
          [
            "347996039099525087389856472078610647008130956498410118469297943770338071862597682851503521738623202711310752371",
            "347996039099525087389856472078610647008130956498410118469297943774186650055461230816304594428112152359435351010"
          ],
          [
            "78267435710873942692439164971029380988254419186345475094041931534294061115182337015103486470698852268720150448",
            "78267435710873942692439164971029380988254419186345475094041931539039668545565500064291835681255847060647927099"
          ]
        ],
        [
          [
            "151178095046626091836059816438856702785590578077308415654178226146578623102061280902997568087538863954062835521",
            "151178095046626091836059816438856702785590578077308415654178226148339697899067853126712696254972068007949869102"
          ],
          [
            "-95004866699208167170441284863409104228300468797246223045152881929192831691001249716975620992635529141078064590",
            "-95004866699208167170441284863409104228300468797246223045152881925809090539847979489047072920126035538588662068"
          ]
        ],
        [
          [
            "102019708499789383476352661887123173056010036560994856236953924936665319965194004042348439357274709963188369330",
            "102019708499789383476352661887123173056010036560994856236953924936874008905500741016312187322617757998374890878"
          ],
          [
            "-13047989932798844259429686924720520899469743227915842058272241885206898919649803331209618400229462668826818713",
            "-13047989932798844259429686924720520899469743227915842058272241884223865102903935943273025276626031220964146917"
          ]
        ],
        [
          [
            "100017205736078892940355689119139316280929689460653272513271725379552062027613578574188687792678986842723553445",
            "100017205736078892940355689119139316280929689460653272513271725379554032469278249008030683321896039653503679505"
          ],
          [
            "-481787242823740078917016228135775025669813912226950798142926791363483810366000361994798241369594199896173014",
            "-481787242823740078917016228135775025669813912226950798142926791314014389193615619891544792115328729968140747"
          ]
        ],
        [
          [
            "100000007089323387712778735610165594731465129472887068560954179024538259604282084844996637179766152094856780280",
            "100000007089323387712778735610165594731465129472887068560954179024538261054216976548644786852978887691417368674"
          ],
          [
            "-6062461323905372182829411140897559306582278366855913695488169340639063650505107364555761786206380978942488",
            "-6062461323905372182829411140897559306582278366855913695488169339692660634146596260171618458297519187803246"
          ]
        ],
        [
          [
            "100000000000522827584812798843043246510566330582569131565853141762041292865285548919660468447619749335576666416",
            "100000000000522827584812798843043246510566330582569131565853141762041292865448327898263978183437531010696003963"
          ],
          [
            "-36912509904919663956540481355832440219633737663194387339117524739121551286402342554615088791093399307678",
            "-36912509904919663956540481355832440219633737663194387339117524731246111907619778429563167583555505783869"
          ]
        ],
        [
          [
            "100000000000000010572253668962743782676525359460577581634817665497651484656028629621790472268273265240987253059",
            "100000000000000010572253668962743782676525359460577581634817665497651484656028634078407198366952828248777097886"
          ],
          [
            "-125316188171685617857837297917177750408617729352849284498648856177449907549597138306809912614899637619",
            "-125316188171685617857837297917177750408617729352849284498648856143564135332034221927557673093453695309"
          ]
        ],
        [
          [
            "100000000000000000000072773728108834266469974688541912930863804315839072044941293597621927947821378438574596878",
            "100000000000000000000072773728108834266469974688541912930863804315839072044941293597660581232344064940991705818"
          ],
          [
            "-258438869651400757313074681045900994345140652944673214822974963944327439831835722560194878352420158",
            "-258438869651400757313074681045900994345140652944673214822974963860137482072380338045303666737632741"
          ]
        ],
        [
          [
            "100000000000000000000000000197084648890296092783524718772030705033120853249777204884649912044863845279227088952",
            "100000000000000000000000000197084648890296092783524718772030705033120853249777204884649912170531668562255242727"
          ],
          [
            "-344164090461149721161652895611453767909400061281473372082372716846311133711982642377841768211552",
            "-344164090461149721161652895611453767909400061281473372082372716716001408681798433545720855108459"
          ]
        ],
        [
          [
            "100000000000000000000000000000000233684363723449027587775158072288973004688334603176907465007639239445772404995",
            "100000000000000000000000000000000233684363723449027587775158072288973004688334603176907465007639412905063850657"
          ],
          [
            "-310084290676882175268746808480708396454342907623613456095593714401204014819464442833982476056",
            "-310084290676882175268746808480708396454342907623613456095593714268298235977451350716167307679"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000131834344267551085949436228255452540867173526729553775431216041037502785",
            "100000000000000000000000000000000000000131834344267551085949436228255452540867173526729553775431221743527360223"
          ],
          [
            "-196150387716238827378166726056426360813246112423052302598892960525924493878318354244961459",
            "-196150387716238827378166726056426360813246112423052302598892960432635470929967945800637623"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000037839285058763339473894501174036125194470014038875373053122397778",
            "100000000000000000000000000000000000000000000037839285058763339473894501174036125194470014038875426177782980815"
          ],
          [
            "-89793526169650112790905998581656338618402131257851894238359019040933895399927680233975",
            "-89793526169650112790905998581656338618402131257851894238359018994275158203917876254404"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000000005839827587001436101458399987807501183416515188576235488720",
            "100000000000000000000000000000000000000000000000000005839827587001436101458399987807501183416515678875015993302"
          ],
          [
            "-30509157218479772667139702529553591490963561912468602086835158250314118892183459660",
            "-30509157218479772667139702529553591490963561912468602086835158233204410764456567092"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000000000000000507726819247710914672714356756197206011632054287626",
            "100000000000000000000000000000000000000000000000000000000000507726819247710914672714356756197210503118844023110"
          ],
          [
            "-7860912673689372032288171442833133958280357851156475508170267824746808439936226",
            "-7860912673689372032288171442833133958280357851156475508170267812627824731564550"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000000000000000000000025878021322575745865164906058037206486235583",
            "100000000000000000000000000000000000000000000000000000000000000000025878021322575745865164906098935608733262089"
          ],
          [
            "-1564608895049464465316622671129268292335023589811264932887311804148233815860",
            "-1564608895049464465316622671129268292335023589811264932887270905084295048423"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000000000000000000000000000000800353695849302383229702172827832067",
            "100000000000000000000000000000000000000000000000000000000000000000000000000800353695849302383600281049432005948"
          ],
          [
            "-244469654258603836998552813905919034663719810514573364091461688569435904",
            "-244469654258603836998552813905919034663719810514573363720882811856390611"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000015480758295186680984442435403",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000015480758298530761583109474922"
          ],
          [
            "-30414703472871552065982146393622505842525335972788469636587031267681",
            "-30414703472871552065982146393622505842525335972785125555988364213979"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000191369607615844622922",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000221442823445186145646"
          ],
          [
            "-3050974709241272035796807973122313618486871928614634454357152712",
            "-3050974709241272035796807973122313618486871898541418625015629986"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001493965818374",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000269660380918640334512"
          ],
          [
            "-249554163618182391512554568144320973583027681205760280896485",
            "-249554163618182391512554568144320973582758020826335606380346"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000008220",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000002411968295617027755490"
          ],
          [
            "-16812988958969623905978608719004296455701392957318199186",
            "-16812988958969623905978608719004294043733097340290451916"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000021527444212908087958068"
          ],
          [
            "-941546207757155843867917457194912662767323879310250",
            "-941546207757155843867917457173385218554415791352180"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000191779726776020260704014"
          ],
          [
            "-44193270460292581996790713570990665734879578466",
            "-44193270460292581996790521791263889714618874451"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000001705707043625828318634401"
          ],
          [
            "-1751765930312001783344510792656345198828213",
            "-1751765930312001781638803749030516880193811"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000015148978936494823372082926"
          ],
          [
            "-59049369342608690689909393630238961114",
            "-59049369342593541710972898806866878187"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000134372931207935029386893460"
          ],
          [
            "-1703518968379035979681843744970452",
            "-1703518834006104771746814358076990"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000001190559913611333285757785719"
          ],
          [
            "-43324503381028476193345284059",
            "-42133943467417142907587498337"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000010537908423331651306137225705"
          ],
          [
            "-10537908423331651306137225704",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999998",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000093189424771284753711636071055"
          ],
          [
            "-93189424771284753711636071055",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999260290441937304961464974710140",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000823430877086597752359288084220"
          ],
          [
            "-823430877086597752359288084220",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999992729401958312114361600115499571",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000007270598041687885638399884500429"
          ],
          [
            "-7270598041687885638399884500429",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999935845745714476460320301451545177",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000064154254285523539679698548454823"
          ],
          [
            "-64154254285523539679698548454823",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999434256781366983447132026337062042",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000565743218633016552867973662937958"
          ],
          [
            "-565743218633016552867973662937958",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999995013739628065949969379802261554420",
            "100000000000000000000000000000000000000000000000000000000000000000000000000004986260371934050030620197738445580"
          ],
          [
            "-4986260371934050030620197738445580",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999956074903495815402369222197109368983",
            "100000000000000000000000000000000000000000000000000000000000000000000000000043925096504184597630777802890631017"
          ],
          [
            "-43925096504184597630777802890631017",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999613231706970289383223974504363915310",
            "100000000000000000000000000000000000000000000000000000000000000000000000000386768293029710616776025495636084690"
          ],
          [
            "-386768293029710616776025495636084690",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999996595874293027617150995750649282362411",
            "100000000000000000000000000000000000000000000000000000000000000000000000003404125706972382849004249350717637589"
          ],
          [
            "-3404125706972382849004249350717637589",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999970050373790419027236985780144463368783",
            "100000000000000000000000000000000000000000000000000000000000000000000000029949626209580972763014219855536631217"
          ],
          [
            "-29949626209580972763014219855536631217",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999736596628907378341902217171641926836655",
            "100000000000000000000000000000000000000000000000000000000000000000000000263403371092621658097782828358073163345"
          ],
          [
            "-263403371092621658097782828358073163345",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999997684167924103224595988803399572604874951",
            "100000000000000000000000000000000000000000000000000000000000000000000002315832075896775404011196600427395125049"
          ],
          [
            "-2315832075896775404011196600427395125049",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999979645559076592891546876421238239403749306",
            "100000000000000000000000000000000000000000000000000000000000000000000020354440923407108453123578761760596250694"
          ],
          [
            "-20354440923407108453123578761760596250694",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999821150708760159552776173026893265430909823",
            "100000000000000000000000000000000000000000000000000000000000000000000178849291239840447223826973106734569090177"
          ],
          [
            "-178849291239840447223826973106734569090177",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999998428914337639181105488986679415055276580716",
            "100000000000000000000000000000000000000000000000000000000000000000001571085662360818894511013320584944723419284"
          ],
          [
            "-1571085662360818894511013320584944723419284",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999986202354616393321759888152660529155526902080",
            "100000000000000000000000000000000000000000000000000000000000000000013797645383606678240111847339470844473097920"
          ],
          [
            "-13797645383606678240111847339470844473097920",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999878853816211828129315277619208419659036702212",
            "100000000000000000000000000000000000000000000000000000000000000000121146183788171870684722380791580340963297788"
          ],
          [
            "-121146183788171870684722380791580340963297788",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999998936541144739585963346611063076600640964907237",
            "100000000000000000000000000000000000000000000000000000000000000001063458855260414036653388936923399359035092763"
          ],
          [
            "-1063458855260414036653388936923399359035092763",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999990666515053026004613629014459172210555200669592",
            "100000000000000000000000000000000000000000000000000000000000000009333484946973995386370985540827789444799330408"
          ],
          [
            "-9333484946973995386370985540827789444799330408",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999918099859380051135989317888233650951845885465823",
            "100000000000000000000000000000000000000000000000000000000000000081900140619948864010682111766349048154114534177"
          ],
          [
            "-81900140619948864010682111766349048154114534177",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999281464578665366578973851808603630936831664511667",
            "100000000000000000000000000000000000000000000000000000000000000718535421334633421026148191396369063168335488333"
          ],
          [
            "-718535421334633421026148191396369063168335488333",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999993697119486051303346347685641571032493787639673178",
            "100000000000000000000000000000000000000000000000000000000000006302880513948696653652314358428967506212360326822"
          ],
          [
            "-6302880513948696653652314358428967506212360326822",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999944720819349181830423845920038103070348953127528049",
            "100000000000000000000000000000000000000000000000000000000000055279180650818169576154079961896929651046872471951"
          ],
          [
            "-55279180650818169576154079961896929651046872471951",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999515247902609705921885709530476104069983830083830361",
            "100000000000000000000000000000000000000000000000000000000000484752097390294078114290469523895930016169916169639"
          ],
          [
            "-484752097390294078114290469523895930016169916169639",
            "484752097390294078114290469523895930016169916169639"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999995749725104933976025579684659182238149350349909829221",
            "100000000000000000000000000000000000000000000000000000000004250274895066023974420315340817761850649650090170779"
          ],
          [
            "-4250274895066023974420315340817761850649650090170779",
            "4250274895066023974420315340817761850649650090170779"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999962738790927564354471082038207294575032433090181128194",
            "100000000000000000000000000000000000000000000000000000000037261209072435645528917961792705424967566909818871806"
          ],
          [
            "-37261209072435645528917961792705424967566909818871806",
            "37261209072435645528917961792705424967566909818871806"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999673380133182593549196698812524094348582264978734967002",
            "100000000000000000000000000000000000000000000000000000000326619866817406450803301187475905651417735021265032998"
          ],
          [
            "-326619866817406450803301187475905651417735021265032998",
            "326619866817406450803301187475905651417735021265032998"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999997137293064827052318673389160291061961669023603454529895",
            "100000000000000000000000000000000000000000000000000000002862706935172947681326610839708938038330976396545470105"
          ],
          [
            "-2862706935172947681326610839708938038330976396545470105",
            "2862706935172947681326610839708938038330976396545470105"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999974912203148277500108207494469849294542506280575308906512",
            "100000000000000000000000000000000000000000000000000000025087796851722499891792505530150705457493719424691093488"
          ],
          [
            "-25087796851722499891792505530150705457493719424691093488",
            "25087796851722499891792505530150705457493719424691093488"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999780162378545222645772259035334312230983425182064542108011",
            "100000000000000000000000000000000000000000000000000000219837621454777354227740964665687769016574817935457891989"
          ],
          [
            "-219837621454777354227740964665687769016574817935457891989",
            "219837621454777354227740964665687769016574817935457891989"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999998073816259036090185445704672088721992946269869848486375063",
            "100000000000000000000000000000000000000000000000000001926183740963909814554295327911278007053730130151513624937"
          ],
          [
            "-1926183740963909814554295327911278007053730130151513624937",
            "1926183740963909814554295327911278007053730130151513624937"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999983124688349764401832539118302071729200266104897389525936401",
            "100000000000000000000000000000000000000000000000000016875311650235598167460881697928270799733895102610474063599"
          ],
          [
            "-16875311650235598167460881697928270799733895102610474063599",
            "16875311650235598167460881697928270799733895102610474063599"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999852168722272259771993458047603443598625539906481296169125440",
            "100000000000000000000000000000000000000000000000000147831277727740228006541952396556401374460093518703830874560"
          ],
          [
            "-147831277727740228006541952396556401374460093518703830874560",
            "147831277727740228006541952396556401374460093518703830874560"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999998705079184650217098765925168910151037015391896938172288678554",
            "100000000000000000000000000000000000000000000000001294920815349782901234074831089848962984608103061827711321446"
          ],
          [
            "-1294920815349782901234074831089848962984608103061827711321446",
            "1294920815349782901234074831089848962984608103061827711321446"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999988658141137561564630146724902538813917526380114050910450206702",
            "100000000000000000000000000000000000000000000000011341858862438435369853275097461186082473619885949089549793298"
          ],
          [
            "-11341858862438435369853275097461186082473619885949089549793298",
            "11341858862438435369853275097461186082473619885949089549793298"
          ]
        ]
      ],
      "multipliers": [
        [
          [
            "0",
            "0"
          ],
          [
            "0",
            "0"
          ]
        ],
        [
          [
            "-15305686611221181537310697730133036752151627512674637598111567311905177305023982360403240259840048882835443729",
            "-15305686611221181537310697730133036752151627512674637598111567311363603250197734347076053507960737945195315755"
          ],
          [
            "2618601693474603671987540840850263712356269897437987127275688624708257092272016296759827245541013729845930246",
            "2618601693474603671987540840850263712356269897437987127275688624982430106970386929475842209177170508826248901"
          ]
        ],
        [
          [
            "-32444541718998595233502341475281077986722962619252601387235357487689452492890462240734094519497294835992272619",
            "-32444541718998595233502341475281077986722962619252601387235357486350420940176612159770793196831865208627339884"
          ],
          [
            "20385067313607786783646329344101957126573081432769254036493437619804480999486994983004093431905528389448548499",
            "20385067313607786783646329344101957126573081432769254036493437620795045690672086557376840852992684246058582514"
          ]
        ],
        [
          [
            "-59226611591796575490537392588447478202016814032003817060380373979922547616801494782938187933483342386715546276",
            "-59226611591796575490537392588447478202016814032003817060380373977229022063660394044230208933222449467863913849"
          ],
          [
            "30925986316645301109013870440624028206541432073439058081861257044640163921351562860355167126579560185536731157",
            "30925986316645301109013870440624028206541432073439058081861257046724672935649422381046636105413218651713078806"
          ]
        ],
        [
          [
            "-46725370622036438322468863986070631121699938829720535938443404319696366828291561221871710560241188781898004452",
            "-46725370622036438322468863986070631121699938829720535938443404315789162426829372646486021470053767702139813996"
          ],
          [
            "37986880864460229444226165491861584303397066498931940479814091169967689455475202908178672091565340826896793518",
            "37986880864460229444226165491861584303397066498931940479814091173518310376650880718351003099349090744654043285"
          ]
        ],
        [
          [
            "-1771941968028837501943139414520320483777831092697151204934989618034124293836691231894279078881764732766343222",
            "-1771941968028837501943139414520320483777831092697151204934989617809891106741282580320856338317166584160343384"
          ],
          [
            "11366219980338350811650222863375516937960999165234826151166954392920870724310822973424045768818557156652263005",
            "11366219980338350811650222863375516937960999165234826151166954393720436933923667716705100150259017974908106753"
          ]
        ],
        [
          [
            "-2001540925517717249693256225253370692107354802080627605253156679908481609229577488496439763687553537607029",
            "-2001540925517717249693256225253370692107354802080627605253156679508772193483424382878111635402388611229004"
          ],
          [
            "363654333250625179547908343994046234016940160117189685536675159812265928214803339512357558571269557185057864",
            "363654333250625179547908343994046234016940160117189685536675159853916111672503651569454120335035402481761484"
          ]
        ],
        [
          [
            "-299787067480495013758208341881795478762193400425167002703827646130399649623407928427943488125241450149",
            "-299787067480495013758208341881795478762193400425167002703827646038843431411150446139047729374390851636"
          ],
          [
            "4429975318620891755175337079821536858081518368755846099474496554050053137676990843582342812295760446350177",
            "4429975318620891755175337079821536858081518368755846099474496554809460458171453511681479396412433649992369"
          ]
        ],
        [
          [
            "-10856877799760348563696992481772358846626282144092634020403246913304062095811535523214992861785468",
            "-10856877799760348563696992481772358846626282144092634020403246908782634492562293364549226607389657"
          ],
          [
            "26749519263794002403793265671167631136080424464684622243557269118374465015352577558466395409982815342309",
            "26749519263794002403793265671167631136080424464684622243557269124507126565880106224370549803363412637698"
          ]
        ],
        [
          [
            "-123454819536947618681658143193836606385581987893015131348481251246860408682038679922620519522",
            "-123454819536947618681658143193836606385581987893015131348481251181770916589156925791543319543"
          ],
          [
            "90599300983651079774356760460978058746736836415607378159253553785689983245768658728343224650717853193",
            "90599300983651079774356760460978058746736836415607378159253553811614779951841519258302495856514828905"
          ]
        ],
        [
          [
            "-520432426155768646262333915252586476122796274768521698404123435074619052618796503553744",
            "-520432426155768646262333915252586476122796274768521698404123434744149162806619512321628"
          ],
          [
            "186811403304222149246488190882773861400339039237709398790612970621722247865324471301500262200286339",
            "186811403304222149246488190882773861400339039237709398790612970685413184740571108129343219949240995"
          ]
        ],
        [
          [
            "-917204499568901444500780705160182195080872429815641006569594500588518681714609223",
            "-917204499568901444500780705160182195080872429815641006569594499911455523851225578"
          ],
          [
            "248964697796823031974974212644495286560458442831391082672538275968313105816477260782275750219487",
            "248964697796823031974974212644495286560458442831391082672538276066162429101190430770222109829538"
          ]
        ],
        [
          [
            "-741105233049197167927906036601124387212531663145626091918693716324832659957",
            "-741105233049197167927906036601124387212531663145626091918693715157817175701"
          ],
          [
            "224567191865780506052532579524926394986306171288578817351913986448065224598962547380846038995",
            "224567191865780506052532579524926394986306171288578817351913986547358006146659215295634370543"
          ]
        ],
        [
          [
            "-295491766302173085369698781175846008358009104234519904225685665702554",
            "-295491766302173085369698781175846008358009104234519904220530777614941"
          ],
          [
            "142236675528897129188535548905272878042816255763904046232999030244514221668238046784224314",
            "142236675528897129188535548905272878042816255763904046232999030313963739139572170042990516"
          ]
        ],
        [
          [
            "-61748144859804737257150572101283287701534602199541467881890198",
            "-61748144859804737257150572101283287701534602199493498109120528"
          ],
          [
            "65197942786806417063281785715472775531963452084724251554377634086559622369662344454879",
            "65197942786806417063281785715472775531963452084724251554377634121208551792020580835955"
          ]
        ],
        [
          [
            "-7112004372669797068714242280821395770134062222248459752",
            "-7112004372669797068714242280821395770133619893240724836"
          ],
          [
            "22180501627492357244223349686333073128124414038567806037809591212791074905109465584",
            "22180501627492357244223349686333073128124414038567806037809591225474347817188912973"
          ]
        ],
        [
          [
            "-471245422949798014019873095637443489863474467212",
            "-471245422949798014019873095637439440705692466640"
          ],
          [
            "5721905553233191762713212839849638881951486180933990516187289607156561962962563",
            "5721905553233191762713212839849638881951486180933990516187289617576707695278461"
          ]
        ],
        [
          [
            "-18638617553856710412900989618085803484193",
            "-18638617553856710412900952768841338458256"
          ],
          [
            "1140169872646662392249607998327504282498172840185333519450244970365269889558",
            "1140169872646662392249607998327504282498172840185333519450281820099198136110"
          ]
        ],
        [
          [
            "-454417910427055960563651432631931",
            "-454417910427055626834019293483984"
          ],
          [
            "178341755629898890220353906982594994500958882234318318673666884324438282",
            "178341755629898890220353906982594994500958882234318319007396516544069614"
          ]
        ],
        [
          [
            "-7025184735979013782962899",
            "-7025181725628047255071323"
          ],
          [
            "22209810092910633411857122239139894012913084940805797152927247352005",
            "22209810092910633411857122239139894012913084940808807503893775254061"
          ]
        ],
        [
          [
            "-27130901374794359081",
            "-68036511980727929"
          ],
          [
            "2229992656925284986807430200893284281146550780842402647871170510",
            "2229992656925284986807430200893284281146550807905267510684801664"
          ]
        ],
        [
          [
            "-242597514562316470970",
            "-455585980"
          ],
          [
            "182559960128959152298662407406800105533282411253145697164237",
            "182559960128959152298662407406800105533525008767707558049227"
          ]
        ],
        [
          [
            "-2169370781055166862285",
            "-1"
          ],
          [
            "12309372420969167721802470615883869947512445751612279610",
            "12309372420969167721802470615883872116883226806779141894"
          ]
        ],
        [
          [
            "-19358073431852921095789",
            "0"
          ],
          [
            "689857399859881126705651761533227114176058680251989",
            "689857399859881126705651761552585187607911601347781"
          ]
        ],
        [
          [
            "-172421653344167339608230",
            "0"
          ],
          [
            "32402530107515545727720872619534875569676125503",
            "32402530107515545727721045041188219737015733735"
          ]
        ],
        [
          [
            "-1533285390281660979026176",
            "0"
          ],
          [
            "1285239775335248520345391639459697752307747",
            "1285239775335248521878677029741358731333925"
          ]
        ],
        [
          [
            "-13615693546213162393056755",
            "0"
          ],
          [
            "43350142788103619756511086430203906737",
            "43350142788117235450057299592596963494"
          ]
        ],
        [
          [
            "-120757237661721866993836710",
            "0"
          ],
          [
            "1251332746672786425265194596864407",
            "1251332867430024086987061590701120"
          ]
        ],
        [
          [
            "-1069802675949611418763949014",
            "0"
          ],
          [
            "31024277602538731144154521297",
            "32094080278488342562918470314"
          ]
        ],
        [
          [
            "-9468105747382039887373276696",
            "2"
          ],
          [
            "-2",
            "9468105747382039887373276696"
          ]
        ],
        [
          [
            "-83721319023902713824262794363",
            "2"
          ],
          [
            "-2",
            "83721319023902713824262794363"
          ]
        ],
        [
          [
            "-739709558062695038535025289861",
            "739709558062695038535025289861"
          ],
          [
            "-2",
            "739709558062695038535025289861"
          ]
        ],
        [
          [
            "-6530888483625190599864859210572",
            "6530888483625190599864859210572"
          ],
          [
            "-2",
            "6530888483625190599864859210572"
          ]
        ],
        [
          [
            "-57623365801898349079833689244255",
            "57623365801898349079833689244255"
          ],
          [
            "-2",
            "57623365801898349079833689244255"
          ]
        ],
        [
          [
            "-508119852831118203788139973693707",
            "508119852831118203788139973693707"
          ],
          [
            "-2",
            "508119852831118203788139973693707"
          ]
        ],
        [
          [
            "-4478140519102931826832057764751877",
            "4478140519102931826832057764751877"
          ],
          [
            "-2",
            "4478140519102931826832057764751877"
          ]
        ],
        [
          [
            "-39446955985081665803945745125879144",
            "39446955985081665803945745125879144"
          ],
          [
            "-2",
            "39446955985081665803945745125879144"
          ]
        ],
        [
          [
            "-347321337044628950972079750510205550",
            "347321337044628950972079750510205550"
          ],
          [
            "-2",
            "347321337044628950972079750510205550"
          ]
        ],
        [
          [
            "-3056804369927753898032169600207432043",
            "3056804369927753898032169600207432043"
          ],
          [
            "-2",
            "3056804369927753898032169600207432043"
          ]
        ],
        [
          [
            "-26892821839653218864982050255329199178",
            "26892821839653218864982050255329199178"
          ],
          [
            "-2",
            "26892821839653218864982050255329199178"
          ]
        ],
        [
          [
            "-236510549252968439232800778102743964171",
            "236510549252968439232800778102743964171"
          ],
          [
            "-2",
            "236510549252968439232800778102743964171"
          ]
        ],
        [
          [
            "-2079321526643806964778395822324651160882",
            "2079321526643806964778395822324651160882"
          ],
          [
            "-2",
            "2079321526643806964778395822324651160882"
          ]
        ],
        [
          [
            "-18275119396763301488345182939435945089816",
            "18275119396763301488345182939435945089816"
          ],
          [
            "-2",
            "18275119396763301488345182939435945089816"
          ]
        ],
        [
          [
            "-160574171843077145735481790167298624000365",
            "160574171843077145735481790167298624000365"
          ],
          [
            "-2",
            "160574171843077145735481790167298624000365"
          ]
        ],
        [
          [
            "-1410511490517741748775531530417646099418923",
            "1410511490517741748775531530417646099418923"
          ],
          [
            "-2",
            "1410511490517741748775531530417646099418923"
          ]
        ],
        [
          [
            "-12387133893088936491336315809053198373679001",
            "12387133893088936491336315809053198373679001"
          ],
          [
            "-2",
            "12387133893088936491336315809053198373679001"
          ]
        ],
        [
          [
            "-108759049895082934193386064982527142589618791",
            "108759049895082934193386064982527142589618791"
          ],
          [
            "-2",
            "108759049895082934193386064982527142589618791"
          ]
        ],
        [
          [
            "-954699805365331102460002871940872216445473976",
            "954699805365331102460002871940872216445473976"
          ],
          [
            "-2",
            "954699805365331102460002871940872216445473976"
          ]
        ],
        [
          [
            "-8378785141608664283910982668886917228353856436",
            "8378785141608664283910982668886917228353856436"
          ],
          [
            "-2",
            "8378785141608664283910982668886917228353856436"
          ]
        ],
        [
          [
            "-73521355478340199726771129097462130925760677745",
            "73521355478340199726771129097462130925760677745"
          ],
          [
            "-2",
            "73521355478340199726771129097462130925760677745"
          ]
        ],
        [
          [
            "-645014065856293221299377062298906932242574810592",
            "645014065856293221299377062298906932242574810592"
          ],
          [
            "-2",
            "645014065856293221299377062298906932242574810592"
          ]
        ],
        [
          [
            "-5657866448092403432352937296130060573969785516234",
            "5657866448092403432352937296130060573969785516234"
          ],
          [
            "-2",
            "5657866448092403432352937296130060573969785516234"
          ]
        ],
        [
          [
            "-49621314202725766143801142665766869077077086955721",
            "49621314202725766143801142665766869077077086955721"
          ],
          [
            "-2",
            "49621314202725766143801142665766869077077086955721"
          ]
        ],
        [
          [
            "-435130783187568311970489326858129060939092829213922",
            "435130783187568311970489326858129060939092829213922"
          ],
          [
            "-435130783187568311970489326858129060939092829213922",
            "435130783187568311970489326858129060939092829213922"
          ]
        ],
        [
          [
            "-3815144111878455662449826013959632789710557260956861",
            "3815144111878455662449826013959632789710557260956861"
          ],
          [
            "-3815144111878455662449826013959632789710557260956861",
            "3815144111878455662449826013959632789710557260956861"
          ]
        ],
        [
          [
            "-33446064960557189866468135778745792177856352557914949",
            "33446064960557189866468135778745792177856352557914949"
          ],
          [
            "-33446064960557189866468135778745792177856352557914949",
            "33446064960557189866468135778745792177856352557914949"
          ]
        ],
        [
          [
            "-293173801856849260936833051697159859239878668707118053",
            "293173801856849260936833051697159859239878668707118053"
          ],
          [
            "-293173801856849260936833051697159859239878668707118053",
            "293173801856849260936833051697159859239878668707118053"
          ]
        ],
        [
          [
            "-2569533133316098420389777788011778179091097727838352056",
            "2569533133316098420389777788011778179091097727838352056"
          ],
          [
            "-2569533133316098420389777788011778179091097727838352056",
            "2569533133316098420389777788011778179091097727838352056"
          ]
        ],
        [
          [
            "-22518263718406401471402727742138927278402621696852741457",
            "22518263718406401471402727742138927278402621696852741457"
          ],
          [
            "-22518263718406401471402727742138927278402621696852741457",
            "22518263718406401471402727742138927278402621696852741457"
          ]
        ],
        [
          [
            "-197319357736370952756338236923548841738172196238605152280",
            "197319357736370952756338236923548841738172196238605152280"
          ],
          [
            "-197319357736370952756338236923548841738172196238605152280",
            "197319357736370952756338236923548841738172196238605152280"
          ]
        ],
        [
          [
            "-1728864383227538861797957090987729165315557933912908606820",
            "1728864383227538861797957090987729165315557933912908606820"
          ],
          [
            "-1728864383227538861797957090987729165315557933912908606820",
            "1728864383227538861797957090987729165315557933912908606820"
          ]
        ],
        [
          [
            "-15146447267008059305662924606940541634418337168697575754249",
            "15146447267008059305662924606940541634418337168697575754249"
          ],
          [
            "-15146447267008059305662924606940541634418337168697575754249",
            "15146447267008059305662924606940541634418337168697575754249"
          ]
        ],
        [
          [
            "-132684830460732168700879027789615859740041756350007045354779",
            "132684830460732168700879027789615859740041756350007045354779"
          ],
          [
            "-132684830460732168700879027789615859740041756350007045354779",
            "132684830460732168700879027789615859740041756350007045354779"
          ]
        ],
        [
          [
            "-1162235984889050732533195803300233103244566346711881298602872",
            "1162235984889050732533195803300233103244566346711881298602872"
          ],
          [
            "-1162235984889050732533195803300233103244566346711881298602872",
            "1162235984889050732533195803300233103244566346711881298602872"
          ]
        ]
      ],
      "inverse_row_bound_numerators": [
        "1290895963803409619158796325908867589164476620047623324326475672206560275204328465338342487524576939611858352622",
        "126010808415969775376217978950173434205552286875083824740676750450800634004476422552833775477234810542967460547",
        "83268677635722340957702437951772721505241181091554068790027718105670950916814049403789107935683547888301235610",
        "200710183773271012183831502946211222031226237051499406795766075733521483128928458014095115537920027312416003296",
        "335943124487392455832948539960447550840057402141536832992114159092674600392238607758269272562463958033987249648",
        "141203431927313446881517358337548084931900900636229935574255804157937880321872235305958090857606042574613103078",
        "100520034054993726765914116980561477352413710388971477386073478410933253918627130350646967219784922112692778355",
        "100004489992296765808882929009449092003494118955225114297669888924419744817724734317331524499622229904620996174",
        "100000026876109127439772275119250455305204009625328530261510596363039661047628426512086757964728129051385543817",
        "100000000090857859412277196027289436261343792909788597507427481057193229280363134192951559345067948717587800622",
        "100000000000187155653081552858222655483860231355621843989744706572809929601125410064783495428535077489105795791",
        "100000000000000249274836001678113679904578677459575996838673960220555236091881313344612910914667006370161875016",
        "100000000000000000224763366849080687558050557832711738823308394079508051607068012157576410026815215206931086533",
        "100000000000000000000142326477383722370608454367424422384776980553378289520217812975573043470335105445412325959",
        "100000000000000000000000065228454083032017292221992141481186100666617474428608178218443082397331209631559855773",
        "100000000000000000000000000022188362964605069019057725393134579600813817503045954722328205618555534620213970511",
        "100000000000000000000000000000005723470228256139855883476241989293736972218586665631680110608132340517402064346",
        "100000000000000000000000000000000001140414350505814376047525205266499614099311622681718462240033124706703940772",
        "100000000000000000000000000000000000000178372171154353814088406938118366391269684169614387071373238394894805155",
        "100000000000000000000000000000000000000000022212861134614078173116158261005177064092056253209882937971127153617",
        "100000000000000000000000000000000000000000000002230242215592519707199398939637566705240559209070573042243407784",
        "100000000000000000000000000000000000000000000000000182576773369606929819843103177784805477132121915382739019240",
        "100000000000000000000000000000000000000000000000000000012310313978967665230423374802410778614236865944698235494",
        "100000000000000000000000000000000000000000000000000000000000689901593596867574264401814115549394740673469828574",
        "100000000000000000000000000000000000000000000000000000000000000032404281889145084283999256205920221776493828381",
        "100000000000000000000000000000000000000000000000000000000000000000001285298825156777261816336704819417868730234",
        "100000000000000000000000000000000000000000000000000000000000000000000000043351846318584783450992985125542534622",
        "100000000000000000000000000000000000000000000000000000000000000000000000000001251379642855908287741245215505637",
        "100000000000000000000000000000000000000000000000000000000000000000000000000000000073175911295865336368703424131",
        "100000000000000000000000000000000000000000000000000000000000000000000000000000000372757699085139014846544284232",
        "100000000000000000000000000000000000000000000000000000000000000000000000000000004773142624471781086507202916608",
        "100000000000000000000000000000000000000000000000000000000000000000000000000000043623588250127313830399307002582",
        "100000000000000000000000000000000000000000000000000000000000000000000000000000384925525713141238078191290728946",
        "100000000000000000000000000000000000000000000000000000000000000000000000000003394459311798099317207841977627756",
        "100000000000000000000000000000000000000000000000000000000000000000000000000029917562231604300183721186430673488",
        "100000000000000000000000000000000000000000000000000000000000000000000000000263550579025107585784666817343786110",
        "100000000000000000000000000000000000000000000000000000000000000000000000002320609758178263700656152973816508148",
        "100000000000000000000000000000000000000000000000000000000000000000000000020424754241834297094025496104305825542",
        "100000000000000000000000000000000000000000000000000000000000000000000000179697757257485836578085319133219787310",
        "100000000000000000000000000000000000000000000000000000000000000000000001580420226555729948586696970148438980078",
        "100000000000000000000000000000000000000000000000000000000000000000000013894992455380652424067179602564370750302",
        "100000000000000000000000000000000000000000000000000000000000000000000122126645540442650718741472570563577504172",
        "100000000000000000000000000000000000000000000000000000000000000000001073095747439042683342961838640407414541070",
        "100000000000000000000000000000000000000000000000000000000000000000009426513974164913367066079923509668340515712",
        "100000000000000000000000000000000000000000000000000000000000000000082785872301640069440671084036825066838587528",
        "100000000000000000000000000000000000000000000000000000000000000000726877102729031224108334284749482045779786736",
        "100000000000000000000000000000000000000000000000000000000000000006380753131562484219920333621540396154210556586",
        "100000000000000000000000000000000000000000000000000000000000000056000909681843972318225913244966736668795982456",
        "100000000000000000000000000000000000000000000000000000000000000491400843719693184064092670598094288924687205070",
        "100000000000000000000000000000000000000000000000000000000000004311212528007800526156889148378214379010012930006",
        "100000000000000000000000000000000000000000000000000000000000037817283083692179921913886150573805037274161960940",
        "100000000000000000000000000000000000000000000000000000000000331675083904909017456924479771381577906281234831714",
        "100000000000000000000000000000000000000000000000000000000002908512584341764468685742817143375580097019497017842",
        "100000000000000000000000000000000000000000000000000000000025501649370396143846521892044906571103897900541024682",
        "100000000000000000000000000000000000000000000000000000000223567254434613873173507770756232549805401458913230844",
        "100000000000000000000000000000000000000000000000000000001959719200904438704819807124855433908506410127590197996",
        "100000000000000000000000000000000000000000000000000000017176241611037686087959665038253628229985858379272820645",
        "100000000000000000000000000000000000000000000000000000150526781110334999350755033180904232744962316548146561629",
        "100000000000000000000000000000000000000000000000000001319025728728664125366445787994126614099448907612747405305",
        "100000000000000000000000000000000000000000000000000011557102445783458887325771967467668042322380780909085846360",
        "100000000000000000000000000000000000000000000000000101251869901413589004765290187569624798403370615663158800518",
        "100000000000000000000000000000000000000000000000000886987666366441368039251714379338408246760561112247112182029",
        "100000000000000000000000000000000000000000000000007769524892098697407404448986539093777907648618372344089510409",
        "100000000000000000000000000000000000000000000000047691907419531842944479491996445210536383612237231472539139198"
      ]
    },
    {
      "parity": 1,
      "degrees": [
        3,
        5,
        7,
        9,
        11,
        13,
        15,
        17,
        19,
        21,
        23,
        25,
        27,
        29,
        31,
        33,
        35,
        37,
        39,
        41,
        43,
        45,
        47,
        49,
        51,
        53,
        55,
        57,
        59,
        61,
        63,
        65,
        67,
        69,
        71,
        73,
        75,
        77,
        79,
        81,
        83,
        85,
        87,
        89,
        91,
        93,
        95,
        97,
        99,
        101,
        103,
        105,
        107,
        109,
        111,
        113,
        115,
        117,
        119,
        121,
        123,
        125,
        127,
        129
      ],
      "pivots": [
        [
          [
            "-139868166500061591610994319190019641392683212854702683183576823689653710063761454817838469211817076256862956491",
            "-139868166500061591610994319190019641392683212854702683183576823689068850280916835728802810446865928419569399206"
          ],
          [
            "161213980353201982862437302401516931005641899431022145688454357997010317860827398120267999132500247885265549443",
            "161213980353201982862437302401516931005641899431022145688454357997504191011454088445739596334744937726377078639"
          ]
        ],
        [
          [
            "195272064259136792303699169742714913371236291913641733714680878258790528770321680726148577263047442067731227483",
            "195272064259136792303699169742714913371236291913641733714680878260357456823871952152250337890576230468198154697"
          ],
          [
            "312891903684791937460088738329077267973356648402394081294258546940869156735442609032575649321628247313276535187",
            "312891903684791937460088738329077267973356648402394081294258546943097700922377774862305651726154386115582812589"
          ]
        ],
        [
          [
            "261908327934890448179156876610901657124589280673815892837920393203684372507240388516893975865481235248574966328",
            "261908327934890448179156876610901657124589280673815892837920393206292653324442707997659833520507855001020142643"
          ],
          [
            "-96712357628002994870031377377466037492859618107749720175977368797221239454834117206094346201918526419659661146",
            "-96712357628002994870031377377466037492859618107749720175977368793841802147326164470863037797639974941773088973"
          ]
        ],
        [
          [
            "110504837765692944309348283031252607830418575649458474221561699233241013855149008687924698940386541754448460439",
            "110504837765692944309348283031252607830418575649458474221561699233942265358593680617654084198877243054117935030"
          ],
          [
            "-43173178401752587433782326944385935912510371164977509216694212191299809729195517636360283832305250899492797106",
            "-43173178401752587433782326944385935912510371164977509216694212189013734460319203634331506176006205973502451750"
          ]
        ],
        [
          [
            "100301388137438172496349321443532804222129324726095818946719912846502759259324603934760591875989816856579876616",
            "100301388137438172496349321443532804222129324726095818946719912846532913556160005597185170913776938251552053815"
          ],
          [
            "-2941314021450712580157619563927171449007412292539453016149703146962583849698932313602855141992248738966447085",
            "-2941314021450712580157619563927171449007412292539453016149703146708753082808929151004336389031423599411326427"
          ]
        ],
        [
          [
            "100000453699418182366722108666943837707905636945709396307952764289069696980325494732797621652771880332101059633",
            "100000453699418182366722108666943837707905636945709396307952764289069767191786263860465199077033123252014869561"
          ],
          [
            "-59989434492159387910564062878873024335570264348775133717473683063763349548643760144384881842143907764689712",
            "-59989434492159387910564062878873024335570264348775133717473683056070999365025329092240399253759421359586246"
          ]
        ],
        [
          [
            "100000000072890218224094976777779973745492917242087111402737025601596523197589187549891153480717979532248340810",
            "100000000072890218224094976777779973745492917242087111402737025601596523216336504727529292088435200730765937825"
          ],
          [
            "-512375563421244428085939480836090985303090653484405421867867347959613683974179942343556689917430898298700",
            "-512375563421244428085939480836090985303090653484405421867867347865014824575826021148276429865218652865213"
          ]
        ],
        [
          [
            "100000000000002720317487406789832276487108269048795157835740821178630624420400472829089999031616337710708799047",
            "100000000000002720317487406789832276487108269048795157835740821178630624420401469290842668859174463292559247475"
          ],
          [
            "-2299572990263357166285209139729049617887292856700726714502507039753536275198791333166442616837059977716",
            "-2299572990263357166285209139729049617887292856700726714502507039197004552533871132338758541436437621238"
          ]
        ],
        [
          [
            "100000000000000000031416071124283419654862398512933926119727975616499307210694015670215489846381631565767320465",
            "100000000000000000031416071124283419654862398512933926119727975616499307210694015685188494906441682387196026812"
          ],
          [
            "-6031176379285227869146987944699508088058175467752481617556061059024933055915061324380091567144375471",
            "-6031176379285227869146987944699508088058175467752481617556061057225489178538934377941616369062872604"
          ]
        ],
        [
          [
            "100000000000000000000000133585632319635899714201886572256878870880695852091328730865227885237879061371293718226",
            "100000000000000000000000133585632319635899714201886572256878870880695852091328730865227963370486817578408917595"
          ],
          [
            "-9929391174341661703869579632180121105303248546814356870196230087441156145742104114274171828533871",
            "-9929391174341661703869579632180121105303248546814356870196230083940659422732024174012993915922816"
          ]
        ],
        [
          [
            "100000000000000000000000000000236606500186225778917325638055180418758668165738581867829681339439469821710895730",
            "100000000000000000000000000000236606500186225778917325638055180418758668165738581867829681339602547126980864967"
          ],
          [
            "-10820530099626257106197193849474414322923306733148684802008406835085316628775380740340014017277",
            "-10820530099626257106197193849474414322923306733148684802008406830713919187165682378111838592326"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000191732464105489591235685721311520389149152850092680769160201794679934438139",
            "100000000000000000000000000000000000191732464105489591235685721311520389149152850092680769160201796691317495636"
          ],
          [
            "-8134949559542808383416540694880546621975430745280762390795712850373336103769675721029199657",
            "-8134949559542808383416540694880546621975430745280762390795712846692427094046664318022238646"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000076571687777574660983166472008173117280626432587901503000566803044757",
            "100000000000000000000000000000000000000000076571687777574660983166472008173117280626432587901503017994865999452"
          ],
          [
            "-4362580943727341850526099220562109748629514583867672588779079448702318228630324487130391",
            "-4362580943727341850526099220562109748629514583867672588779079446529859093498297039840168"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000016014444816416610170439287686607874181738248327560710780816237",
            "100000000000000000000000000000000000000000000000016014444816416610170439287686607874181738248327722269092579105"
          ],
          [
            "-1715554229066918989751508573570961573025225223712320801667781566782436243556791835349",
            "-1715554229066918989751508573570961573025225223712320801667781565855081526309449708168"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000000000001845129075512744900606121437737244329882798150074291832",
            "100000000000000000000000000000000000000000000000000000001845129075512744900606121437737244329884283356492556252"
          ],
          [
            "-506337885788499417810085475410934245059042903961550604552109173156033227628574442",
            "-506337885788499417810085475410934245059042903961550604552109172861089645261226248"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000000000000000000122260762039941204294550708090647760929872772102",
            "100000000000000000000000000000000000000000000000000000000000000122260762039941204294550708090661323515022044037"
          ],
          [
            "-114417933480095883700577706787796059465177075760559581868005384573105092063822",
            "-114417933480095883700577706787796059465177075760559581868005370963479777235177"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000000000000000000000000004834666437607139444175331673892150456187",
            "100000000000000000000000000000000000000000000000000000000000000000000004834666437607139444175454852810334936681"
          ],
          [
            "-20139661258521428676243065185838432076838312485607372548600633925850213793",
            "-20139661258521428676243065185838432076838312485607372548477454998918863343"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000000000000000000000000000000000117831396999002917845500564946231",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000117831396999004031579766715271769"
          ],
          [
            "-2803292637483367370855420684737225571881806076384110636123253915578427",
            "-2803292637483367370855420684737225571881806076384109522388987763974570"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000001820862679544887121153939",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000001820872711822790013593201"
          ],
          [
            "-312702882594041183379143686804488141326840774319883001075368951583",
            "-312702882594041183379143686804488141326840774309850723172476512172"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000017368782399417103",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000090100692688489701269"
          ],
          [
            "-28287579199039809521434069888788540405112971135033525819733223",
            "-28287579199039809521434069888788540405112881051709619729449056"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000116336813",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000806714195159674605439"
          ],
          [
            "-2097388427050111120194813879337309269269859789894674609068",
            "-2097388427050111120194813879337309268463145594735116340441"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000007207597141036892364888"
          ],
          [
            "-128690286408951163024962024597945033880364575701108599",
            "-128690286408951163024962024597937826283223538808743710"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000064267602436149556625495"
          ],
          [
            "-6591311570521452838269503655598571669926814210753",
            "-6591311570521452838269503591330969233777257585256"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000572053214215339842505362"
          ],
          [
            "-284050832346177412139939281922042049814179718",
            "-284050832346177412139367228707826709971674355"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000005084133607950631869793124"
          ],
          [
            "-10374439627040493615840167475301552511860",
            "-10374439627040488531706559524669682718735"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000045124490772290860771591405"
          ],
          [
            "-323271423562891916253592914421908534",
            "-323271423517767425481302053650317128"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000400026870390918635737533052"
          ],
          [
            "-8647238742996643843382047437631",
            "-8646838716126252924746309904577"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000003542455354315381223887439543"
          ],
          [
            "-3542455354315381223887439542",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999998",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000031340564237456557587026611485"
          ],
          [
            "-31340564237456557587026611485",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999998",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000277037530215917954415825646102"
          ],
          [
            "-277037530215917954415825646102",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999997801866401480375604689265710913",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000002447013547606723144567105070494"
          ],
          [
            "-2447013547606723144567105070494",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999978401079899405379650745295779989",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000021598920100594620349254704220011"
          ],
          [
            "-21598920100594620349254704220011",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999809474295941335563310297139042039",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000190525704058664436689702860957961"
          ],
          [
            "-190525704058664436689702860957961",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999998320323659019271332702095175070704",
            "100000000000000000000000000000000000000000000000000000000000000000000000000001679676340980728667297904824929296"
          ],
          [
            "-1679676340980728667297904824929296",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999985199721765142990282982788996919405",
            "100000000000000000000000000000000000000000000000000000000000000000000000000014800278234857009717017211003080595"
          ],
          [
            "-14800278234857009717017211003080595",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999869651603971474019852841177796430788",
            "100000000000000000000000000000000000000000000000000000000000000000000000000130348396028525980147158822203569212"
          ],
          [
            "-130348396028525980147158822203569212",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999998852506565759889301258424909606490968",
            "100000000000000000000000000000000000000000000000000000000000000000000000001147493434240110698741575090393509032"
          ],
          [
            "-1147493434240110698741575090393509032",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999989902385988958537476052290435010179047",
            "100000000000000000000000000000000000000000000000000000000000000000000000010097614011041462523947709564989820953"
          ],
          [
            "-10097614011041462523947709564989820953",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999911177070200770401381320042022368321268",
            "100000000000000000000000000000000000000000000000000000000000000000000000088822929799229598618679957977631678732"
          ],
          [
            "-88822929799229598618679957977631678732",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999218945147636416356250313970615674093558",
            "100000000000000000000000000000000000000000000000000000000000000000000000781054852363583643749686029384325906442"
          ],
          [
            "-781054852363583643749686029384325906442",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999993134072630027182744185585434803164467459",
            "100000000000000000000000000000000000000000000000000000000000000000000006865927369972817255814414565196835532541"
          ],
          [
            "-6865927369972817255814414565196835532541",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999939662383814645346451178194365624923219639",
            "100000000000000000000000000000000000000000000000000000000000000000000060337616185354653548821805634375076780361"
          ],
          [
            "-60337616185354653548821805634375076780361",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999469900419930218475226667018272250280165977",
            "100000000000000000000000000000000000000000000000000000000000000000000530099580069781524773332981727749719834023"
          ],
          [
            "-530099580069781524773332981727749719834023",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999995343973973908296502255603209660924153773281",
            "100000000000000000000000000000000000000000000000000000000000000000004656026026091703497744396790339075846226719"
          ],
          [
            "-4656026026091703497744396790339075846226719",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999959114484337064624451997949750749332647940419",
            "100000000000000000000000000000000000000000000000000000000000000000040885515662935375548002050249250667352059581"
          ],
          [
            "-40885515662935375548002050249250667352059581",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999641056119310286748269434077026438590592271599",
            "100000000000000000000000000000000000000000000000000000000000000000358943880689713251730565922973561409407728401"
          ],
          [
            "-358943880689713251730565922973561409407728401",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999996849402789336337537081494392589769544341218541",
            "100000000000000000000000000000000000000000000000000000000000000003150597210663662462918505607410230455658781459"
          ],
          [
            "-3150597210663662462918505607410230455658781459",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999972351332564898178207967395894308666822881801689",
            "100000000000000000000000000000000000000000000000000000000000000027648667435101821792032604105691333177118198311"
          ],
          [
            "-27648667435101821792032604105691333177118198311",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999757408390367335666473711285101846463269740910858",
            "100000000000000000000000000000000000000000000000000000000000000242591609632664333526288714898153536730259089142"
          ],
          [
            "-242591609632664333526288714898153536730259089142",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999997871849030284407800730098705347713070472090893227",
            "100000000000000000000000000000000000000000000000000000000000002128150969715592199269901294652286929527909106773"
          ],
          [
            "-2128150969715592199269901294652286929527909106773",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999981333683388788859573831860725484227643855742428171",
            "100000000000000000000000000000000000000000000000000000000000018666316611211140426168139274515772356144257571829"
          ],
          [
            "-18666316611211140426168139274515772356144257571829",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999836300080658230921510489865924087276567340156019319",
            "100000000000000000000000000000000000000000000000000000000000163699919341769078489510134075912723432659843980681"
          ],
          [
            "-163699919341769078489510134075912723432659843980681",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999998564590757441504196994744626417572566281375669142485",
            "100000000000000000000000000000000000000000000000000000000001435409242558495803005255373582427433718624330857515"
          ],
          [
            "-1435409242558495803005255373582427433718624330857515",
            "1435409242558495803005255373582427433718624330857515"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999987415268468848868949059741392213128334684676343850572",
            "100000000000000000000000000000000000000000000000000000000012584731531151131050940258607786871665315323656149428"
          ],
          [
            "-12584731531151131050940258607786871665315323656149428",
            "12584731531151131050940258607786871665315323656149428"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999889679463015142602032706849789302026135719526073167886",
            "100000000000000000000000000000000000000000000000000000000110320536984857397967293150210697973864280473926832114"
          ],
          [
            "-110320536984857397967293150210697973864280473926832114",
            "110320536984857397967293150210697973864280473926832114"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999033023342578087181043303399173774989643260649126106858",
            "100000000000000000000000000000000000000000000000000000000966976657421912818956696600826225010356739350873893142"
          ],
          [
            "-966976657421912818956696600826225010356739350873893142",
            "966976657421912818956696600826225010356739350873893142"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999991525274734907526897912729425764729189246001311894228191",
            "100000000000000000000000000000000000000000000000000000008474725265092473102087270574235270810753998688105771809"
          ],
          [
            "-8474725265092473102087270574235270810753998688105771809",
            "8474725265092473102087270574235270810753998688105771809"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999925734366890977277713631628372366227952778605066053586054",
            "100000000000000000000000000000000000000000000000000000074265633109022722286368371627633772047221394933946413946"
          ],
          [
            "-74265633109022722286368371627633772047221394933946413946",
            "74265633109022722286368371627633772047221394933946413946"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999349263452612471101892562646500070816128353565852162011286",
            "100000000000000000000000000000000000000000000000000000650736547387528898107437353499929183871646434147837988714"
          ],
          [
            "-650736547387528898107437353499929183871646434147837988714",
            "650736547387528898107437353499929183871646434147837988714"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999994298622111450512306482865435313247189446152458272208498710",
            "100000000000000000000000000000000000000000000000000005701377888549487693517134564686752810553847541727791501290"
          ],
          [
            "-5701377888549487693517134564686752810553847541727791501290",
            "5701377888549487693517134564686752810553847541727791501290"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999950052484670005614017413043255305050277042162862045271055158",
            "100000000000000000000000000000000000000000000000000049947515329994385982586956744694949722957837137954728944842"
          ],
          [
            "-49947515329994385982586956744694949722957837137954728944842",
            "49947515329994385982586956744694949722957837137954728944842"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999562468462705336855395318062334535544947996070988861829377897",
            "100000000000000000000000000000000000000000000000000437531537294663144604681937665464455052003929011138170622103"
          ],
          [
            "-437531537294663144604681937665464455052003929011138170622103",
            "437531537294663144604681937665464455052003929011138170622103"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999996167624106758580843755796602708085736312699536065611709911161",
            "100000000000000000000000000000000000000000000000003832375893241419156244203397291914263687300463934388290088839"
          ],
          [
            "-3832375893241419156244203397291914263687300463934388290088839",
            "3832375893241419156244203397291914263687300463934388290088839"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999966434599341208162494843391480452219668493344496222326623731784",
            "100000000000000000000000000000000000000000000000033565400658791837505156608519547780331506655503777673376268216"
          ],
          [
            "-33565400658791837505156608519547780331506655503777673376268216",
            "33565400658791837505156608519547780331506655503777673376268216"
          ]
        ]
      ],
      "multipliers": [
        [
          [
            "0",
            "0"
          ],
          [
            "0",
            "0"
          ]
        ],
        [
          [
            "-20062213000136049800741304245659620302850848517914638729486767425506094605714134085089905311153992280896857859",
            "-20062213000136049800741304245659620302850848517914638729486767425240504412356313197961197478060385778654191170"
          ],
          [
            "10618942633168866571118193296108244886058347694676492958868346415885452601490871847373383061009194994897653347",
            "10618942633168866571118193296108244886058347694676492958868346416087521964867646806805730645908060684669418240"
          ]
        ],
        [
          [
            "-45523311733083781004033424138520618593861470936458422407483321260679228531457133826151945169383186826409605189",
            "-45523311733083781004033424138520618593861470936458422407483321259500726348322765173249733928115708804678648258"
          ],
          [
            "29451416302505860463874556155536852316382394980451429855163929475035100862233949502029887057418283009324846786",
            "29451416302505860463874556155536852316382394980451429855163929476020767396896735098452150316956021111159422153"
          ]
        ],
        [
          [
            "-60620204031460610802024988982880972603406338160756948628369324585913907849246033086317663208676235662884688392",
            "-60620204031460610802024988982880972603406338160756948628369324582787163573077533370061130976587458508382969490"
          ],
          [
            "32295551035256352208148233447556530760377218248482814759551338593887700249498342735584830027058892267133325676",
            "32295551035256352208148233447556530760377218248482814759551338596443896634149481625979124767942619476644154664"
          ]
        ],
        [
          [
            "-16675064555129953441031032221449999720601102572575009396034273714700616980861159941834099374393653155714577702",
            "-16675064555129953441031032221449999720601102572575009396034273712973155427937150764480199667027333411545430570"
          ],
          [
            "31730135707147157895061753182171857772422035135176485838607199480069981595609051739001087231849506936931222188",
            "31730135707147157895061753182171857772422035135176485838607199482476196205106980845569420891844828725843162488"
          ]
        ],
        [
          [
            "-81216016212248901983580514239267895738629634438051036874146043168297230196898690470137384985676599822034733",
            "-81216016212248901983580514239267895738629634438051036874146043155498693710435135218197676880927677680840978"
          ],
          [
            "2368993693127385676252186960150888729348740847318048162691598129022225237482623050814675328667961717944591968",
            "2368993693127385676252186960150888729348740847318048162691598129231059342400533317137166928612540133410621166"
          ]
        ],
        [
          [
            "-29949795305882091452959457252806079630067441200621707209867643290779387543100346757129147042746242163889",
            "-29949795305882091452959457252806079630067441200621707209867643283258051068902710634239205444602047160472"
          ],
          [
            "44280118103081079147399143132070386049624142602292393025713956952061711888430678114443110933346543454470195",
            "44280118103081079147399143132070386049624142602292393025713956958380467376906437993691447052964154469293832"
          ]
        ],
        [
          [
            "-2112575664988986669312499285481509518843403404349953291586457113225912440450419047790118635109892290",
            "-2112575664988986669312499285481509518843403404349953291586457112463831711135906918926812040723915910"
          ],
          [
            "372401716005941756742101544963674490561638838473658261577857570732202751093926297475251255162170138594912",
            "372401716005941756742101544963674490561638838473658261577857570806818778211590242120013654507354839665038"
          ]
        ],
        [
          [
            "-41819550347153471269172920757368863888260564214065809103669597674896469097927330958210237142265",
            "-41819550347153471269172920757368863888260564214065809103669597655154106626321637675040536508091"
          ],
          [
            "1663791816160027631558036531273168729384676593918405749347608537188602317888390811779086801505456476481",
            "1663791816160027631558036531273168729384676593918405749347608537617712347916120915862861555346362787370"
          ]
        ],
        [
          [
            "-284573311425240488930648564890207989315093204136207099015293794621107248632130451118550936",
            "-284573311425240488930648564890207989315093204136207099015293794455596857214329326076153696"
          ],
          [
            "4359239821262521880246793933844683288867075870431742991807658568022496503779396991568646985964370510",
            "4359239821262521880246793933844683288867075870431742991807658569390654551877553813636490926640160508"
          ]
        ],
        [
          [
            "-765647895611576557444542724581788995403437787879644171551492148127667252114404041951",
            "-765647895611576557444542724581788995403437787879644171551492147601499427768825691010"
          ],
          [
            "7179601567354229385726371969125117194321663999457658460100364470308194873081981390285541501747933",
            "7179601567354229385726371969125117194321663999457658460100364472945557704085490376608300817559076"
          ]
        ],
        [
          [
            "-904389021227934845711138136399034161533906537030997038595397175558591519138969",
            "-904389021227934845711138136399034161533906537030997038595397174846021627250935"
          ],
          [
            "7831688403727253652045731390271006066174884087247697939867103014072821904576078775416198564889",
            "7831688403727253652045731390271006066174884087247697939867103017346195653305196586915667666215"
          ]
        ],
        [
          [
            "-509103593737998787660626022022687457123495294800816505224520733153533278",
            "-509103593737998787660626022022687457123495294800816505224519049947614296"
          ],
          [
            "5895161163738186058377411726760740235532331297321527164000982445229160331046526071968894563",
            "5895161163738186058377411726760740235532331297321527164000982447973850732876837979844929265"
          ]
        ],
        [
          [
            "-145949934163891063213692892010720260357895076864388796908467878347",
            "-145949934163891063213692892010720260357895076864388781163161483761"
          ],
          [
            "3165554406264203932940252615124345278552636625125051796553374526907698184600379253059298",
            "3165554406264203932940252615124345278552636625125051796553374528522810917025684607819266"
          ]
        ],
        [
          [
            "-22512150908851535676411935072957064095098485683104304478048",
            "-22512150908851535676411935072957064095098485537291299109620"
          ],
          [
            "1246442261547534211179882222908414447175060082645032990551690574668442251730398973977",
            "1246442261547534211179882222908414447175060082645032990551690575356438505808769516580"
          ]
        ],
        [
          [
            "-1956945063767523583290615591597918550655252165825515",
            "-1956945063767523583290615591597918549315858752929519"
          ],
          [
            "368339659766387190453681463285455837672016571405712761565093157713688535873352646",
            "368339659766387190453681463285455837672016571405712761565093157932266903416936348"
          ]
        ],
        [
          [
            "-99752884091679330686870424509404000172638325",
            "-99752884091679330686870424497180808436262383"
          ],
          [
            "83332380437015856102664598027508362936492376296737072830713586375642176939822",
            "83332380437015856102664598027508362936492376296737072830713598633644439340349"
          ]
        ],
        [
          [
            "-3086006129445800340392516249731882828",
            "-3086006129445800340281560523283778272"
          ],
          [
            "14684259258382857052088905105067914340468704292154514884362063090555597756",
            "14684259258382857052088905105067914340468704292154514884473018823471681250"
          ]
        ],
        [
          [
            "-59713944728330044683922123757",
            "-59713944727327266144219902771"
          ],
          [
            "2046053172799932226709525630985433337390842174744169668635054818972033",
            "2046053172799932226709525630985433337390842174744170671413594522137796"
          ]
        ],
        [
          [
            "-750499823750407328805",
            "-741470324387217110526"
          ],
          [
            "228453866613399617787120031025517533290012080365648181468711035504",
            "228453866613399617787120031025517533290012080374677680831901253894"
          ]
        ],
        [
          [
            "-81053830394136757955",
            "-5851236692064"
          ],
          [
            "20684826548409747924552910052940956728566690361460534872020913",
            "20684826548409747924552910052940956728566771415285077772086805"
          ]
        ],
        [
          [
            "-725660370616658234932",
            "-32193"
          ],
          [
            "1534962562394194011494137214200288637664800566176060143687",
            "1534962562394194011494137214200288638390460936792718346426"
          ]
        ],
        [
          [
            "-6481936770420234162154",
            "0"
          ],
          [
            "94254680269103157373805247658198187415272474050511546",
            "94254680269103157373805247658204669352042894284673702"
          ]
        ],
        [
          [
            "-57785665665729322463346",
            "0"
          ],
          [
            "4831084794983564338142416398452905472623091416347",
            "4831084794983564338142416456238571138352413879696"
          ]
        ],
        [
          [
            "-514267548549610520042021",
            "0"
          ],
          [
            "208335780102959027885534952395066794921803178",
            "208335780102959027886049219943616405441845201"
          ]
        ],
        [
          [
            "-4569866059401021349751108",
            "0"
          ],
          [
            "7613923138027604135645919809976255773427",
            "7613923138027608705511979210997605524537"
          ]
        ],
        [
          [
            "-40554624712889839421840302",
            "0"
          ],
          [
            "237394071117469294600407148347783210",
            "237394071158023919313296987769623514"
          ]
        ],
        [
          [
            "-359472245678028796315692755",
            "0"
          ],
          [
            "6353312470113480946083553684063",
            "6353671942359158974879869376821"
          ]
        ],
        [
          [
            "-3182983108637352427571746793",
            "2"
          ],
          [
            "-2",
            "3182983108637352427571746793"
          ]
        ],
        [
          [
            "-28157581128819205159454864696",
            "2"
          ],
          [
            "-2",
            "28157581128819205159454864696"
          ]
        ],
        [
          [
            "-248879949087098749256370781410",
            "2"
          ],
          [
            "-2",
            "248879949087098749256370781410"
          ]
        ],
        [
          [
            "-2198133598519624395310734289088",
            "2198133598519624395310734289088"
          ],
          [
            "-2",
            "2198133598519624395310734289088"
          ]
        ],
        [
          [
            "-19400786502074995953943969930927",
            "19400786502074995953943969930927"
          ],
          [
            "-2",
            "19400786502074995953943969930927"
          ]
        ],
        [
          [
            "-171124917556589440735758891027038",
            "171124917556589440735758891027038"
          ],
          [
            "-2",
            "171124917556589440735758891027038"
          ]
        ],
        [
          [
            "-1508551423424139226562145933902262",
            "1508551423424139226562145933902262"
          ],
          [
            "-2",
            "1508551423424139226562145933902262"
          ]
        ],
        [
          [
            "-13291726811432870490455065069178337",
            "13291726811432870490455065069178337"
          ],
          [
            "-2",
            "13291726811432870490455065069178337"
          ]
        ],
        [
          [
            "-117056669217093109656703757134390879",
            "117056669217093109656703757134390879"
          ],
          [
            "-2",
            "117056669217093109656703757134390879"
          ]
        ],
        [
          [
            "-1030436765023017589084871333259118157",
            "1030436765023017589084871333259118157"
          ],
          [
            "-2",
            "1030436765023017589084871333259118157"
          ]
        ],
        [
          [
            "-9067177246018444934862838231730702800",
            "9067177246018444934862838231730702800"
          ],
          [
            "-2",
            "9067177246018444934862838231730702800"
          ]
        ],
        [
          [
            "-79755752553211153683817119745900975936",
            "79755752553211153683817119745900975936"
          ],
          [
            "-2",
            "79755752553211153683817119745900975936"
          ]
        ],
        [
          [
            "-701299099810372490065868909638424930510",
            "701299099810372490065868909638424930510"
          ],
          [
            "-2",
            "701299099810372490065868909638424930510"
          ]
        ],
        [
          [
            "-6164628270162444765748545655558410602035",
            "6164628270162444765748545655558410602035"
          ],
          [
            "-2",
            "6164628270162444765748545655558410602035"
          ]
        ],
        [
          [
            "-54172987915192208783073259978816666178330",
            "54172987915192208783073259978816666178330"
          ],
          [
            "-2",
            "54172987915192208783073259978816666178330"
          ]
        ],
        [
          [
            "-475926592154589315990259721748933053655697",
            "475926592154589315990259721748933053655697"
          ],
          [
            "-2",
            "475926592154589315990259721748933053655697"
          ]
        ],
        [
          [
            "-4180099433937114181754137068590142792571026",
            "4180099433937114181754137068590142792571026"
          ],
          [
            "-2",
            "4180099433937114181754137068590142792571026"
          ]
        ],
        [
          [
            "-36705416228998261366247913180660524559488559",
            "36705416228998261366247913180660524559488559"
          ],
          [
            "-2",
            "36705416228998261366247913180660524559488559"
          ]
        ],
        [
          [
            "-322238464460714990364318009792900884848239846",
            "322238464460714990364318009792900884848239846"
          ],
          [
            "-2",
            "322238464460714990364318009792900884848239846"
          ]
        ],
        [
          [
            "-2828358746202947472554187597617329570810541617",
            "2828358746202947472554187597617329570810541617"
          ],
          [
            "-2",
            "2828358746202947472554187597617329570810541617"
          ]
        ],
        [
          [
            "-24820308688898874319478416508074003606307656698",
            "24820308688898874319478416508074003606307656698"
          ],
          [
            "-2",
            "24820308688898874319478416508074003606307656698"
          ]
        ],
        [
          [
            "-217771300943765459206810298390079533123951432448",
            "217771300943765459206810298390079533123951432448"
          ],
          [
            "-2",
            "217771300943765459206810298390079533123951432448"
          ]
        ],
        [
          [
            "-1910379668771826740063090996262207396403957674329",
            "1910379668771826740063090996262207396403957674329"
          ],
          [
            "-2",
            "1910379668771826740063090996262207396403957674329"
          ]
        ],
        [
          [
            "-16755936942439313686105048278253564959740299897504",
            "16755936942439313686105048278253564959740299897504"
          ],
          [
            "-2",
            "16755936942439313686105048278253564959740299897504"
          ]
        ],
        [
          [
            "-146943982399329764803405085797659158472919544083181",
            "146943982399329764803405085797659158472919544083181"
          ],
          [
            "-2",
            "146943982399329764803405085797659158472919544083181"
          ]
        ],
        [
          [
            "-1288465260159166038201850287784768275245704786774338",
            "1288465260159166038201850287784768275245704786774338"
          ],
          [
            "-1288465260159166038201850287784768275245704786774338",
            "1288465260159166038201850287784768275245704786774338"
          ]
        ],
        [
          [
            "-11296266270991965012738408320002103390069618869375094",
            "11296266270991965012738408320002103390069618869375094"
          ],
          [
            "-11296266270991965012738408320002103390069618869375094",
            "11296266270991965012738408320002103390069618869375094"
          ]
        ],
        [
          [
            "-99024270713865432954554741890695870474210855057457024",
            "99024270713865432954554741890695870474210855057457024"
          ],
          [
            "-99024270713865432954554741890695870474210855057457024",
            "99024270713865432954554741890695870474210855057457024"
          ]
        ],
        [
          [
            "-867952386708047386002141858935529139882528495816436122",
            "867952386708047386002141858935529139882528495816436122"
          ],
          [
            "-867952386708047386002141858935529139882528495816436122",
            "867952386708047386002141858935529139882528495816436122"
          ]
        ],
        [
          [
            "-7606772878384425716085128715299741670871470192289335692",
            "7606772878384425716085128715299741670871470192289335692"
          ],
          [
            "-7606772878384425716085128715299741670871470192289335692",
            "7606772878384425716085128715299741670871470192289335692"
          ]
        ],
        [
          [
            "-66658860230638296570283242912334030376349924741657078456",
            "66658860230638296570283242912334030376349924741657078456"
          ],
          [
            "-66658860230638296570283242912334030376349924741657078456",
            "66658860230638296570283242912334030376349924741657078456"
          ]
        ],
        [
          [
            "-584077687156890601537154110587595153495296509406180925572",
            "584077687156890601537154110587595153495296509406180925572"
          ],
          [
            "-584077687156890601537154110587595153495296509406180925572",
            "584077687156890601537154110587595153495296509406180925572"
          ]
        ],
        [
          [
            "-5117300201392597091979980454099157657058551032321611751126",
            "5117300201392597091979980454099157657058551032321611751126"
          ],
          [
            "-5117300201392597091979980454099157657058551032321611751126",
            "5117300201392597091979980454099157657058551032321611751126"
          ]
        ],
        [
          [
            "-44830215128601788890606976290595792065899286105633207403324",
            "44830215128601788890606976290595792065899286105633207403324"
          ],
          [
            "-44830215128601788890606976290595792065899286105633207403324",
            "44830215128601788890606976290595792065899286105633207403324"
          ]
        ],
        [
          [
            "-392701322166061355714074961374868662986104642905511885358659",
            "392701322166061355714074961374868662986104642905511885358659"
          ],
          [
            "-392701322166061355714074961374868662986104642905511885358659",
            "392701322166061355714074961374868662986104642905511885358659"
          ]
        ],
        [
          [
            "-3439674571075357800530128435917045600701195821029407478248410",
            "3439674571075357800530128435917045600701195821029407478248410"
          ],
          [
            "-3439674571075357800530128435917045600701195821029407478248410",
            "3439674571075357800530128435917045600701195821029407478248410"
          ]
        ]
      ],
      "inverse_row_bound_numerators": [
        "310145091689215738577933570546713216630542711956942928607205227683977498616774957384045181010588251037531896031",
        "101873713453208656831809866260996913487248570586923146220125756524769631202080852618919631938293538192352836992",
        "114363978992007158679962214319155764220700997361879076641330435377602500372280153325034713832846237752853032362",
        "312113826401897500854192628723547207710800679533029616188538922445224944465918271330256645048421641581092010664",
        "243484303216623563948972055823279777419925097701015447733919632097106235389943485698774082478833794359736221972",
        "105881070687598193922387411282498603044059302766010935928535400002829573375638224415665608335007709716022752588",
        "100047401190275213248794274746528374869237058550869739511474042470010389379189858752666231170915639933285938860",
        "100000374879692063154689422418961272257811934816736080937525255428768755899235868909483903672104391293423627047",
        "100000001669831983146808897924215294677651144515410255934545030826224674505123443713834313434514669360929452163",
        "100000000004369172274092378474253068506251473375618121617055177428461753568014703372518165091536248008970037232",
        "100000000000007190424337555993690204397563518775836824015710146777192425599929228204129170986559527037126364007",
        "100000000000000007839824550313897112424205454564763191461619683998762655843882380738593199425949463625020516896",
        "100000000000000000005899524213793881381812653652100101904313707825249713147902646278768199797510973291805314830",
        "100000000000000000000003167270098491496874228992002274113165726483734970179834094390183683080558563905342022541",
        "100000000000000000000000001246948630518875753677759385621480524540162266575100960087245671530089221600658048542",
        "100000000000000000000000000000368454083155269286475953669739502143989377768655710894881886641204651838783371899",
        "100000000000000000000000000000000083352520855513842214775985238896301091766613294701057639061286949052748431729",
        "100000000000000000000000000000000000014687062635269356400101326117776319584840283550612344088239298131630501375",
        "100000000000000000000000000000000000000002046365883285278918522966371553397661680260163043974692089413412762380",
        "100000000000000000000000000000000000000000000228482154755024522252558573796082986967442499434482014531490095377",
        "100000000000000000000000000000000000000000000000020686923971272404175521110517977070977578019279048110585937524",
        "100000000000000000000000000000000000000000000000000001535091254440829738195050676351973797199536115016922052406",
        "100000000000000000000000000000000000000000000000000000000094261271656388731069861901415878865107010764584469974",
        "100000000000000000000000000000000000000000000000000000000000004831368848576427004567442449955109875385860057472",
        "100000000000000000000000000000000000000000000000000000000000000000208346154628463420794701324267288897386228340",
        "100000000000000000000000000000000000000000000000000000000000000000000007614246411744828647047262254135748676702",
        "100000000000000000000000000000000000000000000000000000000000000000000000000237402719556292902417006437607820010",
        "100000000000000000000000000000000000000000000000000000000000000000000000000000006367482291530742470979103442249",
        "100000000000000000000000000000000000000000000000000000000000000000000000000000000125362256949826230348106445952",
        "100000000000000000000000000000000000000000000000000000000000000000000000000000001108150120863671817663302584420",
        "100000000000000000000000000000000000000000000000000000000000000000000000000000014184321387466141368889888860158",
        "100000000000000000000000000000000000000000000000000000000000000000000000000000129593520603567722095528225320074",
        "100000000000000000000000000000000000000000000000000000000000000000000000000001143154224351986620138217165747774",
        "100000000000000000000000000000000000000000000000000000000000000000000000000010078058045884372003787428949575784",
        "100000000000000000000000000000000000000000000000000000000000000000000000000088801669409142058302103266018483578",
        "100000000000000000000000000000000000000000000000000000000000000000000000000782090376171155880882952933221415280",
        "100000000000000000000000000000000000000000000000000000000000000000000000006884960605440664192449450542361054200",
        "100000000000000000000000000000000000000000000000000000000000000000000000060585684066248775143686257389938925726",
        "100000000000000000000000000000000000000000000000000000000000000000000000532937578795377591712079747865790072400",
        "100000000000000000000000000000000000000000000000000000000000000000000004686329114181501862498116176305955438660",
        "100000000000000000000000000000000000000000000000000000000000000000000041195564219836903534886487391181013195254",
        "100000000000000000000000000000000000000000000000000000000000000000000362025697112127921292930833806250460682174",
        "100000000000000000000000000000000000000000000000000000000000000000003180597480418689148639997890366498319004146",
        "100000000000000000000000000000000000000000000000000000000000000000027936156156550220986466380742034455077360322",
        "100000000000000000000000000000000000000000000000000000000000000000245313093977612253288012301495504004112357494",
        "100000000000000000000000000000000000000000000000000000000000000002153663284138279510383395537841368456446370414",
        "100000000000000000000000000000000000000000000000000000000000000018903583263981974777511033644461382733952688762",
        "100000000000000000000000000000000000000000000000000000000000000165892004610610930752195624634147999062709189874",
        "100000000000000000000000000000000000000000000000000000000000001455549657795986001157732289388921220381554534860",
        "100000000000000000000000000000000000000000000000000000000000012768905818293553195619407767913721577167454640646",
        "100000000000000000000000000000000000000000000000000000000000111997899667266842557008835647094634136865545430982",
        "100000000000000000000000000000000000000000000000000000000000982199516050614470937060804455476340595959063884094",
        "100000000000000000000000000000000000000000000000000000000008612455455350974818031532241494564602311745985145098",
        "100000000000000000000000000000000000000000000000000000000075508389186906786305641551646721229991891941936896576",
        "100000000000000000000000000000000000000000000000000000000661923221909144387803758901264187843185682843560992692",
        "100000000000000000000000000000000000000000000000000000005801859944531476913740179604957350062140436105243358860",
        "100000000000000000000000000000000000000000000000000000050848351590554838612523623445411624864523992128634630939",
        "100000000000000000000000000000000000000000000000000000445593798654136333718210229765802632283328369603678489772",
        "100000000000000000000000000000000000000000000000000003904419284325173388644624120999575103229878604887028399887",
        "100000000000000000000000000000000000000000000000000034208267331296926161102807388120516863323085250366784898546",
        "100000000000000000000000000000000000000000000000000299685091979966315895521740468169698337747022827731127991836",
        "100000000000000000000000000000000000000000000000002625189223767978867628091625992786730312023574067040358556730",
        "100000000000000000000000000000000000000000000000022994255359448514937465220383751485582123802783618397537345595",
        "100000000000000000000000000000000000000000000000141140951777318065621686690950025212527429013657268929706279701"
      ]
    }
  ],
  "scope": "Exact finite inequalities for M02, M13, M24 or M35; uniform infinite-tail argument is separate proof text. No nonlinear pair, original alternative, or verifier acceptance."
}

```


# Complete accompanying file: algebra_checks.json

```text
{
  "kind": "EXACT_RATIONAL_ALGEBRA_TEST",
  "N": 9,
  "checks": [
    {
      "odd_degree": 1,
      "direct_exact": "-213640424128/72747675",
      "all_shell_reindexed_exact": "-213640424128/72747675"
    },
    {
      "odd_degree": 3,
      "direct_exact": "15600742321/79361100",
      "all_shell_reindexed_exact": "15600742321/79361100"
    },
    {
      "odd_degree": 5,
      "direct_exact": "-26982488833831/130509328950",
      "all_shell_reindexed_exact": "-26982488833831/130509328950"
    },
    {
      "odd_degree": 7,
      "direct_exact": "300815143037/4350310965",
      "all_shell_reindexed_exact": "300815143037/4350310965"
    },
    {
      "odd_degree": 9,
      "direct_exact": "80057842517/739728990",
      "all_shell_reindexed_exact": "80057842517/739728990"
    },
    {
      "odd_degree": 11,
      "direct_exact": "25304637674791/120827274750",
      "all_shell_reindexed_exact": "25304637674791/120827274750"
    },
    {
      "odd_degree": 13,
      "direct_exact": "126929293988803/455819295750",
      "all_shell_reindexed_exact": "126929293988803/455819295750"
    },
    {
      "odd_degree": 15,
      "direct_exact": "39621482407/174507210",
      "all_shell_reindexed_exact": "39621482407/174507210"
    },
    {
      "odd_degree": 17,
      "direct_exact": "153451792/392863",
      "all_shell_reindexed_exact": "153451792/392863"
    }
  ],
  "scope": "Independent polynomial complex product vs signed shifted kernel; arbitrary vectors, not an infinite-tail certificate.",
  "source_sha256": "1bf4432a8264617248d49d5648e0f428e24ea513df7ff676d5cdf55aafbdb354"
}

```


# Complete accompanying file: ANGULAR_EXACT_OBSERVATION.json

```text
{
  "classification": "DERIVED_EXACT_ANGULAR_SUBOBJECT_OF_ORIGINAL_DIAGNOSTIC_REPORT",
  "original_path": ".runtime/generation/results/relay001/continuation_016_actual_source/evidence/matched_N452_P500_top.json",
  "original_bytes": 38959,
  "original_sha256": "fb647a3a05fcd30cd31678a0ac722c5014609ff72499dc55d735be3dd4583627",
  "extraction": "Complete original angular value; original actual Decimal value is not a premise and remains in the separate complete native export.",
  "angular": {
    "exact_rational_identity_cases": 880,
    "signed_lower_shell_examples": [
      {
        "m": 2,
        "n": 2,
        "upper": "3/5",
        "lower": "-3/5"
      },
      {
        "m": 2,
        "n": 5,
        "upper": "3/11",
        "lower": "-3/11"
      },
      {
        "m": 2,
        "n": 9,
        "upper": "3/19",
        "lower": "-3/19"
      }
    ]
  },
  "source_code_sha256": "21e0ffa74e38bb83b52cd2bb703f5f778f1352553dd978e5574a7af69783c52e",
  "base_code_sha256": "356bdb22c5fe642296754a433d07d9f3fd53338b4316cf41446a7fecad4eb853"
}

```


# Complete accompanying file: ACTUAL_SOURCE_RESULT.md

```text
# Actual nonlinear-source continuation

Terminal verdict: **CHECKPOINT**.

The actual infinite source has been reduced further. After an exact
two-degree reindexing, both conjugate terms and the two walls have a
first surviving top-shell amplitude with coefficient

    Lambda=2[b/A_b-b^4/(a^3 A_a)]>0.

PROOF.md, Theorem 7, proves its uniform remainder and an unbounded regime
of positive **summands**. Lemma 4 retains the complete alternating sum and
every lower Legendre shell. This is not a lower bound for the sum.

Other new results are the sign-opposite imaginary commutator tails,
the derived l^(1/3) scale for actual unsigned top terms, and an exact
volume formula that performs the wall subtraction before estimation.

The first open arrow is:

> Establish a nonzero lower bound on an unbounded sequence of the exact
> odd-degree sums (27), including all lower shells, that violates the
> QTAIL weighted estimate (40).

Original alternatives A and B and QTAIL remain unresolved. No physical
obstacle pair, exact nonzero-parameter wall family, or new finite jet was
constructed. The local theorem does not solve the original endpoint.

The M02 integer interval certificate was rerun; 880 exact rational kernel
checks and a separate direct-product/all-shell identity check passed.
Actual-field rounded diagnostics and their full limitations are preserved.
They are not an infinite-tail certificate.

RH_MODE=RETHLAS_ONLY; original statement and saved independent assessment
preceded the selected references. Required role gpt-6-astra/ultra; effective
backend UNVERIFIED. No helpers or verifiers were called, as explicitly
required by the input. Root verification remains separate; no verification
JSON or blueprint_verified.md is claimed. No control, Git, Goal, B, runtime,
configuration, publication or merge operation was performed.

See PROOF.md for mathematical statements and proofs, METHOD.md for failure
analysis, and RESUME.md for exact reproduction. CHECKSUMS.sha256 binds the
stable mathematical packet, excluding live logs and status files.

```


# Complete accompanying file: ACTUAL_SOURCE_SCOPE.md

```text
# Input and retrieval scope

The original mathematical target in data/relay001/continuation_016_actual_source.md
was read first. The independent assessment was saved by native memory_append
at 2026-09-10T13:09:04 UTC before any matching reference contents were opened.
The assessment distinguishes the global fixed-plane endpoint from a local
auxiliary obstruction. No B narrative, other-lane memory or outside-workspace
source was read.

All eight staged files in the matching reference directory were then read:
PROOF.md, prior_PROOF.md, METHOD.md, RESULT.md, RESUME.md, quadratic_base.py,
commutator_diagnostics.py, certify_blocks.py. Long proof output was reread
in bounded sections where needed. Their derivations were treated as author
input, not verified authority. The M02 argument and only the used sharp
radiation/commutator identities are reconstructed in the new PROOF.md.
The other coupled blocks, higher jets, and the entire type theorem are
not premises of the new result.

Three actual search_arxiv_theorems requests covered the angular/bulk
identity, the factorial-cubed saddle, and the newly matched coefficient.
The responses included unrelated wave/ellipsoid inversion, hypergeometric
3F2, translated regular spherical waves and Laplace sphere interaction.
None supplied the claimed result in the actual setting, and none was
imported as a theorem. Their appearance is not evidence of falsity or of
prior proof of the present claim.

Primary public retrieval inspected NIST DLMF 34.3 and downloaded its
34.3.19 and 34.3.21 TeX formulas to the matching reference folder's
retrieved/ directory. Both were read before use. They state the ordinary
Legendre product and Gaunt integral convention. The new derivative kernel
is proved independently by orthogonality and integration by parts; the
code computes its polynomial integrals with rational arithmetic.

- paper_id: NIST-DLMF-Ch34
- theorem_id: 34.3.19 and 34.3.21
- arXiv id: not applicable
- URLs: https://dlmf.nist.gov/34.3#E19 and https://dlmf.nist.gov/34.3#E21
- Complete statement and definition expansion: PROOF.md, Lemma 1.
- Applicability: nonnegative integer Legendre degrees, P_l(1)=1; no
  Condon sign; derivative projection uses the weight 1-t^2.
- Limit: angular algebra only, with no nonlinear-tail or obstacle endpoint
  result. No uninspected paper theorem was used as a black box.

The code executes only the explicitly permitted installed interpreter and
its existing standard library. No installation, download of tooling,
replacement runtime, Git, B, Goal, configuration, publishing or helper
operation was performed. Primary mathematical formula downloads stayed in
this task's matching reference folder.

```


# Complete accompanying file: SOURCE_BINDINGS.json

```text
{
  "status": "NEW_AUTHOR_COMBINED_CANDIDATE_PENDING_COMPLETE_FRESH_VERIFICATION",
  "sources": [
    {
      "source": ".runtime/generation/results/relay001/continuation_016_actual_source/PROOF.md",
      "candidate_path": "ACTUAL_SOURCE_COMPLETE_PROOF.md",
      "bytes": 24593,
      "sha256": "c213a94074a8c093dc21e8229d01bb2daa114e74a19a9b88906651c4f26c3a50"
    },
    {
      "source": ".runtime/generation/results/relay001/continuation_016_actual_source/METHOD.md",
      "candidate_path": "ACTUAL_SOURCE_COMPLETE_METHOD.md",
      "bytes": 7534,
      "sha256": "0976bca93d69c7d36cf1a8c593b22ee5ea5143548e0150af95ea76085696201e"
    },
    {
      "source": ".runtime/generation/results/relay001/continuation_016_actual_source/RESULT.md",
      "candidate_path": "ACTUAL_SOURCE_RESULT.md",
      "bytes": 2060,
      "sha256": "751b02685b7681322b44d136a35ade9a48ae52935db5f1aea17f540a687f1750"
    },
    {
      "source": ".runtime/generation/results/relay001/continuation_016_actual_source/SOURCE_SCOPE.md",
      "candidate_path": "ACTUAL_SOURCE_SCOPE.md",
      "bytes": 2698,
      "sha256": "cb5782c853295d17887a0a4de1279afe9b32d2961e6cc2ee883a52ba257af878"
    },
    {
      "source": "continuation_016/inputs/ORIGINAL_PROBLEM.md",
      "candidate_path": "ORIGINAL_PROBLEM.md",
      "bytes": 3562,
      "sha256": "a3dce1f6ee5e58e2d8a39dfbe625f27e3612517e48ca055b517552fb403dcce3"
    },
    {
      "source": "continuation_016/complete_tail_candidate/PROOF.md",
      "candidate_path": "dependencies/TAIL_COMPLETE_PROOF.md",
      "bytes": 23765,
      "sha256": "91eb0a7bfcba2dd572de9c2e4db2bbaec54dda6b9ffd18db762c7f29f7ecf461"
    },
    {
      "source": "continuation_016/complete_tail_candidate/METHOD.md",
      "candidate_path": "dependencies/TAIL_COMPLETE_METHOD.md",
      "bytes": 6833,
      "sha256": "fda690979723ab9315bb43b229979550c7d28ad18c672a6f04d0a21f7848adfa"
    },
    {
      "source": "continuation_016/complete_tail_candidate/STATEMENT.md",
      "candidate_path": "dependencies/TAIL_ORIGINAL_STATEMENT.md",
      "bytes": 12148,
      "sha256": "e83e41a12cd7e743ae64712aed70a2f8a8567824ebfd9d2c0a41ecee33244821"
    },
    {
      "source": ".runtime/generation/results/relay001/continuation_016_actual_source/evidence/input_prior_PROOF.md",
      "candidate_path": "dependencies/GENERIC_COUPLED_COMPLETE_PROOF.md",
      "bytes": 23238,
      "sha256": "4ec547ece586acdea47deccafe3b60599b8668f4eb35208b5780f0ac1f9b2232"
    },
    {
      "source": "continuation_016/native_all_mode/research/PROOF.md",
      "candidate_path": "dependencies/M02_COMPLETE_PROOF.md",
      "bytes": 19886,
      "sha256": "03b9a01eaf1ee0f3d65c785cb70e3f734e37a461715c706847ff32fceeb262fd"
    },
    {
      "source": ".runtime/generation/results/relay001/continuation_016_actual_source/certify_blocks.py",
      "candidate_path": "source/certify_blocks.py",
      "bytes": 8670,
      "sha256": "417fee98d818877f0c29f28317ec2c8a7371141d87c72cf4ff8c592fd870a5b1"
    },
    {
      "source": ".runtime/generation/results/relay001/continuation_016_actual_source/matched_source.py",
      "candidate_path": "source/matched_source.py",
      "bytes": 6721,
      "sha256": "21e0ffa74e38bb83b52cd2bb703f5f778f1352553dd978e5574a7af69783c52e"
    },
    {
      "source": ".runtime/generation/results/relay001/continuation_016_actual_source/quadratic_base.py",
      "candidate_path": "source/quadratic_base.py",
      "bytes": 9179,
      "sha256": "356bdb22c5fe642296754a433d07d9f3fd53338b4316cf41446a7fecad4eb853"
    },
    {
      "source": ".runtime/generation/results/relay001/continuation_016_actual_source/algebra_checks.py",
      "candidate_path": "source/algebra_checks.py",
      "bytes": 2384,
      "sha256": "1bf4432a8264617248d49d5648e0f428e24ea513df7ff676d5cdf55aafbdb354"
    },
    {
      "source": ".runtime/generation/results/relay001/continuation_016_actual_source/evidence/block_02_certificate.json",
      "candidate_path": "evidence/block_02_certificate.json",
      "bytes": 125460,
      "sha256": "7dfe6350e70cb77a6b6d0450755a66b6291be9cba954c2651d1c0f53f1445472"
    },
    {
      "source": ".runtime/generation/results/relay001/continuation_016_actual_source/evidence/algebra_checks.json",
      "candidate_path": "evidence/algebra_checks.json",
      "bytes": 1660,
      "sha256": "e7546be7d5ab71d67016006ddad14d7784decc3dfa21b2874e9a3ae03eded108"
    },
    {
      "source": ".runtime/c016_publication_prepare/m97_prepare_001/preview/SOURCE_BYTES.json",
      "candidate_path": "SOURCE_BYTES.json",
      "bytes": 36835,
      "sha256": "7fb8cf1e0468ab71fbf62722d0065d98f9c7b3681f376bfe478d426243996555"
    },
    {
      "source": ".runtime/c016_publication_prepare/m97_prepare_001/preview/decode_sources.py",
      "candidate_path": "decode_sources.py",
      "bytes": 1587,
      "sha256": "c8b249a597d928d387269617a8d60a85d8380accc11729a678fad6f50b31a72b"
    },
    {
      "source": ".runtime/c016_publication_prepare/m97_prepare_001/preview/evidence/ANGULAR_EXACT_OBSERVATION.json",
      "candidate_path": "evidence/ANGULAR_EXACT_OBSERVATION.json",
      "bytes": 1062,
      "sha256": "5094b856f9e0f3547d1ac96f1598656d20303b1381fbdebfaa9e0a0eed50e501"
    },
    {
      "source": ".runtime/c016_publication_prepare/m97_prepare_002/AUTHOR_BRIDGE_REPAIR.md",
      "candidate_path": "AUTHOR_BRIDGE_REPAIR.md",
      "bytes": 13756,
      "sha256": "d7c39abc0c9bcdc7f28d5d386877a92b4f83fab511c3bd63ffac4949135b2e4b"
    }
  ],
  "native_terminal_status": {
    "started_at_utc": "2026-09-10T13:08:26.1344263Z",
    "finished_at_utc": "2026-09-10T13:36:23.6580894Z",
    "effort": "ultra",
    "state": "terminal",
    "exit_code": 0,
    "problem_id": "relay001/continuation_016_actual_source",
    "fresh_session": true,
    "model": "gpt-6-astra"
  },
  "native_terminal_status_sha256": "06f558a4c523000cf29a1b357d77ed7a3ac26fef2e93ad971db15d4bed6b8a60",
  "root_terminal_confirmation": {
    "outer": 80780,
    "tool": "b6db31",
    "exit_code": 0
  },
  "new_author_bridge": {
    "written_after": "M96R source_qtail_audit S1/S2/S3 completeness findings",
    "is_new_proof": true,
    "prior_verdict_as_premise": false
  },
  "historical_code_comparison": {
    "tail_source_sha256": "6b87f6a3826d6c89ca4783126378da1800156d758f099dda9c1921a654f0cf94",
    "generic_source_sha256": "a2be3d3d92ab4ca24a957beed23229958e3d090ffbd5db90b33a8f578d32d4ae",
    "current_source_sha256": "417fee98d818877f0c29f28317ec2c8a7371141d87c72cf4ff8c592fd870a5b1",
    "same_ast_after_only_output_destination_canonicalization": true,
    "current_vs_tail_all_json_values_except_source_sha256_equal": true
  },
  "root_final_full_source_reads": [
    "c9214b",
    "e21ffb",
    "6428f4"
  ],
  "preparer_full_reads": [
    "e7c599",
    "772c2a",
    "5a7add",
    "0b497b",
    "6a6354",
    "eb5578"
  ],
  "diagnostic_scope": "ANGULAR_EXACT_OBSERVATION is the complete angular subobject only; original large Decimal actual reports and native logs are separate export material, not rigorous premises.",
  "historical_protocol_scope": "The generic proof historical helper save-before-selected gate was false as preserved by native_quadratic_continue/SCOPE.md; no workflow PASS is inferred from its inherited header.",
  "submitted": false,
  "original_goal_completed": false
}

```


# Complete accompanying file: SIGNED_COMPLETE_PROOF.md

```text
# Exact transforms of the complete signed source

Author mathematics, for the root's separate audit. Terminal lane verdict:
CHECKPOINT. RH_MODE=RETHLAS_ONLY; DEVICE=A. Required mathematical role:
gpt-6-astra/ultra; effective backend identity UNVERIFIED. No helper or verifier
calls. The original obstacle alternatives and actual QTAIL are not decided.

The principal new result is an **exact transform of the complete source**,
with a convergent formula for the complete two-radius operator. Theorem 5
also bounds an infinite part of that operator by an entire function of order
at most 1/3. Proposition 6 carries the matched amplitude through all internal
Legendre shells and the full radial operator. It does not estimate the
remaining alternating sum from below. The one first open arrow is (35).

All series and coefficients below refer to the forced actual M02 solution,
not a replacement factorial sequence. Constants are finite and depend only
on the designated radii, except where a type bound T is specified. Low input
degrees are retained. The odd output sector is sufficient for a possible
negative QTAIL result; no assertion is made about the other sector.

# Definitions and dependency boundary

Use the fixed physical frame r=k|x|, t=x dot d/|x| and rho=sqrt(1-t^2).
The prescribed incident field remains exp(irt), with coefficient one. Let
a<b be the first two positive roots of j_1, A_r=j_1'(r), alpha=a/b,
c=alpha^2, beta=b^2/a and gamma_r=b^2/r. In particular A_a<0<A_b.
The spheres are auxiliary; they are not a physical counterexample pair.

Radial functions and their normalization are

    j_l(r)=r^l sum_(v>=0) (-r^2/2)^v/[v!(2l+2v+1)!!],
    y_0=-cos(r)/r, y_1=-cos(r)/r^2-sin(r)/r,
    y_(l+1)=(2l+1)y_l/r-y_(l-1), h_l=j_l+i y_l.

Write B_l=(2l-1)!! and L_l=B_l/l!, the leading coefficient of P_l,
where P_l(1)=1. The actual first field and commutator are

    u=exp(irt)+sum c_l h_l P_l,
    v=(1-t^2)E_r(t), E_r=sum_(l>=2) X_l(r)P_l''(t),
    X_l=e_l h_l,  x_l=X_l(a), x_0=x_1=0,
    B_r(t)=v_r-(u_r)^*,
    G_r(t)=g_r(t)/rho=(E_r^*B_r-E_r B_r^*)/(i A_r).       (1)

The star conjugates Taylor coefficients; radial differentiation is taken
before wall restriction. Rotated real sequences are defined by

    i^l X_l=U_l+i V_l,  i^l [P_l]B_r=D_l+i T_l.          (2)

They are not the physical total scattering field. Uppercase D_l is not
an obstacle; lowercase Taylor coefficients introduced below are also not
scattering coefficients c_l.

# Lemma 0: actual input, bounds and low radial denominators

## statement

The forced infinite M02 system has one bounded solution x, with factorial
decay, and reconstructs (1) with v=u^* on both walls, in every degree.
All y_l(a), l>=1, are nonzero. Put Q_l=y_l(b)/y_l(a). For a finite M,

    |Q_l|<=M alpha^(l+1),
    Q_l=alpha^(l+1)[1+(b^2-a^2)/(4l)+O(l^-2)].           (3)

For r=a,b and sufficiently large l,

    U_l(r)=C_r gamma_r^(l-2)/(2l-3)!!
          [1-(2b^2-r^2)/(4l)+O(l^-2)],
    C_r=b a^2/[2r^3(1-c)],                              (4)
    V_(j+2)(r)=(a/r)^2 2 kappa_j theta_j U_j(r)/(1-c)
                                                    [1+O(j^-2)],
    kappa_j=j(j-1)/[2(2j+1)],
    theta_j=j_j(a)/y_j(a)-j_j(b)/y_j(b),
    V_(l+2)(r)/V_l(r)=gamma_r^2 b^4/(64l^6)[1+O(l^-1)]. (5)

In particular U_l,V_l are eventually positive. Globally, after adjusting
constants, U,D have factorial bounds and V,T have factorial-cubed bounds.
The sharp comparisons used only in Proposition 6 are

    D_n(a)/U_n(a)=O(n^-1),
    D_n(b)/U_n(b)=-2b(1-c)/c+O(n^-1),
    T_j(a)/V_(j+2)(a)=8j/a+O(1),
    T_j(b)/V_(j+2)(b)=-2(1-c)(2j+1)^2/(c b)+8j/b+O(1), (6)
    U_l(b)=Q_l U_l(a)[1+O(l^-8)],
    V_l(b)=Q_l V_l(a)[1+O(l^-7)].                       (7)

The functions in (1), and their needed derivatives, continue by their
actual radial series to every compact annulus with r>0.

## dependencies, reconstruction and checks

The complete supplied derivations are ACTUAL_SOURCE_PROOF.md, Lemmas 0,2,3;
TAIL_PROOF.md, Lemmas 1,2 and Propositions 3,4; and M02_COMPLETE_PROOF.md,
Lemmas 1--4, in the matching reference directory. No verdict in those
documents is a premise. The used computations were executed anew in this
lane. Here is the dependency calculation, including the places where the
sharp comparisons arise.

Let q_j=h_j(b)/h_j(a), delta_j=q_j-conj(q_j),
d_j=conj(q_(j+2))-conj(q_j), and

    p_j=kappa_j delta_j/d_j,
    t_j^op=-(kappa_(j+2)+1)delta_(j+2)/d_j,
    G_j^op=(-i)^j[j_j(b)-conj(q_j)j_j(a)]/2,
    f_j=(G_j^op-G_(j+2)^op)/d_j.

The actual equation is

    -p_(l-2)x_(l-2)+(1-t_(l-2)^op+p_l)x_l+t_l^op x_(l+2)
                                            =f_(l-2)-f_l. (8)

It follows by two parity differences from
sum_(l>=j+2,parity)(q_l-conj(q_j))x_l=kappa_j delta_j x_j+G_j^op.
This uses the exact identity
(1-t^2)P_l''=-l(l-1)P_l+2 sum_(j<=l-2,parity)(2j+1)P_j.
The plane-wave normalization follows from its coefficients
(2j+1)i^j j_j(r); these follow by Rodrigues' formula and integration by
parts. Thus (8) keeps the specified forcing.

The finite Hankel formula obtained from the radial recurrence gives

    B_l/r^(l+1)<=|h_l(r)|<=B_l/r^(l+1) exp(r^2/(l+1)),
    |j_l(r)|<=r^l/(2l+1)!! exp(r^2/[2(2l+3)]).

For j>=128, put eps_j=2*8^(2j+1)/[(2j-1)!!(2j+1)!!]. Then
|q_(j+2)/q_j|<3/4, |d_j|>|q_j|/4,
|p_j|<=4j eps_j, |t_j^op|<=4(j+6)eps_(j+2), and
eps_(j+1)/eps_j=64/[(2j+1)(2j+3)]<1/1000.
The elementary ratio bound uses alpha<3/5 and exp(2/3)<2.

Fresh exact integer-interval arithmetic in block_02_certificate.json
certifies the head 2..129 inverse norm <13, all needed finite denominators,
and the rational inequality 10^5 eps_128<10^-100. Endpoints are integers
divided by 10^110, with floor/ceiling at every product and quotient;
181 Taylor terms with twice-next-term remainders enclose sin, cos and j.
Root signs isolate exactly the first two positive tangent-branch roots.
The tail operator differs from the identity by a norm bounded as above,
including both joining couplings. The convergent geometric inverse series
therefore inverts (8) on bounded sequences. Rearranging (8) proves factorial
decay. Summing Y_j-Y_(j+2)=x_(j+2), with
Y_j=p_jx_j+t_j^op x_(j+2)+f_j tending to zero, restores the genuine parity
tails, including j=0,1. The original wall equations then reconstruct c_j.

The separately rerun radial_head_check.json certifies y_l(a)!=0 for
1<=l<=128, so no unproved low-degree extension of Q is being used. For
l>=128 the preceding estimates give |j_l/h_l|<eps_l<1 on 0<r<=8;
y_l is nonzero, negative there, and (3) follows from the same estimates.

For clarity about the high-degree inputs, the j series and reversed finite
Hankel formula give, uniformly for r in [a,b],

    j_l=r^l/(2l+1)!![1-r^2/(4l)+O(l^-2)],
    y_l=-B_l/r^(l+1)[1+r^2/(4l)+O(l^-2)].

In that reversed finite sum the coefficient is
prod_(v<s)(1-v/l)/(1-v/(2l)); its error from
1-s(s-1)/(4l) is bounded by 10(1+s)^4/l^2. Exponential moments of s
bound the summed remainder and its radial derivative. In (8), replacing
conj(q_j) by Q_j gives f0_j and x0_l=f0_(l-2)-f0_l. It yields (4).
The exact quotient identities, with eta=j_j(a)/y_j(a), are

    q_j-Q_j=-Q_j theta_j/(eta+i),
    delta_j=2i Q_j theta_j/(1+eta^2).

Subtracting the real-radial comparison in (8) first bounds x-x0 by
C K^l/(l!)^3. Its leading difference in degree j+2 is p_j x0_j:
p_j=-2i kappa_j theta_j/(1-c)[1+O(j^-2)],
|f0_j/x0_j|=O(j^-2), |x0_(j+2)/x0_j|=O(j^-2), and
theta_(j+2)/theta_j=O(j^-4). These inequalities prove (5), not merely
an unsigned comparison. Transporting X by h_l(r)/h_l(a) proves (7).

Finally put sigma_n=1/(r^2|h_n|^2), zeta_n=Re(h_n'/h_n). The Wronskian
j_n y_n'-j_n' y_n=1/r^2 gives the exact identities

    D_n=2n(n-1)sigma_n V_n+(2n+1)y_n sigma_n
        +2(2n+1)sum_(j>=n+2,parity)(-1)^((j-n)/2)
           [(zeta_j-zeta_n)U_j-(sigma_j+sigma_n)V_j],
    T_n=-2n(n-1)sigma_n U_n-(2n+1)j_n sigma_n
        +2(2n+1)sum_(j>=n+2,parity)(-1)^((j-n)/2)
           [(zeta_j-zeta_n)V_j+(sigma_j+sigma_n)U_j].     (9)

They are the real and imaginary parts of the differentiated wall
commutator, not differentiated wall restrictions. The differentiated
radial expansion gives zeta_(j+2)-zeta_j=-2/r+O(j^-2). The first V tail
in T is (8j/r+O(1))V_(j+2). At a the sigma terms are exponentially
smaller. At b the diagonal is larger by one power of j and
sigma_j(b)/theta_j=(2j+1)/b[1+O(j^-2)]. Substitution of (5) gives
exactly (6), including its bounded, rather than order-j, error. The first
U tail and the real incident term give the two D statements. Their
remaining tails are bounded geometrically using (4),(5). This also proves
the global factorial/factorial-cubed bounds just asserted.

For radial continuation, |h_l(r)/h_l(a)|<=C(a/r0)^(l+1) on any compact
annulus r0<=r<=r1; radial derivatives add polynomial factors by the ODE.
Factorial decay therefore permits all operations used here throughout
that annulus. Nothing substitutes an interior-radius numerical routine.

# Lemma 1: an exact positive angular transform

## statement

Set S_l(w)=i^(-l)P_l(iw). It is a real polynomial with nonnegative
coefficients. For any of the actual sequences Z=U,V,D,T set
F_(r,Z)(w)=sum_l Z_l(r)S_l(w), and use the lowercase letters
u_(r,n), v_(r,n), d_(r,n), t_(r,n) for their Taylor coefficients.
Then, with the rising factorial (x)_s,

    [w^n]F_(r,Z)=L_n sum_(s>=0) (n+1/2)_s Z_(n+2s)(r)/s!. (10)

All sums are absolute. In particular these Taylor coefficients retain
all lower Legendre monomials. Their degree-zero and degree-one values
are generally nonzero even though U_0=U_1=V_0=V_1=0.

For every T>gamma_r, |u_n|+|d_n|<=C_T T^n/n!, and
|v_n|+|t_n|<=C K^n/(n!)^3. Uniformly at large n,

    u_n=L_n U_n[1+gamma_r^2/(4n)+O(n^-2)],
    v_n=L_n V_n[1+O(n^-5)],
    t_n=L_n T_n[1+O(n^-5)].                            (11)

For d_n the relative error from L_n D_n is O(1/n). Consequently
d_n/u_n has the two comparisons in (6).

## proof

Expansion of Rodrigues' polynomial, or direct substitution in the
Legendre recurrence, gives

    S_l(w)=2^-l sum_(s=0)^floor(l/2)
                  (2l-2s)!/[s!(l-s)!(l-2s)!] w^(l-2s).

This proves positivity and (10), since
[w^n]S_(n+2s)/L_n=(n+1/2)_s/s!. The factorial bounds justify every
exchange of sums. For instance bounding S_l by
(|w|+sqrt(1+|w|^2))^l and using (4) gives exponential type at most
gamma_r for F_U and F_D. One can prove the displayed polynomial bound
by expanding the elementary Legendre integral representation and checking
its recurrence. The cubic-factorial estimates give
|F_V|+|F_T|<=C exp(C|w|^(1/3)). Cauchy's coefficient estimate on a radius
proportional to n^3 gives the claimed Taylor bounds. For an exponential
type strictly less than T, the same estimate and elementary factorial
bounds give C_T T^n/n!; a small slack in T absorbs polynomial factors.

For the more precise U assertion, divide (10) by L_n U_n and use (4).
The s=1 term is gamma_r^2/(4n)+O(n^-2). The sum s>=2 is O(n^-2):
uniformly, its terms are bounded by a constant times

    (gamma_r^2/4)^s (n+1/2)_s/[s!(n-1/2)_(2s)].

For s>=1, the ratio of the two rising factorials equals
1/[(n-1/2)(n+s+1/2)_(s-1)], which is at most (n-1/2)^-s.
This proves a uniform exponential-series majorant, including unbounded s.
The same argument for D gives an O(1/n) relative error using (6).
For V and T their successive two-degree ratios are O(n^-6);
multiplication by (n+1/2)_s/s! gives a tail bounded by
sum_(s>=1)(C/n^5)^s/s!, proving (11).

# Lemma 2: combine both conjugate products exactly

## statement

Let C_r(w) be the even part of G_r(iw). With derivatives now taken in w,

    C_r(w)=[F_V''(-w)F_D(w)+F_V''(w)F_D(-w)
             -F_U''(-w)F_T(w)-F_U''(w)F_T(-w)]/A_r.     (12)

All F's in a term have the indicated radius r. Define, for m>=2,q>=0,

    J_r(m,q)=m(m-1)v_(r,m)d_(r,q)
                       -(q+2)(q+1)u_(r,q+2)t_(r,m-2). (13)

If C_r=sum_n c_(r,n)w^n, then for even n>=0,

    c_(r,n)=2/A_r sum_(m=2)^(n+2)(-1)^m J_r(m,n+2-m),  (14)

and c_(r,n)=0 for odd n. This is an identity for the actual infinite
source. The finite convolution in (14) is the coefficient of a product
of entire functions; it is not a truncation of the original sequences.

## proof

Directly from (2), E_r(iw)=-(F_U''(w)+iF_V''(w)) and
B_r(iw)=F_D(w)+iF_T(w). Coefficient conjugation gives
E_r^*(iw)=-(F_U''(-w)-iF_V''(-w)) and
B_r^*(iw)=F_D(-w)-iF_T(-w). Insert these in (1) and take the even
part. Real-real and imaginary-imaginary products cancel in that part;
the remaining four products are (12). Taylor multiplication and the
change of index in the U''T term give (14), with no boundary term.
In the original basis
C_r=sum_(l odd) i^(l-1)g_(r,l)S_l', so this is precisely the odd sector
of the supplied all-shell formula, rather than a different source.

# Lemma 3: the exact radial operator in Taylor coordinates

## statement

Define the spectral operator Q by Q(S_l')=Q_l S_l', l>=1. Set
lambda_l=l(l+1). For n,j>=0 put

    delta_(n,j)=Q[lambda_(n+1),lambda_(n+3),...,lambda_(n+2j+1)], (15)

where brackets denote the ordinary divided difference of the indicated
values Q_l, and delta_(n,0)=Q_(n+1). No interpolation of Q between
integer degrees is assumed. Then

    Q(w^N)=sum_(j=0)^floor(N/2)
         N!/(N-2j)! delta_(N-2j,j) w^(N-2j),            (16)
    [w^n]Q f=sum_(j>=0) (n+2j)!/n! f_(n+2j)delta_(n,j). (17)

For every entire f with |f_n|<=C T^n/n!, (17) converges absolutely,
locally uniformly in w. It agrees with the spectral action, and

    |delta_(n,j)|<=M alpha^(n+2)
                     (1+alpha^2)^j/[(4n+10)^j j!],     (18)
    |Q f(w)|<=CM alpha^2 exp(T^2/5)exp(alpha T|w|).      (19)

Thus Q contracts exponential type by at most alpha. It is not the
ordinary dilation f(w) -> alpha^2 f(alpha w).

## proof

The differentiated Legendre equation gives

    L=(1+w^2)partial_w^2+4w partial_w+2,
    L S_l'=lambda_l S_l',
    L w^N=(N+1)(N+2)w^N+N(N-1)w^(N-2).

On either finite parity polynomial space this is triangular with distinct
diagonal entries. The matrix entry of a polynomial in L across j lower
steps is the product N!/(N-2j)! times the divided difference at those
j+1 diagonal entries. This can be proved first for 1/(z-L) by solving
its triangular equations: the entry is the product of the lower entries
divided by the j+1 factors z-lambda. Partial fractions give the divided
difference formula. Equivalently apply polynomial interpolation at the
distinct eigenvalues. Since every specified finite list Q_l has an
interpolation polynomial, this proves (16) without any analytic extension
of the Bessel order.

For nodes lambda_(n+2h+1), h=0,...,j, their pairwise distance is
2|h-k|(2n+2h+2k+3), at least (4n+10)|h-k| when h!=k.
The barycentric formula for the divided difference and (3) therefore give

    |delta_(n,j)|<=M alpha^(n+2)/(4n+10)^j
                     sum_(h=0)^j alpha^(2h)/[h!(j-h)!],

which is (18). Substituting the Taylor bound into (17) proves absolute
convergence and bounds its nth Taylor coefficient by
CM alpha^2 (alpha T)^n/n! times
exp(T^2(1+alpha^2)/(4n+10)). This proves (19).

To verify agreement with the infinite spectral action, take Taylor
polynomials of f. Their ordinary Legendre-derivative coefficients, after
the rotation w=-it, are obtained by integrating against
(1-t^2)P_l'(t); the factor is (2l+1)/(2l(l+1)). They converge for each
l. More uniformly, Taylor coefficients bounded by CT^n/n! give bounded
exponential type on the complex t-plane. Integrating an antiderivative
and using Rodrigues' formula bounds these spectral coefficients by a
common factorial sequence (the powers T may be enlarged). This is also
seen by differentiating that antiderivative l times under the integral:
its derivative on [-1,1] is bounded by a constant times (T+1)^l.
Multiplication by Q_l preserves the bound. The spectral series therefore
converges locally uniformly and passes to the same polynomial limit as
(17). This justifies the use of Q on the actual source.

For an explicit counterexample to dilation, even the simpler multiplier
q_l=alpha^(l+1) satisfies

    q(w^2)=alpha^4 w^2+(alpha^4-alpha^2)/5.              (20)

The second term is an exact lower-degree contribution. Rational checks
of (12),(16),(20) are in transform_checks.json, separate from the proof.

# Lemma 4: exact complete mismatch and the Borel test

## statement

Set

    Psi(w)=C_b(w)-Q C_a(w)=sum_(n even) k_n w^n,
    A_n=n! k_n.

Then

    A_n=n!c_(b,n)-sum_(j>=0)(n+2j)!c_(a,n+2j)delta_(n,j). (21)

All expressions are exact and absolute before their signed summation.
Psi has exponential type at most b. Up to its finite degree-126 polynomial
it equals Phi_odd(iw), with the actual odd mismatch
dgamma_l=g_(b,l)-Q_l g_(a,l), l>=129. If actual QTAIL holds, Psi has
order at most 1/2 and

    limsup_(R->infinity) log max_(|w|=R)|Psi(w)|/sqrt(R)
                                                    <=sqrt(2ab). (22)

Consequently the following would exclude QTAIL:

    limsup_(n even -> infinity) |A_n|^(1/n)>0.          (23)

Equivalently, it would suffice to prove that the Borel series
sum_(n even) A_n/zeta^(n+1), initially defined for |zeta|>b, does not
extend as a single-valued holomorphic function throughout zeta!=0.
Neither condition is asserted here.

## proof

Equation (21) is (17). Lemma 1 makes C_r of type at most gamma_r,
because the U,D factors have that type and the V,T factors have type
zero on the order-one scale. Equation (19) and alpha gamma_a=b give
the stated upper bound. The spectral identity in Lemma 2 proves the
relation to the actual dgamma_l, including every lower shell and radius.

For completeness QTAIL means rapidity of s_l h_l(a), where
s_l=dgamma_l/[j_l(b)-Q_l j_l(a)]. The denominators for l>=2 are
nonzero: the positive interior radial mode r j_1(r), up to sign, gives
nonnegativity of int_a^b (|f'|^2+(2/r^2-1)|f|^2) for f in H_0^1;
replace 2 by l(l+1)>2 to obtain strict positivity. A zero determinant
would produce a nonzero radial Dirichlet solution contradicting that
inequality. The j and h bounds give, for every N,

    |dgamma_l|<=C_N l^-N a^(l+1)b^l/[(2l-1)!!(2l+1)!!]. (24)

Combining the Legendre polynomial bound with
sum_l T^l/(l!)^2<=exp(2sqrt(T)) proves (22); polynomial factors are
absorbed by the arbitrary rapid weight. Finite polynomials do not affect
that upper bound. This is a necessary condition, not a sufficient one.

Cauchy's estimate applied on R proportional to n^2 in (22) gives
|n!k_n|^(1/n)->0. More generally, if limsup |n!k_n|^(1/n)=tau,
Taylor majorants show type(Psi)<=tau. Conversely type(Psi)<T and
Cauchy on R=n/T, together with log(n!)=n log n-n+O(log n), show
that limsup is at most T. Thus it equals the exponential type.
These elementary estimates prove (23). The reciprocal variable 1/zeta
then proves the Borel formulation: holomorphy on all of zeta!=0 gives
arbitrarily small positive exterior radii for the Laurent series at
infinity. No unsupported analytic continuation is imported.

# Theorem 5: complete central sum and an infinite small-order remainder

## statement

For even n and m>=2 define the exact matched amplitudes

    M_n(m)=1_(m<=n+2) J_b(m,n+2-m)/A_b
       -1/A_a sum_(j>=max(0,ceil((m-n-2)/2)))
          (n+2j)!/n! delta_(n,j)J_a(m,n+2j+2-m).        (25)

Then

    k_n=2 sum_(m>=2)(-1)^m M_n(m).                     (26)

Let k_n^central be the part with 2<=m<=n+2, and let
k_n^overflow be the part with m>n+2. Both define entire even functions,
and for fixed constants C,K,

    |k_n^overflow|<=C K^n/(n!)^3.                      (27)

In particular the overflow function has order at most 1/3. Positive
exponential type of Psi is equivalent to positive exponential type of
the central function. No finite number of original Legendre degrees,
angular shells, or radial degrees has been substituted for the source.

## proof

Substitute (14) in (21) and reorder. The bounds below prove absolute
convergence, so this gives (25),(26) exactly. To see the infinite remainder
bound, let k=n+2j and q=k+2-m>=0. Lemma 1, with fixed shifts and polynomial
factors absorbed into a constant H, gives

    k! |J_a(m,q)|<=C H^k binom(k+2,m)/(m!)^2.           (28)

For the first product in (13), use cubic-factorial v_m and factorial d_q.
For the second, use cubic-factorial t_(m-2) and factorial u_(q+2).
The differences between m! and (m-2)!, and all displayed derivative
factors, are polynomial in k+2; increasing H absorbs them. This proves
(28) for every m,q, including q=0,1.

For m>n+2, (m!)^-2<=((n+3)!)^-2. Summing the binomial coefficients
over m is at most 2^(k+2). Thus the absolute overflow part of A_n is
bounded, using (18), by

    C M alpha^(n+2) (2H)^n/((n+3)!)^2
       * sum_(j>=0) [(2H)^2(1+alpha^2)/(4n+10)]^j/j!.

The last series is bounded by a constant independent of n. Dividing
by n! proves (27). The same estimate without the restriction on m,
using sum binom<=2^(k+2), proves absolute convergence for all of (26).
Since Psi is entire of finite exponential type, subtracting the entire
overflow function also proves that the central series is entire.

Finally (27) implies |n!k_n^overflow|^(1/n)->0. The triangle inequality
in both directions shows that adding or subtracting this sequence
cannot change a strictly positive limsup in (23). Notice the precise
limitation: this argument makes the overflow harmless for a **positive
exponential-type test**. It does not prove the actual rapid weighted
estimate, and it does not permit its omission in a proposed positive
QTAIL proof.

# Proposition 6: the matched amplitude survives the complete transforms

## statement

Let n be even, q=n+2-m, m,q->infinity, and m/q->0. In (25), which
includes every radial j and every internal Legendre shell, set

    W_n(m)=m(m-1)v_(a,m)u_(a,q),
    Lambda=2[b/A_b-b^4/(a^3 A_a)]>0.

Then, uniformly for sufficiently large m,q with m<=n/2,

    M_n(m)=-Q_(n+1)W_n(m)
                  [Lambda/m+O(m^-2+q^-1)].            (29)

Consequently these exact amplitudes are negative on any window
delta n^(1/3)<=m<=C n^(1/3), for all sufficiently large even n.
This is not a sign or lower bound for their alternating sum (26).

## proof

Equations (4),(10),(11) give

    (q+2)(q+1)u_(r,q+2)/u_(r,q)
                   =gamma_r^2 (2q+3)/(2q-1)[1+O(q^-2)], (30)
    t_(r,m-2)/v_(r,m)
       =m(m-1)/[(2m-1)(2m-3)]
                    * T_(m-2)(r)/V_m(r)[1+O(m^-5)].   (31)

In (30), the adjacent difference of the 1/q term in (11) is O(q^-2);
the bounded O(q^-2) remainders also suffice for the asserted error.
Equations (6),(30),(31) and the d/u comparison yield

    J_a(m,q)/[m(m-1)v_(a,m)u_(a,q)]
                         =-2 beta^2/(a m)+O(m^-2+q^-1),
    J_b(m,q)/[m(m-1)v_(b,m)u_(b,q)]
                         =-2b/(c m)+O(m^-2+q^-1).      (32)

For the second line, the constant terms cancel: the T ratio contains
-2(1-c)(2m-3)^2/(c b)+8m/b+O(1), and multiplication by (30),(31)
gives -2b(1-c)/c+2b/(c m)+O(m^-2+q^-1). Subtract this from
d_q/u_q=-2b(1-c)/c+O(q^-1). This verifies both the sign and the
coefficient in (32) after the exact angular transform.

The radial transport of the Taylor coefficients satisfies

    v_(b,m)/v_(a,m)=Q_m[1+O(m^-5)],
    u_(b,q)/u_(a,q)=Q_q[1+O(q^-1)],
    Q_m Q_q/Q_(n+1)=alpha^2[1+O(m^-1+q^-1)].           (33)

The last power is alpha^2 because m+q=n+2. Using (32),(33) in the
j=0 part of (25) gives exactly the leading expression in (29).

It remains to check the entire j>=1 part, rather than discard it.
Uniformly for q>=n/2 and large m, the inner-wall estimates give

    |J_a(m,q+2j)|<=C m(m-1)v_(a,m)u_(a,q+2j)/m.

This follows from |d_s/u_s|<=C/s, the bounded derivative ratio in
(30), and t_(m-2)/[m(m-1)v_m]=O(1/m). Positivity and (4),(11) give

    u_(a,q+2j)/u_(a,q)
       <=C beta^(2j) (q+2j+1)/(q+1) * q!/(q+2j)!.

Also (n+2j)!q!/[n!(q+2j)!]<= (n/q)^(2j)<=4^j.
Using (18) and Q_(n+1) comparable to alpha^(n+2), the sum j>=1
in (25), divided by Q_(n+1)W_n(m), is therefore at most

    C/m sum_(j>=1) (C0/n)^j(1+2j/q)/j! = O(1/(mn)).   (34)

This is an actual uniform bound over every j, with the low Taylor
coefficients retained in the global definitions. It is smaller than
the error in (29). Finally positivity of v_m,u_q,Q_(n+1) and Lambda
proves the window assertion. The alternating factor (-1)^m in (26)
has not disappeared.

# The first open arrow and a failed implication

The one active first open arrow is

    limsup_(n even -> infinity)
      |2 n! sum_(m=2)^(n+2)(-1)^m M_n(m)|^(1/n) > 0.   (35)

Here every M_n(m) is the exact infinite expression (25), not its
asymptotic (29). Theorem 5 would transfer (35) to the actual infinite
mismatch, and Lemma 4 would then disprove QTAIL for this selected route.
An equivalent sufficient formulation is a nonremovable nonzero Borel
singularity of the exact central function. Its analytic continuation
or singularity has not been established.

The first unsupported line would be replacing the signed sum in (35)
by the positive magnitude of one term of (29), or by its unsigned
cubic maximal term. Neither line is used. There is also a stronger
generic warning about coefficient asymptotics: for n>=1 let
a_n=(1+(-1)^n exp(-sqrt(n)))/n!, and a_0=1. These coefficients are
positive and satisfy a_n n!=1+o(n^-N) for every N. But
sum a_n(-x)^n=e^-x+sum_(n>=1)exp(-sqrt(n))x^n/n!. The term n=floor(x)
alone has logarithm at least x-sqrt(x)-O(log x), whereas the unperturbed
transform is e^-x. This exactly refutes a general all-orders-to-signed-
growth inference. It is an auxiliary inference test, not the actual source.

No structural cancellation of the actual infinite mismatch has been
proved; none has been excluded. The proof above gives no unbounded-sequence
lower bound violating (24), and no positive rapid weighted estimate.
It also constructs no nonzero-parameter physical zero-wall family.
Even a future proof of (35) would exclude only the selected auxiliary
route, not prove original alternative A or construct alternative B.

## Reproducibility and verification boundary

RESUME.md gives exact installed-interpreter commands. Exact computations:
block_02_certificate.json, radial_head_check.json, transform_checks.json.
Rounded full-source diagnostics and all raw finite coefficients:
transform_N180_P400.json, transform_N300_P500.json, transform_N500_P600.json.
The checksums cover the code, proof packet, staged mathematical inputs and
raw logs. The source adaptations preserve the original bytes and assert
exactly one lane-name change before execution. No numerical report is a
premise of the infinite signed lower bound, which remains unproved.

The input explicitly assigns fresh candidate verification to the root.
No verification JSON or blueprint_verified.md is fabricated. This is a
substantive author checkpoint, not a verified proof of the original target.

```


# Complete accompanying file: SIGNED_COMPLETE_METHOD.md

```text
# Method, substantive changes and failed tests

CHECKPOINT. No new incident path, wall jet, target object, or physical
normalization was introduced. The work concerns the actual first-field
source supplied in the matching references.

## Exact transform rather than a factorial surrogate

The rotation S_l(w)=i^(-l)P_l(iw) makes all polynomial coefficients
nonnegative. The exact coefficient conversion is

    [w^n] sum_l Z_l S_l
       =L_n sum_(s>=0)(n+1/2)_s Z_(n+2s)/s!.

Applying this to U,V,D,T keeps all lower Legendre shells. Combining
conjugate products before estimating gives PROOF.md (12). Low Taylor
coefficients include contributions from arbitrarily high original
degrees; they are not set to zero.

The angular differential operator
(1+w^2)d^2/dw^2+4w d/dw+2 has eigenvalues l(l+1) on S_l'. Its
triangular monomial matrix gives the exact radial multiplier through
divided differences. The uniform bound (18) justifies both infinite
reorderings and supplies the type contraction. Even the multiplier
alpha^(l+1) maps w^2 to alpha^4 w^2+(alpha^4-alpha^2)/5, disproving
literal dilation as an exact model.

The full mismatch is then (21), or the single signed sum (26) with
exact infinite matched amplitudes (25). Theorem 5 controls all radial
indices whose radiation index lies beyond n+2; their entire contribution
has order at most 1/3. This is an infinite inequality and is only used
to reduce the positive exponential-type test. The contribution remains
in the full exact transform and in all positive-QTAIL requirements.

Proposition 6 takes the supplied top-shell amplitude further: all
internal Legendre shells and all radial multiplier corrections are now
included in the matched amplitude, with a uniform j>=1 bound. Its
sign convention is the negative of the prior H convention. The
coefficient is still Lambda=2(b/A_b-b^4/(a^3 A_a))>0.

## Direct screening

The full-transform route proves exact identities, convergence, an
infinite small-order remainder bound, and a complete matched-summand
asymptotic. It does not prove the remaining signed-sum lower bound.

The Borel route proves a precise necessary analytic property of QTAIL:
the Borel transform of the mismatch must be holomorphic on the punctured
plane. The exact transform is initially defined outside |zeta|>b, but
analytic continuation or a surviving nonzero singularity has not been
established. Matching exponential scales is not a singularity proof.

These routes meet at the single first open arrow PROOF.md (35). A
candidate next method would analytically continue the exact degree
recurrence into a sector, prove zero-free bounds for its Hankel quotient
denominators, and control the head-dependent homogeneous contribution.
That is a suggested attack on (35), not an assumed lemma or a new
independent endpoint. No such continuation is presently justified.

## Counterexample to an invalid inference

Ordinary coefficient expansions, even to all inverse powers, do not
control signed transforms in general. For n>=1, the positive sequence
(1+(-1)^n exp(-sqrt(n)))/n! has the same complete inverse-power
asymptotics as 1/n!. At negative real arguments its extra positive
sum grows at least exp(x-sqrt(x)-O(log x)), whereas exp(-x) decays.
The proof is a single n=floor(x) term and an elementary factorial
estimate. This auxiliary example tests an inference only. It never
replaces any actual U,V,D,T coefficient.

## Computations and their limits

All code used the permitted installed Python and its standard library.
The copied source files were preserved in archive/ and their only
changes, the destination lane names, were asserted before execution in
prepare_sources.py. No old output was overwritten.

Exact computations:

- certify_blocks.py 02: integer-interval M02 head inverse <13, nonzero
  d_0 through d_131, and the exact rational tail perturbation inequality.
- radial_head_check.py: integer-interval y_l(a)!=0 for 1<=l<=128;
  the unsampled tail nonvanishing has a separate analytic proof.
- transform_checks.py: 57 rational monomial multiplier checks, direct
  complex-product versus rotated odd-product identity, and the failure
  of exact dilation.
- reduction_checks.py: nine exact even-degree checks of complete
  central-plus-overflow reindexing, and 83 internal angular-coefficient
  checks. Arbitrary rational vectors test identities, not solvability.

Rounded actual-source computations:

| first-field N | Decimal precision | commutator cutoff B |
|---:|---:|---:|
| 180 | 400 | 220 |
| 300 | 500 | 340 |
| 500 | 600 | 540 |

The commutator includes additional plane-forcing degrees beyond the
finite first field. Each finite polynomial product includes every lower
shell; it is still not the infinite source. The elementary series stop
at 1e-225 and the root iteration at 1e-210. Increasing Decimal precision
does not improve these inherited input stops. No interval claim is
attached to these tables.

At w=20, N=180 gives approximately +1.30424e84, whereas N=300 and
N=500 give approximately -6.00306e82. The relative change N=180 to
N=300 is about 22.73; N=300 to N=500 changes about 2.65e-21.
The smaller-cutoff sign failure is retained in its original JSON/stdout.

For the normalized Borel coefficients |n!k_n|^(1/n), the N=500 diagnostic
gives 10.05767, 9.72061, 9.20772 and 8.73773 at n=128,160,240,400.
These finite values do not prove a positive limsup, let alone its value.
No asymptotic fit is used as a premise.

The new matched-transform check, with N=500 and radial j=0..20, gives
amplitude/leading-expression about 1.03163 at n=400,m=24; the j>=1
correction/leading-expression is about -0.05783. The analytic all-j
bound is in PROOF.md (34). The finite j diagnostic does not certify it.

## Scope of failure and status

Missing lower-bound evidence is not a false mathematical claim. No
counterexample to the actual QTAIL statement was constructed. Neither
the original uniqueness alternative nor an exact physical pair was
obtained. The task's explicit checkpoint provision is used; the native
full-proof verification gate has not been passed or represented as passed.

```


# Complete accompanying file: ROOT_MULTIPLIER_CROSSCHECK_NOTE.md

```text
# Independent cross-check of the root multiplier candidate

Status: **AUDIT_FINDING_ONLY; ROOT CANDIDATE CROSSCHECK**. This is an independent author-side mathematical check, not a native fresh-verifier verdict, Lean result, endpoint argument or resolution of the original obstacle problem.

The audited source is the complete 4,967-byte ROOT_MULTIPLIER_CONTINUITY_CANDIDATE.md, SHA256 `a3a480d5ffa9fd82f09a7bc24f6b5f5bdb109d19165a0a6586dd848ddbebb94c`. The exact original obstacle problem and the completed native_actual_source/research/PROOF.md were read in full; their hashes are in exact_output.json. The latter was read for conventions and the stated upstream factorial premise, not reverified here. No live signed-transform work, native model, verifier or Lean process was used.

**Finding.** I find no error in the displayed triangular Newton formula, the uniform bound M/(5^j j!), the entire majorant CM exp(sigma|w|+sigma^2/5), or the appended factorial-Legendre/Taylor-norm identification. In fact the proof gives the stronger bounded-operator estimate

    ||T_q f||_sigma <= M exp(sigma^2/5) ||f||_sigma.        (A)

This is an estimate on the same Taylor weighted l1 space. It supplies a short, unambiguous uniqueness and approximation argument for the extension. The application-level qualifications are that the actual q sequence must be defined and bounded, and its proposed spectral input must satisfy the factorial premise (or the finite exponential-type condition proved sufficient below). Boundedness alone does not give sharp radial type contraction or nonlinear noncancellation. Section 7 independently checks a subsequent root-proposed extension: exponentially comparable multipliers do give an exact type contraction, but still no lower bound for a difference of two entire functions.

## 1. Exact finite formula, with an independent proof

Let P_l be the Legendre polynomial normalized by P_l(1)=1. Put

    S_l(w)=i^(-l)P_l(iw), lambda_l=l(l+1), l>=1,
    L=(1+w^2)d^2/dw^2+4w d/dw+2.

The Legendre differential equation, first under t=iw and then differentiated, gives L S_l'=lambda_l S_l'. The degree of S_l' is l-1 and its leading coefficient is nonzero. Consequently the polynomials S_l', l>=1, form a triangular basis of all polynomials. For any prescribed bounded complex sequence q_l, the rule T_q S_l'=q_l S_l' therefore defines one polynomial operator. Write M=sup_l|q_l|.

Fix n>=0, J=floor(n/2), and e_j=w^(n-2j), 0<=j<=J. Direct differentiation gives

    L e_j=d_j e_j+b_(j+1)e_(j+1),
    d_j=lambda_(n-2j+1),
    b_(j+1)=(n-2j)(n-2j-1),

where the final off-diagonal term is zero. In the ordered basis e_0,...,e_J this is a lower bidiagonal matrix A, with A_(j,j-1)=b_j. Its distinct eigenvalues are the d_j, and its eigenvectors are the corresponding S_(n-2j+1)'.

For every polynomial p and j>=0, the following matrix identity holds:

    (p(A))_(j,0)=(b_1 ... b_j) p[d_0,...,d_j].            (B)

The empty product is one. Here divided differences use distinct nodes and are defined by the Lagrange formula

    p[x_0,...,x_j]=sum_(h=0)^j p(x_h)/prod_(v!=h)(x_h-x_v).

For p=1, (B) is immediate. If it holds for p, matrix multiplication gives the j>=1 entry of A p(A) as

    (b_1 ... b_j) (d_j p[d_0,...,d_j]+p[d_0,...,d_(j-1)]).

This is (b_1 ... b_j)(xp)[d_0,...,d_j]. Indeed, inserting the Lagrange formula into (xp)-d_j p cancels the factor x_h-d_j for h<j, and the h=j term vanishes. The j=0 case is evaluation. Induction on monomials p(x)=x^m and linearity prove (B) for every polynomial, without any analytic interpolation assumption.

Choose p interpolating q_(n-2j+1) at the finitely many nodes d_j. Because A is diagonalized by the S_l' just specified, p(A)=T_q on this finite parity space. Its path product is n!/(n-2j)!. We obtain exactly

    T_q w^n=sum_(j=0)^floor(n/2) n!/(n-2j)!
           q[lambda_(n+1),lambda_(n-1),...,lambda_(n-2j+1)]
           w^(n-2j).                                    (C)

In particular no value q_0 is needed, and the last nodes are lambda_1 or lambda_2 according to parity. The cases n=0 and n=1 give q_1 and q_2 w as required.

## 2. Uniform divided-difference bound

For l>=1,

    lambda_(l+2)-lambda_l=4l+6>=10.

If the j+1 nodes in (C) are sorted monotonically, their pairwise differences satisfy |x_h-x_v|>=10|h-v|. Thus

    |prod_(v!=h)(x_h-x_v)|>=10^j h!(j-h)!.

The Lagrange formula, valid also for arbitrary complex q values, proves

    |q[x_0,...,x_j]|
       <= M/10^j sum_h 1/[h!(j-h)!]
       = M/(5^j j!).                                   (D)

The bound includes j=0. Its j=1 constant is attained by q_1=-1, q_3=1: q[lambda_3,lambda_1]=1/5 and T_q w^2=w^2+2/5. Hence replacing 5 by a larger uniform constant in this particular form would fail already at degree two.

## 3. Entire extension and its precise continuity meaning

Suppose f(w)=sum_(n>=0)a_n w^n and |a_n|<=C sigma^n/n! for some sigma>0. From (C),(D), the sum of absolute values of all terms is at most

    CM sum_(n>=0) sum_(j<=n/2)
         sigma^n |w|^(n-2j)/[(n-2j)!5^j j!]
      = CM sum_(h,j>=0) sigma^h|w|^h/h! * sigma^(2j)/(5^j j!)
      = CM exp(sigma|w|+sigma^2/5).                      (E)

The equality uses n=h+2j. This majorant is uniform on every compact disc, so the double series converges normally and defines an entire function. It also justifies every regrouping used to define the extension. The resulting function is independent of which admissible sigma,C were used, because its coefficients come from the same absolutely convergent sums.

For a precise Banach-space statement, define

    E_sigma={sum a_n w^n : ||f||_sigma=sum |a_n|n!/sigma^n<infinity}.

It is isometric to weighted l1 and hence complete. Taylor polynomials are dense. Also |f(w)|<=||f||_sigma exp(sigma|w|), so the coefficient sequence represents an entire function and norm convergence implies compact convergence.

For a monomial, (C),(D) give

    ||T_q w^n||_sigma
      <= M n!/sigma^n sum_(j<=n/2) sigma^(2j)/(5^j j!)
      <= M exp(sigma^2/5) n!/sigma^n.

Applying the triangle inequality to a polynomial and then completion proves (A). There is consequently a unique bounded extension E_sigma to E_sigma agreeing with T_q on polynomials. This extension agrees with the double series in (E). Extensions for different sigma agree on their common domains, either from the same absolute double series or from their common Taylor polynomials.

There is a minor terminology distinction, not an error in the source: the coefficient-supremum class |a_n|<=C sigma^n/n! is larger than E_sigma; polynomials need not be dense in its coefficient-supremum norm (e^(sigma w) is a simple example). Formula (E) nevertheless defines an explicit continuous extension from that class to compact convergence. The uniqueness-by-density argument above is specifically in E_sigma, exactly the l1 class used in the appended identification.

For completeness, every entire function of finite exponential type belongs to E_sigma for each sigma strictly larger than its type. Choose its type<tau<sigma_0<sigma. A global bound A exp(tau|w|) and Cauchy's estimate at radius n/tau give |a_n|<=A(e tau/n)^n for n>=1. The elementary factorial estimate n!<=C_0 sqrt(n)(n/e)^n yields |a_n|<=C_1 sigma_0^n/n!, since sqrt(n)(tau/sigma_0)^n is bounded. Summing (sigma_0/sigma)^n proves membership in E_sigma. The zero function and polynomials are included. In particular T_q does not increase finite exponential type. This is still not a contraction by a prescribed alpha<1.

## 4. Exact factorial-Legendre identification

The finite coefficient formula is

    S_l(w)=2^(-l) sum_(s=0)^floor(l/2)
       (2l-2s)!/[s!(l-s)!(l-2s)!] w^(l-2s).

All coefficients are nonnegative; the Legendre sign (-1)^s cancels i^(-2s). On differentiating, only s with l-2s-1>=0 survive. Their weighted Taylor-norm contributions are

    2^(-l) (2l-2s)!/[s!(l-s)!] sigma^(-(l-2s-1)).

The leading contribution s=0 equals (2l-1)!! sigma^(-(l-1)). The ratio of a general contribution to it is exactly

    sigma^(2s)/s! * l!/(l-s)! * (2l-2s)!/(2l)!
      = sigma^(2s)/s! prod_(v=0)^(s-1) 1/[2(2l-2v-1)]
      <= (sigma^2/2)^s/s!.

All displayed denominators are positive on the allowed index range. Consequently

    ||S_l'||_sigma
       <= (2l-1)!! sigma^(-(l-1)) exp(sigma^2/2).         (F)

Since (2l-1)!!=(2l)!/(2^l l!)<=2^l l!, if |g_l|<=C K^l/l! and sigma>2K, then

    sum_(l>=1)|g_l| ||S_l'||_sigma
       <= C sigma exp(sigma^2/2) sum_(l>=1)(2K/sigma)^l
       <infinity.                                      (G)

Thus f_N=sum_(l=1)^N g_l S_l' converges to f in E_sigma. The same estimate applies to q_l g_l. By (A), T_q f_N converges in E_sigma to T_q f. But each T_q f_N is exactly sum_(l=1)^N q_l g_l S_l'. Its independently absolutely convergent limit is the prescribed spectral multiplier. The two entire functions coincide. This proves the candidate's appended identification without an interchange left implicit.

## 5. Instantiation and convention boundary

In the completed actual-source proof, the entire angular quotient is g_r(t)/rho=sum_l g_(r,l)P_l'(t); g_r itself includes rho=sqrt(1-t^2). Under t=iw the relevant entire function is the analytically continued quotient, with coefficients

    (g_r/rho)(iw)=sum_l [i^(l-1)g_(r,l)] S_l'(w).

The phase i^(l-1) preserves the absolute factorial coefficient bound and commutes with diagonal multiplication by q_l. One must not silently call g_r, including its square-root factor, the entire input. The root candidate does not make that error, but this phase and quotient should be stated when it is attached to the physical-source conventions.

There is a direct sufficient route from the upstream factorial premise to the required quotient-coefficient premise, so it need not be taken on faith. For fixed derivative order d=0 or 2, the calculation leading to (F) also gives

    ||S_l^(d)||_sigma <= (2l-1)!! sigma^(-(l-d)) exp(sigma^2/2), l>=d,

with the harmless l=0 constant handled separately. The actual-source proof states factorial bounds for X_l and for the Legendre coefficients of B_r. Conditional on those upstream estimates, the series E_r=sum X_l P_l'' and B_r=sum b_l P_l are entire of finite exponential type after rotation. Coefficient conjugation preserves finite type. Products do too: if f belongs to E_s and h to E_t, then

    ||fh||_(s+t)<=||f||_s||h||_t,

because binom(m+n,m)s^m t^n/(s+t)^(m+n)<=1 in the Cauchy product. Therefore the actual-source formula (E_r* B_r-E_r B_r*)/(i A_r), with A_r nonzero, defines an entire function of finite exponential type in t. Here star means conjugating coefficients in t; after rotation it corresponds to coefficient conjugation combined with w to -w, which also preserves all the absolute norms.

To see that any entire F(t) of finite exponential type has factorial P_l' coefficients, use their weighted orthogonality:

    g_l=(2l+1)/(2l(l+1)) integral_(-1)^1 (1-t^2)F(t)P_l'(t) dt.

For some C,s>0, |[t^n]F|<=C s^n/n!. P_l' is orthogonal with weight 1-t^2 to every polynomial of degree<l-1. Subtract the Taylor polynomial of degree l-2 (empty for l=1). On [-1,1] the remainder is at most C e^s s^(l-1)/(l-1)!, while |P_l'|<=l(l+1)/2. The latter follows, for example, from P_l'=sum_(j=l-1,l-3,...) (2j+1)P_j and |P_j|<=1. Since integral(1-t^2)=4/3, we obtain

    |g_l|<=(2l+1)C e^s s^(l-1)/[3(l-1)!].              (H)

For every K>s the polynomial factor in l can be absorbed into (K/s)^l, giving |g_l|<=C_K K^l/l!. The resulting series converges to F: it converges normally by (F),(G); on the real interval its difference from F is orthogonal to every P_l', hence every polynomial. Polynomial density in the weighted L2 space makes that difference zero, and analytic continuation gives the entire equality.

This route verifies the spectral class implication under the actual-source proof's stated factorial estimates. It does not audit their infinite inverse, derivative tails, source provenance, or low-degree y_l denominators. For the actual q_l=y_l(b)/y_l(a), nonvanishing at every needed low degree remains a separate premise of boundedness; high-degree asymptotics plus a finite defined head suffice once that premise is supplied. No obstacle hypothesis is added here.

## 6. Actual exact computation and limitations

exact_check.py uses Python Fraction only. It constructs P_l by the three-term recurrence, rotates/differentiates them, and diagonalizes each monomial by exact triangular elimination. A separate construction uses barycentric divided differences. Across degrees 0 through 40 and 15 multiplier cases (constants, parity, alternating values within parity, five deterministic arbitrary rational sequences and six single-degree projections), all 615 full coefficient-vector comparisons agree. It also checks 6,615 rational divided-difference inequalities, 33,075 norm-term inequalities, 2,205 exact Legendre coefficient ratios and 205 finite norm sums. The j=1 sharp example is retained explicitly. Complex coefficients follow by linearity; the executable cases themselves are rational real cases.

Actual execution: tool chunk 6133f3, exit 0. Actual output readback: 7e7936, exit 0. No failures occurred in this bounded exact run. Exact code/output and source hashes are preserved, including the full rational sample vector rather than a floating residual. The finite checks are diagnostics; Sections 1-5 supply the general mathematical arguments.

The candidate needs no mathematical correction for the four assertions audited. The stronger estimate (A), the explicit phase/quotient identification, and the distinction between weighted l1 and coefficient-supremum continuity are useful presentation clarifications. Section 7 supplies an additional conditional sharp type law requested by the root after this original check. A noncancellation bound for the complete actual two-wall mismatch remains open. Neither original alternative A nor B is resolved.

## 7. Subsequent root-proposed exponential multiplier extension

Status: ROOT-PROPOSED-EXTENSION_CHECK, independently derived here after the preceding check. This was not an assumption of the original bounded-multiplier candidate, and is not a native verification result or a premise imported from the live signed-transform lane.

**Statement.** Let 0<alpha<1. Suppose q_l is a complex sequence with

    |q_l|<=M alpha^(l+1), l>=1.                          (I)

Then for every sigma>0 its polynomial multiplier extends uniquely to a bounded map

    T_q:E_sigma -> E_(alpha sigma),
    ||T_q f||_(alpha sigma)
       <=M alpha^2 exp(sigma^2/5)||f||_sigma.             (J)

For input coefficients |a_n|<=C sigma^n/n!, the stronger entire bound is

    |T_q f(w)|<=CM alpha^2 exp(sigma^2/5)
                                exp(alpha sigma|w|).   (K)

Consequently an entire input of exponential type tau<infinity has image of type at most alpha tau. Suppose in addition that for some L>=1 and m>0,

    |q_l|>=m alpha^(l+1), l>=L.                         (L)

For every input of positive finite exponential type tau, its image has exactly type alpha tau. Arbitrary zeros or values in the finitely many degrees l<L are allowed, subject to (I); in particular the lower bound is only a high-degree requirement. Conversely an assumed high-degree upper bound can be extended to (I) by enlarging M to cover finitely many defined head values.

**Proof of the upper bound.** In the nodes of (C), put h=n-2j. The smallest spectral index is h+1. By (I), the largest permissible magnitude among those node values is M alpha^(h+2). Applying precisely the same Lagrange argument as before gives

    |q[lambda_(n+1),...,lambda_(h+1)]|
       <=M alpha^(h+2)/(5^j j!).                       (M)

The absolute double sum for |a_n|<=C sigma^n/n! is therefore bounded by

    CM alpha^2 sum_(h,j>=0)
       (alpha sigma|w|)^h/h! * sigma^(2j)/(5^j j!),

which is (K). For the Taylor norm, divide the contribution of each output monomial by the input monomial weight n!/sigma^n. The resulting bound is

    M alpha^(n-2j+2) sigma^n /
                      [(alpha sigma)^(n-2j)5^j j!]
       =M alpha^2 sigma^(2j)/(5^j j!).

Its sum gives (J) for polynomials; completeness and density give the unique bounded extension. Letting sigma decrease to tau in (K), using the coefficient estimates from Section 3 for every sigma>tau, gives the type upper bound.

**Inverse estimate and exactness.** Define a polynomial multiplier r_l by r_l=0 for l<L and r_l=1/q_l for l>=L. It satisfies |r_l|<=m^(-1)alpha^(-(l+1)) for all l. In a node set from (C), the largest permissible magnitude is now at the largest index n+1, giving

    |r[lambda_(n+1),...,lambda_(n-2j+1)]|
       <=m^(-1)alpha^(-(n+2))/(5^j j!).                 (N)

The same absolute summation, or direct Taylor-norm calculation, yields

    T_r:E_eta -> E_(eta/alpha),
    ||T_r F||_(eta/alpha)
       <=m^(-1)alpha^(-2)
                    exp(eta^2/(5alpha^2))||F||_eta,     (O)

and type(T_r F)<=type(F)/alpha for finite-type F. This defines the inverse-side operator directly even though r is unbounded; no theorem limited to bounded multipliers is being applied to r.

Let H be the polynomial spectral projection onto span{S_1',...,S_(L-1)'}. On polynomials, T_r T_q=I-H, since r_l q_l is one in degrees l>=L and zero below. Both sides extend continuously E_sigma to E_sigma by (J),(O) (use eta=alpha sigma), so polynomial density proves the same identity on E_sigma. Also H has finite-dimensional polynomial range on E_sigma: its polynomial values lie in that fixed finite-dimensional subspace, which is closed, and its bounded extension follows from (A). If L=1, H=0 and T_r is a genuine two-sided inverse between E_sigma and E_(alpha sigma).

For a positive-type input f, subtracting the finite polynomial Hf does not change its exponential type: each of f and f-Hf is the other plus a type-zero polynomial, so the usual maximum-modulus triangle inequality gives equality of their positive types. Put F=T_q f. The upper bound already gives type(F)<=alpha tau. The identity f-Hf=T_r F and (O) give

    tau=type(f-Hf)<=type(F)/alpha.

Therefore type(F)=alpha tau. This argument also rules out a zero or type-zero image when tau>0. It requires no positivity or phase regularity of q_l, only the two magnitude bounds. It does not assert a nonzero limit on a particular complex ray, preservation of an indicator function, or a lower bound after subtraction from another function of the same type.

**Application scope.** A proved asymptotic q_l=alpha^(l+1)(1+O(1/l)) supplies (I),(L) after all finite head values are defined. Thus the actual Q_l asymptotic, if taken with its independently justified denominators and the entire quotient identification from Section 5, suffices for exact contraction of the ordinary exponential type of that quotient whenever its type is positive and finite. This does not prove the type of the actual quotient in the first place and does not exclude cancellation in g_b-T_Q g_a. In particular it is not the missing full-sum lower bound and does not decide QTAIL, QTAIL4 or either original obstacle alternative.

**Subsequent exact diagnostic.** decay_check.py checks the new bounds for alpha=1/3,2/3,4/5, degrees 0 through 24, and three amplitude patterns, including signed rational values. Its separate execution, tool chunk 15c091 exit 0, verifies 1,521 decay divided-difference bounds, 1,521 reciprocal bounds, 9,126 changed-norm term bounds and 225 exact inverse compositions. The initial exact_output.json is deliberately unchanged: its no-sharp-contraction scope describes the earlier bounded-multiplier check before this requested extension. Both original code/output and the new decay code/output are retained. Neither finite diagnostic is substituted for the infinite proof.

```


# Complete accompanying file: ROOT_MULTIPLIER_CONTINUITY_CANDIDATE.md

```text
# Root candidate: continuity of the exact diagonal multiplier

Status: new author derivation, NOT_FRESH_VERIFIED. This only justifies an
operator reformulation; it gives no nonlinear lower bound and no QTAIL verdict.
It is independent of any prior scoped PASS. The native signed-transform
lane separately recorded its own triangular formula at13:51:16.747424UTC.

Put S_l(w)=i^(-l)P_l(iw), l>=1, and lambda_l=l(l+1).
The polynomials S_l' satisfy
L S_l'=lambda_l S_l', where L=(1+w^2)d^2+4w d+2.
For any bounded real or complex sequence q_l, define the polynomial operator
T_q S_l'=q_l S_l'. Let M=sup_l |q_l|.

For n>=0 the exact finite-dimensional triangular functional-calculus formula is

    T_q w^n = sum_(j=0)^floor(n/2)
       n!/(n-2j)! q[lambda_(n+1),lambda_(n-1),...,lambda_(n-2j+1)]
                       w^(n-2j).

Here divided differences mean the unique polynomial interpolating the finite
node values q_l, not an assumed analytic interpolation of the entire sequence.
To prove the formula, restrict L to monomials w^n,w^(n-2),... . Its diagonal
entries are the distinct displayed lambda values and its only adjacent
off-diagonal entries are m(m-1). Applying an interpolating polynomial to
this bidiagonal matrix gives the path product n!/(n-2j)! times the node
divided difference. The matrix identity follows first for monomials in L
by induction, equivalently the recursive divided-difference identity, and
then by linearity for the interpolating polynomial. Its eigenvectors are
the corresponding S_l', so this is exactly T_q on this polynomial space.

Within one parity, consecutive nodes have separation
lambda_(l+2)-lambda_l=4l+6>=10. In j+1 such nodes the Lagrange formula gives

    |q[x_0,...,x_j]|
       <= M sum_(h=0)^j 1/(10^j h!(j-h)!)
        = M/(5^j j!).

Therefore, if f(w)=sum_n a_n w^n with |a_n|<=C sigma^n/n!, sigma>0,
then the complete double series defining T_q f is absolutely convergent
and satisfies for every complex w

    sum_(n,j) |a_n| n!/(n-2j)! |q[nodes]| |w|^(n-2j)
       <= CM exp(sigma |w|+sigma^2/5).

Reindex n=h+2j and sum the two ordinary exponential series to obtain the
bound. The Weierstrass theorem gives an entire result and termwise
operations on compact sets. Any entire function of finite exponential type
has such a coefficient bound after choosing sigma strictly larger than its
type: Cauchy's estimate optimized at radius n/tau gives a factor O(sqrt n)
times tau^n/n!, absorbed by sigma^n/n! when type<tau<sigma.

This proves a continuous polynomial extension of the multiplier on each
such coefficient class; it does NOT by itself identify the extension with
a different infinite spectral prescription. That identification requires
showing the actual Legendre partial sums converge in a suitable coefficient
class, or directly proving the justified interchange of their exact
coefficient expansions. The actual factorial Legendre estimates should
make this check possible, but it is not silently assumed here.

For the actual Q_l=y_l(b)/y_l(a), boundedness additionally needs every
low-degree denominator defined; M96R explicitly identified this prerequisite
as missing in its submitted proof, and M97 is adding its elementary
nonvanishing proof. Even once that is repaired, the estimate above has
type bound sigma, not alpha sigma. Thus it neither computes the exact
radial type contraction nor excludes cancellation in the complete actual
two-wall mismatch. Those are the important remaining steps.

## Subsequent completion of the spectral identification

The preceding open identification can be checked for the actual factorial
Legendre class as follows. Define the Taylor norm
||f||_sigma=sum_n |a_n| n!/sigma^n. The polynomial coefficient formula gives

    ||S_l'||_sigma <= (2l-1)!! sigma^(-(l-1)) exp(sigma^2/2).

Indeed, relative to its leading-degree contribution, the term of degree
l-2s-1 contributes

    sigma^(2s)/s! * l!/(l-s)! * (2l-2s)!/(2l)!
       = sigma^(2s)/s! product_(v=0)^(s-1) 1/[2(2l-2v-1)]
       <= (sigma^2/2)^s/s!.

The allowed indices have l-2s-1>=0; no negative-degree derivative term is
included. Summing proves the bound. Since (2l-1)!! <= 2^l l!, actual
coefficients |g_l|<=C K^l/l! yield convergence of sum_l g_l S_l' in this
norm whenever sigma>2K. The same holds for sum_l q_l g_l S_l' since q is
bounded. The previous absolute Taylor bound, applied to any input with
Taylor norm eta, yields output bounded by eta M exp(sigma |w|+sigma^2/5).
It therefore sends convergence in the Taylor norm to uniform convergence
on compact sets. Applying it to these Legendre partial sums proves that
its entire extension equals the original spectral multiplier on the actual
factorial Legendre class. This resolves the earlier identification question
within exactly that class. It still proves no sharp type contraction or
nonlinear cancellation lower bound. All of this remains an unverified
root candidate, pending inclusion in a complete fresh-checked proof if used.
```


# Complete accompanying file: block_02_certificate.json

```text
{
  "certificate_kind": "EXACT_INTEGER_INTERVAL_FINITE_BLOCK_PLUS_RATIONAL_TAIL",
  "source_sha256": "1e610f184a32b7c0f21cd182fd8f328497c191baa6f9c24cc68e56e9b208ee35",
  "block": "02",
  "arithmetic_scale": "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
  "endpoint_interpretation": "each stored endpoint integer is divided by arithmetic_scale",
  "python": "3.12.14 (main, Aug 25 2026, 14:01:42) [MSC v.1944 64 bit (AMD64)]",
  "root_intervals": [
    [
      "449340945790906417530788092728032208221558387229004080289582396192695030000000000000000000000000000000000000000",
      "449340945790906417530788092728032208221558387229004080289582396192695040000000000000000000000000000000000000000"
    ],
    [
      "772525183693770716419506893306298662637815930461079118664932821672964500000000000000000000000000000000000000000",
      "772525183693770716419506893306298662637815930461079118664932821672964510000000000000000000000000000000000000000"
    ]
  ],
  "root_endpoint_function_intervals": [
    [
      [
        "6402443449220833959996122159981419537112",
        "6402443449220833959996122159981419538163"
      ],
      [
        "-37458608756183952991486904875424038251328",
        "-37458608756183952991486904875424038250298"
      ]
    ],
    [
      [
        "-1289163635082723307363767905641444430450",
        "-1289163635082723307363767905641444428045"
      ],
      [
        "75324148504585532144072906534568343844948",
        "75324148504585532144072906534568343847394"
      ]
    ]
  ],
  "all_d_0_through_131_certified_nonzero": true,
  "finite_head_degrees": [
    2,
    129
  ],
  "finite_inverse_norm_bound": "1000000 (complex l1 coefficient norm)",
  "sharper_inverse_bound_rational": "13",
  "computed_inverse_bound_numerator": "1290895963803409619158796325908867589164476620047623324326475672206560275204328465338342487524576939611858352622",
  "tail_operator_bound": "1e-100",
  "neumann_product_bound": "1e-94",
  "tail_exact_rational": [
    "794889263257962974796277498092801308291525640763748664903194643469338087775424965801409745320266996710649718116931109481559848982586784968419475084821084743272680947722675151641735826243378403750534655587182832000457137589153821622272",
    "3514585452841575965578719126610068618549265292574966641316004750110362768790613952744233512424024411717780616544156370509443814653452620333154914294028579501772865073101919559631976574152351323891282805435585522750476786279280066769180463127102042557822810216394057312743326360623977853818927585731874666848771980514850198899030789292632074371876000672207271562226517797609586622870859236610405943871027280343853435663168945545887297108218525823709971724715127017364679762323476097662933170795440673828125"
  ],
  "blocks": [
    {
      "parity": 0,
      "degrees": [
        2,
        4,
        6,
        8,
        10,
        12,
        14,
        16,
        18,
        20,
        22,
        24,
        26,
        28,
        30,
        32,
        34,
        36,
        38,
        40,
        42,
        44,
        46,
        48,
        50,
        52,
        54,
        56,
        58,
        60,
        62,
        64,
        66,
        68,
        70,
        72,
        74,
        76,
        78,
        80,
        82,
        84,
        86,
        88,
        90,
        92,
        94,
        96,
        98,
        100,
        102,
        104,
        106,
        108,
        110,
        112,
        114,
        116,
        118,
        120,
        122,
        124,
        126,
        128
      ],
      "pivots": [
        [
          [
            "-57667185478986515966572213730224928506090996161186453379729207723785351485227214902980840512556573473539512239",
            "-57667185478986515966572213730224928506090996161186453379729207723036432223882503147964733423786635903713473603"
          ],
          [
            "44432570744766753350222207148059299907597920940676089573024033088128151396944119111238904428497024025733617372",
            "44432570744766753350222207148059299907597920940676089573024033088441412059627264893595578480742615939598081592"
          ]
        ],
        [
          [
            "-42780094363947218406514750838194306063916132758164679310426639761140349738311745966684242727948504470000949986",
            "-42780094363947218406514750838194306063916132758164679310426639758439899240536622370899270413064115476554959897"
          ],
          [
            "299587224391236763987691887360950728701198808503070053774821152614415063938898014769451113005272395151066013263",
            "299587224391236763987691887360950728701198808503070053774821152617444899544343049544711895311676372521354376169"
          ]
        ],
        [
          [
            "347996039099525087389856472078610647008130956498410118469297943770338071862597682851503521738623202711310752371",
            "347996039099525087389856472078610647008130956498410118469297943774186650055461230816304594428112152359435351010"
          ],
          [
            "78267435710873942692439164971029380988254419186345475094041931534294061115182337015103486470698852268720150448",
            "78267435710873942692439164971029380988254419186345475094041931539039668545565500064291835681255847060647927099"
          ]
        ],
        [
          [
            "151178095046626091836059816438856702785590578077308415654178226146578623102061280902997568087538863954062835521",
            "151178095046626091836059816438856702785590578077308415654178226148339697899067853126712696254972068007949869102"
          ],
          [
            "-95004866699208167170441284863409104228300468797246223045152881929192831691001249716975620992635529141078064590",
            "-95004866699208167170441284863409104228300468797246223045152881925809090539847979489047072920126035538588662068"
          ]
        ],
        [
          [
            "102019708499789383476352661887123173056010036560994856236953924936665319965194004042348439357274709963188369330",
            "102019708499789383476352661887123173056010036560994856236953924936874008905500741016312187322617757998374890878"
          ],
          [
            "-13047989932798844259429686924720520899469743227915842058272241885206898919649803331209618400229462668826818713",
            "-13047989932798844259429686924720520899469743227915842058272241884223865102903935943273025276626031220964146917"
          ]
        ],
        [
          [
            "100017205736078892940355689119139316280929689460653272513271725379552062027613578574188687792678986842723553445",
            "100017205736078892940355689119139316280929689460653272513271725379554032469278249008030683321896039653503679505"
          ],
          [
            "-481787242823740078917016228135775025669813912226950798142926791363483810366000361994798241369594199896173014",
            "-481787242823740078917016228135775025669813912226950798142926791314014389193615619891544792115328729968140747"
          ]
        ],
        [
          [
            "100000007089323387712778735610165594731465129472887068560954179024538259604282084844996637179766152094856780280",
            "100000007089323387712778735610165594731465129472887068560954179024538261054216976548644786852978887691417368674"
          ],
          [
            "-6062461323905372182829411140897559306582278366855913695488169340639063650505107364555761786206380978942488",
            "-6062461323905372182829411140897559306582278366855913695488169339692660634146596260171618458297519187803246"
          ]
        ],
        [
          [
            "100000000000522827584812798843043246510566330582569131565853141762041292865285548919660468447619749335576666416",
            "100000000000522827584812798843043246510566330582569131565853141762041292865448327898263978183437531010696003963"
          ],
          [
            "-36912509904919663956540481355832440219633737663194387339117524739121551286402342554615088791093399307678",
            "-36912509904919663956540481355832440219633737663194387339117524731246111907619778429563167583555505783869"
          ]
        ],
        [
          [
            "100000000000000010572253668962743782676525359460577581634817665497651484656028629621790472268273265240987253059",
            "100000000000000010572253668962743782676525359460577581634817665497651484656028634078407198366952828248777097886"
          ],
          [
            "-125316188171685617857837297917177750408617729352849284498648856177449907549597138306809912614899637619",
            "-125316188171685617857837297917177750408617729352849284498648856143564135332034221927557673093453695309"
          ]
        ],
        [
          [
            "100000000000000000000072773728108834266469974688541912930863804315839072044941293597621927947821378438574596878",
            "100000000000000000000072773728108834266469974688541912930863804315839072044941293597660581232344064940991705818"
          ],
          [
            "-258438869651400757313074681045900994345140652944673214822974963944327439831835722560194878352420158",
            "-258438869651400757313074681045900994345140652944673214822974963860137482072380338045303666737632741"
          ]
        ],
        [
          [
            "100000000000000000000000000197084648890296092783524718772030705033120853249777204884649912044863845279227088952",
            "100000000000000000000000000197084648890296092783524718772030705033120853249777204884649912170531668562255242727"
          ],
          [
            "-344164090461149721161652895611453767909400061281473372082372716846311133711982642377841768211552",
            "-344164090461149721161652895611453767909400061281473372082372716716001408681798433545720855108459"
          ]
        ],
        [
          [
            "100000000000000000000000000000000233684363723449027587775158072288973004688334603176907465007639239445772404995",
            "100000000000000000000000000000000233684363723449027587775158072288973004688334603176907465007639412905063850657"
          ],
          [
            "-310084290676882175268746808480708396454342907623613456095593714401204014819464442833982476056",
            "-310084290676882175268746808480708396454342907623613456095593714268298235977451350716167307679"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000131834344267551085949436228255452540867173526729553775431216041037502785",
            "100000000000000000000000000000000000000131834344267551085949436228255452540867173526729553775431221743527360223"
          ],
          [
            "-196150387716238827378166726056426360813246112423052302598892960525924493878318354244961459",
            "-196150387716238827378166726056426360813246112423052302598892960432635470929967945800637623"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000037839285058763339473894501174036125194470014038875373053122397778",
            "100000000000000000000000000000000000000000000037839285058763339473894501174036125194470014038875426177782980815"
          ],
          [
            "-89793526169650112790905998581656338618402131257851894238359019040933895399927680233975",
            "-89793526169650112790905998581656338618402131257851894238359018994275158203917876254404"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000000005839827587001436101458399987807501183416515188576235488720",
            "100000000000000000000000000000000000000000000000000005839827587001436101458399987807501183416515678875015993302"
          ],
          [
            "-30509157218479772667139702529553591490963561912468602086835158250314118892183459660",
            "-30509157218479772667139702529553591490963561912468602086835158233204410764456567092"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000000000000000507726819247710914672714356756197206011632054287626",
            "100000000000000000000000000000000000000000000000000000000000507726819247710914672714356756197210503118844023110"
          ],
          [
            "-7860912673689372032288171442833133958280357851156475508170267824746808439936226",
            "-7860912673689372032288171442833133958280357851156475508170267812627824731564550"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000000000000000000000025878021322575745865164906058037206486235583",
            "100000000000000000000000000000000000000000000000000000000000000000025878021322575745865164906098935608733262089"
          ],
          [
            "-1564608895049464465316622671129268292335023589811264932887311804148233815860",
            "-1564608895049464465316622671129268292335023589811264932887270905084295048423"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000000000000000000000000000000800353695849302383229702172827832067",
            "100000000000000000000000000000000000000000000000000000000000000000000000000800353695849302383600281049432005948"
          ],
          [
            "-244469654258603836998552813905919034663719810514573364091461688569435904",
            "-244469654258603836998552813905919034663719810514573363720882811856390611"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000015480758295186680984442435403",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000015480758298530761583109474922"
          ],
          [
            "-30414703472871552065982146393622505842525335972788469636587031267681",
            "-30414703472871552065982146393622505842525335972785125555988364213979"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000191369607615844622922",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000221442823445186145646"
          ],
          [
            "-3050974709241272035796807973122313618486871928614634454357152712",
            "-3050974709241272035796807973122313618486871898541418625015629986"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001493965818374",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000269660380918640334512"
          ],
          [
            "-249554163618182391512554568144320973583027681205760280896485",
            "-249554163618182391512554568144320973582758020826335606380346"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000008220",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000002411968295617027755490"
          ],
          [
            "-16812988958969623905978608719004296455701392957318199186",
            "-16812988958969623905978608719004294043733097340290451916"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000021527444212908087958068"
          ],
          [
            "-941546207757155843867917457194912662767323879310250",
            "-941546207757155843867917457173385218554415791352180"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000191779726776020260704014"
          ],
          [
            "-44193270460292581996790713570990665734879578466",
            "-44193270460292581996790521791263889714618874451"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000001705707043625828318634401"
          ],
          [
            "-1751765930312001783344510792656345198828213",
            "-1751765930312001781638803749030516880193811"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000015148978936494823372082926"
          ],
          [
            "-59049369342608690689909393630238961114",
            "-59049369342593541710972898806866878187"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000134372931207935029386893460"
          ],
          [
            "-1703518968379035979681843744970452",
            "-1703518834006104771746814358076990"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000001190559913611333285757785719"
          ],
          [
            "-43324503381028476193345284059",
            "-42133943467417142907587498337"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000010537908423331651306137225705"
          ],
          [
            "-10537908423331651306137225704",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999998",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000093189424771284753711636071055"
          ],
          [
            "-93189424771284753711636071055",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999260290441937304961464974710140",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000823430877086597752359288084220"
          ],
          [
            "-823430877086597752359288084220",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999992729401958312114361600115499571",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000007270598041687885638399884500429"
          ],
          [
            "-7270598041687885638399884500429",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999935845745714476460320301451545177",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000064154254285523539679698548454823"
          ],
          [
            "-64154254285523539679698548454823",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999434256781366983447132026337062042",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000565743218633016552867973662937958"
          ],
          [
            "-565743218633016552867973662937958",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999995013739628065949969379802261554420",
            "100000000000000000000000000000000000000000000000000000000000000000000000000004986260371934050030620197738445580"
          ],
          [
            "-4986260371934050030620197738445580",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999956074903495815402369222197109368983",
            "100000000000000000000000000000000000000000000000000000000000000000000000000043925096504184597630777802890631017"
          ],
          [
            "-43925096504184597630777802890631017",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999613231706970289383223974504363915310",
            "100000000000000000000000000000000000000000000000000000000000000000000000000386768293029710616776025495636084690"
          ],
          [
            "-386768293029710616776025495636084690",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999996595874293027617150995750649282362411",
            "100000000000000000000000000000000000000000000000000000000000000000000000003404125706972382849004249350717637589"
          ],
          [
            "-3404125706972382849004249350717637589",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999970050373790419027236985780144463368783",
            "100000000000000000000000000000000000000000000000000000000000000000000000029949626209580972763014219855536631217"
          ],
          [
            "-29949626209580972763014219855536631217",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999736596628907378341902217171641926836655",
            "100000000000000000000000000000000000000000000000000000000000000000000000263403371092621658097782828358073163345"
          ],
          [
            "-263403371092621658097782828358073163345",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999997684167924103224595988803399572604874951",
            "100000000000000000000000000000000000000000000000000000000000000000000002315832075896775404011196600427395125049"
          ],
          [
            "-2315832075896775404011196600427395125049",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999979645559076592891546876421238239403749306",
            "100000000000000000000000000000000000000000000000000000000000000000000020354440923407108453123578761760596250694"
          ],
          [
            "-20354440923407108453123578761760596250694",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999821150708760159552776173026893265430909823",
            "100000000000000000000000000000000000000000000000000000000000000000000178849291239840447223826973106734569090177"
          ],
          [
            "-178849291239840447223826973106734569090177",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999998428914337639181105488986679415055276580716",
            "100000000000000000000000000000000000000000000000000000000000000000001571085662360818894511013320584944723419284"
          ],
          [
            "-1571085662360818894511013320584944723419284",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999986202354616393321759888152660529155526902080",
            "100000000000000000000000000000000000000000000000000000000000000000013797645383606678240111847339470844473097920"
          ],
          [
            "-13797645383606678240111847339470844473097920",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999878853816211828129315277619208419659036702212",
            "100000000000000000000000000000000000000000000000000000000000000000121146183788171870684722380791580340963297788"
          ],
          [
            "-121146183788171870684722380791580340963297788",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999998936541144739585963346611063076600640964907237",
            "100000000000000000000000000000000000000000000000000000000000000001063458855260414036653388936923399359035092763"
          ],
          [
            "-1063458855260414036653388936923399359035092763",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999990666515053026004613629014459172210555200669592",
            "100000000000000000000000000000000000000000000000000000000000000009333484946973995386370985540827789444799330408"
          ],
          [
            "-9333484946973995386370985540827789444799330408",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999918099859380051135989317888233650951845885465823",
            "100000000000000000000000000000000000000000000000000000000000000081900140619948864010682111766349048154114534177"
          ],
          [
            "-81900140619948864010682111766349048154114534177",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999281464578665366578973851808603630936831664511667",
            "100000000000000000000000000000000000000000000000000000000000000718535421334633421026148191396369063168335488333"
          ],
          [
            "-718535421334633421026148191396369063168335488333",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999993697119486051303346347685641571032493787639673178",
            "100000000000000000000000000000000000000000000000000000000000006302880513948696653652314358428967506212360326822"
          ],
          [
            "-6302880513948696653652314358428967506212360326822",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999944720819349181830423845920038103070348953127528049",
            "100000000000000000000000000000000000000000000000000000000000055279180650818169576154079961896929651046872471951"
          ],
          [
            "-55279180650818169576154079961896929651046872471951",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999515247902609705921885709530476104069983830083830361",
            "100000000000000000000000000000000000000000000000000000000000484752097390294078114290469523895930016169916169639"
          ],
          [
            "-484752097390294078114290469523895930016169916169639",
            "484752097390294078114290469523895930016169916169639"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999995749725104933976025579684659182238149350349909829221",
            "100000000000000000000000000000000000000000000000000000000004250274895066023974420315340817761850649650090170779"
          ],
          [
            "-4250274895066023974420315340817761850649650090170779",
            "4250274895066023974420315340817761850649650090170779"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999962738790927564354471082038207294575032433090181128194",
            "100000000000000000000000000000000000000000000000000000000037261209072435645528917961792705424967566909818871806"
          ],
          [
            "-37261209072435645528917961792705424967566909818871806",
            "37261209072435645528917961792705424967566909818871806"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999673380133182593549196698812524094348582264978734967002",
            "100000000000000000000000000000000000000000000000000000000326619866817406450803301187475905651417735021265032998"
          ],
          [
            "-326619866817406450803301187475905651417735021265032998",
            "326619866817406450803301187475905651417735021265032998"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999997137293064827052318673389160291061961669023603454529895",
            "100000000000000000000000000000000000000000000000000000002862706935172947681326610839708938038330976396545470105"
          ],
          [
            "-2862706935172947681326610839708938038330976396545470105",
            "2862706935172947681326610839708938038330976396545470105"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999974912203148277500108207494469849294542506280575308906512",
            "100000000000000000000000000000000000000000000000000000025087796851722499891792505530150705457493719424691093488"
          ],
          [
            "-25087796851722499891792505530150705457493719424691093488",
            "25087796851722499891792505530150705457493719424691093488"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999780162378545222645772259035334312230983425182064542108011",
            "100000000000000000000000000000000000000000000000000000219837621454777354227740964665687769016574817935457891989"
          ],
          [
            "-219837621454777354227740964665687769016574817935457891989",
            "219837621454777354227740964665687769016574817935457891989"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999998073816259036090185445704672088721992946269869848486375063",
            "100000000000000000000000000000000000000000000000000001926183740963909814554295327911278007053730130151513624937"
          ],
          [
            "-1926183740963909814554295327911278007053730130151513624937",
            "1926183740963909814554295327911278007053730130151513624937"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999983124688349764401832539118302071729200266104897389525936401",
            "100000000000000000000000000000000000000000000000000016875311650235598167460881697928270799733895102610474063599"
          ],
          [
            "-16875311650235598167460881697928270799733895102610474063599",
            "16875311650235598167460881697928270799733895102610474063599"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999852168722272259771993458047603443598625539906481296169125440",
            "100000000000000000000000000000000000000000000000000147831277727740228006541952396556401374460093518703830874560"
          ],
          [
            "-147831277727740228006541952396556401374460093518703830874560",
            "147831277727740228006541952396556401374460093518703830874560"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999998705079184650217098765925168910151037015391896938172288678554",
            "100000000000000000000000000000000000000000000000001294920815349782901234074831089848962984608103061827711321446"
          ],
          [
            "-1294920815349782901234074831089848962984608103061827711321446",
            "1294920815349782901234074831089848962984608103061827711321446"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999988658141137561564630146724902538813917526380114050910450206702",
            "100000000000000000000000000000000000000000000000011341858862438435369853275097461186082473619885949089549793298"
          ],
          [
            "-11341858862438435369853275097461186082473619885949089549793298",
            "11341858862438435369853275097461186082473619885949089549793298"
          ]
        ]
      ],
      "multipliers": [
        [
          [
            "0",
            "0"
          ],
          [
            "0",
            "0"
          ]
        ],
        [
          [
            "-15305686611221181537310697730133036752151627512674637598111567311905177305023982360403240259840048882835443729",
            "-15305686611221181537310697730133036752151627512674637598111567311363603250197734347076053507960737945195315755"
          ],
          [
            "2618601693474603671987540840850263712356269897437987127275688624708257092272016296759827245541013729845930246",
            "2618601693474603671987540840850263712356269897437987127275688624982430106970386929475842209177170508826248901"
          ]
        ],
        [
          [
            "-32444541718998595233502341475281077986722962619252601387235357487689452492890462240734094519497294835992272619",
            "-32444541718998595233502341475281077986722962619252601387235357486350420940176612159770793196831865208627339884"
          ],
          [
            "20385067313607786783646329344101957126573081432769254036493437619804480999486994983004093431905528389448548499",
            "20385067313607786783646329344101957126573081432769254036493437620795045690672086557376840852992684246058582514"
          ]
        ],
        [
          [
            "-59226611591796575490537392588447478202016814032003817060380373979922547616801494782938187933483342386715546276",
            "-59226611591796575490537392588447478202016814032003817060380373977229022063660394044230208933222449467863913849"
          ],
          [
            "30925986316645301109013870440624028206541432073439058081861257044640163921351562860355167126579560185536731157",
            "30925986316645301109013870440624028206541432073439058081861257046724672935649422381046636105413218651713078806"
          ]
        ],
        [
          [
            "-46725370622036438322468863986070631121699938829720535938443404319696366828291561221871710560241188781898004452",
            "-46725370622036438322468863986070631121699938829720535938443404315789162426829372646486021470053767702139813996"
          ],
          [
            "37986880864460229444226165491861584303397066498931940479814091169967689455475202908178672091565340826896793518",
            "37986880864460229444226165491861584303397066498931940479814091173518310376650880718351003099349090744654043285"
          ]
        ],
        [
          [
            "-1771941968028837501943139414520320483777831092697151204934989618034124293836691231894279078881764732766343222",
            "-1771941968028837501943139414520320483777831092697151204934989617809891106741282580320856338317166584160343384"
          ],
          [
            "11366219980338350811650222863375516937960999165234826151166954392920870724310822973424045768818557156652263005",
            "11366219980338350811650222863375516937960999165234826151166954393720436933923667716705100150259017974908106753"
          ]
        ],
        [
          [
            "-2001540925517717249693256225253370692107354802080627605253156679908481609229577488496439763687553537607029",
            "-2001540925517717249693256225253370692107354802080627605253156679508772193483424382878111635402388611229004"
          ],
          [
            "363654333250625179547908343994046234016940160117189685536675159812265928214803339512357558571269557185057864",
            "363654333250625179547908343994046234016940160117189685536675159853916111672503651569454120335035402481761484"
          ]
        ],
        [
          [
            "-299787067480495013758208341881795478762193400425167002703827646130399649623407928427943488125241450149",
            "-299787067480495013758208341881795478762193400425167002703827646038843431411150446139047729374390851636"
          ],
          [
            "4429975318620891755175337079821536858081518368755846099474496554050053137676990843582342812295760446350177",
            "4429975318620891755175337079821536858081518368755846099474496554809460458171453511681479396412433649992369"
          ]
        ],
        [
          [
            "-10856877799760348563696992481772358846626282144092634020403246913304062095811535523214992861785468",
            "-10856877799760348563696992481772358846626282144092634020403246908782634492562293364549226607389657"
          ],
          [
            "26749519263794002403793265671167631136080424464684622243557269118374465015352577558466395409982815342309",
            "26749519263794002403793265671167631136080424464684622243557269124507126565880106224370549803363412637698"
          ]
        ],
        [
          [
            "-123454819536947618681658143193836606385581987893015131348481251246860408682038679922620519522",
            "-123454819536947618681658143193836606385581987893015131348481251181770916589156925791543319543"
          ],
          [
            "90599300983651079774356760460978058746736836415607378159253553785689983245768658728343224650717853193",
            "90599300983651079774356760460978058746736836415607378159253553811614779951841519258302495856514828905"
          ]
        ],
        [
          [
            "-520432426155768646262333915252586476122796274768521698404123435074619052618796503553744",
            "-520432426155768646262333915252586476122796274768521698404123434744149162806619512321628"
          ],
          [
            "186811403304222149246488190882773861400339039237709398790612970621722247865324471301500262200286339",
            "186811403304222149246488190882773861400339039237709398790612970685413184740571108129343219949240995"
          ]
        ],
        [
          [
            "-917204499568901444500780705160182195080872429815641006569594500588518681714609223",
            "-917204499568901444500780705160182195080872429815641006569594499911455523851225578"
          ],
          [
            "248964697796823031974974212644495286560458442831391082672538275968313105816477260782275750219487",
            "248964697796823031974974212644495286560458442831391082672538276066162429101190430770222109829538"
          ]
        ],
        [
          [
            "-741105233049197167927906036601124387212531663145626091918693716324832659957",
            "-741105233049197167927906036601124387212531663145626091918693715157817175701"
          ],
          [
            "224567191865780506052532579524926394986306171288578817351913986448065224598962547380846038995",
            "224567191865780506052532579524926394986306171288578817351913986547358006146659215295634370543"
          ]
        ],
        [
          [
            "-295491766302173085369698781175846008358009104234519904225685665702554",
            "-295491766302173085369698781175846008358009104234519904220530777614941"
          ],
          [
            "142236675528897129188535548905272878042816255763904046232999030244514221668238046784224314",
            "142236675528897129188535548905272878042816255763904046232999030313963739139572170042990516"
          ]
        ],
        [
          [
            "-61748144859804737257150572101283287701534602199541467881890198",
            "-61748144859804737257150572101283287701534602199493498109120528"
          ],
          [
            "65197942786806417063281785715472775531963452084724251554377634086559622369662344454879",
            "65197942786806417063281785715472775531963452084724251554377634121208551792020580835955"
          ]
        ],
        [
          [
            "-7112004372669797068714242280821395770134062222248459752",
            "-7112004372669797068714242280821395770133619893240724836"
          ],
          [
            "22180501627492357244223349686333073128124414038567806037809591212791074905109465584",
            "22180501627492357244223349686333073128124414038567806037809591225474347817188912973"
          ]
        ],
        [
          [
            "-471245422949798014019873095637443489863474467212",
            "-471245422949798014019873095637439440705692466640"
          ],
          [
            "5721905553233191762713212839849638881951486180933990516187289607156561962962563",
            "5721905553233191762713212839849638881951486180933990516187289617576707695278461"
          ]
        ],
        [
          [
            "-18638617553856710412900989618085803484193",
            "-18638617553856710412900952768841338458256"
          ],
          [
            "1140169872646662392249607998327504282498172840185333519450244970365269889558",
            "1140169872646662392249607998327504282498172840185333519450281820099198136110"
          ]
        ],
        [
          [
            "-454417910427055960563651432631931",
            "-454417910427055626834019293483984"
          ],
          [
            "178341755629898890220353906982594994500958882234318318673666884324438282",
            "178341755629898890220353906982594994500958882234318319007396516544069614"
          ]
        ],
        [
          [
            "-7025184735979013782962899",
            "-7025181725628047255071323"
          ],
          [
            "22209810092910633411857122239139894012913084940805797152927247352005",
            "22209810092910633411857122239139894012913084940808807503893775254061"
          ]
        ],
        [
          [
            "-27130901374794359081",
            "-68036511980727929"
          ],
          [
            "2229992656925284986807430200893284281146550780842402647871170510",
            "2229992656925284986807430200893284281146550807905267510684801664"
          ]
        ],
        [
          [
            "-242597514562316470970",
            "-455585980"
          ],
          [
            "182559960128959152298662407406800105533282411253145697164237",
            "182559960128959152298662407406800105533525008767707558049227"
          ]
        ],
        [
          [
            "-2169370781055166862285",
            "-1"
          ],
          [
            "12309372420969167721802470615883869947512445751612279610",
            "12309372420969167721802470615883872116883226806779141894"
          ]
        ],
        [
          [
            "-19358073431852921095789",
            "0"
          ],
          [
            "689857399859881126705651761533227114176058680251989",
            "689857399859881126705651761552585187607911601347781"
          ]
        ],
        [
          [
            "-172421653344167339608230",
            "0"
          ],
          [
            "32402530107515545727720872619534875569676125503",
            "32402530107515545727721045041188219737015733735"
          ]
        ],
        [
          [
            "-1533285390281660979026176",
            "0"
          ],
          [
            "1285239775335248520345391639459697752307747",
            "1285239775335248521878677029741358731333925"
          ]
        ],
        [
          [
            "-13615693546213162393056755",
            "0"
          ],
          [
            "43350142788103619756511086430203906737",
            "43350142788117235450057299592596963494"
          ]
        ],
        [
          [
            "-120757237661721866993836710",
            "0"
          ],
          [
            "1251332746672786425265194596864407",
            "1251332867430024086987061590701120"
          ]
        ],
        [
          [
            "-1069802675949611418763949014",
            "0"
          ],
          [
            "31024277602538731144154521297",
            "32094080278488342562918470314"
          ]
        ],
        [
          [
            "-9468105747382039887373276696",
            "2"
          ],
          [
            "-2",
            "9468105747382039887373276696"
          ]
        ],
        [
          [
            "-83721319023902713824262794363",
            "2"
          ],
          [
            "-2",
            "83721319023902713824262794363"
          ]
        ],
        [
          [
            "-739709558062695038535025289861",
            "739709558062695038535025289861"
          ],
          [
            "-2",
            "739709558062695038535025289861"
          ]
        ],
        [
          [
            "-6530888483625190599864859210572",
            "6530888483625190599864859210572"
          ],
          [
            "-2",
            "6530888483625190599864859210572"
          ]
        ],
        [
          [
            "-57623365801898349079833689244255",
            "57623365801898349079833689244255"
          ],
          [
            "-2",
            "57623365801898349079833689244255"
          ]
        ],
        [
          [
            "-508119852831118203788139973693707",
            "508119852831118203788139973693707"
          ],
          [
            "-2",
            "508119852831118203788139973693707"
          ]
        ],
        [
          [
            "-4478140519102931826832057764751877",
            "4478140519102931826832057764751877"
          ],
          [
            "-2",
            "4478140519102931826832057764751877"
          ]
        ],
        [
          [
            "-39446955985081665803945745125879144",
            "39446955985081665803945745125879144"
          ],
          [
            "-2",
            "39446955985081665803945745125879144"
          ]
        ],
        [
          [
            "-347321337044628950972079750510205550",
            "347321337044628950972079750510205550"
          ],
          [
            "-2",
            "347321337044628950972079750510205550"
          ]
        ],
        [
          [
            "-3056804369927753898032169600207432043",
            "3056804369927753898032169600207432043"
          ],
          [
            "-2",
            "3056804369927753898032169600207432043"
          ]
        ],
        [
          [
            "-26892821839653218864982050255329199178",
            "26892821839653218864982050255329199178"
          ],
          [
            "-2",
            "26892821839653218864982050255329199178"
          ]
        ],
        [
          [
            "-236510549252968439232800778102743964171",
            "236510549252968439232800778102743964171"
          ],
          [
            "-2",
            "236510549252968439232800778102743964171"
          ]
        ],
        [
          [
            "-2079321526643806964778395822324651160882",
            "2079321526643806964778395822324651160882"
          ],
          [
            "-2",
            "2079321526643806964778395822324651160882"
          ]
        ],
        [
          [
            "-18275119396763301488345182939435945089816",
            "18275119396763301488345182939435945089816"
          ],
          [
            "-2",
            "18275119396763301488345182939435945089816"
          ]
        ],
        [
          [
            "-160574171843077145735481790167298624000365",
            "160574171843077145735481790167298624000365"
          ],
          [
            "-2",
            "160574171843077145735481790167298624000365"
          ]
        ],
        [
          [
            "-1410511490517741748775531530417646099418923",
            "1410511490517741748775531530417646099418923"
          ],
          [
            "-2",
            "1410511490517741748775531530417646099418923"
          ]
        ],
        [
          [
            "-12387133893088936491336315809053198373679001",
            "12387133893088936491336315809053198373679001"
          ],
          [
            "-2",
            "12387133893088936491336315809053198373679001"
          ]
        ],
        [
          [
            "-108759049895082934193386064982527142589618791",
            "108759049895082934193386064982527142589618791"
          ],
          [
            "-2",
            "108759049895082934193386064982527142589618791"
          ]
        ],
        [
          [
            "-954699805365331102460002871940872216445473976",
            "954699805365331102460002871940872216445473976"
          ],
          [
            "-2",
            "954699805365331102460002871940872216445473976"
          ]
        ],
        [
          [
            "-8378785141608664283910982668886917228353856436",
            "8378785141608664283910982668886917228353856436"
          ],
          [
            "-2",
            "8378785141608664283910982668886917228353856436"
          ]
        ],
        [
          [
            "-73521355478340199726771129097462130925760677745",
            "73521355478340199726771129097462130925760677745"
          ],
          [
            "-2",
            "73521355478340199726771129097462130925760677745"
          ]
        ],
        [
          [
            "-645014065856293221299377062298906932242574810592",
            "645014065856293221299377062298906932242574810592"
          ],
          [
            "-2",
            "645014065856293221299377062298906932242574810592"
          ]
        ],
        [
          [
            "-5657866448092403432352937296130060573969785516234",
            "5657866448092403432352937296130060573969785516234"
          ],
          [
            "-2",
            "5657866448092403432352937296130060573969785516234"
          ]
        ],
        [
          [
            "-49621314202725766143801142665766869077077086955721",
            "49621314202725766143801142665766869077077086955721"
          ],
          [
            "-2",
            "49621314202725766143801142665766869077077086955721"
          ]
        ],
        [
          [
            "-435130783187568311970489326858129060939092829213922",
            "435130783187568311970489326858129060939092829213922"
          ],
          [
            "-435130783187568311970489326858129060939092829213922",
            "435130783187568311970489326858129060939092829213922"
          ]
        ],
        [
          [
            "-3815144111878455662449826013959632789710557260956861",
            "3815144111878455662449826013959632789710557260956861"
          ],
          [
            "-3815144111878455662449826013959632789710557260956861",
            "3815144111878455662449826013959632789710557260956861"
          ]
        ],
        [
          [
            "-33446064960557189866468135778745792177856352557914949",
            "33446064960557189866468135778745792177856352557914949"
          ],
          [
            "-33446064960557189866468135778745792177856352557914949",
            "33446064960557189866468135778745792177856352557914949"
          ]
        ],
        [
          [
            "-293173801856849260936833051697159859239878668707118053",
            "293173801856849260936833051697159859239878668707118053"
          ],
          [
            "-293173801856849260936833051697159859239878668707118053",
            "293173801856849260936833051697159859239878668707118053"
          ]
        ],
        [
          [
            "-2569533133316098420389777788011778179091097727838352056",
            "2569533133316098420389777788011778179091097727838352056"
          ],
          [
            "-2569533133316098420389777788011778179091097727838352056",
            "2569533133316098420389777788011778179091097727838352056"
          ]
        ],
        [
          [
            "-22518263718406401471402727742138927278402621696852741457",
            "22518263718406401471402727742138927278402621696852741457"
          ],
          [
            "-22518263718406401471402727742138927278402621696852741457",
            "22518263718406401471402727742138927278402621696852741457"
          ]
        ],
        [
          [
            "-197319357736370952756338236923548841738172196238605152280",
            "197319357736370952756338236923548841738172196238605152280"
          ],
          [
            "-197319357736370952756338236923548841738172196238605152280",
            "197319357736370952756338236923548841738172196238605152280"
          ]
        ],
        [
          [
            "-1728864383227538861797957090987729165315557933912908606820",
            "1728864383227538861797957090987729165315557933912908606820"
          ],
          [
            "-1728864383227538861797957090987729165315557933912908606820",
            "1728864383227538861797957090987729165315557933912908606820"
          ]
        ],
        [
          [
            "-15146447267008059305662924606940541634418337168697575754249",
            "15146447267008059305662924606940541634418337168697575754249"
          ],
          [
            "-15146447267008059305662924606940541634418337168697575754249",
            "15146447267008059305662924606940541634418337168697575754249"
          ]
        ],
        [
          [
            "-132684830460732168700879027789615859740041756350007045354779",
            "132684830460732168700879027789615859740041756350007045354779"
          ],
          [
            "-132684830460732168700879027789615859740041756350007045354779",
            "132684830460732168700879027789615859740041756350007045354779"
          ]
        ],
        [
          [
            "-1162235984889050732533195803300233103244566346711881298602872",
            "1162235984889050732533195803300233103244566346711881298602872"
          ],
          [
            "-1162235984889050732533195803300233103244566346711881298602872",
            "1162235984889050732533195803300233103244566346711881298602872"
          ]
        ]
      ],
      "inverse_row_bound_numerators": [
        "1290895963803409619158796325908867589164476620047623324326475672206560275204328465338342487524576939611858352622",
        "126010808415969775376217978950173434205552286875083824740676750450800634004476422552833775477234810542967460547",
        "83268677635722340957702437951772721505241181091554068790027718105670950916814049403789107935683547888301235610",
        "200710183773271012183831502946211222031226237051499406795766075733521483128928458014095115537920027312416003296",
        "335943124487392455832948539960447550840057402141536832992114159092674600392238607758269272562463958033987249648",
        "141203431927313446881517358337548084931900900636229935574255804157937880321872235305958090857606042574613103078",
        "100520034054993726765914116980561477352413710388971477386073478410933253918627130350646967219784922112692778355",
        "100004489992296765808882929009449092003494118955225114297669888924419744817724734317331524499622229904620996174",
        "100000026876109127439772275119250455305204009625328530261510596363039661047628426512086757964728129051385543817",
        "100000000090857859412277196027289436261343792909788597507427481057193229280363134192951559345067948717587800622",
        "100000000000187155653081552858222655483860231355621843989744706572809929601125410064783495428535077489105795791",
        "100000000000000249274836001678113679904578677459575996838673960220555236091881313344612910914667006370161875016",
        "100000000000000000224763366849080687558050557832711738823308394079508051607068012157576410026815215206931086533",
        "100000000000000000000142326477383722370608454367424422384776980553378289520217812975573043470335105445412325959",
        "100000000000000000000000065228454083032017292221992141481186100666617474428608178218443082397331209631559855773",
        "100000000000000000000000000022188362964605069019057725393134579600813817503045954722328205618555534620213970511",
        "100000000000000000000000000000005723470228256139855883476241989293736972218586665631680110608132340517402064346",
        "100000000000000000000000000000000001140414350505814376047525205266499614099311622681718462240033124706703940772",
        "100000000000000000000000000000000000000178372171154353814088406938118366391269684169614387071373238394894805155",
        "100000000000000000000000000000000000000000022212861134614078173116158261005177064092056253209882937971127153617",
        "100000000000000000000000000000000000000000000002230242215592519707199398939637566705240559209070573042243407784",
        "100000000000000000000000000000000000000000000000000182576773369606929819843103177784805477132121915382739019240",
        "100000000000000000000000000000000000000000000000000000012310313978967665230423374802410778614236865944698235494",
        "100000000000000000000000000000000000000000000000000000000000689901593596867574264401814115549394740673469828574",
        "100000000000000000000000000000000000000000000000000000000000000032404281889145084283999256205920221776493828381",
        "100000000000000000000000000000000000000000000000000000000000000000001285298825156777261816336704819417868730234",
        "100000000000000000000000000000000000000000000000000000000000000000000000043351846318584783450992985125542534622",
        "100000000000000000000000000000000000000000000000000000000000000000000000000001251379642855908287741245215505637",
        "100000000000000000000000000000000000000000000000000000000000000000000000000000000073175911295865336368703424131",
        "100000000000000000000000000000000000000000000000000000000000000000000000000000000372757699085139014846544284232",
        "100000000000000000000000000000000000000000000000000000000000000000000000000000004773142624471781086507202916608",
        "100000000000000000000000000000000000000000000000000000000000000000000000000000043623588250127313830399307002582",
        "100000000000000000000000000000000000000000000000000000000000000000000000000000384925525713141238078191290728946",
        "100000000000000000000000000000000000000000000000000000000000000000000000000003394459311798099317207841977627756",
        "100000000000000000000000000000000000000000000000000000000000000000000000000029917562231604300183721186430673488",
        "100000000000000000000000000000000000000000000000000000000000000000000000000263550579025107585784666817343786110",
        "100000000000000000000000000000000000000000000000000000000000000000000000002320609758178263700656152973816508148",
        "100000000000000000000000000000000000000000000000000000000000000000000000020424754241834297094025496104305825542",
        "100000000000000000000000000000000000000000000000000000000000000000000000179697757257485836578085319133219787310",
        "100000000000000000000000000000000000000000000000000000000000000000000001580420226555729948586696970148438980078",
        "100000000000000000000000000000000000000000000000000000000000000000000013894992455380652424067179602564370750302",
        "100000000000000000000000000000000000000000000000000000000000000000000122126645540442650718741472570563577504172",
        "100000000000000000000000000000000000000000000000000000000000000000001073095747439042683342961838640407414541070",
        "100000000000000000000000000000000000000000000000000000000000000000009426513974164913367066079923509668340515712",
        "100000000000000000000000000000000000000000000000000000000000000000082785872301640069440671084036825066838587528",
        "100000000000000000000000000000000000000000000000000000000000000000726877102729031224108334284749482045779786736",
        "100000000000000000000000000000000000000000000000000000000000000006380753131562484219920333621540396154210556586",
        "100000000000000000000000000000000000000000000000000000000000000056000909681843972318225913244966736668795982456",
        "100000000000000000000000000000000000000000000000000000000000000491400843719693184064092670598094288924687205070",
        "100000000000000000000000000000000000000000000000000000000000004311212528007800526156889148378214379010012930006",
        "100000000000000000000000000000000000000000000000000000000000037817283083692179921913886150573805037274161960940",
        "100000000000000000000000000000000000000000000000000000000000331675083904909017456924479771381577906281234831714",
        "100000000000000000000000000000000000000000000000000000000002908512584341764468685742817143375580097019497017842",
        "100000000000000000000000000000000000000000000000000000000025501649370396143846521892044906571103897900541024682",
        "100000000000000000000000000000000000000000000000000000000223567254434613873173507770756232549805401458913230844",
        "100000000000000000000000000000000000000000000000000000001959719200904438704819807124855433908506410127590197996",
        "100000000000000000000000000000000000000000000000000000017176241611037686087959665038253628229985858379272820645",
        "100000000000000000000000000000000000000000000000000000150526781110334999350755033180904232744962316548146561629",
        "100000000000000000000000000000000000000000000000000001319025728728664125366445787994126614099448907612747405305",
        "100000000000000000000000000000000000000000000000000011557102445783458887325771967467668042322380780909085846360",
        "100000000000000000000000000000000000000000000000000101251869901413589004765290187569624798403370615663158800518",
        "100000000000000000000000000000000000000000000000000886987666366441368039251714379338408246760561112247112182029",
        "100000000000000000000000000000000000000000000000007769524892098697407404448986539093777907648618372344089510409",
        "100000000000000000000000000000000000000000000000047691907419531842944479491996445210536383612237231472539139198"
      ]
    },
    {
      "parity": 1,
      "degrees": [
        3,
        5,
        7,
        9,
        11,
        13,
        15,
        17,
        19,
        21,
        23,
        25,
        27,
        29,
        31,
        33,
        35,
        37,
        39,
        41,
        43,
        45,
        47,
        49,
        51,
        53,
        55,
        57,
        59,
        61,
        63,
        65,
        67,
        69,
        71,
        73,
        75,
        77,
        79,
        81,
        83,
        85,
        87,
        89,
        91,
        93,
        95,
        97,
        99,
        101,
        103,
        105,
        107,
        109,
        111,
        113,
        115,
        117,
        119,
        121,
        123,
        125,
        127,
        129
      ],
      "pivots": [
        [
          [
            "-139868166500061591610994319190019641392683212854702683183576823689653710063761454817838469211817076256862956491",
            "-139868166500061591610994319190019641392683212854702683183576823689068850280916835728802810446865928419569399206"
          ],
          [
            "161213980353201982862437302401516931005641899431022145688454357997010317860827398120267999132500247885265549443",
            "161213980353201982862437302401516931005641899431022145688454357997504191011454088445739596334744937726377078639"
          ]
        ],
        [
          [
            "195272064259136792303699169742714913371236291913641733714680878258790528770321680726148577263047442067731227483",
            "195272064259136792303699169742714913371236291913641733714680878260357456823871952152250337890576230468198154697"
          ],
          [
            "312891903684791937460088738329077267973356648402394081294258546940869156735442609032575649321628247313276535187",
            "312891903684791937460088738329077267973356648402394081294258546943097700922377774862305651726154386115582812589"
          ]
        ],
        [
          [
            "261908327934890448179156876610901657124589280673815892837920393203684372507240388516893975865481235248574966328",
            "261908327934890448179156876610901657124589280673815892837920393206292653324442707997659833520507855001020142643"
          ],
          [
            "-96712357628002994870031377377466037492859618107749720175977368797221239454834117206094346201918526419659661146",
            "-96712357628002994870031377377466037492859618107749720175977368793841802147326164470863037797639974941773088973"
          ]
        ],
        [
          [
            "110504837765692944309348283031252607830418575649458474221561699233241013855149008687924698940386541754448460439",
            "110504837765692944309348283031252607830418575649458474221561699233942265358593680617654084198877243054117935030"
          ],
          [
            "-43173178401752587433782326944385935912510371164977509216694212191299809729195517636360283832305250899492797106",
            "-43173178401752587433782326944385935912510371164977509216694212189013734460319203634331506176006205973502451750"
          ]
        ],
        [
          [
            "100301388137438172496349321443532804222129324726095818946719912846502759259324603934760591875989816856579876616",
            "100301388137438172496349321443532804222129324726095818946719912846532913556160005597185170913776938251552053815"
          ],
          [
            "-2941314021450712580157619563927171449007412292539453016149703146962583849698932313602855141992248738966447085",
            "-2941314021450712580157619563927171449007412292539453016149703146708753082808929151004336389031423599411326427"
          ]
        ],
        [
          [
            "100000453699418182366722108666943837707905636945709396307952764289069696980325494732797621652771880332101059633",
            "100000453699418182366722108666943837707905636945709396307952764289069767191786263860465199077033123252014869561"
          ],
          [
            "-59989434492159387910564062878873024335570264348775133717473683063763349548643760144384881842143907764689712",
            "-59989434492159387910564062878873024335570264348775133717473683056070999365025329092240399253759421359586246"
          ]
        ],
        [
          [
            "100000000072890218224094976777779973745492917242087111402737025601596523197589187549891153480717979532248340810",
            "100000000072890218224094976777779973745492917242087111402737025601596523216336504727529292088435200730765937825"
          ],
          [
            "-512375563421244428085939480836090985303090653484405421867867347959613683974179942343556689917430898298700",
            "-512375563421244428085939480836090985303090653484405421867867347865014824575826021148276429865218652865213"
          ]
        ],
        [
          [
            "100000000000002720317487406789832276487108269048795157835740821178630624420400472829089999031616337710708799047",
            "100000000000002720317487406789832276487108269048795157835740821178630624420401469290842668859174463292559247475"
          ],
          [
            "-2299572990263357166285209139729049617887292856700726714502507039753536275198791333166442616837059977716",
            "-2299572990263357166285209139729049617887292856700726714502507039197004552533871132338758541436437621238"
          ]
        ],
        [
          [
            "100000000000000000031416071124283419654862398512933926119727975616499307210694015670215489846381631565767320465",
            "100000000000000000031416071124283419654862398512933926119727975616499307210694015685188494906441682387196026812"
          ],
          [
            "-6031176379285227869146987944699508088058175467752481617556061059024933055915061324380091567144375471",
            "-6031176379285227869146987944699508088058175467752481617556061057225489178538934377941616369062872604"
          ]
        ],
        [
          [
            "100000000000000000000000133585632319635899714201886572256878870880695852091328730865227885237879061371293718226",
            "100000000000000000000000133585632319635899714201886572256878870880695852091328730865227963370486817578408917595"
          ],
          [
            "-9929391174341661703869579632180121105303248546814356870196230087441156145742104114274171828533871",
            "-9929391174341661703869579632180121105303248546814356870196230083940659422732024174012993915922816"
          ]
        ],
        [
          [
            "100000000000000000000000000000236606500186225778917325638055180418758668165738581867829681339439469821710895730",
            "100000000000000000000000000000236606500186225778917325638055180418758668165738581867829681339602547126980864967"
          ],
          [
            "-10820530099626257106197193849474414322923306733148684802008406835085316628775380740340014017277",
            "-10820530099626257106197193849474414322923306733148684802008406830713919187165682378111838592326"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000191732464105489591235685721311520389149152850092680769160201794679934438139",
            "100000000000000000000000000000000000191732464105489591235685721311520389149152850092680769160201796691317495636"
          ],
          [
            "-8134949559542808383416540694880546621975430745280762390795712850373336103769675721029199657",
            "-8134949559542808383416540694880546621975430745280762390795712846692427094046664318022238646"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000076571687777574660983166472008173117280626432587901503000566803044757",
            "100000000000000000000000000000000000000000076571687777574660983166472008173117280626432587901503017994865999452"
          ],
          [
            "-4362580943727341850526099220562109748629514583867672588779079448702318228630324487130391",
            "-4362580943727341850526099220562109748629514583867672588779079446529859093498297039840168"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000016014444816416610170439287686607874181738248327560710780816237",
            "100000000000000000000000000000000000000000000000016014444816416610170439287686607874181738248327722269092579105"
          ],
          [
            "-1715554229066918989751508573570961573025225223712320801667781566782436243556791835349",
            "-1715554229066918989751508573570961573025225223712320801667781565855081526309449708168"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000000000001845129075512744900606121437737244329882798150074291832",
            "100000000000000000000000000000000000000000000000000000001845129075512744900606121437737244329884283356492556252"
          ],
          [
            "-506337885788499417810085475410934245059042903961550604552109173156033227628574442",
            "-506337885788499417810085475410934245059042903961550604552109172861089645261226248"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000000000000000000122260762039941204294550708090647760929872772102",
            "100000000000000000000000000000000000000000000000000000000000000122260762039941204294550708090661323515022044037"
          ],
          [
            "-114417933480095883700577706787796059465177075760559581868005384573105092063822",
            "-114417933480095883700577706787796059465177075760559581868005370963479777235177"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000000000000000000000000004834666437607139444175331673892150456187",
            "100000000000000000000000000000000000000000000000000000000000000000000004834666437607139444175454852810334936681"
          ],
          [
            "-20139661258521428676243065185838432076838312485607372548600633925850213793",
            "-20139661258521428676243065185838432076838312485607372548477454998918863343"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000000000000000000000000000000000117831396999002917845500564946231",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000117831396999004031579766715271769"
          ],
          [
            "-2803292637483367370855420684737225571881806076384110636123253915578427",
            "-2803292637483367370855420684737225571881806076384109522388987763974570"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000001820862679544887121153939",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000001820872711822790013593201"
          ],
          [
            "-312702882594041183379143686804488141326840774319883001075368951583",
            "-312702882594041183379143686804488141326840774309850723172476512172"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000017368782399417103",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000090100692688489701269"
          ],
          [
            "-28287579199039809521434069888788540405112971135033525819733223",
            "-28287579199039809521434069888788540405112881051709619729449056"
          ]
        ],
        [
          [
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000116336813",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000806714195159674605439"
          ],
          [
            "-2097388427050111120194813879337309269269859789894674609068",
            "-2097388427050111120194813879337309268463145594735116340441"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000007207597141036892364888"
          ],
          [
            "-128690286408951163024962024597945033880364575701108599",
            "-128690286408951163024962024597937826283223538808743710"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000064267602436149556625495"
          ],
          [
            "-6591311570521452838269503655598571669926814210753",
            "-6591311570521452838269503591330969233777257585256"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000572053214215339842505362"
          ],
          [
            "-284050832346177412139939281922042049814179718",
            "-284050832346177412139367228707826709971674355"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000005084133607950631869793124"
          ],
          [
            "-10374439627040493615840167475301552511860",
            "-10374439627040488531706559524669682718735"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000045124490772290860771591405"
          ],
          [
            "-323271423562891916253592914421908534",
            "-323271423517767425481302053650317128"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000000400026870390918635737533052"
          ],
          [
            "-8647238742996643843382047437631",
            "-8646838716126252924746309904577"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000003542455354315381223887439543"
          ],
          [
            "-3542455354315381223887439542",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999998",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000031340564237456557587026611485"
          ],
          [
            "-31340564237456557587026611485",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999998",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000000277037530215917954415825646102"
          ],
          [
            "-277037530215917954415825646102",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999997801866401480375604689265710913",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000002447013547606723144567105070494"
          ],
          [
            "-2447013547606723144567105070494",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999978401079899405379650745295779989",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000021598920100594620349254704220011"
          ],
          [
            "-21598920100594620349254704220011",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999999809474295941335563310297139042039",
            "100000000000000000000000000000000000000000000000000000000000000000000000000000190525704058664436689702860957961"
          ],
          [
            "-190525704058664436689702860957961",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999998320323659019271332702095175070704",
            "100000000000000000000000000000000000000000000000000000000000000000000000000001679676340980728667297904824929296"
          ],
          [
            "-1679676340980728667297904824929296",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999985199721765142990282982788996919405",
            "100000000000000000000000000000000000000000000000000000000000000000000000000014800278234857009717017211003080595"
          ],
          [
            "-14800278234857009717017211003080595",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999999869651603971474019852841177796430788",
            "100000000000000000000000000000000000000000000000000000000000000000000000000130348396028525980147158822203569212"
          ],
          [
            "-130348396028525980147158822203569212",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999998852506565759889301258424909606490968",
            "100000000000000000000000000000000000000000000000000000000000000000000000001147493434240110698741575090393509032"
          ],
          [
            "-1147493434240110698741575090393509032",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999989902385988958537476052290435010179047",
            "100000000000000000000000000000000000000000000000000000000000000000000000010097614011041462523947709564989820953"
          ],
          [
            "-10097614011041462523947709564989820953",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999911177070200770401381320042022368321268",
            "100000000000000000000000000000000000000000000000000000000000000000000000088822929799229598618679957977631678732"
          ],
          [
            "-88822929799229598618679957977631678732",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999999218945147636416356250313970615674093558",
            "100000000000000000000000000000000000000000000000000000000000000000000000781054852363583643749686029384325906442"
          ],
          [
            "-781054852363583643749686029384325906442",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999993134072630027182744185585434803164467459",
            "100000000000000000000000000000000000000000000000000000000000000000000006865927369972817255814414565196835532541"
          ],
          [
            "-6865927369972817255814414565196835532541",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999939662383814645346451178194365624923219639",
            "100000000000000000000000000000000000000000000000000000000000000000000060337616185354653548821805634375076780361"
          ],
          [
            "-60337616185354653548821805634375076780361",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999999469900419930218475226667018272250280165977",
            "100000000000000000000000000000000000000000000000000000000000000000000530099580069781524773332981727749719834023"
          ],
          [
            "-530099580069781524773332981727749719834023",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999995343973973908296502255603209660924153773281",
            "100000000000000000000000000000000000000000000000000000000000000000004656026026091703497744396790339075846226719"
          ],
          [
            "-4656026026091703497744396790339075846226719",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999959114484337064624451997949750749332647940419",
            "100000000000000000000000000000000000000000000000000000000000000000040885515662935375548002050249250667352059581"
          ],
          [
            "-40885515662935375548002050249250667352059581",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999999641056119310286748269434077026438590592271599",
            "100000000000000000000000000000000000000000000000000000000000000000358943880689713251730565922973561409407728401"
          ],
          [
            "-358943880689713251730565922973561409407728401",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999996849402789336337537081494392589769544341218541",
            "100000000000000000000000000000000000000000000000000000000000000003150597210663662462918505607410230455658781459"
          ],
          [
            "-3150597210663662462918505607410230455658781459",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999972351332564898178207967395894308666822881801689",
            "100000000000000000000000000000000000000000000000000000000000000027648667435101821792032604105691333177118198311"
          ],
          [
            "-27648667435101821792032604105691333177118198311",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999999757408390367335666473711285101846463269740910858",
            "100000000000000000000000000000000000000000000000000000000000000242591609632664333526288714898153536730259089142"
          ],
          [
            "-242591609632664333526288714898153536730259089142",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999997871849030284407800730098705347713070472090893227",
            "100000000000000000000000000000000000000000000000000000000000002128150969715592199269901294652286929527909106773"
          ],
          [
            "-2128150969715592199269901294652286929527909106773",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999981333683388788859573831860725484227643855742428171",
            "100000000000000000000000000000000000000000000000000000000000018666316611211140426168139274515772356144257571829"
          ],
          [
            "-18666316611211140426168139274515772356144257571829",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999999836300080658230921510489865924087276567340156019319",
            "100000000000000000000000000000000000000000000000000000000000163699919341769078489510134075912723432659843980681"
          ],
          [
            "-163699919341769078489510134075912723432659843980681",
            "2"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999998564590757441504196994744626417572566281375669142485",
            "100000000000000000000000000000000000000000000000000000000001435409242558495803005255373582427433718624330857515"
          ],
          [
            "-1435409242558495803005255373582427433718624330857515",
            "1435409242558495803005255373582427433718624330857515"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999987415268468848868949059741392213128334684676343850572",
            "100000000000000000000000000000000000000000000000000000000012584731531151131050940258607786871665315323656149428"
          ],
          [
            "-12584731531151131050940258607786871665315323656149428",
            "12584731531151131050940258607786871665315323656149428"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999889679463015142602032706849789302026135719526073167886",
            "100000000000000000000000000000000000000000000000000000000110320536984857397967293150210697973864280473926832114"
          ],
          [
            "-110320536984857397967293150210697973864280473926832114",
            "110320536984857397967293150210697973864280473926832114"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999999033023342578087181043303399173774989643260649126106858",
            "100000000000000000000000000000000000000000000000000000000966976657421912818956696600826225010356739350873893142"
          ],
          [
            "-966976657421912818956696600826225010356739350873893142",
            "966976657421912818956696600826225010356739350873893142"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999991525274734907526897912729425764729189246001311894228191",
            "100000000000000000000000000000000000000000000000000000008474725265092473102087270574235270810753998688105771809"
          ],
          [
            "-8474725265092473102087270574235270810753998688105771809",
            "8474725265092473102087270574235270810753998688105771809"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999925734366890977277713631628372366227952778605066053586054",
            "100000000000000000000000000000000000000000000000000000074265633109022722286368371627633772047221394933946413946"
          ],
          [
            "-74265633109022722286368371627633772047221394933946413946",
            "74265633109022722286368371627633772047221394933946413946"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999999349263452612471101892562646500070816128353565852162011286",
            "100000000000000000000000000000000000000000000000000000650736547387528898107437353499929183871646434147837988714"
          ],
          [
            "-650736547387528898107437353499929183871646434147837988714",
            "650736547387528898107437353499929183871646434147837988714"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999994298622111450512306482865435313247189446152458272208498710",
            "100000000000000000000000000000000000000000000000000005701377888549487693517134564686752810553847541727791501290"
          ],
          [
            "-5701377888549487693517134564686752810553847541727791501290",
            "5701377888549487693517134564686752810553847541727791501290"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999950052484670005614017413043255305050277042162862045271055158",
            "100000000000000000000000000000000000000000000000000049947515329994385982586956744694949722957837137954728944842"
          ],
          [
            "-49947515329994385982586956744694949722957837137954728944842",
            "49947515329994385982586956744694949722957837137954728944842"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999999562468462705336855395318062334535544947996070988861829377897",
            "100000000000000000000000000000000000000000000000000437531537294663144604681937665464455052003929011138170622103"
          ],
          [
            "-437531537294663144604681937665464455052003929011138170622103",
            "437531537294663144604681937665464455052003929011138170622103"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999996167624106758580843755796602708085736312699536065611709911161",
            "100000000000000000000000000000000000000000000000003832375893241419156244203397291914263687300463934388290088839"
          ],
          [
            "-3832375893241419156244203397291914263687300463934388290088839",
            "3832375893241419156244203397291914263687300463934388290088839"
          ]
        ],
        [
          [
            "99999999999999999999999999999999999999999999999966434599341208162494843391480452219668493344496222326623731784",
            "100000000000000000000000000000000000000000000000033565400658791837505156608519547780331506655503777673376268216"
          ],
          [
            "-33565400658791837505156608519547780331506655503777673376268216",
            "33565400658791837505156608519547780331506655503777673376268216"
          ]
        ]
      ],
      "multipliers": [
        [
          [
            "0",
            "0"
          ],
          [
            "0",
            "0"
          ]
        ],
        [
          [
            "-20062213000136049800741304245659620302850848517914638729486767425506094605714134085089905311153992280896857859",
            "-20062213000136049800741304245659620302850848517914638729486767425240504412356313197961197478060385778654191170"
          ],
          [
            "10618942633168866571118193296108244886058347694676492958868346415885452601490871847373383061009194994897653347",
            "10618942633168866571118193296108244886058347694676492958868346416087521964867646806805730645908060684669418240"
          ]
        ],
        [
          [
            "-45523311733083781004033424138520618593861470936458422407483321260679228531457133826151945169383186826409605189",
            "-45523311733083781004033424138520618593861470936458422407483321259500726348322765173249733928115708804678648258"
          ],
          [
            "29451416302505860463874556155536852316382394980451429855163929475035100862233949502029887057418283009324846786",
            "29451416302505860463874556155536852316382394980451429855163929476020767396896735098452150316956021111159422153"
          ]
        ],
        [
          [
            "-60620204031460610802024988982880972603406338160756948628369324585913907849246033086317663208676235662884688392",
            "-60620204031460610802024988982880972603406338160756948628369324582787163573077533370061130976587458508382969490"
          ],
          [
            "32295551035256352208148233447556530760377218248482814759551338593887700249498342735584830027058892267133325676",
            "32295551035256352208148233447556530760377218248482814759551338596443896634149481625979124767942619476644154664"
          ]
        ],
        [
          [
            "-16675064555129953441031032221449999720601102572575009396034273714700616980861159941834099374393653155714577702",
            "-16675064555129953441031032221449999720601102572575009396034273712973155427937150764480199667027333411545430570"
          ],
          [
            "31730135707147157895061753182171857772422035135176485838607199480069981595609051739001087231849506936931222188",
            "31730135707147157895061753182171857772422035135176485838607199482476196205106980845569420891844828725843162488"
          ]
        ],
        [
          [
            "-81216016212248901983580514239267895738629634438051036874146043168297230196898690470137384985676599822034733",
            "-81216016212248901983580514239267895738629634438051036874146043155498693710435135218197676880927677680840978"
          ],
          [
            "2368993693127385676252186960150888729348740847318048162691598129022225237482623050814675328667961717944591968",
            "2368993693127385676252186960150888729348740847318048162691598129231059342400533317137166928612540133410621166"
          ]
        ],
        [
          [
            "-29949795305882091452959457252806079630067441200621707209867643290779387543100346757129147042746242163889",
            "-29949795305882091452959457252806079630067441200621707209867643283258051068902710634239205444602047160472"
          ],
          [
            "44280118103081079147399143132070386049624142602292393025713956952061711888430678114443110933346543454470195",
            "44280118103081079147399143132070386049624142602292393025713956958380467376906437993691447052964154469293832"
          ]
        ],
        [
          [
            "-2112575664988986669312499285481509518843403404349953291586457113225912440450419047790118635109892290",
            "-2112575664988986669312499285481509518843403404349953291586457112463831711135906918926812040723915910"
          ],
          [
            "372401716005941756742101544963674490561638838473658261577857570732202751093926297475251255162170138594912",
            "372401716005941756742101544963674490561638838473658261577857570806818778211590242120013654507354839665038"
          ]
        ],
        [
          [
            "-41819550347153471269172920757368863888260564214065809103669597674896469097927330958210237142265",
            "-41819550347153471269172920757368863888260564214065809103669597655154106626321637675040536508091"
          ],
          [
            "1663791816160027631558036531273168729384676593918405749347608537188602317888390811779086801505456476481",
            "1663791816160027631558036531273168729384676593918405749347608537617712347916120915862861555346362787370"
          ]
        ],
        [
          [
            "-284573311425240488930648564890207989315093204136207099015293794621107248632130451118550936",
            "-284573311425240488930648564890207989315093204136207099015293794455596857214329326076153696"
          ],
          [
            "4359239821262521880246793933844683288867075870431742991807658568022496503779396991568646985964370510",
            "4359239821262521880246793933844683288867075870431742991807658569390654551877553813636490926640160508"
          ]
        ],
        [
          [
            "-765647895611576557444542724581788995403437787879644171551492148127667252114404041951",
            "-765647895611576557444542724581788995403437787879644171551492147601499427768825691010"
          ],
          [
            "7179601567354229385726371969125117194321663999457658460100364470308194873081981390285541501747933",
            "7179601567354229385726371969125117194321663999457658460100364472945557704085490376608300817559076"
          ]
        ],
        [
          [
            "-904389021227934845711138136399034161533906537030997038595397175558591519138969",
            "-904389021227934845711138136399034161533906537030997038595397174846021627250935"
          ],
          [
            "7831688403727253652045731390271006066174884087247697939867103014072821904576078775416198564889",
            "7831688403727253652045731390271006066174884087247697939867103017346195653305196586915667666215"
          ]
        ],
        [
          [
            "-509103593737998787660626022022687457123495294800816505224520733153533278",
            "-509103593737998787660626022022687457123495294800816505224519049947614296"
          ],
          [
            "5895161163738186058377411726760740235532331297321527164000982445229160331046526071968894563",
            "5895161163738186058377411726760740235532331297321527164000982447973850732876837979844929265"
          ]
        ],
        [
          [
            "-145949934163891063213692892010720260357895076864388796908467878347",
            "-145949934163891063213692892010720260357895076864388781163161483761"
          ],
          [
            "3165554406264203932940252615124345278552636625125051796553374526907698184600379253059298",
            "3165554406264203932940252615124345278552636625125051796553374528522810917025684607819266"
          ]
        ],
        [
          [
            "-22512150908851535676411935072957064095098485683104304478048",
            "-22512150908851535676411935072957064095098485537291299109620"
          ],
          [
            "1246442261547534211179882222908414447175060082645032990551690574668442251730398973977",
            "1246442261547534211179882222908414447175060082645032990551690575356438505808769516580"
          ]
        ],
        [
          [
            "-1956945063767523583290615591597918550655252165825515",
            "-1956945063767523583290615591597918549315858752929519"
          ],
          [
            "368339659766387190453681463285455837672016571405712761565093157713688535873352646",
            "368339659766387190453681463285455837672016571405712761565093157932266903416936348"
          ]
        ],
        [
          [
            "-99752884091679330686870424509404000172638325",
            "-99752884091679330686870424497180808436262383"
          ],
          [
            "83332380437015856102664598027508362936492376296737072830713586375642176939822",
            "83332380437015856102664598027508362936492376296737072830713598633644439340349"
          ]
        ],
        [
          [
            "-3086006129445800340392516249731882828",
            "-3086006129445800340281560523283778272"
          ],
          [
            "14684259258382857052088905105067914340468704292154514884362063090555597756",
            "14684259258382857052088905105067914340468704292154514884473018823471681250"
          ]
        ],
        [
          [
            "-59713944728330044683922123757",
            "-59713944727327266144219902771"
          ],
          [
            "2046053172799932226709525630985433337390842174744169668635054818972033",
            "2046053172799932226709525630985433337390842174744170671413594522137796"
          ]
        ],
        [
          [
            "-750499823750407328805",
            "-741470324387217110526"
          ],
          [
            "228453866613399617787120031025517533290012080365648181468711035504",
            "228453866613399617787120031025517533290012080374677680831901253894"
          ]
        ],
        [
          [
            "-81053830394136757955",
            "-5851236692064"
          ],
          [
            "20684826548409747924552910052940956728566690361460534872020913",
            "20684826548409747924552910052940956728566771415285077772086805"
          ]
        ],
        [
          [
            "-725660370616658234932",
            "-32193"
          ],
          [
            "1534962562394194011494137214200288637664800566176060143687",
            "1534962562394194011494137214200288638390460936792718346426"
          ]
        ],
        [
          [
            "-6481936770420234162154",
            "0"
          ],
          [
            "94254680269103157373805247658198187415272474050511546",
            "94254680269103157373805247658204669352042894284673702"
          ]
        ],
        [
          [
            "-57785665665729322463346",
            "0"
          ],
          [
            "4831084794983564338142416398452905472623091416347",
            "4831084794983564338142416456238571138352413879696"
          ]
        ],
        [
          [
            "-514267548549610520042021",
            "0"
          ],
          [
            "208335780102959027885534952395066794921803178",
            "208335780102959027886049219943616405441845201"
          ]
        ],
        [
          [
            "-4569866059401021349751108",
            "0"
          ],
          [
            "7613923138027604135645919809976255773427",
            "7613923138027608705511979210997605524537"
          ]
        ],
        [
          [
            "-40554624712889839421840302",
            "0"
          ],
          [
            "237394071117469294600407148347783210",
            "237394071158023919313296987769623514"
          ]
        ],
        [
          [
            "-359472245678028796315692755",
            "0"
          ],
          [
            "6353312470113480946083553684063",
            "6353671942359158974879869376821"
          ]
        ],
        [
          [
            "-3182983108637352427571746793",
            "2"
          ],
          [
            "-2",
            "3182983108637352427571746793"
          ]
        ],
        [
          [
            "-28157581128819205159454864696",
            "2"
          ],
          [
            "-2",
            "28157581128819205159454864696"
          ]
        ],
        [
          [
            "-248879949087098749256370781410",
            "2"
          ],
          [
            "-2",
            "248879949087098749256370781410"
          ]
        ],
        [
          [
            "-2198133598519624395310734289088",
            "2198133598519624395310734289088"
          ],
          [
            "-2",
            "2198133598519624395310734289088"
          ]
        ],
        [
          [
            "-19400786502074995953943969930927",
            "19400786502074995953943969930927"
          ],
          [
            "-2",
            "19400786502074995953943969930927"
          ]
        ],
        [
          [
            "-171124917556589440735758891027038",
            "171124917556589440735758891027038"
          ],
          [
            "-2",
            "171124917556589440735758891027038"
          ]
        ],
        [
          [
            "-1508551423424139226562145933902262",
            "1508551423424139226562145933902262"
          ],
          [
            "-2",
            "1508551423424139226562145933902262"
          ]
        ],
        [
          [
            "-13291726811432870490455065069178337",
            "13291726811432870490455065069178337"
          ],
          [
            "-2",
            "13291726811432870490455065069178337"
          ]
        ],
        [
          [
            "-117056669217093109656703757134390879",
            "117056669217093109656703757134390879"
          ],
          [
            "-2",
            "117056669217093109656703757134390879"
          ]
        ],
        [
          [
            "-1030436765023017589084871333259118157",
            "1030436765023017589084871333259118157"
          ],
          [
            "-2",
            "1030436765023017589084871333259118157"
          ]
        ],
        [
          [
            "-9067177246018444934862838231730702800",
            "9067177246018444934862838231730702800"
          ],
          [
            "-2",
            "9067177246018444934862838231730702800"
          ]
        ],
        [
          [
            "-79755752553211153683817119745900975936",
            "79755752553211153683817119745900975936"
          ],
          [
            "-2",
            "79755752553211153683817119745900975936"
          ]
        ],
        [
          [
            "-701299099810372490065868909638424930510",
            "701299099810372490065868909638424930510"
          ],
          [
            "-2",
            "701299099810372490065868909638424930510"
          ]
        ],
        [
          [
            "-6164628270162444765748545655558410602035",
            "6164628270162444765748545655558410602035"
          ],
          [
            "-2",
            "6164628270162444765748545655558410602035"
          ]
        ],
        [
          [
            "-54172987915192208783073259978816666178330",
            "54172987915192208783073259978816666178330"
          ],
          [
            "-2",
            "54172987915192208783073259978816666178330"
          ]
        ],
        [
          [
            "-475926592154589315990259721748933053655697",
            "475926592154589315990259721748933053655697"
          ],
          [
            "-2",
            "475926592154589315990259721748933053655697"
          ]
        ],
        [
          [
            "-4180099433937114181754137068590142792571026",
            "4180099433937114181754137068590142792571026"
          ],
          [
            "-2",
            "4180099433937114181754137068590142792571026"
          ]
        ],
        [
          [
            "-36705416228998261366247913180660524559488559",
            "36705416228998261366247913180660524559488559"
          ],
          [
            "-2",
            "36705416228998261366247913180660524559488559"
          ]
        ],
        [
          [
            "-322238464460714990364318009792900884848239846",
            "322238464460714990364318009792900884848239846"
          ],
          [
            "-2",
            "322238464460714990364318009792900884848239846"
          ]
        ],
        [
          [
            "-2828358746202947472554187597617329570810541617",
            "2828358746202947472554187597617329570810541617"
          ],
          [
            "-2",
            "2828358746202947472554187597617329570810541617"
          ]
        ],
        [
          [
            "-24820308688898874319478416508074003606307656698",
            "24820308688898874319478416508074003606307656698"
          ],
          [
            "-2",
            "24820308688898874319478416508074003606307656698"
          ]
        ],
        [
          [
            "-217771300943765459206810298390079533123951432448",
            "217771300943765459206810298390079533123951432448"
          ],
          [
            "-2",
            "217771300943765459206810298390079533123951432448"
          ]
        ],
        [
          [
            "-1910379668771826740063090996262207396403957674329",
            "1910379668771826740063090996262207396403957674329"
          ],
          [
            "-2",
            "1910379668771826740063090996262207396403957674329"
          ]
        ],
        [
          [
            "-16755936942439313686105048278253564959740299897504",
            "16755936942439313686105048278253564959740299897504"
          ],
          [
            "-2",
            "16755936942439313686105048278253564959740299897504"
          ]
        ],
        [
          [
            "-146943982399329764803405085797659158472919544083181",
            "146943982399329764803405085797659158472919544083181"
          ],
          [
            "-2",
            "146943982399329764803405085797659158472919544083181"
          ]
        ],
        [
          [
            "-1288465260159166038201850287784768275245704786774338",
            "1288465260159166038201850287784768275245704786774338"
          ],
          [
            "-1288465260159166038201850287784768275245704786774338",
            "1288465260159166038201850287784768275245704786774338"
          ]
        ],
        [
          [
            "-11296266270991965012738408320002103390069618869375094",
            "11296266270991965012738408320002103390069618869375094"
          ],
          [
            "-11296266270991965012738408320002103390069618869375094",
            "11296266270991965012738408320002103390069618869375094"
          ]
        ],
        [
          [
            "-99024270713865432954554741890695870474210855057457024",
            "99024270713865432954554741890695870474210855057457024"
          ],
          [
            "-99024270713865432954554741890695870474210855057457024",
            "99024270713865432954554741890695870474210855057457024"
          ]
        ],
        [
          [
            "-867952386708047386002141858935529139882528495816436122",
            "867952386708047386002141858935529139882528495816436122"
          ],
          [
            "-867952386708047386002141858935529139882528495816436122",
            "867952386708047386002141858935529139882528495816436122"
          ]
        ],
        [
          [
            "-7606772878384425716085128715299741670871470192289335692",
            "7606772878384425716085128715299741670871470192289335692"
          ],
          [
            "-7606772878384425716085128715299741670871470192289335692",
            "7606772878384425716085128715299741670871470192289335692"
          ]
        ],
        [
          [
            "-66658860230638296570283242912334030376349924741657078456",
            "66658860230638296570283242912334030376349924741657078456"
          ],
          [
            "-66658860230638296570283242912334030376349924741657078456",
            "66658860230638296570283242912334030376349924741657078456"
          ]
        ],
        [
          [
            "-584077687156890601537154110587595153495296509406180925572",
            "584077687156890601537154110587595153495296509406180925572"
          ],
          [
            "-584077687156890601537154110587595153495296509406180925572",
            "584077687156890601537154110587595153495296509406180925572"
          ]
        ],
        [
          [
            "-5117300201392597091979980454099157657058551032321611751126",
            "5117300201392597091979980454099157657058551032321611751126"
          ],
          [
            "-5117300201392597091979980454099157657058551032321611751126",
            "5117300201392597091979980454099157657058551032321611751126"
          ]
        ],
        [
          [
            "-44830215128601788890606976290595792065899286105633207403324",
            "44830215128601788890606976290595792065899286105633207403324"
          ],
          [
            "-44830215128601788890606976290595792065899286105633207403324",
            "44830215128601788890606976290595792065899286105633207403324"
          ]
        ],
        [
          [
            "-392701322166061355714074961374868662986104642905511885358659",
            "392701322166061355714074961374868662986104642905511885358659"
          ],
          [
            "-392701322166061355714074961374868662986104642905511885358659",
            "392701322166061355714074961374868662986104642905511885358659"
          ]
        ],
        [
          [
            "-3439674571075357800530128435917045600701195821029407478248410",
            "3439674571075357800530128435917045600701195821029407478248410"
          ],
          [
            "-3439674571075357800530128435917045600701195821029407478248410",
            "3439674571075357800530128435917045600701195821029407478248410"
          ]
        ]
      ],
      "inverse_row_bound_numerators": [
        "310145091689215738577933570546713216630542711956942928607205227683977498616774957384045181010588251037531896031",
        "101873713453208656831809866260996913487248570586923146220125756524769631202080852618919631938293538192352836992",
        "114363978992007158679962214319155764220700997361879076641330435377602500372280153325034713832846237752853032362",
        "312113826401897500854192628723547207710800679533029616188538922445224944465918271330256645048421641581092010664",
        "243484303216623563948972055823279777419925097701015447733919632097106235389943485698774082478833794359736221972",
        "105881070687598193922387411282498603044059302766010935928535400002829573375638224415665608335007709716022752588",
        "100047401190275213248794274746528374869237058550869739511474042470010389379189858752666231170915639933285938860",
        "100000374879692063154689422418961272257811934816736080937525255428768755899235868909483903672104391293423627047",
        "100000001669831983146808897924215294677651144515410255934545030826224674505123443713834313434514669360929452163",
        "100000000004369172274092378474253068506251473375618121617055177428461753568014703372518165091536248008970037232",
        "100000000000007190424337555993690204397563518775836824015710146777192425599929228204129170986559527037126364007",
        "100000000000000007839824550313897112424205454564763191461619683998762655843882380738593199425949463625020516896",
        "100000000000000000005899524213793881381812653652100101904313707825249713147902646278768199797510973291805314830",
        "100000000000000000000003167270098491496874228992002274113165726483734970179834094390183683080558563905342022541",
        "100000000000000000000000001246948630518875753677759385621480524540162266575100960087245671530089221600658048542",
        "100000000000000000000000000000368454083155269286475953669739502143989377768655710894881886641204651838783371899",
        "100000000000000000000000000000000083352520855513842214775985238896301091766613294701057639061286949052748431729",
        "100000000000000000000000000000000000014687062635269356400101326117776319584840283550612344088239298131630501375",
        "100000000000000000000000000000000000000002046365883285278918522966371553397661680260163043974692089413412762380",
        "100000000000000000000000000000000000000000000228482154755024522252558573796082986967442499434482014531490095377",
        "100000000000000000000000000000000000000000000000020686923971272404175521110517977070977578019279048110585937524",
        "100000000000000000000000000000000000000000000000000001535091254440829738195050676351973797199536115016922052406",
        "100000000000000000000000000000000000000000000000000000000094261271656388731069861901415878865107010764584469974",
        "100000000000000000000000000000000000000000000000000000000000004831368848576427004567442449955109875385860057472",
        "100000000000000000000000000000000000000000000000000000000000000000208346154628463420794701324267288897386228340",
        "100000000000000000000000000000000000000000000000000000000000000000000007614246411744828647047262254135748676702",
        "100000000000000000000000000000000000000000000000000000000000000000000000000237402719556292902417006437607820010",
        "100000000000000000000000000000000000000000000000000000000000000000000000000000006367482291530742470979103442249",
        "100000000000000000000000000000000000000000000000000000000000000000000000000000000125362256949826230348106445952",
        "100000000000000000000000000000000000000000000000000000000000000000000000000000001108150120863671817663302584420",
        "100000000000000000000000000000000000000000000000000000000000000000000000000000014184321387466141368889888860158",
        "100000000000000000000000000000000000000000000000000000000000000000000000000000129593520603567722095528225320074",
        "100000000000000000000000000000000000000000000000000000000000000000000000000001143154224351986620138217165747774",
        "100000000000000000000000000000000000000000000000000000000000000000000000000010078058045884372003787428949575784",
        "100000000000000000000000000000000000000000000000000000000000000000000000000088801669409142058302103266018483578",
        "100000000000000000000000000000000000000000000000000000000000000000000000000782090376171155880882952933221415280",
        "100000000000000000000000000000000000000000000000000000000000000000000000006884960605440664192449450542361054200",
        "100000000000000000000000000000000000000000000000000000000000000000000000060585684066248775143686257389938925726",
        "100000000000000000000000000000000000000000000000000000000000000000000000532937578795377591712079747865790072400",
        "100000000000000000000000000000000000000000000000000000000000000000000004686329114181501862498116176305955438660",
        "100000000000000000000000000000000000000000000000000000000000000000000041195564219836903534886487391181013195254",
        "100000000000000000000000000000000000000000000000000000000000000000000362025697112127921292930833806250460682174",
        "100000000000000000000000000000000000000000000000000000000000000000003180597480418689148639997890366498319004146",
        "100000000000000000000000000000000000000000000000000000000000000000027936156156550220986466380742034455077360322",
        "100000000000000000000000000000000000000000000000000000000000000000245313093977612253288012301495504004112357494",
        "100000000000000000000000000000000000000000000000000000000000000002153663284138279510383395537841368456446370414",
        "100000000000000000000000000000000000000000000000000000000000000018903583263981974777511033644461382733952688762",
        "100000000000000000000000000000000000000000000000000000000000000165892004610610930752195624634147999062709189874",
        "100000000000000000000000000000000000000000000000000000000000001455549657795986001157732289388921220381554534860",
        "100000000000000000000000000000000000000000000000000000000000012768905818293553195619407767913721577167454640646",
        "100000000000000000000000000000000000000000000000000000000000111997899667266842557008835647094634136865545430982",
        "100000000000000000000000000000000000000000000000000000000000982199516050614470937060804455476340595959063884094",
        "100000000000000000000000000000000000000000000000000000000008612455455350974818031532241494564602311745985145098",
        "100000000000000000000000000000000000000000000000000000000075508389186906786305641551646721229991891941936896576",
        "100000000000000000000000000000000000000000000000000000000661923221909144387803758901264187843185682843560992692",
        "100000000000000000000000000000000000000000000000000000005801859944531476913740179604957350062140436105243358860",
        "100000000000000000000000000000000000000000000000000000050848351590554838612523623445411624864523992128634630939",
        "100000000000000000000000000000000000000000000000000000445593798654136333718210229765802632283328369603678489772",
        "100000000000000000000000000000000000000000000000000003904419284325173388644624120999575103229878604887028399887",
        "100000000000000000000000000000000000000000000000000034208267331296926161102807388120516863323085250366784898546",
        "100000000000000000000000000000000000000000000000000299685091979966315895521740468169698337747022827731127991836",
        "100000000000000000000000000000000000000000000000002625189223767978867628091625992786730312023574067040358556730",
        "100000000000000000000000000000000000000000000000022994255359448514937465220383751485582123802783618397537345595",
        "100000000000000000000000000000000000000000000000141140951777318065621686690950025212527429013657268929706279701"
      ]
    }
  ],
  "scope": "Exact finite inequalities for M02, M13, M24 or M35; uniform infinite-tail argument is separate proof text. No nonlinear pair, original alternative, or verifier acceptance."
}

```


# Complete accompanying file: radial_head_check.json

```text
{
  "kind": "EXACT_INTEGER_INTERVAL_RADIAL_HEAD",
  "scale": "100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
  "degrees": [
    1,
    128
  ],
  "rows": [
    {
      "degree": 1,
      "y_a": [
        "22799270644874652585631574487524938420819548988162202077718738380073805807773672040456419645814152033288460543",
        "22799270644874652585631574487524938420819548988162202077718738380073928001811757158229404497153195187885650851"
      ],
      "y_b": [
        "-13052561912177500543956383274563364300478933407766379277387816052742793353406856531548324666310847002184306489",
        "-13052561912177500543956383274563364300478933407766379277387816052741137575659052336996123420652367182843498498"
      ],
      "Q": [
        "-57249909944429548333036062454948680739432948421710792468027269626891493190687722122979531731670093922593120830",
        "-57249909944429548333036062454948680739432948421710792468027269626883923940989143117052128153049175302013033364"
      ]
    },
    {
      "degree": 2,
      "y_a": [
        "10387312696675765723746318102604603026655349843977161224665537925858931330912365434396856502533057454516751134",
        "10387312696675765723746318102604603026655349843977161224665537925859112854751038819497753876904087905094613123"
      ],
      "y_b": [
        "-3407038493954902256483044457420704188826509800909092035067718355129937361524190230007257296085159082029577268",
        "-3407038493954902256483044457420704188826509800909092035067718355127828418172895362343802141647308287176544637"
      ],
      "Q": [
        "-32799999320760325974539440387678493723013201457210434755148532147701664876300000963492937727630806448561799052",
        "-32799999320760325974539440387678493723013201457210434755148532147680788608948959032490402473378444519994620186"
      ]
    },
    {
      "degree": 3,
      "y_a": [
        "-11240884085652276899653129691014784831698488682093074716771916501694249330345567271358767082999621469283521218",
        "-11240884085652276899653129691014784831698488682093074716771916501693924890097664067791399205576546962226125140"
      ],
      "y_b": [
        "10847430891293232749046498578163150955908111377283376015463256234691190210051500809088778029781500060657687660",
        "10847430891293232749046498578163150955908111377283376015463256234694210983723341629479074354860044135371428448"
      ],
      "Q": [
        "-96499802049722736128233634551269575117485909814086634412536132742991521434823030897327323064710885549305222249",
        "-96499802049722736128233634551269575117485909814086634412536132742961863110411587710082127559920715220513989049"
      ]
    },
    {
      "degree": 4,
      "y_a": [
        "-27898779064617513607366186009475063742428592356845996849813754229720522384584545084502825220234338601305814622",
        "-27898779064617513607366186009475063742428592356845996849813754229719835045973536919705599707766650285861960475"
      ],
      "y_b": [
        "13236105279323560224118716434366945848925008619102918517951683191718715159936603660995464869750019915912350217",
        "13236105279323560224118716434366945848925008619102918517951683191723561411929210954823081037678036817849036231"
      ],
      "Q": [
        "-47443313733073660739290465971650712281695263993051779351853618533176400971341637178937818475120688654598020788",
        "-47443313733073660739290465971650712281695263993051779351853618533157861277564154805691723605080821570901274333"
      ]
    },
    {
      "degree": 5,
      "y_a": [
        "-44638513047765841598445577332169167921992912137731257599176218065469720533374611249122980987581684994813666372",
        "-44638513047765841598445577332169167921992912137731257599176218065468018156062039115304247415663077078743137544"
      ],
      "y_b": [
        "4572771586032505487345352966206617982278247357062099121502271998221057600900411503902817282949647025196600079",
        "4572771586032505487345352966206617982278247357062099121502271998229724508947465585155503392571435048065327870"
      ],
      "Q": [
        "-10244005173602826336947328562422140405773112713310298727985159756163095515038531771558096490750599004049760578",
        "-10244005173602826336947328562422140405773112713310298727985159756143289076464810690562833442590210168913836729"
      ]
    },
    {
      "degree": 6,
      "y_a": [
        "-81377628555246760473040993544185484036535957827836015187209651806912530015879022454529370205598971537821371937",
        "-81377628555246760473040993544185484036535957827836015187209651806907672775046867842870581430037421074679611307"
      ],
      "y_b": [
        "-6724927584656108040730493278919263385180294134914453398041157777965715515631460269717791689973124515657766573",
        "-6724927584656108040730493278919263385180294134914453398041157777948528353381465711011924749863245520956335266"
      ],
      "Q": [
        "8263852982752620982933779049759839252593630641180136643176702679123655136197135841438990267420658579866949241",
        "8263852982752620982933779049759839252593630641180136643176702679145268640797409717315864332953628595609644248"
      ]
    },
    {
      "degree": 7,
      "y_a": [
        "-190797224809626950922264982120451055266325589793071737398040680179381759822361019037823574526634929676326595395",
        "-190797224809626950922264982120451055266325589793071737398040680179365999595439257326118143144808123248580951502"
      ],
      "y_b": [
        "-15889432899585790941819476534607919525864462377910940851747501228903338306670452559269805509380812057741177213",
        "-15889432899585790941819476534607919525864462377910940851747501228865748815174697595458869666697761658713226768"
      ],
      "Q": [
        "8327916150478550640410324934408467814886207298138865430191441551547946974568492660352124404931102210072000327",
        "8327916150478550640410324934408467814886207298138865430191441551568336154766338792525182247511099446917224355"
      ]
    },
    {
      "degree": 8,
      "y_a": [
        "-555545936713646086885083348534457210260688096842766680495976503912741248917249020702845783562518263040018493836",
        "-555545936713646086885083348534457210260688096842766680495976503912683766359628355852677576992971903252994481246"
      ],
      "y_b": [
        "-24127334390050664100022602444164060541550676917919097204279966296688818674588896235739241839990184465820629932",
        "-24127334390050664100022602444164060541550676917919097204279966296598644188486682706942365383875018843059364091"
      ],
      "Q": [
        "4342995384463949617515669296920402108040469565297558660462774217579222541229839523635035876432366724061193181",
        "4342995384463949617515669296920402108040469565297558660462774217595903601211080589138740866186300515244221539"
      ]
    },
    {
      "degree": 9,
      "y_a": [
        "-1911010102699477397368221064889284109761848261488393642972966392267597034257307260995689984198670059143644348558",
        "-1911010102699477397368221064889284109761848261488393642972966392267363752420249645541741327628440912590385390744"
      ],
      "y_b": [
        "-37204588277780865673987296359873353911918351143162623001694064325348915775219386618702373049849466506303899639",
        "-37204588277780865673987296359873353911918351143162623001694064325112889830712487068745345788380931156410856787"
      ],
      "Q": [
        "1946854609780762829214472689342149963958463072281547850826822180507277591811577669276167181139427576178609044",
        "1946854609780762829214472689342149963958463072281547850826822180519866096831284950603733974573403855012613296"
      ]
    },
    {
      "degree": 10,
      "y_a": [
        "-7524997866696152465401682848548962780756216568173362201153308591877243146261065420185850164459155003792740489093",
        "-7524997866696152465401682848548962780756216568173362201153308591876199071450946596467695821434320984474454464857"
      ],
      "y_b": [
        "-67376113290180146354485606909997353421421311999409382536569422498106429345121376200036965104724003321160847854",
        "-67376113290180146354485606909997353421421311999409382536569422497435755712760454055594040575446886686092591966"
      ],
      "Q": [
        "895363885594848733351132678968604262374892347563404826066705473964331916846810668509648788667637608558561850",
        "895363885594848733351132678968604262374892347563404826066705473973368755304385972088725509784963115722672298"
      ]
    },
    {
      "degree": 11,
      "y_a": [
        "-33257152665657175591561889784013537754885489586577401828366257742910497203901407494791908185898636514512558822572",
        "-33257152665657175591561889784013537754885489586577401828366257742905383643951663375560754869746007646906879260906"
      ],
      "y_b": [
        "-145947807133919957502537276868515749197602137557488382649558823579600388598934757581344028202087415798541359665",
        "-145947807133919957502537276868515749197602137557488382649558823577541229261225511047174766592337411579090023525"
      ],
      "Q": [
        "438846369685256295757243281873820149265359332589684029213871177453915614606324191957858990832721511403694064",
        "438846369685256295757243281873820149265359332589684029213871177460174719319338096960104690158144793574512742"
      ]
    },
    {
      "degree": 12,
      "y_a": [
        "-162705317993736407465861945436668100543042555743931536156465695140105823996302021039509287002148465787323765947733",
        "-162705317993736407465861945436668100543042555743931536156465695140078601825999479074086205945276250660422478708236"
      ],
      "y_b": [
        "-367146881549920196141235500264531124053703797318554448672035806728081813843171116151596130572245153565762395511",
        "-367146881549920196141235500264531124053703797318554448672035806721280504055602863255209025670599968392245727145"
      ],
      "Q": [
        "225651432956883488251501645431252436148736227321740124431551715913796699825569254861277796432908594223048955",
        "225651432956883488251501645431252436148736227321740124431551715918014593309052132592332222773045980735104042"
      ]
    },
    {
      "degree": 13,
      "y_a": [
        "-871987069554905328183261336799650040429643025570488160100342924178581426888743481473129337568816370286334941944556",
        "-871987069554905328183261336799650040429643025570488160100342924178424837086007152243878044691647497019783008361876"
      ],
      "y_b": [
        "-1042191069434592542044398220080854463853883400649120727981938408534770254072994638810681563410559736838410593337",
        "-1042191069434592542044398220080854463853883400649120727981938408510701085600036919580533491969181339886914159358"
      ],
      "Q": [
        "119519096764424003849775153001285655082569498250497603795928342794165006787684635480627322573276054377834731",
        "119519096764424003849775153001285655082569498250497603795928342796946736475854748353358342380942523834658475"
      ]
    },
    {
      "degree": 14,
      "y_a": [
        "-5076890827988940886648793289492533492176517099040988827232218997176517143539413617728169246275099474722144755629513",
        "-5076890827988940886648793289492533492176517099040988827232218997175548887912644562687867384196343866569194813193462"
      ],
      "y_b": [
        "-3275343935408141868597184201289064533119560822866552875915464277470460154805199912673707073292815734607851426422",
        "-3275343935408141868597184201289064533119560822866552875915464277379536291250303861082344681377545698616261009070"
      ],
      "Q": [
        "64514760044693965379843813414562503270696350520507688785294663131731114392125973411304792009143794342493900",
        "64514760044693965379843813414562503270696350520507688785294663133534354494206119567372204921746333052140035"
      ]
    },
    {
      "degree": 15,
      "y_a": [
        "-31893741358005382290059698714359170700495109835452895179645952502664008320677628858758303033490223476078497018271015",
        "-31893741358005382290059698714359170700495109835452895179645952502657601979987019252958264568788459664227216167105460"
      ],
      "y_b": [
        "-11253197628791741903685951376149944493483556847792312216415553295666504263541256134876968706601903851523788923286",
        "-11253197628791741903685951376149944493483556847792312216415553295301113759752959207413773593402445277349579112312"
      ],
      "Q": [
        "35283404046189678291982748871693148574560658898421972387408486262220003430918010746161207781891316660811415",
        "35283404046189678291982748871693148574560658898421972387408486263372740184915858003865134634896446934117950"
      ]
    },
    {
      "degree": 16,
      "y_a": [
        "-214957804732171578874622695100904834218422346870463016229176221932929025254771633151442941271298822051449881257471788",
        "-214957804732171578874622695100904834218422346870463016229176221932883854803298043194690436320653278927812862671001387"
      ],
      "y_b": [
        "-41881646911744347670437494874067788901510985631922728122783280299540668302992624435060455304522211836514813346257",
        "-41881646911744347670437494874067788901510985631922728122783280297983499665516369680770308145008498522458018010575"
      ],
      "Q": [
        "19483659578644806824932558958351922041910591832287231713983251332451038639407374448000636037632325115109054",
        "19483659578644806824932558958351922041910591832287231713983251333179539517252976922035830012901198217654793"
      ]
    },
    {
      "degree": 17,
      "y_a": [
        "-1546775557002032853385245187972972361284748548963998320721227504305208976872079335857089473332508465127396339832302116",
        "-1546775557002032853385245187972972361284748548963998320721227504304870799572271188727640843415997983418348635010327009"
      ],
      "y_b": [
        "-167652859708935931553218076760605989013593017651201683722839756990963717080792833480798295593489831281616466717936",
        "-167652859708935931553218076760605989013593017651201683722839756983946558581348902090177589073125394059243977926828"
      ],
      "Q": [
        "10838861459246319948869075124991276623838705588145337444401447242996964782384128899002361143254893371457511",
        "10838861459246319948869075124991276623838705588145337444401447243452998176274092343688664943593104485559596"
      ]
    },
    {
      "degree": 18,
      "y_a": [
        "-11833164006152830515529994617099958182708969664517656995606234657601594771864899488926568798205955048361088232182647378",
        "-11833164006152830515529994617099958182708969664517656995606234657598915207549178640599995888084101131306187970946092395"
      ],
      "y_b": [
        "-717685835633753568999693738347137912317187576694369766178734650837361872766278483174775720880703232202536410867965",
        "-717685835633753568999693738347137912317187576694369766178734650804012779590761273632555941158181604710251894662625"
      ],
      "Q": [
        "6065037510344503720939526059555509575259644979962738931830278193692308365814676986851318123859565783720596",
        "6065037510344503720939526059555509575259644979962738931830278193975509120396922467187276035454879566404802"
      ]
    },
    {
      "degree": 19,
      "y_a": [
        "-95890832194727433126552284460546928568049554059957982893456392106272063761798059392465659874754506808956330583028970645",
        "-95890832194727433126552284460546928568049554059957982893456392106249659128197919758289365998539032244387503626811901076"
      ],
      "y_b": [
        "-3269694747715477432992276150939229878427457234917131084431580124320162699029928101963501931391153528260528716681595",
        "-3269694747715477432992276150939229878427457234917131084431580124153420418647852756974496850923362151354916256051067"
      ],
      "Q": [
        "3409809543706579617567870029778938250104152567051854458211032714984213928494465661415871930586013314461700",
        "3409809543706579617567870029778938250104152567051854458211032715158898235516274722507769090978790177769237"
      ]
    },
    {
      "degree": 20,
      "y_a": [
        "-820439632547446559949579248249425166767255170148601474799500254926405523652022016865681205691660070216391362881654135500",
        "-820439632547446559949579248249425166767255170148601474799500254926208367277642398652868967697894367225566801734021792052"
      ],
      "y_b": [
        "-15788972827736351198305140305512135718341839466788329135944346394244204956173982349167407178589884353343970723796930",
        "-15788972827736351198305140305512135718341839466788329135944346393369077404143125488268358956937927165829357017908883"
      ],
      "Q": [
        "1924452720392351911963842671739443999140585881833529393612115156625695530857015178815541529714595851101081",
        "1924452720392351911963842671739443999140585881833529393612115156732823672693849680528387755293455864887799"
      ]
    },
    {
      "degree": 21,
      "y_a": [
        "-7390189670715466481851511830315216197565249798889157825451263867437818578096569071889365185194914543656079614713588321908",
        "-7390189670715466481851511830315216197565249798889157825451263867435997058551821602368820381671198905156549034071065187267"
      ],
      "y_b": [
        "-80526652556063728960555622467159543343549446881588228261468579215813026441037092506393205613153185791525272764951156",
        "-80526652556063728960555622467159543343549446881588228261468579211001744568904594434446046728792822477468155574375101"
      ],
      "Q": [
        "1089642568649631175296772345189113046916886353324769079208716276436835243208964379818071254597750374586038",
        "1089642568649631175296772345189113046916886353324769079208716276502207447979733453370015102174634810705194"
      ]
    },
    {
      "degree": 22,
      "y_a": [
        "-69900503744074636926254004105150267652750229057479382923128420458591399058482542984070884209831073352697246155606874369571",
        "-69900503744074636926254004105150267652750229057479382923128420458573769167955569673683451603908694308337732917945206954482"
      ],
      "y_b": [
        "-432435387102429315938222657497490304834528284545481418649334583117183484314132870303687739606772734655618218904440230",
        "-432435387102429315938222657497490304834528284545481418649334583089527978634501351275820018488799328747392439563486519"
      ],
      "Q": [
        "618644164118897682188461190654284376393455823135937312193976559386098179334980331105051306380893566810267",
        "618644164118897682188461190654284376393455823135937312193976559425818310780915371009777199633774253107810"
      ]
    },
    {
      "degree": 23,
      "y_a": [
        "-692640087549352754652401912377007997972068374895613649606203928271183723298389186662392649008474302114972563901262406721786",
        "-692640087549352754652401912377007997972068374895613649606203928271005328714632587037316976078532101793033848638006411756957"
      ],
      "y_b": [
        "-2438432318666693098146588542849980498560776873956487643841072971633377820376533306344904344647824069991681525423480087",
        "-2438432318666693098146588542849980498560776873956487643841072971467471724542629048970649184381816735056624588677503381"
      ],
      "Q": [
        "352048973557706076602208586263401810717634052710890919373861418329663157183278102302942992701217379726315",
        "352048973557706076602208586263401810717634052710890919373861418353706543514571818412290066118347950760818"
      ]
    },
    {
      "degree": 24,
      "y_a": [
        "-7174950965894327502170852254631767306784430930885916842114654670768556081667407301495762700177595256113533135016613891472774",
        "-7174950965894327502170852254631767306784430930885916842114654670766672325397734569962324437153195735883210941221114410442718"
      ],
      "y_b": [
        "-14402850425763001498903148721677034524232210713669363779788591637577504651276371551403579685316223096827463995260519352",
        "-14402850425763001498903148721677034524232210713669363779788591636540485547838217211549292326244884733679478957023730230"
      ],
      "Q": [
        "200737963147428237332603259868528802533687776738947907082463260915428725853317595098324870359584013258765",
        "200737963147428237332603259868528802533687776738947907082463260929934755544000309660516250771137517741518"
      ]
    },
    {
      "degree": 25,
      "y_a": [
        "-77549194007939621781455633920526005558546252936829248527049099253069995083905444959545554299230886754752903688340272787477952",
        "-77549194007939621781455633920526005558546252936829248527049099253049272850114048190085633909623204965516219918238546780162466"
      ],
      "y_b": [
        "-88916475684195586889225060745407193058002723266168946884730719461191478244158577517858136259940165899495024699529696377",
        "-88916475684195586889225060745407193058002723266168946884730719454447929596790323462362945561116131550193808590978862912"
      ],
      "Q": [
        "114658155796038528753022823591079411391667933503311872817775353415275800490357144523870396891328325363282",
        "114658155796038528753022823591079411391667933503311872817775353424002272074033906227512602236253381770196"
      ]
    },
    {
      "degree": 26,
      "y_a": [
        "-873004995120149763458799536206731109199180162547177405453196848737275195341183739909709945773196574962623751458512424549769902",
        "-873004995120149763458799536206731109199180162547177405453196848737038095553244506070779711911096807021267842035460504183459513"
      ],
      "y_b": [
        "-572599406019969612425250034682738718691226202023963701095639038214452102584049477721783630811880395392365636789042169488",
        "-572599406019969612425250034682738718691226202023963701095639038168896011872929335445027679353624006753481365621436784236"
      ],
      "Q": [
        "65589476488752966593295197553205730485111353855018076577481054121531337637444331087789798171029594548042",
        "65589476488752966593295197553205730485111353855018076577481054126767459249153350171532947295416691582287"
      ]
    },
    {
      "degree": 27,
      "y_a": [
        "-10219590466818473396006684821230898514025621932464538844008483990755741555746396064553586424791984416072853535437828615000142782",
        "-10219590466818473396006684821230898514025621932464538844008483990752923999929449867633925064726973918545162628498050568208048755"
      ],
      "y_b": [
        "-3839469182107933648689706017125993242407823624337366186510721994898111580637930021786000119486063181657420270006200549936",
        "-3839469182107933648689706017125993242407823624337366186510721994578825055853096269053907596255003927199768732483077190178"
      ],
      "Q": [
        "37569697088881718727151499618119105980598580670864011109099012294091407270014322304495834795552624953090",
        "37569697088881718727151499618119105980598580670864011109099012297226024777542481557040440820273947266347"
      ]
    },
    {
      "degree": 28,
      "y_a": [
        "-124216302120143223166188845810837739308205679404528860615038569662973773892398102848841422079322473892338524114197609276045520626",
        "-124216302120143223166188845810837739308205679404528860615038569662939046706559810902779808233507219088334690579477275020220801627"
      ],
      "y_b": [
        "-26762536000988915679859907216820241346807609941479259038813814361908080913309622185983343061760036733214013713489959430984",
        "-26762536000988915679859907216820241346807609941479259038813814359589361181160439898286400414400599756417752940166707751738"
      ],
      "Q": [
        "21545107642235178538686241650717511808649294150651235641957965709080927524919651639596278146404004065830",
        "21545107642235178538686241650717511808649294150651235641957965710953629981855808253196646859665516858346"
      ]
    },
    {
      "degree": 29,
      "y_a": [
        "-1565494638821976643880004443479773509991402281920884385187104321671322044665485195270523556466000053577027268831975045725184612517",
        "-1565494638821976643880004443479773509991402281920884385187104321670878669180828452630640291139776430872075107390658752409929760336"
      ],
      "y_b": [
        "-193625232843847369847338857702687198909855053438166803732159988065208861372412457431627857225866834105770319216380884732907",
        "-193625232843847369847338857702687198909855053438166803732159988047781130065668947638916673209660783200706756352635365417939"
      ],
      "Q": [
        "12368310184029052477149912205798624675769935646236658230363943493066177922949131968430333479274974349286",
        "12368310184029052477149912205798624675769935646236658230363943494182922045121361472130837110749358093385"
      ]
    },
    {
      "degree": 30,
      "y_a": [
        "-20431262684537086406609843330512044336338027405445943471311564944515141323352045776179594815650558957980519958506519845477285556551",
        "-20431262684537086406609843330512044336338027405445943471311564944509284467248799592497475002388120810794986440218204850809532313953"
      ],
      "y_b": [
        "-1452009804230631127437177776375100351383311266222111558614168725457728913757841615345379001706834788409955469274640115220137",
        "-1452009804230631127437177776375100351383311266222111558614168725322309511138091662157841984148241947132380523838333942681200"
      ],
      "Q": [
        "7106804051467411738419547471408580698453174627417618420685540120593208442000567793608917802271832840342",
        "7106804051467411738419547471408580698453174627417618420685540121258050551878524726382290873654283303851"
      ]
    },
    {
      "degree": 31,
      "y_a": [
        "-275797838356144211062144211195970178169836334000734554578044755167665258121923041296059785464445570087050694397226619649344710070547",
        "-275797838356144211062144211195970178169836334000734554578044755167585299188824906206120016631368268625251139504989527690059937183461"
      ],
      "y_b": [
        "-11271709480849927968293336316047055642003677466411148357594881884271010876141321572848689349158668648922653241940980092800133",
        "-11271709480849927968293336316047055642003677466411148357594881883184286650597217704397212515276744382360951344872459281830000"
      ],
      "Q": [
        "4086946274863295121678133695822551898672916888346871018403599847930329894356121515044188985417312263426",
        "4086946274863295121678133695822551898672916888346871018403599848325544052189456738803488251326794955167"
      ]
    },
    {
      "degree": 32,
      "y_a": [
        "-3846401702171148438240031196345809350072543917492893369986831695791216670340912423853246477985852189824871327087451977769613104637655",
        "-3846401702171148438240031196345809350072543917492893369986831695790089660490480622711752808787053338365899081926629376046824600737578"
      ],
      "y_b": [
        "-90469614536631814293766776579133610006395858997047002088972969387352046042760896899473049507174341561382307345227701927605900",
        "-90469614536631814293766776579133610006395858997047002088972969378354309029459863379676925194746957082521272019730848614814844"
      ],
      "Q": [
        "2352058405276940652379159880827789379657094031941648164458438049507474989745038427204247460381341184082",
        "2352058405276940652379159880827789379657094031941648164458438049742090239060328831074123875965733514000"
      ]
    },
    {
      "degree": 33,
      "y_a": [
        "-55364827166573992873901077857289573881736142042551672419056816703278417828402550179858766856109767756285465447535974275916453209090379",
        "-55364827166573992873901077857289573881736142042551672419056816703262033723357947109626246653003351138586438710380439273481501273216943"
      ],
      "y_b": [
        "-749936477514916711878626780698368056524879878187216204870874475229786046485544380578352260940745569533529302280889425132857555",
        "-749936477514916711878626780698368056524879878187216204870874475152992666434366787961267426132252274676405481641211657030510818"
      ],
      "Q": [
        "1354535931736248585178200762581922688914895918157983255404096673190074822331623016657254130998723217513",
        "1354535931736248585178200762581922688914895918157983255404096673329179941199577217491225548135870502091"
      ]
    },
    {
      "degree": 34,
      "y_a": [
        "-821683400312931067493744442309775125776379837792358419776861966995240403191742168391166236112343007331914787695455677932946299433361107",
        "-821683400312931067493744442309775125776379837792358419776861966994994958898712415786308907042170392256770917131930156030971403400979641"
      ],
      "y_b": [
        "-6413621780031658683906350598922913572808680301540610084798951887865010761761981086259590922943471816947639034647004658321465631",
        "-6413621780031658683906350598922913572808680301540610084798951887189994981267319522072160126978082834788543867796457311700860281"
      ],
      "Q": [
        "780546592226286414033262452455161589649712853351493911094430308389749685757149729489866329789314855517",
        "780546592226286414033262452455161589649712853351493911094430308472133191046646342934732692462574151633"
      ]
    },
    {
      "degree": 35,
      "y_a": [
        "-12562259974819507947244876874607268607884552316392540763177686960775417947797733744729036773740781615436481475232212683419675205461823483",
        "-12562259974819507947244876874607268607884552316392540763177686960771632283786153659639051502290374704215837319348478533563626546360257995"
      ],
      "y_b": [
        "-56534914833896497282959381584439247410803798846714144975014198785545417288138185173002296228537932518332303211638278981318394848",
        "-56534914833896497282959381584439247410803798846714144975014198779439552550190724279941167841326173299781329652434299366734758885"
      ],
      "Q": [
        "450037771445728893974869255296718046165583204820595607286064521371395355074465377756236047016759897921",
        "450037771445728893974869255296718046165583204820595607286064521420135802001791219230787872416989604204"
      ]
    },
    {
      "degree": 36,
      "y_a": [
        "-197673572054823335307158979595518853975496912246399329475088584748385247723442339142870601668133619844757826720060421407618003549722873876",
        "-197673572054823335307158979595518853975496912246399329475088584748325180890320699446492632420174581772809736178409659729059548082255811084"
      ],
      "y_b": [
        "-513178365372298397508584612869660526381752345333710970547371456898288333915466075254923421874402179599116418470965724851598955393",
        "-513178365372298397508584612869660526381752345333710970547371456841496513465815860627631515012297599949995493135891405882863290953"
      ],
      "Q": [
        "259608990740538694786861936468253829339216422833367038236992703417270255372702191349342288229482569639",
        "259608990740538694786861936468253829339216422833367038236992703446079245242674823776643218722173089306"
      ]
    },
    {
      "degree": 37,
      "y_a": [
        "-3198845668720143306154102901157225152297447785607757037350819827480499745614401639594612436949929712354289863286483041816409670167252969713",
        "-3198845668720143306154102901157225152297447785607757037350819827479520041775171469569044186082006780481694907884987042229222248878936522930"
      ],
      "y_b": [
        "-4792759511149210688711838095774226820755915069225781038863347306689484608821614356314949173900461101445640047872145310377988600011",
        "-4792759511149210688711838095774226820755915069225781038863347306146722662798256484890276322327530241014889321563915532660367983844"
      ],
      "Q": [
        "149827781878167057190989434108027436629061993785126773416520317943814523845117139556737930459086824002",
        "149827781878167057190989434108027436629061993785126773416520317960827842739379324444958153914891016901"
      ]
    },
    {
      "degree": 38,
      "y_a": [
        "-53194617382362360332733986076710413427457858822262238236564152758307805327463148753967285576063561437562122172849062987943776363677692565733",
        "-53194617382362360332733986076710413427457858822262238236564152758291391726001212676102230928094445139451637015201752201028339506435291901950"
      ],
      "y_b": [
        "-46016950480068639598612718570502807050258595716986323746970751407463044740915599959019749776986578217113765652663576280692926167903",
        "-46016950480068639598612718570502807050258595716986323746970751402136890644128683404990810915673047000367961198481767428624325333747"
      ],
      "Q": [
        "86506779716638010244978084085075672632743321308458747977774755510783578673380362823651997278530565038",
        "86506779716638010244978084085075672632743321308458747977774755520822851888677238533264118433962352740"
      ]
    },
    {
      "degree": 39,
      "y_a": [
        "-908355192931604239567406218932423277542940116524649356966036950838892667427626987443944345981536272186062274614821918047973626668545361641189",
        "-908355192931604239567406218932423277542940116524649356966036950838610400545351743684704070247455577782321401384054970641998843932550590940965"
      ],
      "y_b": [
        "-453872570986329147855999147884470364989359558223164489651074932694031116698746906071478549224708439472565076763109174334984776243890",
        "-453872570986329147855999147884470364989359558223164489651074932640400905958084001727605160298436899877295772891161784707382115230482"
      ],
      "Q": [
        "49966420021391792801758535527357726352819309515188580458160646233343667134605157097220437167814601123",
        "49966420021391792801758535527357726352819309515188580458160646239263295250904219727026732401354181210"
      ]
    },
    {
      "degree": 40,
      "y_a": [
        "-15916874639335035670317635679376308052200318976686672635288102765913554636475362621211513721713823502600762438738153091955095870097832891777642",
        "-15916874639335035670317635679376308052200318976686672635288102765908575247450546501909593531453815025652262306889750291860553682144241944889465"
      ],
      "y_b": [
        "-4595376477819261537870017156536590744913426294156016914541097544903198238198684068531107269635954314524476566894400345584342110934862",
        "-4595376477819261537870017156536590744913426294156016914541097544349438557003940907997035292432343301214969453557661564615595504033710"
      ],
      "Q": [
        "28871098013568598673388069037884162222568236529199977408239807157867261892185629319357249505557424847",
        "28871098013568598673388069037884162222568236529199977408239807161355366800095925918829579441233985634"
      ]
    },
    {
      "degree": 41,
      "y_a": [
        "-286015607081825675720988105745130748588045664770345122897191342985044147256874551498857409473118492098979217852541173513017633469788376886545736",
        "-286015607081825675720988105745130748588045664770345122897191342984954098142082086059044093807216985641050675504204941574591557954243786478527089"
      ],
      "y_b": [
        "-47729086711142461048971433764590436983501244126502589754541399134874468127340939291522183315991635842440645846323404649817962392521239",
        "-47729086711142461048971433764590436983501244126502589754541399129014614386047972614408206554790655711905255337505970766040790127380003"
      ],
      "Q": [
        "16687581212128656657767106712443608499346761356576860385051261169561698736508504061381559151634044804",
        "16687581212128656657767106712443608499346761356576860385051261171615740759038424445164371236089528583"
      ]
    },
    {
      "degree": 42,
      "y_a": [
        "-5267219596711359632499693614844646760696415454009547421211398049216069008305945219369947840595366714050047879215638101612994667606389043807269291",
        "-5267219596711359632499693614844646760696415454009547421211398049214400569374352930727353482554774138769794959006195086158575517502210185084204562"
      ],
      "y_b": [
        "-508205277875368794152296003714971065968838769655424952179631529582787155999488600671096725203173011867218246434983375904090683295297968",
        "-508205277875368794152296003714971065968838769655424952179631529519275201288087813235444856515828523456692003421436802712628062626461905"
      ],
      "Q": [
        "9648454341882228690052546834320903202011413127473816848309941821017838084563292936831425879890042379",
        "9648454341882228690052546834320903202011413127473816848309941822226690916894272250931931733756834223"
      ]
    },
    {
      "degree": 43,
      "y_a": [
        "-99351836209966229994261174703673750057419666029375444627551283940461517973270816137387745948817488666443600657049785108018118166279682662739509929",
        "-99351836209966229994261174703673750057419666029375444627551283940429864525739062294044672845205797150345811987064307410883850174454490056136448677"
      ],
      "y_b": [
        "-5543991355703565012562102274941721736664504693514239409220354747404520430232882667437859872906899063522528459282120864411102733447359573",
        "-5543991355703565012562102274941721736664504693514239409220354746699846243497484320373974379610538121456200053973588559292370766928659064"
      ],
      "Q": [
        "5580159931807514433951204475990326857949777575380005788595671831401546411881434504155910137584894043",
        "5580159931807514433951204475990326857949777575380005788595671832112595675468911294753668551134378233"
      ]
    },
    {
      "degree": 44,
      "y_a": [
        "-1918352212648225159786225705158188518090344444469342722892089651413187668212442088158919751324479388340524740237948349116735734983279223688708127404",
        "-1918352212648225159786225705158188518090344444469342722892089651412573092731985871903595696699502946402208417868566725213138229862610761247152661360"
      ],
      "y_b": [
        "-61926943520769474473689681573239290064155870357359857811017496992272236138276446369062251305068203036887799293517519077711181222317171471",
        "-61926943520769474473689681573239290064155870357359857811017496984272845615003516311745058947461730627185689729330423866066808443765893764"
      ],
      "Q": [
        "3228132097561024420794125346572736434957343133575782560828416429566729042366437810157278276866182261",
        "3228132097561024420794125346572736434957343133575782560828416429984756022956773793356560124643781115"
      ]
    },
    {
      "degree": 45,
      "y_a": [
        "-37897040107367785605878676022693365825754030948015768795786901256484758756336062237093457208303851926426787063341956727046068944950258784081861054329",
        "-37897040107367785605878676022693365825754030948015768795786901256472553492201101200275037746035279178892109725897865803738114077451609561376726619775"
      ],
      "y_b": [
        "-707895271167192150781241541636189139212383319336148962990025459530876556397531826097804401460614906073891888559491358581335586252220989838",
        "-707895271167192150781241541636189139212383319336148962990025459438013614371410025202659097901110848741487279718878734097920793032456790077"
      ],
      "Q": [
        "1867943430836874470199286097661982504006577014067516239455275353923561496531576270952071340518224597",
        "1867943430836874470199286097661982504006577014067516239455275354169203185676710171897935215134791721"
      ]
    },
    {
      "degree": 46,
      "y_a": [
        "-765568048053049639689259220003039999790729526326446775988138564565289725771174898203141889837939246787542200509625366907361439570370179916152147968663",
        "-765568048053049639689259220003039999790729526326446775988138564565041914541277296289969039983710956770107286007852122789118842884331757124886877974255"
      ],
      "y_b": [
        "-8276761689023537609312128908576399478462700000034655974789599040513876128142055273270048201208277515815193620975599401870026812831536367393",
        "-8276761689023537609312128908576399478462700000034655974789599039411992844042603479587533361855113529717891110134742131684767333028063071363"
      ],
      "Q": [
        "1081126845624310030389954137404144747771941579306968099807529705045431668800156088104054555542565876",
        "1081126845624310030389954137404144747771941579306968099807529705189711780887044863892720922522279333"
      ]
    },
    {
      "degree": 47,
      "y_a": [
        "-15807048570984210970635634709242645389736299137806821797740175886785763500332174310126592584195702438920097557410545536391884258882257445592195018333742",
        "-15807048570984210970635634709242645389736299137806821797740175886780621998686097090784336449506732708686830092192859852017827407984424689852075909532697"
      ],
      "y_b": [
        "-98931424368710563907421672011162976302707551954268037235222481745312128221006330064315065027735029038084336495938740121300712816525873831293",
        "-98931424368710563907421672011162976302707551954268037235222481731954305437127056160718177257125566646229998138215865454294489809953743033060"
      ],
      "Q": [
        "625869047750706646165802462927272111545703514427272389243177783987809196595080789047895797453410754",
        "625869047750706646165802462927272111545703514427272389243177784072518254020580611292349005523816148"
      ]
    },
    {
      "degree": 48,
      "y_a": [
        "-333428239195651343631094351876121897357779496471423583981601977481665715240626802664794866542843802485927285772924843775193710451093950291237702236649362",
        "-333428239195651343631094351876121897357779496471423583981601977481556757978292183194567663150951743485382675976466086594573566854012219580178472537773937"
      ],
      "y_b": [
        "-1208315980322228073465465652431937777284727136975356550607542548655186293115481844943335120851840344666648520315298620883102724810855252501093",
        "-1208315980322228073465465652431937777284727136975356550607542548489818789381287829677111883817719697985109854039916459785283542815110591745304"
      ],
      "Q": [
        "362391614830561489977173742018426603943385235292654847532191869059428476669364789700829504396499760",
        "362391614830561489977173742018426603943385235292654847532191869109143028777045274654524502285421756"
      ]
    },
    {
      "degree": 49,
      "y_a": [
        "-7181965490286015656496906667406226939004536096669401041519890942431444837518309155412233672587735915831615107017959502855717854513290690427118215140427432",
        "-7181965490286015656496906667406226939004536096669401041519890942429087456737621199893017515985084750576165816739778292679732415005685749407532001902247162"
      ],
      "y_b": [
        "-15072955857136002796212887809611232282077952434353822979291723810415758255559432161255839855718951990872007812964444093824284029046930211847495",
        "-15072955857136002796212887809611232282077952434353822979291723808326008657078559261531991007965417195105859193860400821880223827136636343794902"
      ],
      "Q": [
        "209872295787594144672099651363023524476508027011105551175836391574956453599288224039353549224144259",
        "209872295787594144672099651363023524476508027011105551175836391604122523674101946027289534498188701"
      ]
    },
    {
      "degree": 50,
      "y_a": [
        "-157901557955268529836701801218411992588399564430295450030350818026909198160487711936736494215031267005805588363972061106200826598044712809435868585465426589",
        "-157901557955268529836701801218411992588399564430295450030350818026857147237336665639496718539091839077637916547046273952412448358652790465237498751167587872"
      ],
      "y_b": [
        "-191953364875376828109215773601319551272266389670535740339489507046259818319826949955873393296552127273971909146656114185165333350717034861621037",
        "-191953364875376828109215773601319551272266389670535740339489507019314064372693146564471054856452278194749887459944980038382513261269254466779122"
      ],
      "Q": [
        "121565212757276742628902366704312305420864317679258458209999535081723734028734985560194052533869531",
        "121565212757276742628902366704312305420864317679258458209999535098828713936694987083531661590380519"
      ]
    },
    {
      "degree": 51,
      "y_a": [
        "-3542028829313019871749789837753490989950758631589238624926327749987032063266893076726592532983622085235128576807402769076123298627902217876938655033010655276",
        "-3542028829313019871749789837753490989950758631589238624926327749985859659352720871728014607767524001711984926421590241096575345642179141475400302058692625545"
      ],
      "y_b": [
        "-2494526764855423820302954964729512650381285221732619656687971452225622065439324768596282578705685779379232137103591443829174569507938599255851077",
        "-2494526764855423820302954964729512650381285221732619656687971451871243295746024778944408618589439868362209367528743266671987217923117234583352510"
      ],
      "Q": [
        "70426495239431460178739690392096526352751406073040330373952026733898630241705498456518124236160529",
        "70426495239431460178739690392096526352751406073040330373952026743926906966629661595349842679748859"
      ]
    },
    {
      "degree": 52,
      "y_a": [
        "-81034113733926976326383300411551032073635889839032736917695388551216446855530935511708075109231230871616766316690230443105967182431590788415095487166689073083",
        "-81034113733926976326383300411551032073635889839032736917695388551189518615492924078365343628826770247391578513127598809834307233948913075737111564591478163875"
      ],
      "y_b": [
        "-33067319239234094599925421484207780797737815225505591733328039602253005464331846131289772896623654497216113244639504204220327624296632690163084198",
        "-33067319239234094599925421484207780797737815225505591733328039597501163050082932892595075007904053961540352299087884397983878468141905104515661917"
      ],
      "Q": [
        "40806664891541384332541432276742785320240674887394420627697942546788284402244932898027829679129488",
        "40806664891541384332541432276742785320240674887394420627697942552665847210620950340698626979515827"
      ]
    },
    {
      "degree": 53,
      "y_a": [
        "-1890027213360706377848676450862879425195381016815493100238841546551424857403315659502648878832885968608425543137893378785370279626766485714856104916541390634187",
        "-1890027213360706377848676450862879425195381016815493100238841546550794395684149272762925169139146939296492831148992725002107560770850829376870767066926705463716"
      ],
      "y_b": [
        "-446949529352272952687712722569008309077349880281032513120676089017318665972764755626570484222835657999813808747598025768521989038949433679606358044",
        "-446949529352272952687712722569008309077349880281032513120676088952378237586555277594834193682190886870234462429439917233052970878806526790841861476"
      ],
      "Q": [
        "23647782751103377477384694078786877923851509628683061460442420518223902848224697464817167299027322",
        "23647782751103377477384694078786877923851509628683061460442420521667743134955249692819639314178832"
      ]
    },
    {
      "degree": 54,
      "y_a": [
        "-44925527991047286414568592256478981571816126197573917765411932419869640546582798771002870212369725885911076769527270278354192439936566880860802642426659237677148",
        "-44925527991047286414568592256478981571816126197573917765411932419854599650610915751553484751271631416610618653118635109675890794695715646471135689664142934075017"
      ],
      "y_b": [
        "-6157488102142407161270852444774041053960650090488578781535702265517100993455590533509759414112162603924407969275343290662196605204345560762345549479",
        "-6157488102142407161270852444774041053960650090488578781535702264612879903559256360491216439087858047331294873826200479728645682288088045923294793600"
      ],
      "Q": [
        "13705989395092841503973236083144913480684536426207572690067705251526543803275652006075989603101252",
        "13705989395092841503973236083144913480684536426207572690067705253543843619281755441803164794298451"
      ]
    },
    {
      "degree": 55,
      "y_a": [
        "-1087902166641779252042390044508949121984994475326738750216010222788193822280643865957303843841119940882552176702704613464332596653784037124238022075923281302274280",
        "-1087902166641779252042390044508949121984994475326738750216010222787828309282509337904152739117745847994521994852941192450969850294989337501161798604992102341190497"
      ],
      "y_b": [
        "-86432574569058598375389067575891884463289080828428856371386114586697869603909737993273897669902944976671770447963105460442274659988619103934404201848",
        "-86432574569058598375389067575891884463289080828428856371386114573874755129287891531807830054240897135107581502390150959013870334466942374249133434561"
      ],
      "Q": [
        "7944884863669806841960081293359724748335965488264030917937738227510303011301736030198614019742014",
        "7944884863669806841960081293359724748335965488264030917937738228691673400622533856036735314704566"
      ]
    },
    {
      "degree": 56,
      "y_a": [
        "-26829353708833697858391739755801293248661012828258334702781277866937307854779535335509759399957448578043287217756957308731960544069046554095696940251907258407352307",
        "-26829353708833697858391739755801293248661012828258334702781277866928263004648298022663570089598966386349654611984385194722660481722965472277835408092129598062131688"
      ],
      "y_b": [
        "-1235745815462984604793610796652334472507721996944739582649250189769091414986953942277436463771163221866496737040413807428949164804903925908658632567739",
        "-1235745815462984604793610796652334472507721996944739582649250189583938723954933613445465651371564905089678118385274043480199031097552446851179614922535"
      ],
      "Q": [
        "4605947011895814554210122085828273387590335414131365116479391515834096086484364631131618817681431",
        "4605947011895814554210122085828273387590335414131365116479391516525761245661385351353986335792555"
      ]
    },
    {
      "degree": 57,
      "y_a": [
        "-673615126234640081918644493635791941337999814245037452377398722170839335255751458236267848725658092194097499779217894662360745730378245549414190606328584470718871555",
        "-673615126234640081918644493635791941337999814245037452377398722170611495361727675800246902144214390811206285688820763947621623899763773022350301499248458732126440799"
      ],
      "y_b": [
        "-17989259984687407553037688456373648245015875464282817576161980273301769363805187871340480994575752637857843982591795650454668195801827743261690556052998",
        "-17989259984687407553037688456373648245015875464282817576161980270580651900381400444576415142959939923577419670399533791041689704540049203203270385583093"
      ],
      "Q": [
        "2670554636331194256268529176259316861772366165579116455628564038496341832023681654356545168935812",
        "2670554636331194256268529176259316861772366165579116455628564038901202403893780433982521041705756"
      ]
    },
    {
      "degree": 58,
      "y_a": [
        "-17213028318427514508411527884039672725101698243830329563804793325225042101170881674848314798828874562710214426528990845135133526033706147276051089274111085600034007456",
        "-17213028318427514508411527884039672725101698243830329563804793325219201557534816185396250473253495038524637891762184648157532189558559565798362279801869110157026011515"
      ],
      "y_b": [
        "-266556805405638835123796534403776378771210459919570251096100098870475906500290226629568962485557414644455440661324508872347955276279478791951045999171081",
        "-266556805405638835123796534403776378771210459919570251096100098829783526125528005820663618324567965195834355083298937512914239133963987564129338240562852"
      ],
      "Q": [
        "1548575883769823288260963987762095084475148873728432332418309713318134736757005433777296886452276",
        "1548575883769823288260963987762095084475148873728432332418309713555064722989184442894508263744950"
      ]
    },
    {
      "degree": 59,
      "y_a": [
        "-447521532037844746340764225617300133110173943644067879920160197176786542139066806629847661754265283608547347959845987976855213263958243778570904309391521993231608958870",
        "-447521532037844746340764225617300133110173943644067879920160197176634227463700552705584523516471023097285179181534332284348551507908988600856752552269680824154660519825"
      ],
      "y_b": [
        "-4019050164845550957595701982103586515573472601914460300011154823701585125950891915431612619872344836635163239938538577540508144300773601321925292449731346",
        "-4019050164845550957595701982103586515573472601914460300011154823082572267060124821847406801259377063175095530917019542541091893348547924263340471793618323"
      ],
      "Q": [
        "898068556957317349872015440589465648638680075086442144123755326369694542833936332449538385346417",
        "898068556957317349872015440589465648638680075086442144123755326508320442301361379767878739235370"
      ]
    },
    {
      "degree": 60,
      "y_a": [
        "-11834603017238415990215645133612142269173429657759726126898186742194394719931516736353592881927920599638268438331212866238869357587761515423342592073625989624479953619888",
        "-11834603017238415990215645133612142269173429657759726126898186742190354830917563053929939706427447802949767201314084370735351268375442323764665464157796901793605789267912"
      ],
      "y_b": [
        "-61643006754687410107054314079695465042949606552251717230952102972346411983398813731452103123675215357434334050100724937693427474281836786351394240738574741",
        "-61643006754687410107054314079695465042949606552251717230952102962770427038612649972033104937003588820553861788238597676006506807828475505702856047194171867"
      ],
      "Q": [
        "520870929636570930889686701187646704801304705330926072897527432501355139925579978580575217826525",
        "520870929636570930889686701187646704801304705330926072897527432582448080164219936564447576569473"
      ]
    },
    {
      "degree": 61,
      "y_a": [
        "-318238540466015730962710465351666595934550013124845326325146012937376116553749653469785468691604833042432074970738538989732241614839128632197120916102778261519862206186004",
        "-318238540466015730962710465351666595934550013124845326325146012937267169693668652673235005670574196400106841448123226049242558720009337512498149077602856253404264016701115"
      ],
      "y_b": [
        "-961490421209727703089968636014542140099039073809272199125212332451356406213741585727519075872759430285364525331102157149112692530589922465939160072571138993",
        "-961490421209727703089968636014542140099039073809272199125212332300749496606959190803774392546476415579813887696088721351295687218780646768851635017131940122"
      ],
      "Q": [
        "302128843288986860481327784921772212958087717282022431110033918446210612760838740211967729605533",
        "302128843288986860481327784921772212958087717282022431110033918493639208076139042450590963136756"
      ]
    },
    {
      "degree": 62,
      "y_a": [
        "-8699443735622004771417554248375236361352246855779745412697954471610520961110436081310832937616291557880087089029975508484018690787023553557831303923974308196966153663440882",
        "-8699443735622004771417554248375236361352246855779745412697954471607534478814752814751409301347177079657519472079680158384898988491067970965817789347383895298084487488522755"
      ],
      "y_b": [
        "-15247025798491166463322262143601015543695837060340857235215728408391651629864026416199844984721890357178663259062035714481233629032771313460681460369509389082",
        "-15247025798491166463322262143601015543695837060340857235215728405984140690368387172127993898307649211731198902393603081674234139704903394712104909476523403671"
      ],
      "Q": [
        "175264376227395804642130334794874978234157782786530976644885800389328900927402098343713926029181",
        "175264376227395804642130334794874978234157782786530976644885800417063377434017499361553567380667"
      ]
    },
    {
      "degree": 63,
      "y_a": [
        "-241687409317579147887713274797645212687868770790372052753169156976672726658349730021056693420928883743236025576505383738586652410113038494124559423071016123047946639342554585",
        "-241687409317579147887713274797645212687868770790372052753169156976589532808806660650009274445744105735244044379721468420795852411874046781545612699863320471307635035529871470"
      ],
      "y_b": [
        "-245746094656934039094655998412378740286063824116513317772617489627217632755521196511913422362121835560090898866095413670769552790907403491170488230911341233535",
        "-245746094656934039094655998412378740286063824116513317772617489588111804908158460348853832500792205987684854074791853099149273602419022119863064341654590336427"
      ],
      "Q": [
        "101679311864368468982885272495381080068949046473645320795210221431000075400247172775623965536707",
        "101679311864368468982885272495381080068949046473645320795210221447215408624161658975322975058658"
      ]
    },
    {
      "degree": 64,
      "y_a": [
        "-6822260714882028454004665445548710109117752341447061821908934714973486128516262098898643475388944678021912615780484236532998518789020284742754502289463145183699976296699243728",
        "-6822260714882028454004665445548710109117752341447061821908934714971131630984959426052595307087584816778491155497592358419912826398680341962910832304768570093570918749367020627"
      ],
      "y_b": [
        "-4024718878251852596814027547785658644834935960702752877411953730848258414833282339044267656938630489116972591182578243680021327749534499861264068976262788745499",
        "-4024718878251852596814027547785658644834935960702752877411953730202966937721318610836671100872385871112535437089147419032595132482125453152936120366171443876277"
      ],
      "Q": [
        "58993917800185515684827111776467827646752518957166858157708639426507737722608629732731471601335",
        "58993917800185515684827111776467827646752518957166858157708639435986714186224625084449399129272"
      ]
    },
    {
      "degree": 65,
      "y_a": [
        "-195616633641466172621695331106390266591330025135298349913556008525605282956670778086137423658420898410228255086529601434423970401693102437118583018805327509026003455119894235090",
        "-195616633641466172621695331106390266591330025135298349913556008525537600811464708753384545162557498824463404258315583126924177964143566894550700475375757531817531039294016065296"
      ],
      "y_b": [
        "-66960960722592353434427303296975851941366763496516393640419617228723873395478056039698836494065194083700795400713544642220477135024479739252132103862260192771581",
        "-66960960722592353434427303296975851941366763496516393640419617217909376806892541808746994652662158149437940365704798571998711838350161411288466295567353380697493"
      ],
      "Q": [
        "34230709053771482819628753570436871328964600249271610447332080106133013286798894427191619437059",
        "34230709053771482819628753570436871328964600249271610447332080111673270505750965354543247440922"
      ]
    },
    {
      "degree": 66,
      "y_a": [
        "-5696147666035708989446841011077653558048788090660404181772443314369847190221968168568554983184156631457386157721983633325116423432342523163910309724533906927600710024026601412425",
        "-5696147666035708989446841011077653558048788090660404181772443314367871516488331941343817608848817611412065300068495599131956591326351768200297753440974312432077435750397355022649"
      ],
      "y_b": [
        "-1131457468604295935492110514175885787895086963524872098817803574485276200724153609606328504456218659501113010479066600633254718334565034014100776154795393202630241",
        "-1131457468604295935492110514175885787895086963524872098817803574301245409776450766897951697289250702467659579200512357746168522257105436141256467340372072166605298"
      ],
      "Q": [
        "19863555773857686723409046792297288594932309403098518795220530794993222993489087641674556839647",
        "19863555773857686723409046792297288594932309403098518795220530798230906438764731716165992348411"
      ]
    },
    {
      "degree": 67,
      "y_a": [
        "-168404117416698232795263782438453678602134609245000971982376212997314828013762538184404547716025346705897797607823260967953701444460945594619418913671838231578561536017930114632995",
        "-168404117416698232795263782438453678602134609245000971982376212997256278800163640738355071172847987935569950240623565444933943595622090407865311916008534204345547987937692034338825"
      ],
      "y_b": [
        "-19412513171737950641825659132513073972047042576123792463035020857200057575832530823836087054872704180868025409326913984968057789727782263945055552141724523412033181",
        "-19412513171737950641825659132513073972047042576123792463035020854020919552629410272863560278722745696077320856965222476322316372752909264849441860802799409401605152"
      ],
      "Q": [
        "11527338802354655951844148107967309618153043842271195305504226166368013181431416445002304375092",
        "11527338802354655951844148107967309618153043842271195305504226168259823927090109468638588313845"
      ]
    },
    {
      "degree": 68,
      "y_a": [
        "-5053837390110737778670705832952771112952923237876214821084543823410524384262630646624230144980397437585282087959913497196338998091004932208331257237289595158291953750318298998275926",
        "-5053837390110737778670705832952771112952923237876214821084543823408763243335151531669892449861733979518411832451696142297927466929026423394874111768863859673791203748319993025471933"
      ],
      "y_b": [
        "-338105286329700871915425067827599577049996369002366488741970278326667378873561752123715061973388116568085678191711137086537415974544202056325825877356589203416822097",
        "-338105286329700871915425067827599577049996369002366488741970278270927402967143972007087823339022803383038244357657122675986614942698280077556645648966421411747983080"
      ],
      "Q": [
        "6690070539097666464668840431377456713358653552686033393538309542931744155865869440503188697865",
        "6690070539097666464668840431377456713358653552686033393538309544036999294981754544118409730150"
      ]
    },
    {
      "degree": 69,
      "y_a": [
        "-153918537865243609511936113269521282005203454002165659774639593307679837541152675201862095270059068720734598397056901733404222300426224344368951319966285951928289506337163342562964341",
        "-153918537865243609511936113269521282005203454002165659774639593307626079964948752072076841908914991483660292267084118562498546474069459795405456680914767582268407835388570620361261553"
      ],
      "y_b": [
        "-5976563437501017547490527033633862260474689626426785763611771166588140175856173106242888894694489072133461977354616382454995066380293819757112813722646295692317698518",
        "-5976563437501017547490527033633862260474689626426785763611771165596465457369939556184228450904579740264884380049971305064916973646117935499549370554423348303377225779"
      ],
      "Q": [
        "3882939326472504844534329906948191537573649451968758492372314614440250950985245260915665826573",
        "3882939326472504844534329906948191537573649451968758492372314615085892539280254537996981606063"
      ]
    },
    {
      "degree": 70,
      "y_a": [
        "-4756292076815653734868209221879000810488445123432892347446766112354474261094216045722506560098728457429645977115547826055490843041616932291724591538971389337484705634159076141899065128",
        "-4756292076815653734868209221879000810488445123432892347446766112352809446697862769456464608322471841236079828334066390969918338835270237376694554432485866070671481854173105306076343567"
      ],
      "y_b": [
        "-107197847631154477522435979366639347232516788329578128642909166827309266472057772244542606502596821858585811944433109367382276470583138543904375075355548832670887072290",
        "-107197847631154477522435979366639347232516788329578128642909166809410380468976311138743150242021098265935723495779040640374163753865232715280318925328312992714388049774"
      ],
      "Q": [
        "2253811286184166238948896793769665426689959795171729536899036866103803323032567490661845450160",
        "2253811286184166238948896793769665426689959795171729536899036866480912371176830067884171647214"
      ]
    },
    {
      "degree": 71,
      "y_a": [
        "-149095151486364732514689892875433796321646989290585235512595276480354056807767808363484704160204614867814943396561740708430058048757070468324385096714254915567123242176677692588638432838",
        "-149095151486364732514689892875433796321646989290585235512595276480301759034374258192811344587217908073573937852726109787830044799781070452976316783371289387621534873505159927326982169856"
      ],
      "y_b": [
        "-1950580560528613230739333627728621665059769942928642750367971125237229148982485034922659399013030255057427827339734132934039644531468082854298429091535818544980521610105",
        "-1950580560528613230739333627728621665059769942928642750367971124909549985576172260731954926642577746865690074579912975425763257679021776971710468796273659977236028170274"
      ],
      "Q": [
        "1308279002424167074389414674561458348356993152775553660813385944094957952759284313210954832216",
        "1308279002424167074389414674561458348356993152775553660813385944315195405768871905099900226945"
      ]
    },
    {
      "degree": 72,
      "y_a": [
        "-4740105457618116035230133821832443329036785759856844166033395186153849218746965693745426011593954715019015939093618034099056301817154985736140448135854068456111538964775579772383537392219",
        "-4740105457618116035230133821832443329036785759856844166033395186152183103774730196568194480165251560009378708652542112219828589309076845895625151673561368258671011068699845143713921861592"
      ],
      "y_b": [
        "-35999459390634472055285819350950682488540070263303902704083827802759378467925705891051156358108340415920576817550068714850755491704603581993274235425208965157994087368856",
        "-35999459390634472055285819350950682488540070263303902704083827796675900754612441992745297975763852953360943931787396706557460576206964391141625270971843726156428094732645"
      ],
      "Q": [
        "759465368703506775784161328713367636438024536646972759006728334512059280856212422029368464988",
        "759465368703506775784161328713367636438024536646972759006728334640666784086603799090147201760"
      ]
    },
    {
      "degree": 73,
      "y_a": [
        "-152811657211032127404860880666825078041743998792978379304185998145109360302557487288599332321855956930544168247257703422011119073834483595705089807256635863763495125185778723531016389582848",
        "-152811657211032127404860880666825078041743998792978379304185998145055539931940403029618579998576764986652579612532067978173902655198899523560994818417215940786191300673099887947890350148586"
      ],
      "y_b": [
        "-673745399560577368360599670770939772917876247335301672828197759271560248424380521293670933860887772840951774906746282920036777616511554602709551719690422040079674508250400",
        "-673745399560577368360599670770939772917876247335301672828197759157048028145782838967743809917493967770348051262209163600686201436331223660630652511649520629404643392028243"
      ],
      "Q": [
        "440899216628570667091163634862492228352046201230940642404968477647908896658644697223898672909",
        "440899216628570667091163634862492228352046201230940642404968477723001017224136962454469425576"
      ]
    },
    {
      "degree": 74,
      "y_a": [
        "-4994428971040178825055646949261168593766227748017121860123528675787639314473500736050524206140769104245542479771347276331796004348644531332622713906837966291063137586508045339483461509722566",
        "-4994428971040178825055646949261168593766227748017121860123528675785876826320890114104302961222337282074952664148629913618665093655481125182279850798016823480452501944889327753602212450209034"
      ],
      "y_b": [
        "-12784368837452435842246772154453549954938896369869575582432864824991226776326683486702501031715104002263319347561915127553172909715990660845321426151118497116062447869620457",
        "-12784368837452435842246772154453549954938896369869575582432864822806146675810272746894415157330739144253554376089807975312592803449467732815090549559449143843168454637019308"
      ],
      "Q": [
        "255972582883481537172502462252076075164014273858252509763322274406084335108965394139891165166",
        "255972582883481537172502462252076075164014273858252509763322274449925014387013912347618024682"
      ]
    },
    {
      "degree": 75,
      "y_a": [
        "-165460832871697345462696150710173049039959024003604038570245623705368629604373915180112385597828705259941544665365814032961820148850623861850044495262763268359593916789031539011534889869719148",
        "-165460832871697345462696150710173049039959024003604038570245623705310128562897913911860594715752511198728262797753106552679593658211467400631549666249202680468731928491042079393814495162150784"
      ],
      "y_b": [
        "-245903453245591232903065683654489430130808878693734446512061634190604179173666765488251620744838611903510313850004511917709170721250441892145137586548023395892004459615658913",
        "-245903453245591232903065683654489430130808878693734446512061634148345156132660814236387876092493114495806345312858070377759578561000304702869497555367896929886990848046495540"
      ],
      "Q": [
        "148617318659498830061714049022969595601571824100303120779784559832141166736264658861500926352",
        "148617318659498830061714049022969595601571824100303120779784559857733909734888166498887005052"
      ]
    },
    {
      "degree": 76,
      "y_a": [
        "-5555279122251793256925758740033537540867485677089052987347149861952019739008819554507240583275695818419143691152425133042718059344607489961306590931393657872819375072770317630617279764724767896",
        "-5555279122251793256925758740033537540867485677089052987347149861950051938621609738253915035722385097252333276542451027400786160520169346696956097816516886377616947880372471163406909455281934740"
      ],
      "y_b": [
        "-4793715435161582770166903747081947628294368360250383557706770836199716511966828289638787210566686853121093534822432603149772308815720650502523111251907462191815121910506541363",
        "-4793715435161582770166903747081947628294368360250383557706770835371524319796376473330294124926516277903113312178903559346441249465267161229076724346361564081211715838446768000"
      ],
      "Q": [
        "86291171508561103385474595132328991090732036364679122693648959663271764765905505093344064833",
        "86291171508561103385474595132328991090732036364679122693648959678210532232213030787353154135"
      ]
    },
    {
      "degree": 77,
      "y_a": [
        "-188991061328373433644838212855575712449497464394685915451456405437238491729810566292245495266427621286400160354582724762431562293495319372736114563687959210019676952873376024000942527664694528703",
        "-188991061328373433644838212855575712449497464394685915451456405437171425675214105229472298446461846964384831251748572850384729196515211471852469724806088051164508854563779714933214470531927202405"
      ],
      "y_b": [
        "-94694491638192289393204281841837250657915134043649458617560855733600892677542604502057531790974557381475504150717898671785453575611047136613243312225918960760829167812640657001",
        "-94694491638192289393204281841837250657915134043649458617560855717156137325482519732443248002809413192095174183939289296029664802385573130844386404737060063599360446966890720971"
      ],
      "Q": [
        "50105275335567260684674306308738822244867553606985953108085879693270991609565799279616762991",
        "50105275335567260684674306308738822244867553606985953108085879701990112433349664387894115812"
      ]
    },
    {
      "degree": 78,
      "y_a": [
        "-6513684683382566230230244735668979459134699471336962565307693152613932012761557915155712318951577168336625402920979812120144637971714896322538344456346139246595896158437458280007021191222146538881",
        "-6513684683382566230230244735668979459134699471336962565307693152611616458700263764620085142691188202805160519260349920356579559065372505609202196431251749135525817927286168665146239843095981759770"
      ],
      "y_b": [
        "-1895163271564246002312842129549234731393329288997323225451663574123395815697931041617850111393355158841597844242695533487700238479518940145406745227190865814890651911956998942684",
        "-1895163271564246002312842129549234731393329288997323225451663573792618862822327444241517321638580603533219345221389814780038005306053740714198986079706186591820447656122989723832"
      ],
      "Q": [
        "29095103058935374679368225190020887815453966177368519682160124276429621754239597169835737331",
        "29095103058935374679368225190020887815453966177368519682160124281518149704659200011323835079"
      ]
    },
    {
      "degree": 79,
      "y_a": [
        "-227399548302928879986618016856381660587111413936034731075960315250212936358804610264364276875112938091516663854330769087513226798099925396382994085535067774844624579199844625237806727977086617428713",
        "-227399548302928879986618016856381660587111413936034731075960315250131958627945765790822875338436228801730746098130638863965770488121771369907939442430265776999080661852665153154918810230382367943535"
      ],
      "y_b": [
        "-38420636777294503809821919091122956929991668372671269547624342608949162555068508743272461017694041984112219332269030029079368849928807709186517261639969977327021379629961861699902",
        "-38420636777294503809821919091122956929991668372671269547624342602210349836940913960412542489677137560822767392945301753773474936482646123741314161354492582725882623835959641570534"
      ],
      "Q": [
        "16895652196332727031206219174609060333798869030823619936011055510162818128367703553780053015",
        "16895652196332727031206219174609060333798869030823619936011055513132258694227884813060887801"
      ]
    },
    {
      "degree": 80,
      "y_a": [
        "-8040055077601314900174681452316831918750466781216965006546410074417603589859247221129772603800659519306616454689992385245233414420898465015633840625900945843217106112677896199946326706607658723152969",
        "-8040055077601314900174681452316831918750466781216965006546410074414735685494718549259897640086444477740300558882026287899181566644447560899497741738884688999248553714704219162926161952727871977277496"
      ],
      "y_b": [
        "-788872746504615815805707315534178135956915948203949095604638712107312047576345127228924412817636807987860517204099676546771284714459820676212059120264078987288211871219836665363492",
        "-788872746504615815805707315534178135956915948203949095604638711968284005618344436464983195980367708031871147957658687579552127622366513978851531106127848293432668930702479967643703"
      ],
      "Q": [
        "9811782865795610811098576002614188317343870154180264914246761445522065870314751543251198966",
        "9811782865795610811098576002614188317343870154180264914246761447254758409886367976233982915"
      ]
    },
    {
      "degree": 81,
      "y_a": [
        "-287849812114522622092913145278369625239266699997412199308504819404422815706674743557909661437671454768567365708817847325918779514076531763156270085482417810780773963827537286172802883071607164189500905",
        "-287849812114522622092913145278369625239266699997412199308504819404319970577415803028325428651551806267375965238253105034743658203076664856618005515157797152972483183359739401721559110298953985691962463"
      ],
      "y_b": [
        "-16402274743528827661843944300286279895161816895442947892041142961536126131919349524891229865680560842316236582023357180292558613571581700707760061266536143837365946263344538293376385",
        "-16402274743528827661843944300286279895161816895442947892041142958631939200774511344220033939025551338836368747232330270728775040870001645416105850859235794781089302484460134086955633"
      ],
      "Q": [
        "5698205818874425023358361486566079741360435960638623590382093136110772238698905344197724935",
        "5698205818874425023358361486566079741360435960638623590382093137121732515833608435845471670"
      ]
    },
    {
      "degree": 82,
      "y_a": [
        "-10433812576910321536342517157833752957493818541219840231362658138877074632778403535857053358850637089700324335124735850828254258549056200325434690726417831449038937338106097127298378284828404607660162490",
        "-10433812576910321536342517157833752957493818541219840231362658138873340789450697165712266308475341009774108108139353320018570655387288632272214977306855182832983096496109890502650395693484253691235428147"
      ],
      "y_b": [
        "-345293150160725733872089058123838873767860221017862561584110068439011282391674202104876711991599155873311863209185139815435657362679212614056038811474652981745793224150463932776850478",
        "-345293150160725733872089058123838873767860221017862561584110068377594963411268306981355571088362213353944547240400949515795710086717424288918333851025518628126307889395083875673314318"
      ],
      "Q": [
        "3309366999028216522981207350097132355620238053655731584506767168646237753224837373170942120",
        "3309366999028216522981207350097132355620238053655731584506767169236049819577975979304887674"
      ]
    },
    {
      "degree": 83,
      "y_a": [
        "-382846402990057703264310981803315386689337734161273809645717851285114619984793727255835152777334938793977061192641154356084448653799021225306129062347719165621339310892137213159161753172098032636439359195",
        "-382846402990057703264310981803315386689337734161273809645717851284977400220258789677225430741834557741102909808855932789453580778731722299084700766304013195839173318072287313154961901976311862480790823501"
      ],
      "y_b": [
        "-7358550798514988016952999016248769402570201560969804362502466728288525420314288337938187088469228520154619816870909795740765306860588601212331442520137130386411062545242474796552686945",
        "-7358550798514988016952999016248769402570201560969804362502466726973859030265208639251995150378064505389525307567597005938147827657407896133372026391914148864933231531453946578814320207"
      ],
      "Q": [
        "1922063454441306392277058588724001453977961299392621372286983338092246065980528177668507398",
        "1922063454441306392277058588724001453977961299392621372286983338436327616886384737418539388"
      ]
    },
    {
      "degree": 84,
      "y_a": [
        "-14218260433571519468568365745571570979094845767289251937975358967515076517873865406045011774039985456223183664761841266172965457914109122760226808866779307334077918182630933477238278989433813052297559148719",
        "-14218260433571519468568365745571570979094845767289251937975358967509972620388334635157778171137178502551663500752719207687696381738861207367143960540416696586569538642390246194987630897333031109563210457975"
      ],
      "y_b": [
        "-158727577131713568459527515684004076927679103524964187478999973871420675212021764899006398310110924461632091996485756108527376349890116844169988839542131329538127665075174922587240467663",
        "-158727577131713568459527515684004076927679103524964187478999973842939563628775027063622714923847684812466449531570465106716442897826059811581175041294522165638693044781027677419812458814"
      ],
      "Q": [
        "1116364254778546082377347409753270367715246462752114556541777730362260261657555444095685618",
        "1116364254778546082377347409753270367715246462752114556541777730562974616298246127558275233"
      ]
    },
    {
      "degree": 85,
      "y_a": [
        "-534375010805894518633943857669513380726303807899998069773207233416834977769428234375556008328259957336800254426493538254797591494736326103928917737918339382097082350339748173515188847355969501562359901149637",
        "-534375010805894518633943857669513380726303807899998069773207233416642867804041308760145319520584752809371810613317314537584813761858601528199114744667310398613932543285788638413432060732201478906145982127806"
      ],
      "y_b": [
        "-3465015049631968566224897353571773640061875104430053360307311800382419478052774622605040743836801645215516926197947132619882614955921200661976592833025891214187558931790644213014341052219",
        "-3465015049631968566224897353571773640061875104430053360307311799758043155369322947042212596972296513795480953138748045517004165668508600366095896878441181837818483582124202882010741632266"
      ],
      "Q": [
        "648423855824836617007534122710197021710728353702638426406827812744290317194277514204620863",
        "648423855824836617007534122710197021710728353702638426406827812861365778598232877222778033"
      ]
    },
    {
      "degree": 86,
      "y_a": [
        "-20321815591760549334166872382428570206075671839760441038252472344014590935973203822314307935199752801740642370481809865449677338309003129721889441794967566161964391326304425056881678261244304984980535375183449",
        "-20321815591760549334166872382428570206075671839760441038252472344007274493549307426841445085591903978863729291161982103739940435093063267903549927891273921610051308290097280231934104985314339827146413774902723"
      ],
      "y_b": [
        "-76540076033902515399451626509862857622477735966557786889459971588267865470559050728281981842988462811076268189446638080522096129321438526253627237972651356799084806346030264915557504031147",
        "-76540076033902515399451626509862857622477735966557786889459971574418688140601955269415252475006111147365747105488124776494451333260960849368398874689369734242616429049447908104544480554499"
      ],
      "Q": [
        "376639949753975615482157645716718667674435916481249487004536936519960447689026571924305808",
        "376639949753975615482157645716718667674435916481249487004536936588245360089533439370896850"
      ]
    },
    {
      "degree": 87,
      "y_a": [
        "-781872421055034371502329848573507965807658876951310794891625550423171116600814055967623710181742090332769325712016138009029435868221782773500989217005249624147077165129569276601693500353607472505700174034075516",
        "-781872421055034371502329848573507965807658876951310794891625550422889217962238050664587277093600142451121594122936161804868926974036451350977934234523895746282772658106553179834955887646733272301165940605608231"
      ],
      "y_b": [
        "-1710580485778214754620202828070360355950007178557041638023166893631573803460680876283781529382894942724039423670967514784752570840332373462102774383307640592250069905515145986870963754007143",
        "-1710580485778214754620202828070360355950007178557041638023166893320809654343630321943643827730271789183775032610645179051062246079408705301941580484920302372888820019613149476866129193959671"
      ],
      "Q": [
        "218780000382928272697914154613366882121552068757907135014068333822411460962648204664842312",
        "218780000382928272697914154613366882121552068757907135014068333862236485937878678503721311"
      ]
    },
    {
      "degree": 88,
      "y_a": [
        "-30430424987327369013312087475125106247021853991428020438394985669454812266747346852626061595806677041320188890718122063344083162451930950491910406413602606759426448284629194400377996068547301468192260943914703495",
        "-30430424987327369013312087475125106247021853991428020438394985669443825468624560220819791488471163763236058096857816161623367610327738989799638487950738920514360223393018254150391787295606718462336140427701404177"
      ],
      "y_b": [
        "-38673210913294448869761442394109826451921924860862971074127011892075286750546274417272291008848624066172625930022450985576845901104306758643818324792507408658230177391145081497071427883942478",
        "-38673210913294448869761442394109826451921924860862971074127011885021702025641381864996101334373714720505158600800123061171852100744532669383863474006254056299841867351707693201095017124066447"
      ],
      "Q": [
        "127087317805780746362127239871057855994729470958051011588701936110701217337114174783402132",
        "127087317805780746362127239871057855994729470958051011588701936133926484663795055435481761"
      ]
    },
    {
      "degree": 89,
      "y_a": [
        "-1197903729950761529146865139674286326631619178344235552403834937193846748660406851506869113346739324548858002122523132503224227330770070237688154956114603595607312887919843059174302593822544561119780977560943778638",
        "-1197903729950761529146865139674286326631619178344235552403834937193413658856209977111748744249482149671081000642753669406520024115374471982887554595952206394934465673287354514609091002730169087617885774595506270085"
      ],
      "y_b": [
        "-884365171624141463619832424440827094148264830241819589769031106991222097742712950485856005001547847275599682259261227695697599621067963254676645089949766288968849738647224355869838711616155115",
        "-884365171624141463619832424440827094148264830241819589769031106829300474650951906040283269063520235603405565682376487179083900796633063361061010193541067875070948216782473740478856237822059643"
      ],
      "Q": [
        "73826063773963896791037823351221421361459096340371249674062681581859426331669636528905872",
        "73826063773963896791037823351221421361459096340371249674062681595403198856150774156934922"
      ]
    },
    {
      "degree": 90,
      "y_a": [
        "-47689406743149455518478223154098055761128434568808869839252410110274745240245904486662335646271625586201723741454810275913973189084075333478935838067899954103448714077975097146229170302003344411470678910333428750975",
        "-47689406743149455518478223154098055761128434568808869839252410110257480573884149484970343940872809627917990230000085610182723108349923847655796289875728020935792232375698450240838375398645011485262949075681183780439"
      ],
      "y_b": [
        "-20452744941154618587672836704970889154521625914364771462484859521492058225079857842440527812074436507878251985418393310364101278380583562822245164967653139923443131741764184749570799028270016525",
        "-20452744941154618587672836704970889154521625914364771462484859517733156390698887345365789411411735762618376291280298734667290327203906312099689006152517209687992787603166454208705898206091474248"
      ],
      "Q": [
        "42887396463770518091819277246876728956998952204643163963283959862469342239977686110909666",
        "42887396463770518091819277246876728956998952204643163963283959870366916266378654941314825"
      ]
    },
    {
      "degree": 91,
      "y_a": [
        "-1919789422567865121953724264438129849946565507039327616044809847137487443136737479464157935489572349405716398330305497435057535089306258376081490696561778113922734273382555697700677132840804451082990897236729033975172",
        "-1919789422567865121953724264438129849946565507039327616044809847136791525529111374905954405127062137940556636128687522832824952479610820871138087808276386292412108239844533856847862595091968861640870864615919853128312"
      ],
      "y_b": [
        "-478316431448158176308632711134530215555371687154767701779481134079216219988731083311459689992594664067393369423374530945272184843190174412932641593203677025380636475322508077335044909152384911207",
        "-478316431448158176308632711134530215555371687154767701779481133990984511864966381331454920695441880903535597853174785200884174399105536544282143082029655107583353359210842807899161487027081224059"
      ],
      "Q": [
        "24915046714257513806630762344878980041703837635482693988298897917689008283775873599796142",
        "24915046714257513806630762344878980041703837635482693988298897922293945433734170290450533"
      ]
    },
    {
      "degree": 92,
      "y_a": [
        "-78138255502315085027142224739877083366753159691379685490792830281697965468738068763068730116417188400121743674039882238236507354884329423539817535030779625664347357843847544149749948250636728296836136533004007024003237",
        "-78138255502315085027142224739877083366753159691379685490792830281669604305750601565700847775400119228724388170871155004225421462618405446055417781182001820012283658563579997948553609806795846363111772576051083268551321"
      ],
      "y_b": [
        "-11310169065533133849386763731020585182959869528423335470885250583789076238471123987894001567961610298624545439738618966855766829081521673984784587652339431301225343773705942852875527960691225785796",
        "-11310169065533133849386763731020585182959869528423335470885250581695236124978591788701065199826763955031107376485729870407634856132409634578271328134927976702486225867471666050808863358181202230799"
      ],
      "Q": [
        "14474560498983798616453814887225373221128120624697929847041621715013750723589441467809824",
        "14474560498983798616453814887225373221128120624697929847041621717698665115010952648713461"
      ]
    },
    {
      "degree": 93,
      "y_a": [
        "-3215142310823903135472309292064622895998523253912884679001699638437957784901502485570329750554532530882668696203606972150524790344363071886705897561938955920012641074169034381861459031534394480656367319682320726320277176",
        "-3215142310823903135472309292064622895998523253912884679001699638436789348338836190161047078776419441211686756685445240807945440850991869364688808560889104585272843773546510973424053733364499200957267662471308052712278194"
      ],
      "y_b": [
        "-270371271554676384141159402535774213378884877775675398761743890836369515240897939574609815394881260441156737249589435604357053151299478114459168005970017177217732093578184165864005455682819628280273",
        "-270371271554676384141159402535774213378884877775675398761743890786139170853813654681736996917992973467030936431230691785257180005892998639631620380724343633225764576233494366536758428165482306807812"
      ],
      "Q": [
        "8409309617321163570283017492331238907238557168284245461694436261054029387290569247368324",
        "8409309617321163570283017492331238907238557168284245461694436262619390947364835929579175"
      ]
    },
    {
      "degree": 94,
      "y_a": [
        "-133724849822028315198437637316722806282588395504097466752133010024496092045223278081459159503578735990293613912268014108844268855682569217365577130848669281940785863045709874233830339694449738562738497048647700876980521102",
        "-133724849822028315198437637316722806282588395504097466752133010024447434459511703497000831785440209226643463532369241391791489086812598405371102158889534601396559255165810169135892732310685582152330799005699517986449826664"
      ],
      "y_b": [
        "-6533386217268230800865926664171459607999784029556200809729950246071036730022535544967137357529036661153271913811678847172537014355195391425010059285162204887430506801239848538986618301529006406813578",
        "-6533386217268230800865926664171459607999784029556200809729950244853050482370673555927302592343077116793755469202306348041323737854915323978308053526711392698585405125099119280735658010503770392134441"
      ],
      "Q": [
        "4885693441393564272275112553469299886394023648584147165427889683627145244360538222787506",
        "4885693441393564272275112553469299886394023648584147165427889684539738161645448118618636"
      ]
    },
    {
      "degree": 95,
      "y_a": [
        "-5621466261222830343818639142817628982809943856396408705252816800197826005389447800970917147240600486532052265975172246155100978091050808571051903543071847089236827475393110570080174004615490256735256378408642587664465192303",
        "-5621466261222830343818639142817628982809943856396408705252816800195778095774771454761450114571920782093853793204732031243080690518241745060722175442953146186521985842515892925952107299936625271164593306062632281850378813615"
      ],
      "y_b": [
        "-159570371933675871044947360695706447873244378094443866754425594989910622667388677972446831188488150105447813732144508882803131751684159151496980926433084286645118427437930711464890156273784791334088396",
        "-159570371933675871044947360695706447873244378094443866754425594960062086500841189543381787866538316133281431283736156917574948963112599808345491623897702172685638633918054891893591726147011984559229133"
      ],
      "Q": [
        "2838589871727963244182047975788070472131373079928208272832102802163099903214364758958751",
        "2838589871727963244182047975788070472131373079928208272832102802695108217980026542841381"
      ]
    },
    {
      "degree": 96,
      "y_a": [
        "-238816245312298396069729659078289059859684813144296084380619777353174017898823798544909832992370061938116980164929345676496990999637205728800180841686072662417365366343739304436998497935410897326563106273242181338334124941164",
        "-238816245312298396069729659078289059859684813144296084380619777353086914047389310686849404713262043448560173660407403924497154997729915757406283992822811098177886853267442736941330003247048347151931757527767897055621249820300"
      ],
      "y_b": [
        "-3938702533937997421151872347419746742489781939023938552371662388257298881551483967600416021670557499694028297559157201085405724876037021516436948805574071333450531406642990238920350104711043772802692023",
        "-3938702533937997421151872347419746742489781939023938552371662387518102260733639376321738569222178554572473189097424460411691484665695166759525735505114210061413352654357245457310101849323773526315093789"
      ],
      "Q": [
        "1649260722940930017721080906860192584089956714599948669993280058562559036914626530473692",
        "1649260722940930017721080906860192584089956714599948669993280058872685841504155765745298"
      ]
    },
    {
      "degree": 97,
      "y_a": [
        "-10251964844762732937544133990330237229799341975938309122376107810703521663669195414553259876048608244515217490344377855264831929775468068535379450576935515601280280133603620733132198827955774502271871181385797162729903260545444",
        "-10251964844762732937544133990330237229799341975938309122376107810699778120744944238784794359440796572058382594045981807686372731007000599261598403226683924532474797829633035595220418590695920002738681048136702961766788635647346"
      ],
      "y_b": [
        "-98241052040832226053994497700987353145915250258497152030613141836443354070164041690724471796871668167391573455580485986780915641994640143256736869391495650615074644276891508672401477123846503763491443213",
        "-98241052040832226053994497700987353145915250258497152030613141817946151890487188633775243080879672028852756488729642342155480682665574579794824415185910046244659847421861808167928103562422625130115879818"
      ],
      "Q": [
        "958265596189779703488626029161102128541089564995855710868297884162791809269597271588367",
        "958265596189779703488626029161102128541089564995855710868297884343567646333321327090205"
      ]
    },
    {
      "degree": 98,
      "y_a": [
        "-444664583601760035868493803328957624984077409337769964591232166488809686700094533460575356323176815322476644133689005660551610771917882901852112286542794553414907394186514107644189524530332920299268561565765212898609306698586328",
        "-444664583601760035868493803328957624984077409337769964591232166488647131571148258362282033526513204081603783663246682999948722617065982998518790345938491208907598529480737753133339506537874199354973511818637332223796171693120692"
      ],
      "y_b": [
        "-2475851672242520860327219221609901155616194554011804954980391430828503508937015093467673164557573399218287057748192399569047106081184972149661505519707731439941800110002139183442203543483087694537465250752",
        "-2475851672242520860327219221609901155616194554011804954980391430360859834746981581673441703110402456058437070992544555426694180451884392540319556509971704685893971871649145759254996548168053952862778169077"
      ],
      "Q": [
        "556790840455124823622836626236870587827163299378895149150143084195156097054508351472855",
        "556790840455124823622836626236870587827163299378895149150143084300527377686636890632821"
      ]
    },
    {
      "degree": 99,
      "y_a": [
        "-19484727023851601705476809829423232948375400341085798315281254368357217415642325172823855309661362188414296926027026049980875406122560422283355682691524772574465866258638239449343332952909566711222839501862881973531596990114790833",
        "-19484727023851601705476809829423232948375400341085798315281254368350086498357434052929625575029950505797171278302935337369854910562469668339908685575841477164078307266787070430909684642624335064052632122635590402299394503874584505"
      ],
      "y_b": [
        "-63037924567786784570740800047635246478596202564290387282039837749991798199836016997739644461979385687309390225666378794009461846719750989637561176516208606764275681620859019151541459348014632091056361862395",
        "-63037924567786784570740800047635246478596202564290387282039837738048018550738483961450210901520463512024251126573043495154525836687707667182849779424077786649331283102316473477807434184966265929598305478198"
      ],
      "Q": [
        "323524802223921009136333193978004737194015902837438534089793919414772534051433015838864",
        "323524802223921009136333193978004737194015902837438534089793919476189098525194409007570"
      ]
    },
    {
      "degree": 100,
      "y_a": [
        "-862477068694358336083702470143525920975174887581686257673935833246227093231081044141547815900828755037715960690766872061173368147814691631034805408948208837863026067965433278650306541379390418151737503619998394653833022243775935239",
        "-862477068694358336083702470143525920975174887581686257673935833245911103942341439093620181948321760160016057245984224295834697874607400387145398501398153629555619569229608950316078659197092616571556394681013455398947141730252272558"
      ],
      "y_b": [
        "-1621360788708692094720244392648135804931738041193379341713214711067548141931218778625170973969792745497467385320690574139270550847287029933840507482725625364289280089552641967580908923733841775572523171244853",
        "-1621360788708692094720244392648135804931738041193379341713214710759412559046357984848975712462272401224239416424375751351018778917130642871437354742490247388038189301470050704569692025627385604489978751386613"
      ],
      "Q": [
        "187988857624139844480886130270035878497526296531222467383816547622097909580631640054103",
        "187988857624139844480886130270035878497526296531222467383816547657893598387331213993329"
      ]
    },
    {
      "degree": 101,
      "y_a": [
        "-38560994624224795113464913346598764286497867089121918923880425407357055606615802564703246433325644804552306803615345075913815339050724558569371660029744829811214927196548364389777325872063324375264422514038443616650256291222774225072",
        "-38560994624224795113464913346598764286497867089121918923880425407342912727403245984272950460793382686279935474445551865949919733057556600658113301944495434505387720190932257041318234837862933280091567397849095142656585441524074487605"
      ],
      "y_b": [
        "-42122450058129671614807286933294507905320226678705796657243309328371140141225169198084772663702709039337823053631120382936415380698568296191944760112000952946687885672832087448752905111220864587266813295538464",
        "-42122450058129671614807286933294507905320226678705796657243309320341948809558793020553416346213512750557349125653849924143527297934377531024566704961134716708829565382250485413983132155955923876834677291523308"
      ],
      "Q": [
        "109235901378092302410731467288155050934691995229173463652604900552769760990113064284293",
        "109235901378092302410731467288155050934691995229173463652604900573631879593768639373837"
      ]
    },
    {
      "degree": 102,
      "y_a": [
        "-1741218226246558901512637784173857786616287239147933184202297286896470380940026215448178239389688704681254830152889868300195773505885437919837871264227409155152163000100841038159246520286282599156413196345127226025417006985195292235882",
        "-1741218226246558901512637784173857786616287239147933184202297286895831089421105824117653126205779938181981488504342637053866898557048092916055206090764674116995972970937603703616229553251093965761539980403159884107220283831961347454952"
      ],
      "y_b": [
        "-1105249656789649831049063825834398669278004886063143144776500384113657525631008379035298286565464846668437154949928419955872460645000790864686133193489189362917711839614682528323312576210912325041119195243171834",
        "-1105249656789649831049063825834398669278004886063143144776500383902362617652949485516387698321554220592176449150875055612832879215783126269672226184352419714648583792088311852345064821420877067614241884259274902"
      ],
      "Q": [
        "63475654006457945025138880056994158727644818552121909451645340555851696488827692649196",
        "63475654006457945025138880056994158727644818552121909451645340568009891209029542833842"
      ]
    },
    {
      "degree": 103,
      "y_a": [
        "-79399945494531872252028239828833938773377429924411017899923075067437701843060812256540264266067597695854621711383033035638481144426545448188899530299831053827757567723391830118208064623004035726098941465664677401873968289608882376964306",
        "-79399945494531872252028239828833938773377429924411017899923075067408519936491905358061980574487909903490847371749859038869542393620074176264757071851321026460894046658337698679735952393238267447386015248259541948452510382658514756890188"
      ],
      "y_b": [
        "-29287171199440952702266506233903785654769593290582909194499917259780677947914364192374506676638434835647214469644149924898791315183385605185086681097964434512713976067396297147741131109592007837621304431732311015",
        "-29287171199440952702266506233903785654769593290582909194499917254165652378636564352688612843920360944018503922660084233068867307086103550893109434633367939150435158232245164836375728906210738816482483298011096024"
      ],
      "Q": [
        "36885631365399244695920448918874791376440168578042975400757451217786982158829697996318",
        "36885631365399244695920448918874791376440168578042975400757451224872364226437842397466"
      ]
    },
    {
      "degree": 104,
      "y_a": [
        "-3656013293426076241547862496989600150292852267618295924347409044269907010118275024733573137230582521282207788666752457518423583126411034742835403411262028340876275322988891813972234766287620076431894814234481276453509884731775622346519848",
        "-3656013293426076241547862496989600150292852267618295924347409044268561952853766394893335876098421933486227921473050013454017378868215695016502704491770885061526658824562783349264512233099511069545589835974925722130209218146252181013445585"
      ],
      "y_b": [
        "-783651618630294249944238743881451596067475591951115637774647829522756716143071786388499047955179191436847170348346065389222852884911802090068054063872768158238704895906199072750695434355935979714566090472085928773",
        "-783651618630294249944238743881451596067475591951115637774647829372089436647161940506017634382969008326914545980878050161787249876088564695647244153177278729418823483616027756794822756358820997504584712686006057064"
      ],
      "Q": [
        "21434594344593553313695893101837344344675573020688363544425931864836720227342350537879",
        "21434594344593553313695893101837344344675573020688363544425931868965687354887945308609"
      ]
    },
    {
      "degree": 105,
      "y_a": [
        "-169971156426818516761245825835800402166248494353768676028015410434984655502280364131644805078129371992013881528808937341008906856006550414425158829847415657259646325038103354806555148589432893961821518000287275911001099933314679784995924641",
        "-169971156426818516761245825835800402166248494353768676028015410434922060472330923556205010596931497187183465295069897570138326327199739396116995843575076602987007108289477915354244687515308314637319245172862065139238652949867726204636260710"
      ],
      "y_b": [
        "-21171728892848409925265342740347609498005965287154145345210955161785898755114871410776399118947045947815184141222972704922408187697080727906482763559553342528651368018997322380065948486990792205360123957844630541994",
        "-21171728892848409925265342740347609498005965287154145345210955157704110654619767011726451294444786509596191077521005934679253997874790814965957848744445718998000813312884571327224514066258568703320072417566550809066"
      ],
      "Q": [
        "12456071569980726614317066261233366451250029929349004135348215507220749363670130624240",
        "12456071569980726614317066261233366451250029929349004135348215509626795817784619202363"
      ]
    },
    {
      "degree": 106,
      "y_a": [
        "-7977792003408662459367474713949593954041905109275069365106595425933104196221207361800526219077140709172203795383477074289938718797478916318324773150858162968554532475172288197308093441138723556408691408075717855629008147355621017993820432505",
        "-7977792003408662459367474713949593954041905109275069365106595425930163357314593115828316630702736758173027844884794311902337252432624481979982321160691102332018466153708759531759670726436070978126144642187724943444818701826934475811561118568"
      ],
      "y_b": [
        "-577480318370188621293897131705221506361996666110983545489719754014768626785813205535350281294354857969864684659331240458355592673298794486734383013524908675658403364993948276945787624818180568676980455789935443673116",
        "-577480318370188621293897131705221506361996666110983545489719753903131969766432417741656837968064050918871904574321492303437936096046805768099587327360201253527874491263177381155971805491985146639699900712877057602558"
      ],
      "Q": [
        "7238598325494688725757164796736488757182196164141937330482202954973160431856822852429",
        "7238598325494688725757164796736488757182196164141937330482202956375171570871736196167"
      ]
    },
    {
      "degree": 107,
      "y_a": [
        "-377999370552479658086566210555439120733951357615421514372005339238364339484562549386008543119550304577451177326248326265571347911135133514155296796445374484334295475222429679219678052461230003478516483371905611573522137008002203383484140632255",
        "-377999370552479658086566210555439120733951357615421514372005339238224864599174688197270263961285404009448206079500167491456605816804023527414808071590862718018168736785992521044806024686717936319555159026289089908947574381574901377642060748613"
      ],
      "y_b": [
        "-15901067495040171674119327044689160915535026360240229591973353289852768941149564807859173477059903120753230123204267701674993801992535484886810024754705035352934151337224671120092832681816151675957238836320518855352032",
        "-15901067495040171674119327044689160915535026360240229591973353286770650340882454269004541229489739801306756932444215358300899499811121897477079024961603954986986981664035362476305170619769736078746097385121702125504400"
      ],
      "Q": [
        "4206638617360486347897525808013258996515629072422383534719945486444441633118035043381",
        "4206638617360486347897525808013258996515629072422383534719945487261370455021624465689"
      ]
    },
    {
      "degree": 108,
      "y_a": [
        "-18078480927162761198751415278787033973525026120576135395204892083911873089348684676569924638619871439709290175278535535498136912199668994807747307250839828525071872808041453394766415894577309276007162302581670471074423997873432179655296091141843",
        "-18078480927162761198751415278787033973525026120576135395204892083905196172037084890779416036691344960866792001292956869423798525184879445442493845485744432363550619482344469928035120640463567864491486843337547746193366883879896728174380541830131"
      ],
      "y_b": [
        "-441962074843733448283424329080502400641957045817602590767356386704528401556149316030144705691234076561409585599470271862923550560314667360373144642136320883579713173959312516698626135733683753559663166532045656353746076",
        "-441962074843733448283424329080502400641957045817602590767356386618638908422924598042379957669498077633996095870911291060671398832991138260560032127677830400175802092980774541849853199291058084569934499864928486770885928"
      ],
      "Q": [
        "2444685903779057311061911129611817760429755065539552920145735847769041657830500665678",
        "2444685903779057311061911129611817760429755065539552920145735848245036975889856581947"
      ]
    },
    {
      "degree": 109,
      "y_a": [
        "-872685183039678673736583097053562179090745583755532924924675780524690100130654363556141675284848624593345746123746254368759491781563327019630300756078242977760756205676056009741357887913887329013189660051002502160421887845989106632275927744990454",
        "-872685183039678673736583097053562179090745583755532924924675780524367493189470087964112189406208826736535035215844449681903761299447755777319151530626487487208537791693167080560683871668939394309478167461397651334102230767787316886748304677435555"
      ],
      "y_b": [
        "-12398680653002921347169885389776025046706836820725176753364506768259185234839169424524587854527475878224144946805225036748166406144654727869361714840070081060918567706073050274246482325412356568970779424917776393632590195",
        "-12398680653002921347169885389776025046706836820725176753364506765843492932807515987368184770126454468897352677552860201928649228759093667323261037293140877210817503655876440260230187585134238310308025214652650292500920351"
      ],
      "Q": [
        "1420750677789287768979982890694232194221507901808486953695506793208185178555833535079",
        "1420750677789287768979982890694232194221507901808486953695506793485521816025141962887"
      ]
    },
    {
      "degree": 110,
      "y_a": [
        "-42514892724110390787620956821530535820799458345464927184531649488575687687963501954223887729459941770342630559172661857535998472449753716187234914633511112998706359708214875942155240000882955043692288029822996265399575142897390237031952968461027613",
        "-42514892724110390787620956821530535820799458345464927184531649488559956832317694263403676658663883759648850457368864296887848134938105754408818395676256533256452578830364683798885393901576493245079803263959868068194114297611406323952041091026158981"
      ],
      "y_b": [
        "-351043157157721005508903748895752622540163648389923063750996777990523747999522453869568710351557860152663523075185532110046749163584263148716185474048154689745215240776568448734543972209614755920646333663871471391980693508",
        "-351043157157721005508903748895752622540163648389923063750996777921956382373288258330483720619247496568439001157720549750168349479477297037652435876374393488199125172012953728240145483561818942605255775939920680303083694651"
      ],
      "Q": [
        "825694561752105327454670757149480332911177762863000011441081912214416231602955152684",
        "825694561752105327454670757149480332911177762863000011441081912376000208520437001076"
      ]
    },
    {
      "degree": 111,
      "y_a": [
        "-2090143363997703518342282817935736737330448761209131085314681255111607349336109089301732407092094264217379352231369858954651850304619137424177670823028942984172080980212930713305934091219787160565324476433970549256883130125978971061090015194109518976",
        "-2090143363997703518342282817935736737330448761209131085314681255110833287270991249721358563579978026705180500153740818677354073341364639270416046385746248396587968082792718331618763059188697059703452984902940290882507905799866889922932801332304590857"
      ],
      "y_b": [
        "-10030061988513906409923297661116906844099631392965392109913955215457136943132172766289498153828711042329140058607812961349836416246673369177823009066701149646016665208240021182666646882012408594233425039321728299349187694113",
        "-10030061988513906409923297661116906844099631392965392109913955213493181468374242127714560361148839135004437564392177420745392442072479894335294048713659924479900648539976465010161844070076427410666602773620798516647728202198"
      ],
      "Q": [
        "479874355093516285539737210132173706331506995635082342165781157653177644441916586070",
        "479874355093516285539737210132173706331506995635082342165781157747318076815774571016"
      ]
    },
    {
      "degree": 112,
      "y_a": [
        "-103687620216837202588480595467330889654257641461242897798406771161999471278771924073685154026710416888639872169398526559670837974765587704906032947120196244379111972755111297434916621968765346142939993661512440286264522166859696314475977058594176588898",
        "-103687620216837202588480595467330889654257641461242897798406771161961037901994662652821945960953710023871703065893912795996537386658014148815599613157092775801118243726307927410492895933964240314853828553684089412942897613377277596960751930595613177997"
      ],
      "y_b": [
        "-289180466060958771599517015063816224095452815867611258517864957492472813446566704340873908508372745347664041428653497556692168047828535110109896508797400407584874449124961341390274778922474260978920449603666366081069530253713",
        "-289180466060958771599517015063816224095452815867611258517864957435711971308733458044319026500509670058649225074947459773671446182273731036749100253302318688792124664668000739476075694084765703513014481092108535419404171108686"
      ],
      "Q": [
        "278895846443585859175647962287893263915279941646895236318069569364235753945748610372",
        "278895846443585859175647962287893263915279941646895236318069569419081290095953924917"
      ]
    },
    {
      "degree": 113,
      "y_a": [
        "-5189894866531912837619824923590646288904960347407032344358842779934729833038000250798577044423226297484417170176137629900625438438459407568154043837634742316184590407998197052282669243320144899413784798079288485188905311739061879721860659103669569252460",
        "-5189894866531912837619824923590646288904960347407032344358842779932804456053723581269328219635470648684506704215583979270447223837232320677281807360612157428125019728397837425426968470222388690025631677375630126960772397001766270864324410338119850452904"
      ],
      "y_b": [
        "-8412427384979034365726657507924415218473228597791670568917198910521925755506966981497239615328689541636496324673654238821677630642936676409288709575569676688342531627536503311734357681915560923035897498777143582881164461674809",
        "-8412427384979034365726657507924415218473228597791670568917198908866787173129595358231391126360934389327348686717008090899107068731418260791460195469148064653280284611257594308289041570919767938907903716117345631993087726996059"
      ],
      "Q": [
        "162092443128824718891961173287078682261895954799726960589472928893734355771756101684",
        "162092443128824718891961173287078682261895954799726960589472928925686052590592404236"
      ]
    },
    {
      "degree": 114,
      "y_a": [
        "-262081663111420460924688969056991800612612470402133297530074570693561434853491236163482917445594441525233540521386472004626355730705184151800926606249245365167677368429123808229421565122759491062386318832814494939282847282915190127418539474000919617708280",
        "-262081663111420460924688969056991800612612470402133297530074570693464123559036432761780674122016487951026219111844357260148351746944736752354542506939478190252547556303435167704294664835939936370766806279149517507379906547144879468470817224901622535356101"
      ],
      "y_b": [
        "-246902892581905243891705158775765763207540970859837666577235897260490883513675397961338370113563344214930822521664672509495404996012038283672079879368838024965938065924300425791439693519503803459204490984750613577733213484708630",
        "-246902892581905243891705158775765763207540970859837666577235897211799270261625084323558157315401199720927801853550415942665786238524729630494124568611039819625576774750068704838850372181257069092691907658126492010225235101092367"
      ],
      "Q": [
        "94208381330722031927630907694720881184301616573781143658231134751731928248579243703",
        "94208381330722031927630907694720881184301616573781143658231134770345702317415415476"
      ]
    },
    {
      "degree": 115,
      "y_a": [
        "-13351416355845169766286356200145095978431945049225287788813353126034395543573346126646059828253450353838222841915648509271222813943850764363330536395600279974204923573502263958188588182309201603279531812842324926803356929323618537702702704116893269169257339",
        "-13351416355845169766286356200145095978431945049225287788813353126029433994040243812608750333318220932264520569587685442577924947238763758110565783487359295873758825595506432277391590324083886052248000597602384787417598345269636202763131822808547762181003829"
      ],
      "y_b": [
        "-7310541516732534820025043319133486998855757611956511979026072814558053337633360372505901663415351513563977058684999661412657305628282967585320614738290322830859437533880059525382675810517860793004678374279460951702480952336297331",
        "-7310541516732534820025043319133486998855757611956511979026072813113030344905411058727779695424917533921343091594114238564032176766401046728439584013439846905310746482768279037225255143331038976368089380126148488466856192590034040"
      ],
      "Q": [
        "54754801452446831380076754892330366178933857109680172998654610553368041490471861092",
        "54754801452446831380076754892330366178933857109680172998654610564211383056177379412"
      ]
    },
    {
      "degree": 116,
      "y_a": [
        "-686115869665500965494199816298262421797134575718094059501733913209424007185280516176111057080401311318122133581194773234103584834093499255753368517362767235279562462143521767483147763363363055018140260438263609441217347475453253675905458225137058355760749586",
        "-686115869665500965494199816298262421797134575718094059501733913209168828161384885050140543679084243136510596888356558820203023087832938423035019523863242225374435653367073597489993603006169835518588798805108503049245906520957682093664170592418282052450847178"
      ],
      "y_b": [
        "-218352454903193305459834199786061594467117116208121819676958541485375434941711704623743357654335984311657188808535069332461885402891781896877857305063343621364694198303713691431739047394338938627829774224504197927928009963192130757",
        "-218352454903193305459834199786061594467117116208121819676958541442117752835224076751242987801616928148580471714929392494044178778332197965013105337957540276592445969007168674560629659349293313003085651417050009075849754584422724826"
      ],
      "Q": [
        "31824428577879376524234699622061154037125364850096832508733850324330188905027117377",
        "31824428577879376524234699622061154037125364850096832508733850330646744648566738568"
      ]
    },
    {
      "degree": 117,
      "y_a": [
        "-35564309406580226748676438525567734410467803934668082250981075508099464395283577099232531453560989920808418499079432668552394722115414571721682926218107264463363962753374905488015953748564332238626123453134828396412817837938181023298270918333536360258831815483",
        "-35564309406580226748676438525567734410467803934668082250981075508086226660070583283398009890771806597092059712090181079729542998533214046613134271544107974689737414798617165952220690537248526046466689932085255009145705228056879557454171145754336061256714376752"
      ],
      "y_b": [
        "-6578380522842323329610234944957696343273874671196486227223195472394696929353207856321674519436615695666079137527470450380375382629054560247671324215565742782253028798313150511700895667122811980356128644389577842231824440506422031744",
        "-6578380522842323329610234944957696343273874671196486227223195471088564266122196187332666992850965778081452454130956744913149856251191298497577222660366986156452528760726614551135671045930943684729830981830582659008018898704359715676"
      ],
      "Q": [
        "18497141186228600006312998519251583852297022726103329399613049813083260423686992873",
        "18497141186228600006312998519251583852297022726103329399613049816762739338469744648"
      ]
    },
    {
      "degree": 118,
      "y_a": [
        "-1859285201864515337984617838866898008539965543851359224649885478633546081446299770397544445571870540943873900645434048437735185691491647240582103179151622253422392275080847710177116705955389282834883970872758358055576094182771416098761443326021073206113720327086",
        "-1859285201864515337984617838866898008539965543851359224649885478632853466979450589648140232718684214292835262345567562468302988018752753779938237062950052945861114970304372707352881741497840510880439248916449235741297636075679315469976306750165276357745087410242"
      ],
      "y_b": [
        "-199894142969032273314896951922538653900941391470705903495764708288977679850064841005464012237830652175950040836287503932231765463873302345343788980153700204285326404291373639730208683601834690813714811277006212802676637134458201260114",
        "-199894142969032273314896951922538653900941391470705903495764708249202229308830942179914732590851438342812721815377962289495413030093301703225268746981201542458298716121834658800076211135937382071217583168054189680203454322739606139477"
      ],
      "Q": [
        "10751128593320477766723833244676205691875344204142179989836279326416139802303737868",
        "10751128593320477766723833244676205691875344204142179989836279328559431986486066851"
      ]
    },
    {
      "degree": 119,
      "y_a": [
        "-98030413645546984497315982533602722617558234716493417648521059238509261623147554634488489058257611760969528913493451030805734570981769878656095890742174163914133004804600910469487920934298680466129697149084441213759981952719839264775175224989720777375325266541423",
        "-98030413645546984497315982533602722617558234716493417648521059238472715005407965122977444886382588379792289465951095115185048531990175141579632170464718391069000534803389894135714867488211286797977387914582369600409804041592822532895971156420894774596265463953224"
      ],
      "y_b": [
        "-6125896376758349727829120087237865320634456399272075444075544912331202038739830043408093343732387016088006723159074735734571873886964345350182648361112499519263325991201159830303811540430285577961280004728368348316066762002566775685168",
        "-6125896376758349727829120087237865320634456399272075444075544911109640231504740677945152212603020349802958276729921927611526927881374316584951098557712951103741596654618179555671850316804331028433491189419943202170703073215256298196007"
      ],
      "Q": [
        "6248975342395301183741240400123819316097368247171145217631477181691738398975589883",
        "6248975342395301183741240400123819316097368247171145217631477182940172992744856068"
      ]
    },
    {
      "degree": 120,
      "y_a": [
        "-5212281353605657546433839428020855343038745895353632400570559342490769237248622696633745251354888416083870138076995871676789821983283241698685943660024521090112978296584051867543852584717782099270499798850649380877343343036563840747944627196623741747386616913023455",
        "-5212281353605657546433839428020855343038745895353632400570559342488824550182804302551793057501483251682318600274980880261741558255388826949338706381227749357555943761832885055972115685823547947616307606808206906748171056606657769539020434059358868252637960270516261"
      ],
      "y_b": [
        "-189320041899091588411249178376916652366330460505564942328030810142753761664594882315048644181381118769515362028946795276265221454317900380558337683278437138348711578684395470303735934778573265537523824222752395493168944619582620360616900",
        "-189320041899091588411249178376916652366330460505564942328030810104921911982217296952752151097700192869355320446886114895090040951941693852803859894908770299634785067735459565165807650383076185291297846832009724860125778076526685492697609"
      ],
      "Q": [
        "3632191531029444532416792910634151626105570448312072514879603869996233773862523492",
        "3632191531029444532416792910634151626105570448312072514879603870723410260892867168"
      ]
    },
    {
      "degree": 121,
      "y_a": [
        "-279458021173849270806785466932398708072984339247153537188610017536807463839022315247768749031858896180448233099668054544399285772557338790321509413941360135547775726575996974022485563297256236709779894588292456049321777932657865453605794674898555031471043476062901006",
        "-279458021173849270806785466932398708072984339247153537188610017536703119518350640990839788576997600124173993869823054328925228040578385287697637410344976011629216299106139341235597874700051077663118856691350973759913436691001790451351476971124177314507869631391642718"
      ],
      "y_b": [
        "-5899976721472304360087853124156063714927776499442430423095976327110343057654514621216896421071304662247248271709793227136284471237174843542814539222510396342772336498519422527154944670442370576110996185590350794623383334185329740321961072",
        "-5899976721472304360087853124156063714927776499442430423095976325928904131221218223071279920906226691597167878263088425284358174048446638785718657036210396846718819575125843377962570320376444945192552238384813488850413349475815356907388171"
      ],
      "Q": [
        "2111221104582989179849436078352396647982301163719660193660323203883108780134604356",
        "2111221104582989179849436078352396647982301163719660193660323204306657855870889470"
      ]
    },
    {
      "degree": 122,
      "y_a": [
        "-15107654636598137751699546806103859341024017856040519534112256976932248171605417123818449962363362603748886212744953510846511620690768237273904456225210115084832768772210196272439134759744432798028038428264442984060500604004598876926080265309730861501154471884214935506",
        "-15107654636598137751699546806103859341024017856040519534112256976926603032936713096101246896832103057368628108113325151231670664303794090841802141879659606222386657745647111412363168721672856367456528300548295250061470581591700500663852511953964640235718139233318065513"
      ],
      "y_b": [
        "-185396130578968558386772098365210320529835313858542338455855009018211507450592483666133471873964705302445902566333641195330225660818616762857545666179020621830481401835200847874783228091000323747276021089928159102348016911624449055120305939",
        "-185396130578968558386772098365210320529835313858542338455855008981011174786485065040198635766149485694582214607665132191926808784200978689620399357423191246561595250810591207136970096753313850123257946016555052973016290169065144287126680385"
      ],
      "Q": [
        "1227166857057006992983853416407662222933132906640201432580641804840684384793839982",
        "1227166857057006992983853416407662222933132906640201432580641805087377924137792302"
      ]
    },
    {
      "degree": 123,
      "y_a": [
        "-823454817841796194103583081376737207426975641789561868211875858191335168654065364532630833110610208092932357536021397959566389518692097860997902403718988671121826403255783969367968903495445227411261277308925561207809756628424218804453493527320560054868219335627853951762",
        "-823454817841796194103583081376737207426975641789561868211875858191027248750041906353602691822368657786173642462187646832727534772170308923909355991052470139578968492903262338557203924950728360727436923613958803887032768119462088154243168135582816899843934643105907977318"
      ],
      "y_b": [
        "-5873785624551122052683117392751415562073441927582904111470925820057159238125582414323836923234354384044986942275498565123401565339734289207723955996572622777499435001733734501872151140343587048770106483942806677522618939230152966103354483939",
        "-5873785624551122052683117392751415562073441927582904111470925818876199808390282053249156441269884258054338063661421087261613576328800222108332663120474819625258039680249605362503877448572627730574648965311799505777776978339280300307873682248"
      ],
      "Q": [
        "713310007699730968445692712049823443557602152286656925591907816926079268263000007",
        "713310007699730968445692712049823443557602152286656925591907817069761207768478667"
      ]
    },
    {
      "degree": 124,
      "y_a": [
        "-45249705604017439498983851144885760483502223983824389842632670150901211259265138703814906256966883666518070329588724745732356296196266161330593144810418957972719546054016336015690510856784156608764672840907475243717638358523099877044743009493934949091496715572592067076908",
        "-45249705604017439498983851144885760483502223983824389842632670150884278435891857550512331640484277577067541989460911296782976630942675527068937542049226404210996717415674062492731418642707103444569996871617917229081178744468175830423872548117082603392102617347129922886735"
      ],
      "y_b": [
        "-187617549312198306827526235777617682367467619442809896153795503418621808529599466701564427798251994422916937646849462016643658475851344492212338460775252716307130791993635364144677859561366795659278997646947973151029328745635108531679972133209",
        "-187617549312198306827526235777617682367467619442809896153795503380825709965270391710064036587732197995011423915125138325840198944387061466309167207240157603100437231148675806954665616006461820497724541117733368471952951903162868696031705769531"
      ],
      "Q": [
        "414627115928773939467809727273088007920879280091788504754911889479451290039407455",
        "414627115928773939467809727273088007920879280091788504754911889563134280096618150"
      ]
    },
    {
      "degree": 125,
      "y_a": [
        "-2506665969625427592136252006217430877414577923155888958857205606847147635007386449708380276872542268822587569929583754952778579215366025249965843336283866439190287627262295886165952428406948316127629067781552371807435829048260524152398605837172891963362136626485557084530261",
        "-2506665969625427592136252006217430877414577923155888958857205606846208947487673700378671118594664050280487021427184485397944041113111569579141691866951049219173192852227596945251160964876836414492048938836135112409596046322593973054746794214865677200131976870828845803469165"
      ],
      "y_b": [
        "-6041407360002919338302855472164184585751158620790202849751834532403348218757546546164735200906151859514081560894940224218566211114419348650801513960730680171829818845679222438645148794897955372211159216574861113582596915744694840238763082555834",
        "-6041407360002919338302855472164184585751158620790202849751834531183924884076434439732194363666494461615745246992441127527483445806058741493638936260562285548483804640921700696715733214805941818939579019499647191893267584555362307408970325501015"
      ],
      "Q": [
        "241013658509342192181346343541769738268646188586270694121059870963770401198821533",
        "241013658509342192181346343541769738268646188586270694121059871012507876180256717"
      ]
    },
    {
      "degree": 126,
      "y_a": [
        "-139976078034414123711332076806108431421309846261449470778143818114285655056535143677420179529337423966891917201143828786359258901073524947786312236700195160435528975515373512014634141258906990689320198534133013993561981062550885233835903046195148867927153783326960620177887104",
        "-139976078034414123711332076806108431421309846261449470778143818114233200309667038717724101369960783144855365744375654637374752191395845209503400581709576966842570646677082950182353427655275801958278328449495046120245866762289613930167088570008427371609563357898219188747269581"
      ],
      "y_b": [
        "-196102843832181304892598108342528273965983525568946422779655337883015075469966913152256278492051466428083352184426513635023583423281771601785635214714364226357377708181586369345829041499230986563095257297523250586771334466596563102683557363797042",
        "-196102843832181304892598108342528273965983525568946422779655337843357175963183644293839224221638160509629852662683675257698793877774843847161694820877705583453798522559055724715321960512757351635373448696598419579070998093443318336541753312192183"
      ],
      "Q": [
        "140097398488310276031932495714755245805845669373462846674682258797710963288669636",
        "140097398488310276031932495714755245805845669373462846674682258826095375682879500"
      ]
    },
    {
      "degree": 127,
      "y_a": [
        "-7878802187460812742640382034799383159369203699739924080798532898326278481113793306658580731598924994388097934393958005266259543783617764154706982630468689145329404685473765706399504969604932547683528195183474623395869660007513891261387720204709596061047804714423456821472806378",
        "-7878802187460812742640382034799383159369203699739924080798532898323323919077937176172994130491231689588798801377944131459372672888622834012038174718328054871091256947852391051441245207247769521990283225358796175321977183528526819959199770762101805060680785321220223902193553011"
      ],
      "y_b": [
        "-6416276018243676400910062919525436004048761508845101718887119257021949495571685969704851405179945560916250601170898273432053879126029414114035598415739960717471695660418306040240963981927068812657826544638230241762966039722783505770389208163527536",
        "-6416276018243676400910062919525436004048761508845101718887119255721944035324430528160337804177650780385870926481700484692765840341229440403234369454938171667930997242654787787989587014118806433738436702236446063088028829498862885900568232133884116"
      ],
      "Q": [
        "81437201564157044102377776158157728827787152369803950404330824184596711826424884",
        "81437201564157044102377776158157728827787152369803950404330824201127290230341839"
      ]
    },
    {
      "degree": 128,
      "y_a": [
        "-446980317904122976448805601844759720229031268940883674970208887750774981026311167759460370995716424530205011981126537241161032268828288678165858041624662632164281324386365036724537604582685861015472467551998705803296054948628922636936397134564739727038182518000489732561412864743",
        "-446980317904122976448805601844759720229031268940883674970208887750607247874260715603501445562056634150780114803391534381292177381594460768215193110062149949976995106987315443284321009086180130895022018526201078911421484322269941963574262950460970240294797872651016588865234431822"
      ],
      "y_b": [
        "-211596395211572072248135944271440996672788910741598178365351151982917874206430615038930182091199380627812557914500618762489258756037374723361615856251354608520863922732990410041914676717836680524963764439780369198470977000330357359261603246294861226",
        "-211596395211572072248135944271440996672788910741598178365351151939966810887458926335399929619710497272882263901675901598133792608113691631531644640469872208068710995097718748282815249468250006485830900669140510934430058023859879535771067138008654951"
      ],
      "Q": [
        "47339085578474929286960331689504664687459699510599589084023552432134520355612210",
        "47339085578474929286960331689504664687459699510599589084023552441761446852316332"
      ]
    }
  ],
  "root_signs": [
    [
      [
        "6402443449220833959996122159981419537112",
        "6402443449220833959996122159981419538163"
      ],
      [
        "-37458608756183952991486904875424038251328",
        "-37458608756183952991486904875424038250298"
      ]
    ],
    [
      [
        "-1289163635082723307363767905641444430450",
        "-1289163635082723307363767905641444428045"
      ],
      [
        "75324148504585532144072906534568343844948",
        "75324148504585532144072906534568343847394"
      ]
    ]
  ],
  "source_sha256": "cb0c9b775cc838263da8c16e697ba326edf0b84e7ce73c93499919988aae4285",
  "certificate_module_sha256": "1e610f184a32b7c0f21cd182fd8f328497c191baa6f9c24cc68e56e9b208ee35",
  "scope": "No low-degree y_a zero; tail nonvanishing has a separate analytic proof."
}

```


# Complete accompanying file: transform_checks.json

```text
{
  "kind": "EXACT_RATIONAL_IDENTITIES",
  "product_degree": 10,
  "odd_product_identity": true,
  "newton_cases": [
    [
      0,
      0
    ],
    [
      0,
      1
    ],
    [
      0,
      2
    ],
    [
      0,
      3
    ],
    [
      0,
      4
    ],
    [
      0,
      5
    ],
    [
      0,
      6
    ],
    [
      0,
      7
    ],
    [
      0,
      8
    ],
    [
      0,
      9
    ],
    [
      0,
      10
    ],
    [
      0,
      11
    ],
    [
      0,
      12
    ],
    [
      0,
      13
    ],
    [
      0,
      14
    ],
    [
      0,
      15
    ],
    [
      0,
      16
    ],
    [
      0,
      17
    ],
    [
      0,
      18
    ],
    [
      1,
      0
    ],
    [
      1,
      1
    ],
    [
      1,
      2
    ],
    [
      1,
      3
    ],
    [
      1,
      4
    ],
    [
      1,
      5
    ],
    [
      1,
      6
    ],
    [
      1,
      7
    ],
    [
      1,
      8
    ],
    [
      1,
      9
    ],
    [
      1,
      10
    ],
    [
      1,
      11
    ],
    [
      1,
      12
    ],
    [
      1,
      13
    ],
    [
      1,
      14
    ],
    [
      1,
      15
    ],
    [
      1,
      16
    ],
    [
      1,
      17
    ],
    [
      1,
      18
    ],
    [
      2,
      0
    ],
    [
      2,
      1
    ],
    [
      2,
      2
    ],
    [
      2,
      3
    ],
    [
      2,
      4
    ],
    [
      2,
      5
    ],
    [
      2,
      6
    ],
    [
      2,
      7
    ],
    [
      2,
      8
    ],
    [
      2,
      9
    ],
    [
      2,
      10
    ],
    [
      2,
      11
    ],
    [
      2,
      12
    ],
    [
      2,
      13
    ],
    [
      2,
      14
    ],
    [
      2,
      15
    ],
    [
      2,
      16
    ],
    [
      2,
      17
    ],
    [
      2,
      18
    ]
  ],
  "power_multiplier_on_w_squared": [
    "-4/81",
    "0",
    "16/81"
  ],
  "scope": "Polynomial identity checks supporting all-degree proofs; not an actual QTAIL certificate.",
  "source_sha256": "6811c482f5281afcb57fa08a521fc703dc3719d2a7c8bbdc0a848479d68d7fd8"
}

```


# Complete accompanying file: reduction_checks.json

```text
{
  "kind": "EXACT_RATIONAL_COMPLETE_REDUCTION_CHECK",
  "rows": [
    {
      "n": 0,
      "central": "-84710863607699299/8029628006400",
      "overflow": "-13754310729235797114035854651/1426536639800832688128000",
      "direct": "-489667458577650455113253013227/24251122876614155698176000"
    },
    {
      "n": 2,
      "central": "4848719619548636647/32118512025600",
      "overflow": "2073656555348781898139789671/98984175006588390604800",
      "direct": "119116505698493218663311950929/692889225046118734233600"
    },
    {
      "n": 4,
      "central": "3824298198805986045887/685959649689600",
      "overflow": "-192186344573923552705469/9788644840660008960",
      "direct": "116646285151467579367880926819/20996643183215719219200"
    },
    {
      "n": 6,
      "central": "11781880025173856922041/228284222668800",
      "overflow": "9691442219757720951881/66050235092172800",
      "direct": "10255746188510180971187231/198150705276518400"
    },
    {
      "n": 8,
      "central": "3791908274979948954763501/16318293375713280",
      "overflow": "24774181420101645807/97132698664960",
      "direct": "3796070337458526031259077/16318293375713280"
    },
    {
      "n": 10,
      "central": "4320476887900290446646769/7601689460736000",
      "overflow": "0",
      "direct": "4320476887900290446646769/7601689460736000"
    },
    {
      "n": 12,
      "central": "129875458379654638240087/168926432460800",
      "overflow": "0",
      "direct": "129875458379654638240087/168926432460800"
    },
    {
      "n": 14,
      "central": "2899152084237248281/5368709120",
      "overflow": "0",
      "direct": "2899152084237248281/5368709120"
    },
    {
      "n": 16,
      "central": "10300304304669093/67108864",
      "overflow": "0",
      "direct": "10300304304669093/67108864"
    }
  ],
  "angular_coefficient_cases": 83,
  "scope": "Algebraic identities for arbitrary finite vectors, not physical or QTAIL evidence.",
  "source_sha256": "cc9d1d5467622f2357d79e4bfa67d30853f077c56d356b833f194fc89d6000cb"
}

```


# Complete accompanying file: exact_output.json

```text
{
  "status": "EXACT_FINITE_DIAGNOSTIC_ALL_ASSERTIONS_PASSED_NOT_NATIVE_VERIFICATION",
  "max_monomial_degree": 40,
  "basis_eigenvector_identities": 41,
  "multiplier_cases": 15,
  "diagonalization_vs_newton_comparisons": 615,
  "exact_divided_difference_bounds": 6615,
  "exact_operator_norm_term_bounds": 33075,
  "exact_Legendre_term_ratios": 2205,
  "exact_Legendre_norm_checks": 205,
  "rational_sigma_values": [
    "1/3",
    "1",
    "2",
    "5",
    "23/2"
  ],
  "sharp_j1_example": {
    "q1": "-1",
    "q3": "1",
    "divided_difference": "1/5",
    "T_w2_coefficients": [
      "2/5",
      "0",
      "1"
    ]
  },
  "sample_rational_case_values": {
    "1": "25/4",
    "2": "-5",
    "3": "-7/4",
    "4": "7/6",
    "5": "5/9",
    "6": "21",
    "7": "-13/3",
    "8": "-4",
    "9": "-1/3"
  },
  "sample_exact_T_w8_coefficients": [
    "108781/262548",
    "0",
    "208313/65637",
    "0",
    "17024/1989",
    "0",
    "112/17",
    "0",
    "-1/3"
  ],
  "source_bindings": {
    "candidate": {
      "path": "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\continuation_016\\ROOT_MULTIPLIER_CONTINUITY_CANDIDATE.md",
      "length": 4967,
      "sha256": "a3a480d5ffa9fd82f09a7bc24f6b5f5bdb109d19165a0a6586dd848ddbebb94c"
    },
    "original_problem": {
      "path": "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\continuation_016\\inputs\\ORIGINAL_PROBLEM.md",
      "length": 3562,
      "sha256": "a3dce1f6ee5e58e2d8a39dfbe625f27e3612517e48ca055b517552fb403dcce3"
    },
    "completed_actual_source_conventions": {
      "path": "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\continuation_016\\native_actual_source\\research\\PROOF.md",
      "length": 24593,
      "sha256": "c213a94074a8c093dc21e8229d01bb2daa114e74a19a9b88906651c4f26c3a50"
    }
  },
  "script_sha256": "18d43a9d392761c537060022dd81bb4aeea0263c01d715f0d363c9f713e91aa7",
  "limitations": "Finite rational tests are diagnostics. The complete independent proof is in NOTE.md. No native verifier, Lean, sharp type contraction, nonlinear lower bound, QTAIL or original-obstacle conclusion is claimed."
}

```


# Complete accompanying file: decay_output.json

```text
{
  "status": "EXACT_DECAY_EXTENSION_FINITE_DIAGNOSTIC_PASS_NOT_NATIVE_VERIFICATION",
  "source": "Subsequent root-proposed extension; Section 7 of NOTE.md is the independent general proof.",
  "max_degree": 24,
  "alpha_values": [
    "1/3",
    "2/3",
    "4/5"
  ],
  "multiplier_amplitude_patterns": 3,
  "exact_decay_divided_difference_bounds": 1521,
  "exact_reciprocal_divided_difference_bounds": 1521,
  "exact_inverse_compositions": 225,
  "exact_changed_Taylor_norm_term_bounds": 9126,
  "sample_alpha_2_over_3_T_w2": {
    "2": "16/81",
    "0": "-4/81"
  },
  "script_sha256": "63bae6462c8c0ff5e7cbe9586d28f65393a13f8e14fff2f844a824555d397ed3",
  "scope": "Finite tests support formula bookkeeping only; no native fresh verdict, nonlinear noncancellation, QTAIL or original-obstacle conclusion."
}

```


# Complete accompanying file: SIGNED_RESULT.md

```text
# Signed-transform continuation

CHECKPOINT

RH_MODE=RETHLAS_ONLY; Device A author lane. Required gpt-6-astra/ultra;
effective backend UNVERIFIED. Original target assessed in native memory
before reading the matching staged references. No helper or verifier calls.

The complete actual source now has an exact Taylor/Borel transform that
combines both conjugate products and the complete two-radius multiplier.
The multiplier is expressed by divided differences at l(l+1), including
every lower-degree contribution. Its series converges absolutely and
contracts exponential type by a/b.

The main new infinite estimate is PROOF.md Theorem 5: the part of the
radial transfer beyond the central index range has Taylor coefficients
bounded by C K^n/(n!)^3. Its entire order is at most 1/3, so it cannot
cancel positive exponential type in the exact central sum. Proposition 6
also carries the surviving Lambda/m amplitude through all internal
Legendre shells and the complete radial transfer. These are scoped author
derivations; they have not received independent verification.

Exactly one first open arrow remains in this selected attack:

> Prove limsup over even n of
> |2 n! sum_(m=2)^(n+2) (-1)^m M_n(m)|^(1/n) > 0,
> with the exact infinite M_n(m) defined in PROOF.md (25).

No unbounded-sequence lower bound for the actual infinite mismatch has
been proved. No positive QTAIL rapid-weight estimate has been proved.
The calculations do not establish or exclude an exact structural
cancellation of that mismatch. Original alternatives A and B remain
unresolved. Even proving the displayed arrow would exclude only this
auxiliary route.

Fresh exact checks establish the required M02 head inverse and low radial
denominators; rational tests check the angular transform and complete
radial reindexing. Rounded computations at N=180,300,500 use the actual
forced source and all polynomial product terms. At w=20 the N=180 result
has the wrong sign relative to N=300 and N=500; that failed cutoff is
preserved. N=300 versus N=500 changes the full result there by about
2.65e-21 relatively. This agreement is a diagnostic, not an infinite
certificate. Raw coefficients, stdout, exact certificates, code and
checksums are included.

The working blueprint preserves the complete original target as its last
statement. No blueprint_verified.md or verification JSON is fabricated;
the task assigns fresh verification of complete candidates to the root.

```


# Complete accompanying file: SIGNED_SOURCE_SCOPE.md

```text
# Source scope and retrieval

The original target in data/relay001/continuation_016_signed_transform.md
was read and independently assessed in native memory before opening any
matching reference contents. Only this workspace was inspected. All
downloaded material is inside this problem's matching reference directory.

The staged mathematical derivations actually used are
ACTUAL_SOURCE_PROOF.md, M02_COMPLETE_PROOF.md and TAIL_PROOF.md.
ACTUAL_SOURCE_METHOD.md and ACTUAL_SOURCE_RESUME.md were also read to
understand formulas and numerical limitations; historical verdicts were
not imported. The needed actual-input estimates are reconstructed in
PROOF.md Lemma 0. The exact head computations were rerun, including a new
low-y-denominator certificate. The copied numerical code is not used as
an infinite-tail premise.

Two theorem-search retrievals were made through search_arxiv_theorems.
The first requested exact Legendre/Hankel Fourier-Borel cancellation
criteria. Its five hits concerned Darboux boundary asymptotics,
Nikishin transforms, double Gegenbauer expansions, isolated meromorphic
poles and stable-algebra factorization. None supplies this actual
recurrence's analytic continuation or a cancellation bound. No theorem
from those papers was used or downloaded.

The second requested the exact triangular multiplier at l(l+1), its
type contraction and the Borel coefficient criterion. Its three hits
concerned Laguerre semigroups, double Gegenbauer expansions and finite
smoothness Legendre bounds. Their hypotheses and conclusions do not
give the exact source transform. The raw response is preserved in
logs/relay001/continuation_016_signed_transform/theorem_search_transform.json.
The new operator result was proved directly.

Web fallback inspected the primary formula sources
[NIST DLMF 18.5](https://dlmf.nist.gov/18.5) and
[NIST DLMF 10.49](https://dlmf.nist.gov/10.49).
HTML, extracted text, exact TeX and a download manifest are in
data/relay001/continuation_016_signed_transform.refs/retrieval/.

For explicit provenance, the contextual formulas checked were:

- paper_id=NIST-DLMF-Ch18, theorem_id=18.5.8, arXiv id=not applicable.
  For nonnegative integer n, the Jacobi polynomial has the finite sum
  P_n^(alpha,beta)(x)=2^-n sum_(l=0)^n binom(n+alpha,l)
  binom(n+beta,n-l)(x-1)^(n-l)(x+1)^l. The specialization alpha=beta=0
  gives the Legendre normalization P_n(1)=1 used here. The new rotated
  coefficient identity is derived directly from the polynomial recurrence
  or Rodrigues expansion in PROOF.md, not from an asymptotic theorem.
- paper_id=NIST-DLMF-Ch10, theorem_id=10.49.6, arXiv id=not applicable.
  For integer n>=0 and z!=0, h_n^(1)(z)=exp(iz) sum_(v=0)^n
  i^(v-n-1)(n+v)!/[2^v v!(n-v)! z^(v+1)]. This is the outgoing
  spherical h=j+i y, not a cylindrical function or incoming h^(2).
  The same finite identity is derived from the radial recurrence in the
  supplied dependency proof. No large-complex-degree uniformity is
  inferred from it.

These are normalization/background checks, not external black-box proof
dependencies. No primary paper result was imported, no useful paper was
left unread, and no unseen proof was cited as solving the signed sum.
The absence of a useful retrieval result is not evidence of falsity.

```


# Complete accompanying file: SIGNED_SELF_REVIEW.md

```text
# Author scope review, not independent verification

CHECKPOINT. This document records the author's checks and limitations; it
does not replace the root's independent verification or nonauthor audit.

The original fixed k,d, coefficient-one, arbitrary smooth obstacle
statement is preserved in the final target section of blueprint.md.
The work changed neither incident field nor hypotheses and makes no
physical endpoint claim.

The main new exact identities were checked in two forms: direct rational
complex-polynomial multiplication versus the rotated product; and spectral
polynomial multiplier application versus its divided-difference and
central/overflow expansions. These tests cover algebra, not the infinite
asymptotics. The latter are proved by explicit summable majorants in
PROOF.md (18),(28),(34).

The crucial indexing checks are:

- S_l' has eigenvalue l(l+1) and monomial degree l-1. This gives the
  nodes lambda_(n+1), lambda_(n+3), ... in the Taylor coefficient formula.
- The internal coefficient ratio is (n+1/2)_s/s!, not a discarded leading
  Legendre monomial. Low Taylor coefficients include higher input degrees.
- In the product reindexing q=n+2-m, so the radial amplitude factor is
  Q_m Q_q/Q_(n+1) asymptotic to alpha^2, not to one.
- The transformed J convention is the negative of the prior H convention;
  therefore Proposition 6 has -Lambda/m.
- The all-j inner correction is bounded before signed m summation. This
  does not give a relative error estimate for the signed sum.
- The overflow bound (27) controls an entire function of order <=1/3,
  not merely a finite collection of coefficients. It is harmless for a
  positive-exponential-type test, but remains part of any positive QTAIL
  proof obligation.

New finite radial denominator evidence is supplied rather than assuming
y_l(a)!=0 in low degrees. The annular continuation uses actual radial
series and analytic bounds; the root-specialized numerical Bessel routine
was never used at an interior radius.

Neither positive exponential type nor its failure has been proved. The
Borel continuation in the suggested next approach is an unproved
requirement, not an imported theorem. Large finite values and agreement
between cutoffs do not fill this gap. The w=20 cutoff sign failure is
preserved and explicitly reported.

Exactly one first open arrow is carried forward: PROOF.md (35), positive
exponential type of the exact central signed transform. No solver result,
formal proof, independent verification JSON or terminal original-target
success is claimed.

```


# Complete accompanying file: ROOT_EXACT_REPRODUCTION.json

```text
{
  "status": "ROOT_COMPUTATIONAL_REPRODUCTION_ONLY",
  "started_at_utc": "2026-09-10T14:25:24.189361+00:00",
  "root_authored": true,
  "fresh_mathematical_verdict": false,
  "original_goal_completed": false,
  "source_files": [
    {
      "name": "certify_blocks.py",
      "source": "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\.runtime\\generation\\results\\relay001\\continuation_016_signed_transform\\certify_blocks.py",
      "sha256": "1e610f184a32b7c0f21cd182fd8f328497c191baa6f9c24cc68e56e9b208ee35",
      "bytes": 8673
    },
    {
      "name": "quadratic_base.py",
      "source": "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\.runtime\\generation\\results\\relay001\\continuation_016_signed_transform\\quadratic_base.py",
      "sha256": "3fca0829018ee351e4a3636bea9e76d3194be02d445f0a49f55a66135082342a",
      "bytes": 9182
    },
    {
      "name": "transform_checks.py",
      "source": "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\.runtime\\generation\\results\\relay001\\continuation_016_signed_transform\\transform_checks.py",
      "sha256": "6811c482f5281afcb57fa08a521fc703dc3719d2a7c8bbdc0a848479d68d7fd8",
      "bytes": 4015
    },
    {
      "name": "radial_head_check.py",
      "source": "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\.runtime\\generation\\results\\relay001\\continuation_016_signed_transform\\radial_head_check.py",
      "sha256": "cb0c9b775cc838263da8c16e697ba326edf0b84e7ce73c93499919988aae4285",
      "bytes": 1282
    },
    {
      "name": "reduction_checks.py",
      "source": "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\.runtime\\generation\\results\\relay001\\continuation_016_signed_transform\\reduction_checks.py",
      "sha256": "cc9d1d5467622f2357d79e4bfa67d30853f077c56d356b833f194fc89d6000cb",
      "bytes": 2573
    }
  ],
  "python": "C:\\Users\\dell\\src\\Rethlas\\agents\\generation\\.venv-win\\Scripts\\python.exe",
  "python_sha256": "5912d0884b23c0343983a864c6064242391e2265536f50b88624857e353882c9",
  "runs": [
    {
      "command": [
        "C:\\Users\\dell\\src\\Rethlas\\agents\\generation\\.venv-win\\Scripts\\python.exe",
        "-X",
        "utf8",
        "-B",
        "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\.runtime\\c016_root_exact_signed_reproduction\\isolated\\results\\relay001\\continuation_016_signed_transform\\certify_blocks.py",
        "02"
      ],
      "started_at_utc": "2026-09-10T14:25:24.189361+00:00",
      "finished_at_utc": "2026-09-10T14:25:24.621930+00:00",
      "elapsed_seconds": 0.42199999999138527,
      "exit_code": 0,
      "stdout_bytes": 2259,
      "stderr_bytes": 0,
      "output_name": "block_02_certificate.json",
      "output_sha256": "ec2a9b01a3b2f685f22b46b78ceda177f30da588687b422def78840854b9adae",
      "author_output_sha256": "ec2a9b01a3b2f685f22b46b78ceda177f30da588687b422def78840854b9adae",
      "output_bytes": 125460,
      "whole_output_byte_identical": true
    },
    {
      "command": [
        "C:\\Users\\dell\\src\\Rethlas\\agents\\generation\\.venv-win\\Scripts\\python.exe",
        "-X",
        "utf8",
        "-B",
        "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\.runtime\\c016_root_exact_signed_reproduction\\isolated\\results\\relay001\\continuation_016_signed_transform\\radial_head_check.py"
      ],
      "started_at_utc": "2026-09-10T14:25:24.629931+00:00",
      "finished_at_utc": "2026-09-10T14:25:25.022608+00:00",
      "elapsed_seconds": 0.39100000000325963,
      "exit_code": 0,
      "stdout_bytes": 1052,
      "stderr_bytes": 0,
      "output_name": "radial_head_check.json",
      "output_sha256": "50a7dcaf12dacb7af95e460072351084947ee9734a309b1b8299a47a523584cb",
      "author_output_sha256": "50a7dcaf12dacb7af95e460072351084947ee9734a309b1b8299a47a523584cb",
      "output_bytes": 138744,
      "whole_output_byte_identical": true
    },
    {
      "command": [
        "C:\\Users\\dell\\src\\Rethlas\\agents\\generation\\.venv-win\\Scripts\\python.exe",
        "-X",
        "utf8",
        "-B",
        "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\.runtime\\c016_root_exact_signed_reproduction\\isolated\\results\\relay001\\continuation_016_signed_transform\\transform_checks.py"
      ],
      "started_at_utc": "2026-09-10T14:25:25.033596+00:00",
      "finished_at_utc": "2026-09-10T14:25:25.138230+00:00",
      "elapsed_seconds": 0.09299999999348074,
      "exit_code": 0,
      "stdout_bytes": 2368,
      "stderr_bytes": 0,
      "output_name": "transform_checks.json",
      "output_sha256": "5e416c4b53ba1ab620f1f83f5b8e7b876395c593394a9e4df19b780fc5b4a592",
      "author_output_sha256": "5e416c4b53ba1ab620f1f83f5b8e7b876395c593394a9e4df19b780fc5b4a592",
      "output_bytes": 2368,
      "whole_output_byte_identical": true
    },
    {
      "command": [
        "C:\\Users\\dell\\src\\Rethlas\\agents\\generation\\.venv-win\\Scripts\\python.exe",
        "-X",
        "utf8",
        "-B",
        "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\.runtime\\c016_root_exact_signed_reproduction\\isolated\\results\\relay001\\continuation_016_signed_transform\\reduction_checks.py"
      ],
      "started_at_utc": "2026-09-10T14:25:25.138230+00:00",
      "finished_at_utc": "2026-09-10T14:25:25.226681+00:00",
      "elapsed_seconds": 0.09400000001187436,
      "exit_code": 0,
      "stdout_bytes": 2107,
      "stderr_bytes": 0,
      "output_name": "reduction_checks.json",
      "output_sha256": "0fb79d7f1edf368c6db2eeb2039adebef5b257e79d6a8f515ce8e1c23b12075c",
      "author_output_sha256": "0fb79d7f1edf368c6db2eeb2039adebef5b257e79d6a8f515ce8e1c23b12075c",
      "output_bytes": 2107,
      "whole_output_byte_identical": true
    }
  ],
  "finished_at_utc": "2026-09-10T14:25:25.227681+00:00",
  "scope": "Unmodified native source bytes rerun under the same installed interpreter; four complete raw certificates compare byte-for-byte. Exact arithmetic computations do not replace the complete infinite proofs or fresh verification. Rounded diagnostics were not rerun."
}

```


# Complete accompanying file: COMBINED_SOURCE_BINDINGS.json

```text
{
  "status": "PRIVATE_COMPLETE_M97_V3_AUTHOR_CANDIDATE_NOT_SUBMITTED",
  "created_utc": "2026-09-10T14:32:51.698582+00:00",
  "sources": [
    {
      "source": ".runtime/generation/results/relay001/continuation_016_signed_transform/PROOF.md",
      "candidate_path": "signed/SIGNED_COMPLETE_PROOF.md",
      "bytes": 26777,
      "sha256": "620f6d01c84b715147f086e29f41f34bc75de5e086a2249a65c163a7b0c0f934"
    },
    {
      "source": ".runtime/generation/results/relay001/continuation_016_signed_transform/METHOD.md",
      "candidate_path": "signed/SIGNED_COMPLETE_METHOD.md",
      "bytes": 6106,
      "sha256": "8f42db434ac0bffc193995fe8e588bbdbf2fb8513146159157b620929c5f442d"
    },
    {
      "source": ".runtime/generation/results/relay001/continuation_016_signed_transform/RESULT.md",
      "candidate_path": "signed/SIGNED_RESULT.md",
      "bytes": 2448,
      "sha256": "d3b170c11b145f15cac475764cb98f06ccd53a4754f0234505226d1664e0dc5c"
    },
    {
      "source": ".runtime/generation/results/relay001/continuation_016_signed_transform/RESUME.md",
      "candidate_path": "signed/SIGNED_RESUME.md",
      "bytes": 4595,
      "sha256": "021122b9cdcf1d395c638280e0e04e5cc57ce04de25b514cac84c23e0dd6f0bc"
    },
    {
      "source": ".runtime/generation/results/relay001/continuation_016_signed_transform/SOURCE_SCOPE.md",
      "candidate_path": "signed/SIGNED_SOURCE_SCOPE.md",
      "bytes": 3275,
      "sha256": "03e0186addff2b92e9524b504643f301c2c4280b07f8cbefd13a86d7d6c8e72b"
    },
    {
      "source": ".runtime/generation/results/relay001/continuation_016_signed_transform/SELF_REVIEW.md",
      "candidate_path": "signed/SIGNED_SELF_REVIEW.md",
      "bytes": 2557,
      "sha256": "b3878cf6bdf6db63c47858f8dc917fb549d8c3eca0f9cec8f313d2c778232e84"
    },
    {
      "source": ".runtime/generation/results/relay001/continuation_016_signed_transform/ORIGINAL_TARGET.md",
      "candidate_path": "signed/ORIGINAL_TARGET.md",
      "bytes": 1970,
      "sha256": "842743f38b9623da11fbfd14577aced17d6bbc5c34be78e94111ab6fd5d26011"
    },
    {
      "source": ".runtime/generation/logs/relay001/continuation_016_signed_transform/source_adaptations.json",
      "candidate_path": "signed/source_adaptations.json",
      "bytes": 1281,
      "sha256": "66bdc25007bba30404e9186e2c3d65cc3e016a36d25f7fa7ef2466a9cfa30ee6"
    },
    {
      "source": ".runtime/generation/logs/relay001/continuation_016_signed_transform/block_02_certificate.json",
      "candidate_path": "signed/evidence/block_02_certificate.json",
      "bytes": 125460,
      "sha256": "ec2a9b01a3b2f685f22b46b78ceda177f30da588687b422def78840854b9adae"
    },
    {
      "source": ".runtime/generation/logs/relay001/continuation_016_signed_transform/radial_head_check.json",
      "candidate_path": "signed/evidence/radial_head_check.json",
      "bytes": 138744,
      "sha256": "50a7dcaf12dacb7af95e460072351084947ee9734a309b1b8299a47a523584cb"
    },
    {
      "source": ".runtime/generation/logs/relay001/continuation_016_signed_transform/transform_checks.json",
      "candidate_path": "signed/evidence/transform_checks.json",
      "bytes": 2368,
      "sha256": "5e416c4b53ba1ab620f1f83f5b8e7b876395c593394a9e4df19b780fc5b4a592"
    },
    {
      "source": ".runtime/generation/logs/relay001/continuation_016_signed_transform/reduction_checks.json",
      "candidate_path": "signed/evidence/reduction_checks.json",
      "bytes": 2107,
      "sha256": "0fb79d7f1edf368c6db2eeb2039adebef5b257e79d6a8f515ce8e1c23b12075c"
    },
    {
      "source": "continuation_016/inputs/NATIVE_SIGNED_TRANSFORM_BINDING.json",
      "candidate_path": "signed/NATIVE_INPUT_BINDING.json",
      "bytes": 3652,
      "sha256": "4569b0b70d71703087c285a65c8834639e151e15a729c285d5d0b7d013082b76"
    },
    {
      "source": "continuation_016/root_exact_signed_reproduction/EXECUTION_RECEIPT.json",
      "candidate_path": "signed/ROOT_EXACT_REPRODUCTION.json",
      "bytes": 6592,
      "sha256": "32b9514fab70d1faabc077ab54d95975d36dc9b5cb4e3b570f54f5a05ef0da35"
    },
    {
      "source": "continuation_016/root_multiplier_crosscheck/NOTE.md",
      "candidate_path": "root_multiplier/ROOT_MULTIPLIER_CROSSCHECK_NOTE.md",
      "bytes": 19780,
      "sha256": "b278fe6f513432ccfa31c77e70bf7ce5c8ffba68f2765a563fc3a9b8addb7119"
    },
    {
      "source": "continuation_016/ROOT_MULTIPLIER_CONTINUITY_CANDIDATE.md",
      "candidate_path": "root_multiplier/ROOT_MULTIPLIER_CONTINUITY_CANDIDATE.md",
      "bytes": 4967,
      "sha256": "a3a480d5ffa9fd82f09a7bc24f6b5f5bdb109d19165a0a6586dd848ddbebb94c"
    },
    {
      "source": "continuation_016/root_multiplier_crosscheck/exact_output.json",
      "candidate_path": "root_multiplier/exact_output.json",
      "bytes": 2325,
      "sha256": "d55174a89f6e92fa5d0a5c61e73ce7a905938932568242a70d41a31c1c0c89ea"
    },
    {
      "source": "continuation_016/root_multiplier_crosscheck/decay_output.json",
      "candidate_path": "root_multiplier/decay_output.json",
      "bytes": 831,
      "sha256": "7d7908e8ed87333e002137654c94ee0df3465247d45cd62070216709a16b3728"
    },
    {
      "source": ".runtime/c016_publication_prepare/m97_prepare_003/NEW_AUTHOR_CLARIFICATIONS.md",
      "candidate_path": "NEW_AUTHOR_CLARIFICATIONS.md",
      "bytes": 5412,
      "sha256": "03ff7262fb90da75ca5dcb1c01e9106324e0a39dd39e6ba436327234d7af34b7"
    },
    {
      "source": ".runtime/generation/results/relay001/continuation_016_signed_transform/certify_blocks.py",
      "candidate_path": "signed/source/certify_blocks.py",
      "bytes": 8673,
      "sha256": "1e610f184a32b7c0f21cd182fd8f328497c191baa6f9c24cc68e56e9b208ee35"
    },
    {
      "source": ".runtime/generation/results/relay001/continuation_016_signed_transform/matched_source.py",
      "candidate_path": "signed/source/matched_source.py",
      "bytes": 6724,
      "sha256": "331e9ac8b35348929201ddbf823c6679b8d93bd995e4697b9b9d989c03adcf64"
    },
    {
      "source": ".runtime/generation/results/relay001/continuation_016_signed_transform/quadratic_base.py",
      "candidate_path": "signed/source/quadratic_base.py",
      "bytes": 9182,
      "sha256": "3fca0829018ee351e4a3636bea9e76d3194be02d445f0a49f55a66135082342a"
    },
    {
      "source": ".runtime/generation/results/relay001/continuation_016_signed_transform/algebra_checks.py",
      "candidate_path": "signed/source/algebra_checks.py",
      "bytes": 2387,
      "sha256": "b0129564e53a026c9da234cdd8a708203b23ddfc63f06c602ed4dd264a143510"
    },
    {
      "source": ".runtime/generation/results/relay001/continuation_016_signed_transform/radial_head_check.py",
      "candidate_path": "signed/source/radial_head_check.py",
      "bytes": 1282,
      "sha256": "cb0c9b775cc838263da8c16e697ba326edf0b84e7ce73c93499919988aae4285"
    },
    {
      "source": ".runtime/generation/results/relay001/continuation_016_signed_transform/transform_checks.py",
      "candidate_path": "signed/source/transform_checks.py",
      "bytes": 4015,
      "sha256": "6811c482f5281afcb57fa08a521fc703dc3719d2a7c8bbdc0a848479d68d7fd8"
    },
    {
      "source": ".runtime/generation/results/relay001/continuation_016_signed_transform/reduction_checks.py",
      "candidate_path": "signed/source/reduction_checks.py",
      "bytes": 2573,
      "sha256": "cc9d1d5467622f2357d79e4bfa67d30853f077c56d356b833f194fc89d6000cb"
    },
    {
      "source": "continuation_016/root_multiplier_crosscheck/exact_check.py",
      "candidate_path": "root_multiplier/source/exact_check.py",
      "bytes": 5604,
      "sha256": "18d43a9d392761c537060022dd81bb4aeea0263c01d715f0d363c9f713e91aa7"
    },
    {
      "source": "continuation_016/root_multiplier_crosscheck/decay_check.py",
      "candidate_path": "root_multiplier/source/decay_check.py",
      "bytes": 2644,
      "sha256": "63bae6462c8c0ff5e7cbe9586d28f65393a13f8e14fff2f844a824555d397ed3"
    }
  ],
  "native_signed_terminal": {
    "fresh_session": true,
    "state": "terminal",
    "exit_code": 0,
    "model": "gpt-6-astra",
    "problem_id": "relay001/continuation_016_signed_transform",
    "finished_at_utc": "2026-09-10T14:20:42.2180827Z",
    "started_at_utc": "2026-09-10T13:46:41.3539516Z",
    "effort": "ultra"
  },
  "native_signed_status_sha256": "1bc770168c62b28422ef0d3216d0fde56f6e0914df3a53df4a8de3b709d3c14a",
  "root_outer_terminal": {
    "outer": 20750,
    "tool": "677892",
    "exit_code": 0,
    "source": "Parent actual terminal confirmation"
  },
  "previous_spec_sha256": "2d26ed6362a54e3919e8c702787fe854b044343d5c50a6c6b25a39a81291e581",
  "previous_full_appendices_preserved": [
    {
      "path": "continuation_016/complete_actual_source_candidate/SOURCE_BYTES.json",
      "sha256": "7fb8cf1e0468ab71fbf62722d0065d98f9c7b3681f376bfe478d426243996555"
    },
    {
      "path": "continuation_016/complete_actual_source_candidate/decode_sources.py",
      "sha256": "c8b249a597d928d387269617a8d60a85d8380accc11729a678fad6f50b31a72b"
    },
    {
      "path": "continuation_016/complete_actual_source_candidate/COMPUTATIONAL_GROUNDING.md",
      "sha256": "f76f9ba55d532e42c1022185a4a9a9b1d3faf22702ff329382751f3d42bb776f"
    },
    {
      "path": "continuation_016/complete_actual_source_candidate/dependencies/TAIL_COMPLETE_PROOF.md",
      "sha256": "91eb0a7bfcba2dd572de9c2e4db2bbaec54dda6b9ffd18db762c7f29f7ecf461"
    },
    {
      "path": "continuation_016/complete_actual_source_candidate/dependencies/TAIL_COMPLETE_METHOD.md",
      "sha256": "fda690979723ab9315bb43b229979550c7d28ad18c672a6f04d0a21f7848adfa"
    },
    {
      "path": "continuation_016/complete_actual_source_candidate/ACTUAL_SOURCE_COMPLETE_PROOF.md",
      "sha256": "c213a94074a8c093dc21e8229d01bb2daa114e74a19a9b88906651c4f26c3a50"
    },
    {
      "path": "continuation_016/complete_actual_source_candidate/ACTUAL_SOURCE_COMPLETE_METHOD.md",
      "sha256": "0976bca93d69c7d36cf1a8c593b22ee5ea5143548e0150af95ea76085696201e"
    },
    {
      "path": "continuation_016/complete_actual_source_candidate/dependencies/GENERIC_COUPLED_COMPLETE_PROOF.md",
      "sha256": "4ec547ece586acdea47deccafe3b60599b8668f4eb35208b5780f0ac1f9b2232"
    },
    {
      "path": "continuation_016/complete_actual_source_candidate/dependencies/M02_COMPLETE_PROOF.md",
      "sha256": "03b9a01eaf1ee0f3d65c785cb70e3f734e37a461715c706847ff32fceeb262fd"
    },
    {
      "path": "continuation_016/complete_actual_source_candidate/evidence/block_02_certificate.json",
      "sha256": "7dfe6350e70cb77a6b6d0450755a66b6291be9cba954c2651d1c0f53f1445472"
    },
    {
      "path": "continuation_016/complete_actual_source_candidate/evidence/algebra_checks.json",
      "sha256": "e7546be7d5ab71d67016006ddad14d7784decc3dfa21b2874e9a3ae03eded108"
    },
    {
      "path": "continuation_016/complete_actual_source_candidate/evidence/ANGULAR_EXACT_OBSERVATION.json",
      "sha256": "5094b856f9e0f3547d1ac96f1598656d20303b1381fbdebfaa9e0a0eed50e501"
    },
    {
      "path": "continuation_016/complete_actual_source_candidate/ACTUAL_SOURCE_RESULT.md",
      "sha256": "751b02685b7681322b44d136a35ade9a48ae52935db5f1aea17f540a687f1750"
    },
    {
      "path": "continuation_016/complete_actual_source_candidate/ACTUAL_SOURCE_SCOPE.md",
      "sha256": "cb5782c853295d17887a0a4de1279afe9b32d2961e6cc2ee883a52ba257af878"
    },
    {
      "path": "continuation_016/complete_actual_source_candidate/SOURCE_BINDINGS.json",
      "sha256": "9e3c586d77bd46a321ba39efd2b3778d4dc205df0559679ed2dcfdcaa9d2f34a"
    }
  ],
  "source_adaptations": [
    {
      "name": "quadratic_base.py",
      "change": "Exactly one lane-name replacement; no mathematical or arithmetic changes.",
      "original_sha256": "356bdb22c5fe642296754a433d07d9f3fd53338b4316cf41446a7fecad4eb853",
      "adapted_sha256": "3fca0829018ee351e4a3636bea9e76d3194be02d445f0a49f55a66135082342a"
    },
    {
      "name": "matched_source.py",
      "change": "Exactly one lane-name replacement; no mathematical or arithmetic changes.",
      "original_sha256": "21e0ffa74e38bb83b52cd2bb703f5f778f1352553dd978e5574a7af69783c52e",
      "adapted_sha256": "331e9ac8b35348929201ddbf823c6679b8d93bd995e4697b9b9d989c03adcf64"
    },
    {
      "name": "certify_blocks.py",
      "change": "Exactly one lane-name replacement; no mathematical or arithmetic changes.",
      "original_sha256": "417fee98d818877f0c29f28317ec2c8a7371141d87c72cf4ff8c592fd870a5b1",
      "adapted_sha256": "1e610f184a32b7c0f21cd182fd8f328497c191baa6f9c24cc68e56e9b208ee35"
    },
    {
      "name": "algebra_checks.py",
      "change": "Exactly one lane-name replacement; no mathematical or arithmetic changes.",
      "original_sha256": "1bf4432a8264617248d49d5648e0f428e24ea513df7ff676d5cdf55aafbdb354",
      "adapted_sha256": "b0129564e53a026c9da234cdd8a708203b23ddfc63f06c602ed4dd264a143510"
    }
  ],
  "current_actual_vs_signed_all_M02_values_except_source_sha256_equal": true,
  "root_full_signed_read_tools": [
    "22e771",
    "0e8b81",
    "aecd7d",
    "db80a3"
  ],
  "preparer_full_reads": [
    "1f8584",
    "eb7245",
    "caecf6",
    "09def9",
    "431c42",
    "f4e7d8",
    "068dfe",
    "f457b8",
    "60e429"
  ],
  "upstream_reference_mapping": {
    "ACTUAL_SOURCE_PROOF.md": "ACTUAL_SOURCE_COMPLETE_PROOF.md",
    "ACTUAL_SOURCE_METHOD.md": "ACTUAL_SOURCE_COMPLETE_METHOD.md",
    "TAIL_PROOF.md": "dependencies/TAIL_COMPLETE_PROOF.md",
    "M02_COMPLETE_PROOF.md": "dependencies/GENERIC_COUPLED_COMPLETE_PROOF.md"
  },
  "full_byte_bundle_executable_sources": 13,
  "full_byte_bundle_documentary_inputs": 3,
  "large_Decimal_diagnostics": "Explicit nonpremises, original full files separately preserved/exported; not truncated into proof premises.",
  "submitted": false,
  "public_written": false,
  "original_goal_completed": false
}

```


# Fresh complete verification boundary

Fresh COMPLETE independent verification of this single combined mathematical candidate. Preserve the full original fixed k,d coefficient-one obstacle statement. Independently check the original three NEW author repairs S1/S2/S3, ALL tail six statements and complete proofs/METHOD, ALL actual-source eight statements/full proofs/METHOD, ALL signed-transform seven statements/full proofs/METHOD, and the COMPLETE new root multiplier note Sections1--7 as AUTHOR mathematics. Do not limit the audit to the newly added transform, a code hash or previously unchallenged statements. No previous verifier verdict, partial successful audit, helper reconstruction, root crosscheck or agreed result is a premise. Do not reduce a conclusion to a hypothesis or silently weaken it to obtain acceptance.

FIRST recover the full physical source bytes using FULL_REPRODUCTION_BYTES_V3.json and decode_reproduction_v3.py. All13 executable files and3 read-only documentary inputs must pass exact size/hash checks. All computations run only in their NEW decoded hierarchy, never in an original/output directory. Preserve exact source hashes and report metadata differences honestly. The complete older bundle/decoder remains supplied for provenance, but V3 gives the normative combined hierarchy and is sufficient; do not redundantly decode over the same root.

Retain the OLD COMPLETE mathematical fresh scope printed below as audit requirements, with the preceding V3 instruction superseding only its old four-source decoder choice. All original full appendices remain intact. The new grounding maps signed's M02_COMPLETE_PROOF reference to the full23238-byte generic proof, while the separate19886-byte originalm0 proof is also complete. All used finite M02 inequalities are bound to the actual unchanged code and complete raw output for their respective lanes, whose only adaptation is an explicitly proved exact lane-name replacement. Low y divisors are supported both by the new elementary all-degree proof and the full signed radial head interval report; neither determinant nonzero nor numerical exit stands in for those distinct facts.

Audit NEW_AUTHOR_CLARIFICATIONS in full. Prove the Cartesian Y_l=(omega_x+i omega_y)P_l'(omega_z) polynomial C^m bound, its Legendre integral/derivative identities and global pole behavior. Verify that signed Lemma1's relative d_n/(L_nD_n) estimate uses the STRONG full actual-source equation22, D_a/U_a=(2beta^2/(a n))(1+O(1/n)), with an eventual lower bound and uniform rising-factorial summation; its weaker local O(1/n) display alone is insufficient.

For signed Lemma0 inspect the complete actual forced reconstruction, all low degrees and explicit128-row y_a interval proof, all unsampled tails, and factorial radial continuation to every compact positive-radius annulus. Prove the high-degree real/imaginary and D/T estimates using the full supplied dependencies, not finite fits. For Lemma1 derive the exact rotated polynomial coefficient identity(10), low Taylor coefficients fed by all higher Legendre degrees, whole unbounded-s sum and all error orders including relative D and factorial-cubed V,T bounds. For Lemma2 verify coefficient-star after rotation, both conjugate products, the even/odd sector and every finite convolution endpoint and phase.

For signed Lemma3 prove the full triangular functional calculus, exact spectral node indices, barycentric bound(18), absolute entire extension, type upper bound(19) and agreement with the original spectral action on actual factorial inputs. Do not replace the multiplier by dilation; check its exact w² counterexample. For Lemma4 prove the full actual mismatch identification, precisely degree126 finite polynomial, necessary QTAIL growth bound with exact sqrt(2ab), equality of exponential type with limsup |n!k_n|^(1/n), and equivalence to the stated Borel singularity test with the required single-valued holomorphy and Laurent-domain logic. No actual singularity is asserted.

For signed Theorem5 justify every infinite reindexing before cancellation, all low m/q/n cases, exact lower j limit, uniform bound(28), all infinite overflow and its cubic-factorial(27), and the precise equivalence for POSITIVE EXPONENTIAL TYPE only. The overflow remains part of any positive-QTAIL obligation and cannot be discarded to claim that condition. For Proposition6 verify the -Lambda sign relative to prior top-shell convention, the exact derivative-ratio expansions(30)--(33), outer constant cancellation, full-j bound(34) uniform in q>=n/2, complete internal Legendre shells and matching radii, and the claimed quantifiers. The eventual negative matched amplitudes do NOT give the remaining alternating-sum lower bound. Check the all-inverse-powers coefficient perturbation counterexample and complete METHOD limitations, including the retained small-cutoff sign failure, without treating Decimal diagnostics as exact infinite premises.

For the new root multiplier note independently prove ALL Sections1--7. Check the finite bidiagonal/Newton formula, sharp divided-difference constant, same E_sigma norm bound, difference from coefficient-supremum continuity, density and extension uniqueness, full spectral quotient/phase identification, and the product estimates. In Section7 prove E_sigma->E_(alpha sigma), the inverse-side bound for an unbounded reciprocal multiplier without misapplying the bounded-sequence theorem, finite head projection, composition/density and exact positive finite type after subtracting a polynomial. Finite low q zeros are allowed only as stated; high-degree two-sided comparison is a conditional theorem, not an assumption hiding the actual mismatch problem. Exact type of an individual image says nothing about a difference of equal-type functions or any particular complex ray. Every application to actual Q must justify all its internal premises here.

Reproduce the four signed exact computations unchanged: M02, radial_head_check, transform_checks and reduction_checks, comparing their COMPLETE original raw outputs and all source/module hashes, not selected values. Reproduce both unchanged root Fraction scripts in the documentary tree supplied by V3. For root exact_output absolute source path strings alone necessarily differ in the isolated tree; compare and report all mathematical values, lengths and hashes separately and never edit the original output. The root decay output supplements later Section7 and does not overwrite the older diagnostic scope. Root receipt records true prior arithmetic only, not a mathematical verdict.

All original raw certificates are fully supplied; large Decimal diagnostic arrays remain complete separate native export materials and explicit nonpremises. Audit the general proofs using the complete exact-source input, not a rounded finite surrogate or an absent old proof. If any new gap remains, state it precisely and retain the entire wrong/revision history. No local PASS, process completion, root agreement, bibliography or finite jet is the original Goal. Effective backend identity remains UNVERIFIED despite requested GPT-6 Astra/ultra; no new Lean claim.

# Retained complete prior002 audit scope

Fresh COMPLETE independent audit of the combined exact M97 statement and entire submitted proof. Audit the NEW AUTHOR_BRIDGE_REPAIR in full, then ALL six tail statements/full proof/full METHOD, ALL eight actual-source statements/full proof/full METHOD, and every internally used mathematical dependency. In particular the exact tail entire order1/3/type theorem IS in scope, as are the actual QTAIL identification and order-at-most1/2 consequence. Do not issue a hash-only verdict or import any previous PASS, wrong verdict's partial findings, helper reconstruction or absence of another prior gap as a premise. The originals and failed records are preserved outside the candidate; the repair expressly identifies itself as new author work, not a claim that the omitted steps were already present. Independently audit every statement again.

The complete generic and older m0 proofs are included intact. Their required m0/first-field/scalar/analytic arguments must be checked; unrelated M13/M24/M35 blocks, changed incidences and higher jets are neither premises nor newly asserted endpoints. COMPUTATIONAL_GROUNDING explicitly rebinds all needed finite root/head/tail inequalities to the CURRENT full source and actual raw M02 output. Check its exact code diffs and mapping; do not silently interpret an old filename/hash as the current byte identity.

FIRST inspect the explicit new bridges. S1 must derive the second Taylor trace from U0+eps W+eps^2 V/2 and r+eps H+eps^2 K/2, including the factor2, radial-before-wall restriction, real H and pole extension, and actual m=1 Fourier projection. S3 must prove y_l(a)!=0 for EVERY l>=2 by the complete y2/y3 seed and all-degree induction, separately prove the nonzero scalar Dirichlet determinant, and avoid assuming that the latter establishes the former. S2 must identify sigma_l=alpha_l^sc+i s_l as an actual outgoing coefficient, write BOTH original scalar equations, derive the quotient, prove resonant l1 flux compatibility, and prove full smooth outgoing trace rapidity iff actual QTAIL with every weight. Audit the spherical-harmonic normalization, factorial source bounds, scalar necessity/sufficiency scope, radial convergence, and Sommerfeld dominated summation. Do not promote scalar projected sufficiency to the full second jet or a nonlinear family. Distinguish the scalar sigma_l from the later positive radial sigma_l and alpha_l^sc from a/b.

Audit ALL tail claims independently: infinite M02 recurrence/head inverse and couplings, complete radial large-degree bounds and uniform derivative remainders, sharp nonzero leading coefficients for all degrees, full cubic-factorial radiation remainder, exact order1/3 and type3[b^4/(4r)]^(1/3), including its claimed positive-axis saddle lower bound on z=iR and noncancellation, exact DtN commutator and g provenance, entire convergence, every rapid weight in the QTAIL mismatch implication, and exact necessary type bound sqrt(2ab). Check the complete tail METHOD annihilation and opposite-direction indicator counterexamples. Finite arithmetic or asymptotic fitting does not prove any unsampled tail, type lower bound or actual mismatch lower bound.

FIRST recover physical executable source bytes from the COMPLETE SOURCE_BYTES.json bundle using the full strict decode_sources.py. Its canonical base64 preserves all original LF/CRLF and source hashes. Decode by binary exclusive creation to a NEW verifier-owned root with results/relay001/continuation_016_actual_source and logs/relay001/continuation_016_actual_source. Do not overwrite frozen sources/outputs or previous attempts. The current certify_blocks.py must be exactly 8670 bytes, SHA417fee98d818877f0c29f28317ec2c8a7371141d87c72cf4ff8c592fd870a5b1; its raw M02 output is the complete supplied125460-byte certificate SHA7dfe6350e70cb77a6b6d0450755a66b6291be9cba954c2651d1c0f53f1445472. Never edit its embedded source hash to fit a normalized-source run. Using the existing installed interpreter only, run unchanged certify_blocks.py with argument02, and compare EVERY exact arithmetic and source-hash field, as well as full raw bytes on matching interpreter/serialization. Report genuine metadata differences separately. The preceding M96 newline problem is not a mathematical premise and does not justify skipping the new full audit.

The bundle also contains every byte of matched_source.py, quadratic_base.py and algebra_checks.py. Reproduce matched_source.exact_checks() through import without invoking its Decimal main, then run unchanged algebra_checks.py in the same fresh hierarchy. Compare the full actual angular subobject (880 rational test cases and signed examples) and complete raw algebra_checks.json. The angular subobject is explicitly a derivative of the original N452 diagnostic JSON, not the complete diagnostic file. Exact finite algebra tests supplement the complete general proofs; they do not prove all indices or the infinite source. No large Decimal run is needed for acceptance. N100/N450/N452 numerical reports and the old matched_source version remain nonpremise native export material. Keep their input accuracy/cutoff limitations and never use quadratic_base's root-specialized j1=0 routine at interior r to certify the volume identity.

Independently check current Lemma0's actual forcing and both-wall reconstruction, low degrees0/1, poles, recurrence equivalence at infinity, exact roots/head inverse, every unsampled analytic bound and both finite/infinite couplings. Audit outgoing smooth convergence on the entire shell, all O(l^-2) constants and radial derivative remainders, real/imaginary rotations and signs, positivity of U_l/V_l in every sufficiently large degree, their adjacent ratios and the two-radius relative errors. All O constants must be uniform in the stated domains, not inferred from finite fits.

For Lemma1 audit the weighted derivative orthogonality, Gaunt normalization, coefficient prefactors, parity/degree support, signed lower kernel, exact top ratio and all edge indices. Ground external formulas in the actual primary DLMF statements if used; the derivative-kernel proof must be complete locally. For Lemmas2--3 independently check both exact real/imaginary commutator identities, outgoing DtN forcing and Wronskian signs, radial-before-wall restriction, the entire parity tails, the exponentially small inner radiation terms versus outer diagonal radiation, every error order and especially the uniform O(1) shifted outer formula(24).

For Lemma4 derive BOTH conjugate cross terms and the full odd-degree phase factor; justify the exact two-index shift bijection with m>=2,n>=0, all small indices, every shell s>=0, signed K and absolute convergence before regrouping. The exact formula(27) must retain all lower Legendre degrees, not just the top monomial convolution. For Lemma5 derive the m=0/m=2 product PDE and complete forcing(29), polar factors, W=0 and W_r=A_r g on both walls, the scalar ground-state/nonzero determinant and the explicit homogeneous z_l endpoint values, and all signs/measures in the Green identity. Check the actual shell extension and factorial differentiations. The endpoint-sign-changing z_l is NOT a positivity argument.

For Lemma6 audit the exact top-weight ratio and the uniform local unsigned m~(b^2*l/4)^(1/3) scale; this is not an alternating complex saddle theorem. For Theorem7 verify the two conjugate contributions after the exact shift, the cancellation of the constant outer term, the first surviving1/m coefficient at both radii, Q_m*Q_n/Q_l=alpha^2*(1+O(1/m+1/n)), the exact Lambda=2*(b/A_b-b^4/(a^3*A_a))>0, uniform O(m^-2+n^-1) and its relative O(l^-1/3) on every fixed delta/C window. Audit quantifiers m,n->infinity,m/n->0 and actual positivity of each top-shell summand. No lower bound for the alternating sum follows from this positivity. Check the exact counterexample sum(-1)^m*(m^3+x)*x^m/(m!)^3=0 for every x>0 and the lower-shell sign counterexample, including convergence and scope.

Reconstruct the actual second-order scalar coefficient s_l, its real/imaginary-coefficient interpretation and rapid trace norm from the explicit NEW AUTHOR_BRIDGE_REPAIR and check all supporting full proofs. Audit (40) as a NECESSARY full weighted bound for the actual dgamma_l if quadratic QTAIL holds; do not replace it by a finite list or single-summand estimate. Neither a lower bound on the complete signed sums nor positive QTAIL has been established here. Fixed-I3 fourth-order QTAIL4 is a distinct unresolved condition and is not declared equivalent. No auxiliary summand result, finite jet, small residual, source code exit, mathematical consensus or source check solves the original coefficient-one full-class problem. Configured fresh roles gpt-6-astra/ultra; effective backend identity UNVERIFIED; no new Lean claim. Preserve exact errors/gaps if present and audit the complete current statements rather than issuing a hash-only check.
