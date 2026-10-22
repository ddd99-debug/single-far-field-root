# R007 C — first independent singular-history report 004

Terminal verdict: CHECKPOINT.
Finding for the reconstructed local claims below: AUDIT_FINDING_ONLY.
RH_MODE = AUDIT_RH. Problem_id: cb2d/CB2D-R001-20261016.
This is the same native C session, not a full-chain M/N2 review or a round decision.

## 1. Exact object, independence and challenge

The primary object is input/inbox/A_DEGENERATE_004/A004_SINGULAR_HISTORY_ATTACK.md,
33380 bytes, SHA256
1c4d4e8fa677ae4e8decdb038cd683f39c0deb24a92dca6572db6d340cc28633.
The complete coordinator JET_PROBE_001.md is also reconstructed. It is author work
by a different context; neither its wording nor A's acceptance is evidence.

All 109 entries in the four supplied frozen manifests were verified before their
proof bodies were read. B002 is bound to
8aced93273301cb983a9c1fe43b99ee5e7529a8e4740601ff63ef74068e229cb.
Its full bearing proof was read, independently of R1's supplied B-only first report
5212ac0afebc8c29d07b9691478529676409fb36e4458d7863d34e5ded11bc4b.
That report was read as a separate scoped review, never as a proof of A004.
The final A002 was reused after checking
113a00defc0448d26a53adb886920ccb07e11fb729041dff775f4d5c92066a21
against C's earlier full reading and reconstruction. A001's full prior reading
was hash-reused; its exact Goursat, two-arm transport and source-endpoint clauses
were reread. No new A004 response or A004 review was read before this freeze.
MAIN_003 proof bodies are reserved for the separate post-freeze route challenge.
No C001-C003 proof is independently certified here.

The challenge was whether the new rank-one equations genuinely determine the
physical reflected coordinate, or instead lose a moving-source term, substitute
the frozen kernel for the actual tangent, or impose a constraint on a whole
interval that is known only at one flat point. I also tested whether the Banach
root construction grants a selector it has not earned, and whether the claimed
original-mu transfer silently replaces the original disk measure.

No unsupported implication was found within A004's explicitly qualified
pointwise, finite-correspondence and OPEN-ARC theorems. Their exact qualifications
matter: no positive-mass set is shown to contain an arc; noninterior P-zero
contacts are not covered by the P-identically-zero continuation theorem; no
original mixed-arrival class is removed. The complete calculations follow.

## 2. Hypotheses and complete moving fields

Fix an actual regular z-source collar of the same normalized S, its original
source cut T, prescribed arriving integer n, and its genuine exterior graph
X(t)=(b(t),g(t)), g=phi(b), tau=b'(t), |tau|=1, v=phi'.
The opposite coordinate is in the interior of its exterior domain, so
r_src=g-bar b is nonzero. This r_src is A's r, not main's phase mismatch.

For each f=q or bar q, with q the actual inner density, retain

 F_f(t;z,w)=X_f(z,w)-(i/2) integral_t^T
             J((z-b(s))(w-bar b(s)))f(s)ds+(in/2)B_f(z,w).

Here X_f is the COMPLETE actual ie reference, including the original plane,
regular E or E^c remainder and original logs; B_f is its actual full-wall period.
The distinct outer density q_+ is not replaced by q. A002 supplies a common
full field bidisk about the mixed point, on the specified coordinate lift.
All fixed endpoints, remote arcs and n remain in the initial state.

Write kappa=k^2/4, J(u)=sum_j(-kappa u)^j/(j!)^2. Then
uJ''+J'+kappa J=0, J(0)=1, J'(0)=-kappa, and

 partial_t F_f=(i/2)J((z-b)(w-bar b))f,  F_f,zw=-kappa F_f.

The derivative is at fixed field variables. At the moving root both phases
vanish. Put P=F_q,z, A=F_q,w, B=F_barq,w, h=B/A and
Delta=qB-bar q A. Only the explicitly good sector q A B v h' !=0 is used for
the singular jets, where h'=tau^{-1}d h/dt is the actual exterior holomorphic
graph derivative. No exceptional-set theorem is inferred from this notation.

