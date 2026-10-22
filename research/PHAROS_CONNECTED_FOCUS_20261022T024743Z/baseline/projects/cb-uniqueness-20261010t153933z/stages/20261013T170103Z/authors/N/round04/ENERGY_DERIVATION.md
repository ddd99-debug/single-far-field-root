# The original-direction cross energy and a full positive-inverse test

Stage11 N04. Execution backend PHAROS. AUTHOR_UNVERIFIED.
No fact_submit is authorized or made. One continuing source-energy
derivation, with internal algebraic steps rather than separate facts.
Classification: exact source identities and a tested missing estimate;
no original-pair exclusion or general uniqueness claim.

## 1. Fixed state, spaces, and accepted scopes

Fix the original k>0, original unit direction d, and coefficient-one
p(x)=exp(ikd.x). Keep the original strictly nested smooth CB obstacles
closure(D_-) compactly contained in D_+, their complete walls Gamma_±,
their connected own exteriors, and every shell component of
Omega=D_+\closure(D_-). Material normals are nu_±; the shell normal n
is -nu_- and nu_+ on its respective walls. Let

    E_Omega={e in H¹_0(Omega;C):(Delta+k²)e=0},
    q_e=partial_nu- e,   r_e=partial_nu+ e,
    v_e=S_-^+q_e,        psi_e=S_+^+r_e,
    D_d=grad-ikd,        t=d.x.

The outgoing kernels are exp(ik|x-y|)/(4pi|x-y|). Every e is smooth
up to the full walls and all eigenspace multiplicities are included.
The full Green representation is reproduced here, without treating
the unverified N03 or Main11/Main12 notes as predecessors:

    L(1_Omega e)=q_e delta_Gamma_--r_e delta_Gamma_+,
    1_Omega e=S_+^+r_e-S_-^+q_e,    L=Delta+k².             (1.1)

The second equality holds because both sides have the first displayed
source and their difference is an entire outgoing homogeneous field.
The layer/jump/uniqueness/regularity inputs are exactly accepted fact
2abf707933a28273, proof §1 and analytic addenda A–B. In particular

    psi_e=e+v_e in Omega,   psi_e=v_e in D_- .              (1.2)

Both complete source densities always come from this SAME e. The
physical endpoint of a matching original pair is the additional
condition psi_e=p throughout the WHOLE D_+; the outer boundary
equation alone is insufficient at a real-frequency resonance.

The coordinate commutator below is already contained in accepted fact
4cd51a75ed22d09d, part 1 and proof §2, even for rough bounded filled
domains. Its full variational Dirichlet spectral framework, part 1 and
proof §0, is used later on the smooth D_+. No external source is newly
imported. Everything new in this manuscript is proved inside it.

All volume inner products in this manuscript are linear first,
(a,b)=integral a conjugate(b), with the Euclidean component sum for
vectors. This is stated explicitly because 4cd uses the opposite
notation for its scalar inner product.

## 2. Mean momentum of the entire complex eigenspace

If e,f belong to E_Omega, multiplication by x_l preserves the zero
Dirichlet domain and

    L(x_l e)=2 partial_l e.

Green for x_l e and conjugate(f) has zero traces on both complete
walls. Hence

    2 integral_Omega conjugate(f) partial_l e
       =integral_Omega conjugate(f)L(x_l e)=0.             (2.1)

Taking f=e proves all three components of
integral conjugate(e)grad e=0, including their imaginary parts.
No real-eigenfunction, simple-eigenvalue or pointwise zero-current
assumption was used. The Dirichlet energy identity then gives

    A_e:=||D_d e||²_Omega
       =||grad e||²+k²||e||²
                         -2k Im integral conjugate(e)partial_d e
       =2k²||e||².                                       (2.2)

For later comparison the current J_e=Im(conjugate(e)grad e) is
divergence-free, with zero trace on both walls. Therefore for every
real smooth w=w(t), an antiderivative W'(t)=w(t) gives

    integral_Omega w(t) J_e.d
       =integral_Omega J_e.grad W(t)=0.                   (2.3)

This is an integrated statement on the entire shell, not a pointwise
claim. It preserves complex phase currents and every multiplicity.

## 3. The complete unweighted energy and its first volume expression