Differentiating the two zeros gives

 P+vA=-iq/(2tau),  P_barq+vB=-i bar q/(2tau),
 V:=P_barq-hP=i Delta/(2tau A).                              (R1)

The source derivative of F_w vanishes at X because it contains z-b.
The source derivative of F_z does not:

 (partial_t F_f,w)(X)=0,
 (partial_t F_f,z)(X)=-i kappa r_src f/2.                    (R2)

This is precisely the term that a frozen-field-only calculation would miss.

## 3. Independent quadratic and cubic jets

Let G=F_barq(t0;.)-h0 F_q(t0;.), where h0=h(t0) is a fixed scalar.
This is not the varying ambient combination U#-h(z)U. At Delta=0,
G=G_z=G_w=G_zw=0.

At all moving roots, A_t=tau v F_q,ww and B_t=tau v F_barq,ww. Therefore

 F_barq,ww-h F_q,ww=A h'/v.                                 (R3)

Differentiating V, retaining (R2) and the derivative of h, gives

 V_t=tau(F_barq,zz-hF_q,zz)-tau h'P
                 +i kappa r_src Delta/(2A).
 F_barq,zz-hF_q,zz=h'P+V_t/tau
                 -i kappa r_src Delta/(2tau A).             (R4)

At Delta=0 this becomes

 G_ww=A h'/v,   G_zz=h'P+i Delta_t/(2tau^2 A).                (R5)

In particular the sign of the Delta_t term is positive with the supplied
definition Delta=qB-bar q A. Neither Delta_t nor a source derivative has been
silently set to zero.

Since A!=0, solve the FROZEN F_q(t0;z,w)=0 as w=psi(z), with psi'=-P/A.
For R(z)=G(z,psi(z)), R=R'=0 and

 R''=h'P+(P^2/A^2)(A h'/v)+i Delta_t/(2tau^2 A)
    =-i P q h'/(2tau A v)+i Delta_t/(2tau^2 A).              (R6)

The frozen kernel e=(A,-P) gives A^2 R'', namely

 D^2G[e,e]=-i A P q h'/(2tau v)+i A Delta_t/(2tau^2).         (R7)

The actual graph tangent is (1,v), not e. Indeed dF_q(t;X(t))/dt=0
contains iq/2, whereas the frozen F_q derivative along tau(1,v) is -iq/2.
This directly challenges and rules out the tempting identification of those
directions.

When Delta_t=0 and P!=0, (R6) is nonzero, so the frozen intersection has
multiplicity two. For the cubic sector require all of

 Delta=Delta_t=Delta_tt=0,  P=P_t=0.                         (R8)

In (R4), V_t=V_tt=0 at such a point; the total derivative of its right side
is zero, since P=P_t=0 as well. The left side is a moving-h combination.
Changing to the fixed h0 combination adds tau h' F_q,zz to that derivative.
Its explicit source term is proportional to bar q-h0 q=0 (including the
r_src^2 J''(0) term). Its w-chain term is
tau v G_zzw=-tau v kappa G_z=0. Hence

 G_zzz=h'F_q,zz.
 P_t=-i kappa r_src q/2+tau F_q,zz,
 G_zzz=i kappa r_src q h'/(2tau) !=0.                        (R9)

Because psi'=0, G_w=G_zw=0, all other terms in R''' vanish.
Also R''=0. Thus its order is exactly three, not merely at most three.
The coordinate change (z,w)->(z,F_q) is biholomorphic locally; modulo its
second coordinate the other generator is a unit times (z-b)^m.
The quotient local algebra has dimension m=2 or 3. This proves the stated
isolated FROZEN common root without any global finite-degree assertion.