The zero extension of e into D_- is H¹(D_+), because its inner trace
vanishes. Formula (1.2) consequently gives the exact expansion

    ||D_d psi_e||²_D+
        =2k²||e||²_Omega+||D_d v_e||²_D+ +2 Re I_e,
    I_e=integral_Omega D_d e dot conjugate(D_d v_e).        (3.1)

The v_e norm includes its ENTIRE inner-material contribution. For
readability write e,q,r,v,psi for this same state in the rest of the
manuscript. Since Lv=0 in Omega, integration by parts using e=0 on
both walls gives the full volume expression

    I_e=2k² integral_Omega e conjugate(v)
                  -2ik integral_Omega e partial_d conjugate(v).   (3.2)

Before the final integration, all four terms are
integral[grad e.grad conjugate(v)+k²e conjugate(v)
         +ik partial_d e conjugate(v)-ik e partial_d conjugate(v)].
The first term becomes k² integral e conjugate(v), and integrating
the third gives another -ik integral e partial_d conjugate(v).
There is no missing wall term because it contains e, whose full
trace is zero.

This expression already uses the actual inner source, not a trial v:

 I_e=integral_Gamma- conjugate(q(y)) integral_Omega e(x)
   [2k² conjugate(Phi^+(x-y))
                    -2ik partial_(d,x)conjugate(Phi^+(x-y))] dx dS_y.

For smooth q the local kernel singularities are integrable in this
formula; e also has zero trace. No angular truncation or free phase
of q has been inserted.

## 4. Both original walls, every normal and tangential derivative

Apply Green's second identity to e and respectively
t conjugate(v) and x.grad conjugate(v). The product rules are

    L(t conjugate(v))=2 partial_d conjugate(v),
    L(x.grad conjugate(v))=-2k² conjugate(v).

With b_e=partial_n e on the whole shell boundary and e=0 there,

    2 integral e partial_d conjugate(v)
         =-integral_boundary(Omega) t b_e conjugate(v),
    2k² integral e conjugate(v)
         = integral_boundary(Omega) b_e x.grad conjugate(v).

Substitution in (3.2) yields the full two-wall identity

    I_e=integral_Gamma+ r x.dot conjugate(D_d v)
                   -integral_Gamma- q x.dot conjugate(D_d v)|shell.
                                                                  (4.1)

This is a bounded-domain dilation test, with the origin fixed; no
translation, radial cutoff or far-cutoff limit is performed.

Here is its explicit trace/source form. Set

    s_j=v|Gamma_j,
    a_+=partial_nu+ v|Gamma_+,
    a_-^out=partial_nu- v|shell,
    a_-^in=partial_nu- v|D_-,
    x_T,j=x-(x.nu_j)nu_j,   d_T,j=d-(d.nu_j)nu_j.

The source equations specify every one of these quantities:

    s_-=Lambda_-q,      s_+(x)=integral_Gamma- Phi^+(x-y)q(y)dS_y,
    a_+(x)=integral_Gamma- partial_nu+(x)Phi^+(x-y)q(y)dS_y,
    a_-^out=N_-^+Lambda_-q,      a_-^out-a_-^in=-q.         (4.2)

The material derivative a_-^in is the derivative of THIS layer, not
a single-valued interior Dirichlet-to-Neumann map at resonance. If
a_-^av=(a_-^out+a_-^in)/2, its two derivatives are
a_-^out=a_-^av-q/2 and a_-^in=a_-^av+q/2. This records the entire
jump even when a real boundary layer has a kernel.

In (4.1) the complete outer integrand, before multiplication by r, is

    (x.nu_+)[conjugate(a_+)+ik(d.nu_+)conjugate(s_+)]
       +x_T,+.dot[grad_Gamma+ conjugate(s_+)
                                      +ik d_T,+ conjugate(s_+)].
                                                                  (4.3)

The complete inner integrand, before multiplication by -q, is

    (x.nu_-)[conjugate(a_-^av)-conjugate(q)/2
                                      +ik(d.nu_-)conjugate(s_-)]
       +x_T,-.dot[grad_Gamma- conjugate(s_-)
                                      +ik d_T,- conjugate(s_-)].
                                                                  (4.4)

All tangential derivatives are present. In particular replacing the
shell derivative by the material derivative would lose the FULL q
jump, not a small error. No division at zeros of q or r is used.