The original variable-h forcing remains
(partial_z partial_w+kappa)(U#-hU)=-h'U_w.
Likewise L(ph)=4 eta p h' remains. A constant h0 has not erased either.

## 4. Original angular measure: what is actually transferred

This paragraph concerns a measurable restriction E_good,0 of actual arrivals
to an already supplied regular collar, with the good factors nonzero and
Delta=0. It does not prove that this restriction is positive, nor that all
mixed arrivals are regular or good.

For nonnegative continuous a on the original wall, its bounded nonnegative
exterior harmonic extension H_a composed with z o pi is bounded harmonic on
the ORIGINAL disk. Its full mean is H_a(z0). Fatou's lemma, or bounded
boundary integration, gives

 integral_source-face a(z_b)dmu <= H_a(z0).                 (R10)

At the source arrivals continuity gives the displayed boundary value; other
contributions are nonnegative. No conditioned measure is inserted in the
mean formula. The countable-localization and fixed-sheet clauses of R006
M_SAME_MEASURE_ENTRANCE_001 were reread. Only those clauses on the already
regular set are used, not any inference that the audited C statement removes
corners or makes all of its mixed mass regular.

There is also A's direct no-atom proof, which does not require an imported
Poisson-density theorem. Fix b on the source wall and a0 strictly inside D.
For z in G, |z-a0|>=delta>0 and
|z-b|/|z-a0| <=1+|a0-b|/delta. Consequently a fixed C makes

 W_b(z)=C+log |(z-a0)/(z-b)| >0

on G. It is harmonic there, finite at z0, and tends to infinity at b.
The positive harmonic pullback to the same disk has finite circle means.
Fatou implies zero angular measure for its infinite radial-limit set.
Thus every fixed base point b, and every countable set of such base points,
has zero mass for this original source marginal.

For a C-infinity complex-valued function f of one real variable, if some
derivative at a zero is nonzero, take its first nonzero order m. Taylor's
formula gives f(t0+s)=c s^m+o(s^m), c!=0, hence a punctured neighborhood
without another zero. Every nonisolated zero is therefore flat to all orders.
The isolated zeros are countable, by rational isolating intervals.

Apply this to the smooth local Delta. Outside a countable parameter set,
every Delta-zero arrival has Delta_t=Delta_tt=0. On its P=0 subset apply the
same argument to the local smooth P; outside another countable set P_t=0.
The nonatomic marginal transfers both removals to the SAME original mu.

For multiple actual collars, include source/product charts, their actual lift,
compact source subintervals away from cuts, and the integers in a countable
atlas/exhaustion. Second countability of S and of its finite charts gives
countably many such local graphs; none is a newly chosen root. A countable
union of the preceding exceptional arrival sets is still mu-null. This
pays only the qualified jet alternatives on their union. A positive measure
zero set has not been made into an arc. No Delta-zero mass is excluded.

## 5. Finite Banach-state correspondence

Reflect a frozen pair coefficientwise:
C(eta)=overline(F(bar eta)), Y0=(bar b,bar g). This reflection does not mean
physical # at a mixed point. Its field root has the same multiplicity.

Use H-infinity on a fixed larger bidisk and evaluate on strictly smaller
bidisks. Since C_1,eta2(Y0)=bar A!=0, the parameter-dependent implicit
equation gives eta2=psi_C(s). Explicitly, subtract the equation divided by
the nonzero base derivative to obtain a contraction on a small eta2 disk.
Cauchy estimates bound changes of derivative evaluation under small
sup-norm perturbations. Uniform contraction iterates are holomorphic in
the Banach state C and s; their limit is holomorphic. The same chosen
smaller domains work for every sufficiently near state.

The reduced R_C(s)=C_2(s,psi_C(s)) has, at the central state, a single root
of order m. Choose a circle on which it is nonzero, inside the implicit
domain, and shrink the state ball so R_C stays separated from zero there.
The straight interpolation of states stays in that ball, so the contour
count integral R_C'/R_C remains the same integer m. All roots inside are
counted with multiplicities, and every pair root in the chosen implicit
box comes from one of them.

The integrals of s^j R_C'/R_C, j=1,...,m, are holomorphic in the Banach
state; uniform contour bounds justify differentiation. Newton identities
then give a monic degree-m polynomial with exactly those roots. This is a
local finite analytic correspondence, not a holomorphic root selector.
The inequalities |R_C0(s)|>=c|s-s0|^m and
|R_C-R_C0|<=K||C-C0|| imply the stated exponent 1/m root displacement.
They do not give a Lipschitz estimate.

Actual histories are continuous in the fixed field sup norm by the full
endpoint integral, so their actual reflected roots belong to this local
correspondence for small real t. Holomorphic dependence of its coefficients
on the STATE does not give holomorphic dependence of the ACTUAL STATE on
the endpoint coordinate. This missing composition is not supplied by a
finite frozen root, by the power sums, or by normalization of an algebraic
constraint.

## 6. Complete history and quotient evolution

Let bold v=(1,v), L=DF(X)bold v and Pi swap the two phases.
The two source equations give (q/tau,bar q/tau)=2iL, with the SAME tau
in both denominators. Reflecting the full source derivative gives

 F'(xi)=-J((xi1-z)(xi2-Y1))L,
 C'(eta)=+J((eta1-Y1)(eta2-z))Pi L.                          (R11)

The plus sign in the reflected state follows from conjugating i and then
substituting 2iL. This coefficientwise reflection does not exchange the
two field coordinates; the later physical # transport does.

For j>=1 every explicit endpoint contribution to F_{w^j} at X contains
(z-b)^j. The field PDE then gives exactly

 d[F_{w^j}(X)]/dz=-kappa F_{w^{j-1}}(X)+v F_{w^{j+1}}(X).   (R12)

At j=1 the first term is zero. At Delta=0 direct differentiation gives

 Delta_t=A(h q_t+q tau h'-bar q_t).                         (R13)

This retains the phase forcing q tau h'. It supplies no reflected coordinate.

Here is the complete subsystem calculation behind that failure. For a state
solving the first equation of (R11), put W(z,w)=F(z;z,w).
On the whole vertical slice the kernel is J(0)=1. Thus

 W_z=F_field,z(z,w)-F_field,z(z,phi)-vF_field,w(z,phi)
    =-kappa integral_phi^w W(z,s)ds-v W_w(z,phi).             (R14)

The actual complete U obeys the same identity, by its field PDE and
U(z,phi(z))=0. The fixed-end jump gives the same initial vertical trace
F_t(b(t),w)=U(b(t),w), for all w in the source-separated transverse disk,
not only at the graph point. The difference obeys a homogeneous linear
equation with bounded integration and interior derivative-evaluation
operators on a fixed transverse holomorphic sup-norm space. Short-path
Picard uniqueness on the exterior cap therefore gives W=U from that trace.
The equation has no Y1. Repeated pure-w differentiation and the quotient
hierarchy preserve an existing vertical trace; they supply no independent
row for the missing reflected coordinate.

For the second reflected derivative, set ell=(-bar h,1), K=(bar A,-bar P),
s=Y'=(bar tau/tau)(1,bar v). At a flat-Delta rank-one point DC K=0 and
ell Pi L=0. Differentiating C(Y)=0 twice gives BEFORE projection

 D^2C[s,s]+DC Y''+Pi L'
                  -kappa(Y2-z)s1 Pi L=0.                  (R15)

Thus A's projected equation ell D^2C[s,s]+ell Pi L'=0 keeps the endpoint
term until its stated cancellation. The mixed Hessian is zero at the
root, and the reflected (R5) yields ell D^2C[s,K]=0. In detail the two
remaining summands are
bar h' bar P s1 bar A and
bar h'(bar A/bar v)s1 bar v(-bar P), which cancel.
For P!=0 the K,K coefficient is nonzero by (R7); the kernel-velocity
equation has a double root at the actual velocity. Its value singles out
that velocity at that fixed constrained state, but its derivative does
not give an analytic inverse in a state neighborhood. At P=0 even that
quadratic coefficient vanishes. The whole-interval conditions needed for
boundary uniqueness have not been obtained at a merely flat point.

## 7. OPEN-ARC theorem: both sectors and actual boundary matching

Assume Delta identically zero on an OPEN actual source interval, with
q A B v h' all nonzero there after shrinking. Assume either P!=0 on the
smaller interval or P identically zero on it. These are additional
hypotheses, not consequences of Section 4.

The known exterior functions h,h',phi,v are smooth to the boundary.
On this entire interval h=bar q/q, so |h|=1 and bar h=h^{-1}.
At the actual reflected state define
R=C_1,eta2(Y),
T=C_2,eta2eta2(Y)-h^{-1}C_1,eta2eta2(Y),
Pc=C_1,eta1(Y), Sc=C_1,eta1eta1(Y).

The identity C_2,eta2-h^{-1}C_1,eta2=0 holds throughout that interval.
Its state endpoint derivative vanishes at Y, since it has eta1-Y1.
Its eta1 derivative is -kappa(C_2-h^{-1}C_1)=0 there. Hence

 T Y2'+(h'/h^2)R=0,
 Y2'=-h'R/(h^2 T).                                        (R16)

At the actual state
T=overline(F_barq,ww-hF_q,ww)=overline(Ah'/v)!=0.
This checks the conjugation and the inverse h, not a guessed real
conjugacy rule. h also stays nonzero.

If P!=0, differentiation of C_1(Y)=0, with its complete state derivative,
gives

 Y1'=(-L2-RY2')/Pc,    Pc=bar P!=0.                         (R17)

If P is identically zero, C_1,eta1(Y)=0 on the WHOLE interval.
Its state derivative at Y is -kappa(Y2-z)L2, and its mixed field derivative
is -kappa C_1(Y)=0. Therefore

 Y1'=kappa(Y2-z)L2/Sc,
 Sc=overline(i kappa r_src q/(2tau))!=0.                    (R18)

The displayed sign follows from J'(0)=-kappa; the use of P_t=0 is legitimate
in this sector precisely because P vanishes on an interval. It is not
legitimate at an arbitrary isolated P-zero.

Keep the two full history equations (R11), and use (R16) with (R17) or
(R18). This is a holomorphic vector field on
H-infinity(Bx;C^2) x H-infinity(By;C^2) x C^2.
Roots and X stay at a positive distance delta from field boundaries;
Cauchy estimates bound first, second and subsequent evaluation derivatives
by their appropriate powers of delta^{-1}. Entire J and its finite-state
derivatives are uniformly bounded on the fixed bounded bidisks. Shrink
the state ball so h,T and Pc or Sc have positive lower modulus bounds.
The vector field is bounded and locally Lipschitz there. No unbounded
whole-space differentiation operator has been used.

For completeness, the one-sided cap and its primitive need no analytic
wall. In coordinates with boundary y=a(x), small ||a'||, vertical-horizontal-
vertical paths above that graph have length at most
|y-y'|+(1+2||a'||)|x-x'|. They prove local quasiconvexity, and paths from
the boundary base have length O(rho). A bounded holomorphic Banach-valued
integrand has an interior primitive extending continuously to the cap;
normalize its value at that base to zero. The primitive norm is at most
C rho times the integrand norm. Continuous boundary traces differentiate
along the edge as tau times the integrand.