Since psi is smooth throughout D_+, (1.2) gives on the original walls

    D_d v|Gamma+=D_d psi-r nu_+,
    D_d v|Gamma-,shell=D_d psi-q nu_- .                   (4.5)

Consequently

 I_e=integral_Gamma+ r x.dot conjugate(D_d psi)
       -integral_Gamma- q x.dot conjugate(D_d psi)-R_e,
 R_e=integral_Gamma+ (x.nu_+)|r|²
                          -integral_Gamma- (x.nu_-)|q|².          (4.6)

Green with x.grad conjugate(e) gives R_e=2k²||e||². Indeed
L(x.grad conjugate(e))=-2k² conjugate(e), and on the full Dirichlet
boundary grad e=n b_e, so its boundary term is precisely R_e.
This proves the entire Rellich identity, not a sign assumption on
either wall separately. Every component is included.

At the physical endpoint psi=p on all D_+, D_d psi=0. Thus

    I_e=-2k²||e||²=-A_e.                                  (4.7)

Also D_d v=-D_d e in Omega and D_d v=0 in D_-, so
||D_d v||²_D+=A_e. Substitution in (3.1) gives A_e+A_e-2A_e=0.
The attempted unweighted sign is therefore exactly the complete
Rellich return, not an independent estimate from the second wall.

## 5. The inner material and the full source energy are not omitted

For clarity, one may evaluate the v norm in (3.1) without using
psi=p. Write J_v=Im(conjugate(v)grad v). Green separately on D_- and
Omega, then add, to obtain

 ||D_d v||²_D+
   =2k²||v||²_D+ -2k integral_D+ J_v.d
       +Re integral_Gamma+ conjugate(s_+)a_+
       +Re integral_Gamma- conjugate(s_-)q.                (5.1)

The last term is the jump a_-^in-a_-^out=q. Prior to adding, the
material piece is

 ||D_d v||²_D-
   =2k²||v||²_D- -2k integral_D- J_v.d
                     +Re integral_Gamma- conjugate(s_-)a_-^in,

and the shell piece has the same two volume terms over Omega with
boundary terms +Re integral_Gamma+ conjugate(s_+)a_+ and
-Re integral_Gamma- conjugate(s_-)a_-^out. This exhibits every
material and shell contribution before their combination.

At the physical endpoint v=p in D_-, the material's covariant norm
is zero, but its two volume terms are EACH nonzero:
2k²|D_-| and -2k²|D_-|. Its real boundary term vanishes because
partial_nu p=ik(d.nu)p. Dropping the material from the start would
not justify this cancellation in a candidate estimate.

The current is itself sourced across the inner wall:

    div J_v=-Im(conjugate(s_-)q) delta_Gamma_- in D_+.

For any real antiderivative W'(t)=w(t), the exact bounded source
balance is

 integral_D+ w J_v.d
   =integral_Gamma+ W Im(conjugate(s_+)a_+)
                    +integral_Gamma- W Im(conjugate(s_-)q).        (5.2)

Thus the volume current in (5.1) is not freely set to zero; its full
wall sources determine it. Formula (5.2) follows from div(WJ_v),
with its inner delta source retained.

## 6. Nonconstant weights: the exact remainder and the overlap

The initial alternative test was a finite positive weight along the
same original d. It is recorded here to make the comparison complete,
not to claim a new exponential-multiplier mechanism. The older global
finding 5d5851c1078410fd (A33 §§2–5) already evaluated longitudinal
exponential stresses with full exterior compensation. Its formulas are
not used as proof premises here and no far-limit argument is repeated.

For any smooth real w near closure(D_+), put

    I_w=integral_Omega w D_d e.dot conjugate(D_d v),
    Z_v=x.dot(grad+ikd)conjugate(v).

Integration off e gives

 I_w=integral_Omega e[2k²w conjugate(v)
       -2ik w partial_d conjugate(v)
                       -grad w.dot(grad+ikd)conjugate(v)].         (6.1)

Since LZ_v=-2k² conjugate(v)+2ik partial_d conjugate(v), the full
product rule and Green give

 I_w=integral_Gamma+ w r Z_v-integral_Gamma- w q Z_v|shell
                                      +R_w(e,v),
 R_w(e,v)=integral_Omega e[(Delta w)Z_v+2grad w.grad Z_v
                       -grad w.dot(grad+ikd)conjugate(v)].         (6.2)

This is an explicit volume term, not a remainder named to have a
chosen sign. It contains the full first and second derivatives of the
same source layer v. On each original wall Z_v decomposes exactly as
(4.3)–(4.4); the weight does not remove either conormal jump.

For w(t)=exp(2tau t), with any finite real tau, (2.3) and integration
of the ordinary weighted Dirichlet energy give

    A_w:=integral_Omega w|D_d e|²
        =2(k²+tau²) integral_Omega w|e|²,
    R_w=integral_Omega e w[4tau² Z_v+4tau partial_d Z_v
                                  -2tau d.dot(grad+ikd)bar v].    (6.3)

The complete weighted source norm is

 integral_D+ w|D_d v|²
   =2k² integral_D+ w|v|² +(1/2)integral_D+ (Delta w)|v|²
       -2k integral_D+ w J_v.d
       +Re integral_Gamma+ w conjugate(s_+)a_+
       -(1/2)integral_Gamma+ (partial_nu+ w)|s_+|²
       +Re integral_Gamma- w conjugate(s_-)q.              (6.4)

To check the normal-weight term, integrate
-Re integral grad w.conjugate(v)grad v
=-(1/2)integral grad w.grad|v|². The two inner-wall contributions
cancel because v and w have common traces there; the complete source
jump term remains separately in (6.4). This proves its sign and scope.

At psi=p, all terms in (6.2) remain: D_d v=-D_d e on Omega, so
R_w(e,v)=-R_w(e,e), and the weighted wall Rellich identity is

    integral_Gamma+ w(x.nu_+)|r|²
        -integral_Gamma- w(x.nu_-)|q|²=A_w-R_w(e,e).

Hence I_w=-A_w, while the FULL weighted v norm is A_w. The positive
quantity in (6.3) cancels exactly. The nonconstant weight supplies
additional explicit derivatives and wall terms, but no opposite
physical inequality. This motivates the genuinely nonlocal test next.

## 7. Different pairing: a positive inverse on the whole D_+

Fix any mu>0 as a mathematical parameter; neither k nor d is changed.
Let A_+=-Delta with zero Dirichlet condition on the whole smooth D_+,
and let

    R_mu=(A_++mu²)^(-1)

act componentwise on L²(D_+;C³). This is a positive bounded
self-adjoint inverse. It is not an inverse at the real Helmholtz
frequency. Fact 4cd51a75ed22d09d, part 1 and proof §0, supplies the
variational construction and complete Dirichlet eigenbasis for any
bounded open domain; its specialization to this smooth D_+ includes
every eigenvalue equal to k².

Define inside the ENTIRE D_+

    E=1_Omega e,   f=D_d E,   B_mu=R_mu f,
    zeta_mu=-div B_mu+ik d.dot B_mu,
    c_mu=k²+mu²,
    Q_mu(h)=(D_d h,R_mu D_d h)_D+,
    K_mu=(D_d v,B_mu)_D+.

Here E is the zero extension only into D_-, with zero trace at Gamma_+.
It is in H¹_0(D_+), and f is an L² vector equal to D_d e on Omega and
zero in D_-. The positive inverse B_mu generally does NOT vanish in
D_-. Keeping its response there is part of this test.

The complete new norm expansion is

    Q_mu(psi)=Q_mu(E)+Q_mu(v)+2 Re K_mu.                  (7.1)

For nonzero e, Q_mu(E)>0, since ||f||²=2k²||e||²>0 and R_mu is
strictly positive on every nonzero vector. This definition by itself
is not the desired estimate. The next subsection evaluates the actual
source term K_mu instead of assuming its sign.

### 7.1 Full Green expression with normal and tangential sources

The vector test satisfies

    L B_mu=c_mu B_mu-f,   B_mu|Gamma_+=0.

On the full D_+, distributionally,

    L v=-q delta_Gamma_-,
    L(D_d v)=-D_d(q delta_Gamma_-).                       (7.2)

For the weak Green pairing with B_mu, define

    V_mu(v)=integral_Gamma+ D_d v.dot partial_nu+ conjugate(B_mu),
    Q_mu^wall=integral_Gamma- q conjugate(zeta_mu).