Picard's map Z0+primitive(G(z,Z)) contracts if C rho Lip(G)<1 and stays
in its state ball if C rho sup|G| is below its radius. It gives holomorphic
states on the exterior cap with continuous first derivative to the edge.

The ACTUAL histories F_t, their coefficientwise conjugates C_t, and
Y(t)=(bar b,bar g) solve these same equations throughout the assumed interval:
(R11) holds everywhere there, and (R16)-(R18) were derived on that entire
interval. They have the prescribed initial values and stay in the state
ball by continuity. Real-parameter Lipschitz uniqueness in each direction
therefore gives Y1(b(t))=bar b(t), Y2(b(t))=bar g(t). This matching precedes
and justifies the reflection step; no analytic geometry was assumed.

The F zero equations are also directly preserved by
dF(X)/dz=-L+DF(X)bold v=0. For the modified C equation an arbitrary nearby
initial state need not satisfy every reflected constraint. For the actual
initial state they are recovered: C(Y) is holomorphic on the cap, continuous
to its edge, and zero on the whole edge interval by the just-proved matching.
A holomorphic function with such zero trace is zero locally: glue it to zero
on the other side by continuous-trace Morera, then use the identity theorem.
This makes explicit the boundary-uniqueness step already licensed by A's
boundary matching; it adds no new hypothesis or substitute proof.
The complete field Helmholtz equations are preserved by both J-valued
state equations, with the original full initial histories.