The superscript distinguishes Q_mu^wall, which can be complex, from
the positive quadratic Q_mu(h). Integration of
L(D_d v).conjugate(B_mu)-D_d v.dot L conjugate(B_mu), using the zero
outer trace of B_mu, gives

    c_mu K_mu=conjugate(I_e)+V_mu(v)-Q_mu^wall.            (7.3)

The sign can be checked before rearrangement: the left side of that
Green identity is -Q_mu^wall-c_mu K_mu+conjugate(I_e), and its
outer boundary is -V_mu(v). This proves (7.3) with every term retained.

All inner distributional derivatives in (7.2) are explicit. Write at
Gamma_- B_n=B_mu.nu_-, B_T=B_mu-B_n nu_-, delta=d.nu_-,
d_T=d-delta nu_- and H=div_Gamma- nu_-. Then

 zeta_mu=-partial_nu- B_n-H B_n-div_Gamma- B_T
                                 +ik(delta B_n+d_T.dot B_T),
 Q_mu^wall=integral_Gamma- q[-partial_nu- conjugate(B_n)
       -H conjugate(B_n)-div_Gamma- conjugate(B_T)
                     -ik(delta conjugate(B_n)+d_T.dot conjugate(B_T))].
                                                                  (7.4)

Equivalently, after tangential integration on the WHOLE closed wall,

 Q_mu^wall=integral_Gamma- (grad_Gamma- q-ikq d_T).dot conjugate(B_T)
       -integral_Gamma- q[partial_nu- conjugate(B_n)
                                      +(H+ik delta)conjugate(B_n)].
                                                                  (7.5)

Thus the curvature, tangential derivative of the actual q, normal
derivative of the test, and both gauge terms are all present. There
is no wall-patch endpoint term because the complete smooth wall is
closed. At Gamma_+ the test has zero value and all its tangential
derivatives of the zero trace vanish, so

    zeta_mu|Gamma_+=-nu_+.dot partial_nu+ B_mu.            (7.6)

The field D_d v in V_mu(v) still has BOTH components

    nu_+[a_+-ik(d.nu_+)s_+]
                          +grad_Gamma+ s_+-ik d_T,+ s_+.

Formula (4.2) gives their actual inner source. No independent trial
field has replaced v.

Regularity suffices for these formulas without an unproved smooth
inverse: f is piecewise smooth and in L², so B_mu is H² on the smooth
D_+ and H¹_0 there. Its traces and derivative traces on the separated
inner wall have the usual Sobolev meanings, sufficient to pair with
smooth q. Green follows by smooth approximation or by the variational
formula; it does not require differentiating a singular source as an
ordinary function. The piecewise source formulas in (7.2) keep precisely
the delta and its derivatives.

### 7.2 The full same-state boundary remainder and every spectral mode

The new scalar test is NOT homogeneous Helmholtz. In the whole D_+,

 L zeta_mu=c_mu zeta_mu-2k²E-2ik partial_d E+q delta_Gamma_-.
                                                                  (7.7)

Indeed L commutes with -div+ikd.dot, and
(-div+ikd.dot)D_d E=-Delta E+2ik partial_d E+k²E.
Since LE=q delta_Gamma_- in D_+, (7.7) follows. Thus Green cannot
annihilate the following two-wall pairing as if zeta_mu solved L=0.

Define its COMPLETE mixed source value

    R_mu^wall=integral_Gamma+ r conjugate(zeta_mu)
                                -integral_Gamma- q conjugate(zeta_mu).

Using instead Lf=D_d(q delta_Gamma_-), f|Gamma_+=r nu_+, in the
same vector Green identity with B_mu gives

    R_mu^wall=||f||²-c_mu(f,R_mu f)
             =2k²||e||²-c_mu Q_mu(E).                    (7.8)

This quantity is real, but it has not been assigned an unsupported
sign. Let {phi_l} be a complete L²-orthonormal Dirichlet eigenbasis
on the whole D_+, with eigenvalues lambda_l and all multiplicities.
For coordinate a=1,2,3 put f_(l,a)=integral_D+ f_a conjugate(phi_l).
Then exactly

 Q_mu(E)=sum_(l,a) |f_(l,a)|²/(lambda_l+mu²),
 R_mu^wall=sum_(l,a)
              [(lambda_l-k²)/(lambda_l+mu²)] |f_(l,a)|².          (7.9)