## 8. Reflection and legitimate full-field consequence

Let sigma0=Y1. On the source edge sigma0(b)=bar b and
sigma0'(b)=bar tau/tau!=0. Its derivative is continuous up to the edge.
On a smaller quasiconvex cap the affine error for sigma0(z)-sigma0(z')
is at most C sup|sigma0'-sigma0'(b0)| |z-z'|. Make this less than its
nonzero affine part; sigma0 is injective up to the edge. The real map
bar sigma0 fixes the edge, fixes its tangent and reverses its normal.
A local C1 inverse chart therefore covers an opposite-side neighborhood.
This is a smooth real assertion, not an assumed analytic boundary.

There sigma_i(z)=overline(sigma0^{-1}(bar z)) is holomorphic and has the
same trace bar z. Continuous-trace Morera glues the two functions.
The full holomorphic coordinate

 H(z)=1/2{(z-b0)/tau0+(sigma(z)-bar b0)/bar tau0}

is real on the actual wall and has derivative 1/tau0. Its inverse takes
a real interval to this same wall. Thus the wall is analytic.
On the opposite side overline(Y2(overline(sigma(z)))) is holomorphic,
has trace phi, and glues to the original exterior phi. This proves both
stated open-arc sectors without substituting another graph.

To check the full-field consequence, choose an actual exterior z1 and a
transverse disk about c. For either COMPLETE phase u, the Goursat formula is

 u(z,w)=g(z)+(w-c) integral_z1^z J'((z-zeta)(w-c))g(zeta)d zeta
               + integral_c^w J((z-z1)(w-eta))h'(eta)d eta,

where g(z)=u(z,c), h(w)=u(z1,w). The continued zero graph makes this a
second-kind Volterra equation for g with full-disk analytic kernel.
Its iterates are bounded by M^j|z-z1|^j/j!, proving a holomorphic solution
which agrees with actual g near z1 and then on the exterior overlap.
This yields BOTH complete phase germs on the specified arriving lift.

Transport one retained characteristic disk along a fixed finite exterior
path. Reflect the OTHER full phase using exchanged coordinates and the
actual reflected logarithm, then transport its retained transverse disk
along a fixed finite exterior path. Choose a physical exterior intersection
of these two arms. Each transported branch differs from the physical branch
by its actual integer multiple -imH_f/2=+imB_f/2. Correct by the opposite
prescribed entire term, not by a freely chosen integer. The two data then
match the same physical field; Goursat uniqueness fills a physical bidisk.
This gives local continuation of the physical field, not its zero interior
source branch and not a physical wall zero imposed at a mixed point.

After analytic wall and physical field are paid, actual source density
traces and arclength extend locally. The continued full-source expression is

 Utilde_f,n(z,w)=X_f(z,w)-(i/2)A_f(t(z);z,w)+(in/2)B_f(z,w),

using a short local complex endpoint segment followed by the UNCHANGED real
arc to T. The complete source-face fixed-w derivative is still

 X_f,z + i f/(2tau) -(i/2) integral_t^T J_z f +(in/2) B_f,z.

Along the graph the field derivatives become partial_z+phi' partial_w.
Every regular term, remote arc, endpoint, phase and actual integer remains.
No whole contour is made analytic, no inner domain is filled from an oval,
and no resonant inverse is invoked.

## 9. Failed closure and abstract diagnostic

The diagnostic polynomial constraint is f=y^2+x^2 y, y=Y-x,
with x'=1 and f'=(2x+1)y. Differentiation gives
(x^2+2y)y'=y. For x>0, y=e^{-1/x}u gives exactly

 u'=-2 e^{-1/x}u^2/[x^2(x^2+2e^{-1/x}u)].

Writing it as -2(e^{-1/x}/x^4)u^2/
[1+2(e^{-1/x}/x^2)u] proves smooth flat extension at x=0 uniformly on a
small compact positive u interval, with bounded local u derivative.
The real integral contraction yields u(0)=c>0 and a positive solution.
Set y=0 on x<=0. Then Y=x+y is smooth, Y'(0)=1, and nonanalytic; f satisfies
the displayed analytic differential-algebraic system. Its frozen polynomial
has degree two and multiplicity two at zero. The constraint's derivative
in f is -1, so its variety is already nonsingular. Normalizing that variety
does not divide out the vanishing evolution coefficient x^2+2y.

This refutes only the unrestricted abstract rule about finite frozen roots
and analytic DAE data. It satisfies neither the original source system nor
the complete J history. It is not a physical example, a free-density match,
or evidence that actual-source continuation fails.

For the actual fields, fix h0 and r_h0(s)=bar q(s)-h0 q(s).
At a good flat-Delta point (R13) gives

 r_h0(t0)=0,  r_h0'(t0)=q0 tau0 h0' !=0.

The exact integral motion is

 F_q(t0;X(t))=-(i/2) integral_t0^t J((b(t)-b(s))(g(t)-bar b(s)))q(s)ds,
 G(X(t))=-(i/2) integral_t0^t J((b(t)-b(s))(g(t)-bar b(s)))r_h0(s)ds.

Thus the moving root leaves the first FROZEN zero equation at order one:
F_q(t0;X(t))=-iq0 epsilon/2+O(epsilon^2).
The second is -i q0 tau0 h0' epsilon^2/4+O(epsilon^3).
Retaining the first J correction, with d1=r_h0'(t0), d2=r_h0''(t0), gives

 G(X(t))=-i d1 epsilon^2/4
         -i(d2-kappa tau0 r_src,0 d1)epsilon^3/12
         +O(epsilon^4).

Indeed integrate u(epsilon-u) to epsilon^3/6. This independently checks
the sign and coefficient in A (7.6). The full integral, not its Taylor
truncation, remains the source equation. Its reference is the complete
X_barq-h0 X_q, including p^{-1}-h0 p and E^c; its whole-wall period is
the same fixed combination. This is an exact explanation why a frozen
finite ideal cannot trap the actual moving root.

## 10. Finding, limitations and first open arrow

AUDIT_FINDING_ONLY applies to:
the qualified quadratic/cubic jets; their original-mu almost-everywhere
coverage ON explicitly good Delta-zero regular collars; the local Banach
finite correspondence; the vertical-history identity and projected singular
calculation; the two stated OPEN-ARC continuation sectors and their scoped
full-field consequence; and the abstract DAE diagnostic at its nonphysical
scope. No new repair theorem or added exclusion is supplied.

B002's Delta!=0 full-history theorem was also reconstructed from its own
body: its reflected matrix inverse is paid exactly by
det DF=-i Delta/(2tau), with the same fixed-space and boundary-matching
argument. A004 replaces that inverse only under its stated interval
identities. R1's B-only review has not been treated as an A004 review.

Corner scope: no corners are removed; the regular one-sided collar theorem
is not a corner theorem. Nonregular arrivals remain.
Regular mixed-source results: local continuation at Delta!=0; the qualified
finite-root alternatives at almost every good Delta-zero arrival; continuation
on the specified open Delta-zero sectors.
Original mixed mass: no zero-mass conclusion. The audited R005 C retains
only conditional positive mixed mass for the same actual source/S/original mu.
No q/A/B/v/h' exceptional set is newly certified or promoted here.
M: OPEN. N2: OPEN. X2: OPEN. Original CB2D: OPEN.
All source cuts, actual integers, signed circulation, full resonance kernels
and hidden fluid remain in those global obligations.

First unsupported line within the explicitly qualified local theorems:
none found. The first OPEN arrow for their singular continuation route is:
the actual full-history system at a good Delta-zero arrival without an
interval of the requisite identities supplies a holomorphic reflected
physical coordinate, or a source-valid exclusion of that arrival.
Even paying that arrow would not supply a comparison eliminating the
original mixed mass. Continuation leaves the original exterior product,
and the old end remains an end of the old S with its old mu.

Reproduction: verify the manifest/hash bindings, read the complete frozen
A004/probe/B002 bodies, and recompute (R1)-(R18) at fixed field variables
before graph restriction. Use the fixed original disk in Section 4 and
the full interval BEFORE real-parameter uniqueness in Section 7. Check
the actual path integers in Section 8. No numerical or whole-target
verification is claimed. Native theorem retrieval was diagnostic only;
no returned external theorem is used. This first report is immutable
after the separate SHA256/freeze record is written.