Both sums converge absolutely: the first multiplier is bounded by
mu^-2 and the second is bounded on [0,infinity). Every resonant mode
lambda_l=k² remains in Q_mu(E), even though its coefficient in the
second, different, form is zero. No uniform spectral gap, choice of
a first eigenspace, or deletion of a real-frequency mode occurs.

The positivity of R_mu does not supply positivity of the different
operator I-c_mu R_mu in (7.9). This can be checked without constructing
a physical counterpair. A nonzero e gives Rayleigh quotient k² for
its extension E in H¹_0(D_+), so lambda_1(D_+)<=k². Equality would
put E in the first eigenspace on D_+, by its spectral expansion. It
would then solve LE=0 throughout connected D_+, while vanishing on
the nonempty open D_-; interior continuation would force E=0. Hence

    lambda_1(D_+)<k²,

whereas lambda_l tends to infinity. The form of I-c_mu R_mu is
negative on phi_1 times a nonzero constant vector and positive on
phi_l times that vector for lambda_l>k². These are ONLY logical
test vectors for an asserted unconditional operator sign. They are
not substituted for the actual f=D_d E or for v, and prove no sign
either way for the physical source in (7.8).

### 7.3 Return to the original plane: what the nonlocal test did

At psi=p on the WHOLE D_+, D_d v=-f, so K_mu=-Q_mu(E) and
Q_mu(v)=Q_mu(E). This equality by itself is only the norm expansion.
The actual second-wall/source calculation is its full return through
(7.3): (4.7) gives I_e=-||f||², and (4.5),(7.6) give

    V_mu(v)=integral_Gamma+ r conjugate(zeta_mu).

Consequently the COMPLETE right side of (7.3) is

    -||f||²+R_mu^wall=-c_mu Q_mu(E),

by the independently expanded source balance (7.8)–(7.9). The original
plane therefore retains exactly the entire positive-inverse energy;
the two-wall source term pays its cancellation. The missing inequality
is not positivity of R_mu. It would have to be a further constraint
on THIS correlated V_mu(v)-Q_mu^wall, or equivalently on the actual
all-mode coefficients in (7.9), strong enough to conflict with that
computed value. No such constraint has been obtained here.

This is a different bounded nonlocal pairing from the unweighted
Rellich test and from the historical exterior exponential stress. It
uses the original d and the same complete q,r on the same geometry.
It has neither a far-cutoff limit nor a new illumination. Its complete
evaluation diagnoses the retained term; it supplies no reverse sign.

## 8. Historical relative form, exact gap, and scope

The actual C087 REQ3 statement and proof §§2–5 were read before any
positivity comparison. They assert only E⊂rad(Q|X_H), not equality
with the full radical, and their explicit resonant projection cancels
on the original e. Its historical independent-acceptance status is
not imported, and the packet is not confused with REQ4. No positivity
in this manuscript is justified by its filename or by that old form.

The three checks have precise outcomes:

* The unweighted same-state cross energy is the complete Rellich
  balance (4.6)–(4.7), with both wall jumps and the whole material norm.
* A nonconstant original-direction weight retains R_w and the sourced
  current (5.2),(6.2),(6.4). Its endpoint is the corresponding weighted
  Rellich balance. Related exponential stresses were already explored.
* The different positive-inverse pairing retains (7.4)–(7.9): a real
  two-wall mixed source value with a signed all-mode expansion. Neither
  positivity of the inverse nor deletion of resonant terms gives its
  needed opposite estimate.

For the unweighted test the missing bound is, for the same physical
source, a strictly stronger inequality than

    ||D_d v_e||²_D+ +2 Re I_e >= -2k²||e||².

The endpoint attains equality in the identities above. Requiring
strictness without a new source argument is precisely the original
unpaid assertion, not progress. For (7.1), the analogous unpaid strict
bound is Q_mu(v)+2 Re K_mu>-Q_mu(E). The full Green evaluation has
not supplied it. No Cauchy–Schwarz equality test, free trial density,
nonresonance assumption, hidden-material deletion or renamed
remainder is used to claim such a bound.

General N and general CB remain OPEN. The full source-interface
candidate is preserved separately as SOURCE_INTERFACE_COMPLETE.md;
this energy body does not use it as a newly accepted predecessor.
