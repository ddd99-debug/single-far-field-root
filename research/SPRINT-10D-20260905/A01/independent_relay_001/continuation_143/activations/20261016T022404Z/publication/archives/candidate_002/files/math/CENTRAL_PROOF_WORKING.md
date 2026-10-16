# Actual competitor sources: original-branch exclusion and first contact

Author proof for CENTRAL_STATEMENT_WORKING.md. No independent acceptance.
All pairings below are bilinear; complex dots are bilinear and ||.|| is
Hermitian. Norms of actual real data are not complex continuation inputs.

## 1. Fixed physical foundation and both sources

The sole imported local physical theorem is local-C048, Appendix F section
2, in data/c143.refs/C048_P.md, lines 1-46, read in full. Its used statement:
for a fixed smooth bounded obstacle with connected exterior and fixed real
kappa>0, the outgoing exterior Dirichlet problem has a unique solution for
each H^(1/2) boundary datum, bounded in H1 on a fixed enclosing annulus,
with bounded H^(-1/2) normal trace. Smooth data have smooth traces; the
actual differentiated far-field expansion and the Rellich implication hold.
No interior nonresonance or uniform inverse over changing obstacles is
required. The complete fixed source and exact binding are in the dependency
packet. Its proof uses the entire outgoing spherical DtN and positive
imaginary flux in every mode, not a frequency exclusion.

Normalize the physical field by

    y=O^T(x-c)/a, kappa=ka, delta=O^T d,
    u_D(y)=exp(-ik d.c)U_D(c+aOy), p(y)=exp(i kappa delta.y).

Let Gamma_D=partial D in these coordinates, nu point into its own connected
exterior G_D, gamma=partial_nu u_D, s=u_D-p and t=gamma-partial_nu p.
For real exterior points define Phi_+=exp(i kappa r)/(4pi r),
S_+g=<g,Phi_+> and D_+f=integral f partial_nu_v Phi_+. The convention is
(Delta+kappa^2)Phi_+=-delta. Exterior Green identity with the actual outgoing
asymptotics gives the COMPLETE formula

    s=D_+(-p)-S_+t=-D_+p-S_+gamma+S_+(partial_nu p).       (1.1)

The entire plane solves Helmholtz on all of D, whatever its shape. Bounded
domain Green identity therefore gives

    D_+p-S_+(partial_nu p)=0 outside closure(D),
    D_+p-S_+(partial_nu p)=-p inside D.                  (1.2)

The exterior line alone yields

    u_D=p-S_+gamma on G_D.                              (1.3)

It is an identity of physical exterior germs. Its piecewise interior
evaluation is not used as continuation. On any continuation chain common
to the two full source terms, (1.2)'s exterior zero identity continues as
zero. Thus using (1.3) on such a chain retains the compensation in (1.1).

Define the FULL reflected initial germ u_D^sharp(y)=conjugate(u_D(conjugate y))
near a real exterior point. Since sources are real and the initial distance
is positive,

    u_D^sharp=p^- - S_- bar(gamma),  p^-=exp(-i kappa delta.y),
    Phi_-=exp(-i kappa r)/(4pi r).                       (1.4)

This is a reflection of the actual germ, not a second illumination. The
incoming bounded-plane identity has the same signs as (1.2).

For the fixed D let N_D=||gamma||H^(-1/2)(Gamma_D). With compatible surface
Sobolev norms, the actual outgoing DtN gives

    N_D<=sqrt(area(Gamma_D))[kappa+C_nu,D sqrt(1+kappa^2)]. (1.5)

Here C_nu,D is paid by the fixed positive real problem in C048: an annular
form bound C_b, fixed collar lift C_E and its inverse bound 1/beta give
C_nu,D<=C_b C_E^2(1+C_b/beta). These are fixed real-problem inputs. The
existence of a finite bound, not a numerical value or uniform class bound,
is all that the contradiction uses. Radii below are paid separately by
explicit source geometry.

## 2. Two actual wall parameters and the escape germ

The real quartic has Hessian diag(2+12y_i^2)>0. Each ray crosses it once,
rho<=|y|<1 on its boundary, and rho^2+rho^4=1. In particular rho>3/4.
For the central theorem closure(D) is strictly inside K, hence G_K is a
connected subset of G_D. Equal far fields and Rellich identify the actual
fields on G_K. Since u_D is defined in a full real neighborhood of Gamma_K,
its trace is zero on that entire wall. For the broader theorem the stipulated
visible collar gives precisely the same conclusion on V, with no assertion
in a hidden common-fluid component.

Constant-coefficient interior Helmholtz solutions are real analytic: the
function exp(kappa t)u(y) is harmonic in one extra real variable, and the
harmonic mean-value derivative estimates yield factorial derivative bounds.
Thus u_D has a full holomorphic germ near the real fluid point b. This is
INTERIOR regularity of D's actual field. No analytic boundary regularity of
D or of the reference's normal quotient is being used.

First take Q=I, b=rho e1. Since P_1(b)>0, the implicit theorem writes the
complex quartic as y1=g(s,t) for independent complex s=y2,t=y3 near zero.
Both u_D(g(s,t),s,t) and u_D^sharp(g(s,t),s,t) vanish for all small real s,t.
The one-variable identity theorem in s, and then in t, gives vanishing on
the FULL two-variable complex wall germ. A scalar curve identity alone
would not justify this step.

For

    f(z)=(1-z^2-z^4)/(2z^4), Lambda^4=f(z),
    Y(z)=z(1,Lambda(z),i Lambda(z)),                     (2.1)

direct substitution gives P(Y)=0 and Y.Y=z^2. At (z,lambda)=(rho,0), the
equation z^2+z^4(1+2lambda^4)=1 has nonzero z derivative. Hence it gives
z=zeta(lambda); the resulting curve lies in the full wall germ. This pays
the attachment at the apparent fourth-root endpoint.

The only zeros of f are +/-rho and +/-i eta, eta^2=(1+sqrt(5))/2; its only
pole is zero. A logarithm on Re z>rho defines Lambda there, chosen on the
positive ray as Lambda=exp(i pi/4)L, L=(-f)^(1/4)>0. It attaches to the
preceding wall germ. On this ray

    L^4=1/2+1/(2z^2)-1/(2z^4)<=5/8,
    omega=Y/z,
    ||omega||^2=1+2L^2<(13/8)^2,
    ||Re omega||^2=1+L^2<(27/20)^2.                     (2.2)

The maximum 5/8 follows by differentiation, at z=sqrt(2). The last two
strict rational bounds follow by squaring positive quantities. Also
Y=R+iI has R.I=0, R=z(1,L/sqrt(2),-L/sqrt(2)) and
I=z(0,L/sqrt(2),L/sqrt(2)). A signed coordinate permutation preserves all
these norms, P, and the argument with b=Q rho e1. The original incident
phase is retained; no restriction on delta is used.

## 3. Central competitors: a full principal-root tube

Assume closure(D) is contained in B_(3/10)(0). Put r0=3/10. Every real source
v in Gamma_D satisfies |v|<=r0. For the target center Y(z), |R|>=z>rho>r0.
Minimizing |v-R|^2 over the closed real source ball gives exactly

    Re q_v(Y)=z^2-2R.v+|v|^2
       >=z^2-2r0|R|+r0^2,
    q_v(y)=(y-v).(y-v).                               (3.1)

This is not an invalid replacement of |v|^2 by r0^2; it is the minimum of
the WHOLE quadratic over the ball, attained in the direction of R.
Write t=r0/z<2/5. By (2.2),

    Re q_v(Y)/z^2>=1-(27/10)t+t^2>=2/25.              (3.2)

The quadratic decreases on [0,2/5]. For every full complex displacement
||h||<z/100,

    |q_v(Y+h)-q_v(Y)|
       <=2||Y-v||||h||+||h||^2
       <[2(13/8+2/5)/100+1/10000]z^2
       =(203/5000)z^2.

It follows that, on every THREE-dimensional complex ball B(Y(z),z/100),

    Re q_v> (197/5000)z^2,
    m z<|sqrt(q_v)|<M z,
    m=sqrt(197/5000), M=407/200.                       (3.3)

The upper bound uses ||Y+h-v||<(13/8+1/100+2/5)z=M z.
The principal square root is holomorphic for Re q>0, jointly smooth in the
actual real source, and compatible on ALL overlaps. In this particular
tube it is a single-valued function on the geometric union, because one
global principal-root choice is available. This is a proved additional
feature of (3.3), not the convention for an arbitrary chain or packet 001's
nontrivial loop. The conjugate tube obeys the same bound. The union contains
b for centers sufficiently near rho and the root there is the positive
physical distance for every source.

For clarity, the tube has an actual transverse norm bound as well. On a
compact segment rho<z<=Z, set r_*=m rho, R_*=M Z and

    C0=exp(kappa R_*)/(4pi r_*),
    C1=C0(kappa+1/r_*)R_*/r_*.

Then |Phi_+/-|<=C0 and ||grad_v Phi_+/-||<=C1. The source H^(1/2) norm is
at most sqrt(area(Gamma_D))sqrt(C0^2+C1^2). By (1.5) this pays the norm of
the actual source integral, and

    |u_D|, |u_D^sharp|
      <=exp(327 kappa Z/200)+N_D sqrt(area(Gamma_D))sqrt(C0^2+C1^2). (3.4)

The plane bound uses ||Im(Y+h)||<327z/200. At each center, a polydisk of
radius z/(200sqrt(3)) lies in its ball, so Cauchy bounds give all transverse
derivatives, with factor alpha!(200sqrt(3)/z)^|alpha|. Uniform source C1
bounds justify holomorphy and differentiation under the actual dual pairing.
No continuation of a density, no analytic source cutoff, and no uniform
inverse over D are postulated.

Equations (1.3)-(1.4) now define the continuation of the INITIAL physical
germs on the tube. Their restrictions to Y vanish near the start by section
2. Holomorphic identity on overlapping neighborhoods of each real z>rho
propagates both zero identities along the entire positive ray. An all-Q
angular product domain is neither defined nor used.

## 4. The paid tail and the central contradiction

Here and for the broader theorem choose R_D=max(1,sup_(Gamma_D)|v|).
For z>48R_D and ||omega||<=2, omega.omega=1, put

    h0^2=1-2omega.v/z+|v|^2/z^2,  h0 near 1,
    psi=z(h0-1)=(-2omega.v+|v|^2/z)/(h0+1).

Then |h0^2-1|<=193/2304, |h0|>1/2, |h0+1|>=1 and |psi|<5R_D.
For each sign,

    z exp(-/+i kappa z)Phi_+/-=exp(+/-i kappa psi)/(4pi h0).

The source derivatives satisfy ||grad_v psi||<5 and ||grad_v h0||<5/z.
Thus the normalized kernels have C1 source bounds

    C_tail=exp(5kappa R_D)/(2pi),
    ||grad_v K_+/-||<=C_tail(5kappa+1).

With

    B_D=N_D sqrt(area(Gamma_D)) C_tail sqrt(1+(5kappa+1)^2),

we obtain

    |S_+/-gamma(z omega)|, |S_+/-bar(gamma)(z omega)|<=B_D/z. (4.1)

The equal norm of gamma and its conjugate is used; z is real, so the
removed phases have modulus one. These are complete source integrals.
For the central tube its principal root equals z h0 on the tail, since
both are the principal root with positive real part. The two zero equations
are consequently p=S_+gamma and p^-=S_-bar(gamma). Multiplication yields

    1=|p(Y)p^-(Y)|<=B_D^2/z^2,

impossible for z>max(48R_D,B_D). This proves T_central_Q1 at every positive
kappa, including every interior resonance. Scaling back gives exactly the
physical ball stated in the theorem and the original coefficient-one plane.

## 5. Absence of source incidence would suffice for a visible competitor

Now drop the central-ball hypothesis. Retain the visible real patch at b,
and suppose for contradiction that q_v(QY(z))!=0 for every z>rho and every
actual source v in Gamma_D. At z=rho the positive real distances are also
nonzero, since b lies in the open fluid G_D. Compactness and continuity give
a positive initial gap and a physical holomorphic source germ at b.

For any compact parameter interval I contained in (rho,infinity), define
the CONCRETE geometric quantities

    eta_I=min_(z in I,v in Gamma_D)|q_v(QY(z))|>0,
    M_I=max_(z in I,v in Gamma_D)||QY(z)-v||,
    r_I=min(1,eta_I/[4(M_I+1)]).

On each ball of radius r_I about this segment, variation of q is bounded
by (2M_I+1)r_I<=eta_I/2. Thus |q|>=eta_I/2 and |sqrt(q)|>=sqrt(eta_I/2).
A finite chain of overlapping such balls transports the initially positive
root, smoothly in v, and both full field germs. Local square roots on each
ball exist because it is simply connected and q has no zero. Their signs
on overlaps are fixed by the preceding germ and vary continuously in v.
The initial global source root trivializes this choice along the interval.

These are explicit conditional geometric radii, not hidden analytic norms.
Putting r_*=sqrt(eta_I/2), R_*=M_I+1 in the kernel bounds of section 3,
and using (1.5), gives a finite actual full-germ norm on every compact
segment. The statement is about compatible germs along the path. If a
projected ball is revisited, its continued germ need not equal its earlier
germ. No geometric-union single-valuedness is inferred.

The two-variable initial zero identities from section 2 therefore propagate
along this chain. On the large positive tail compare the transported root
r(z,v) with the standard root z h0 of section 4. The quotient is in {+1,-1}
and is continuous in (z,v). Because the CB wall Gamma_D is connected and
the tail interval is connected, it is one constant sigma. It follows that

    u_D^path=p-sigma S_sigma gamma,
    (u_D^sharp)^path=p^- -sigma S_(-sigma)bar(gamma).    (5.1)

This accounts for the denominator sign as well as the exponential sign.
For sigma=-1 the outgoing kernel returns as -Phi_-, exactly as in packet
001; it is not an outgoing physical germ on the tail, but (4.1) bounds it.
Both expressions in (5.1) are zero. Their product and (4.1) again imply
1<=B_D^2/z^2. This is a contradiction for either sigma. Thus a finite real
source incidence is NECESSARY under the stated visibility hypothesis.

The proof does not identify incidence with a singularity. It proves that
a hypothetical absence of all incidence would be strong enough to force
an impossible original-branch zero continuation with its actual sources.

## 6. The first contact is a real-cycle tangency

There is a source-free interval immediately after rho, since b is a real
fluid point at positive distance from Gamma_D. There are no incidences
for z>48R_D by the estimate for h0 in section 4. The nonempty incidence
parameter set is closed in the remaining compact interval, so its minimum
z_*>rho is attained at a source v_*.

Write QY(z_*)=R+iI. Then I!=0, R.I=0 and incidence says

    |v_*-R|^2=|I|^2, (v_*-R).I=0.                    (6.1)

Use a smooth real chart on Gamma_D and define F=(Re q,Im q). If its source
derivative were invertible at (z_*,v_*), the real implicit function theorem
would give a source zero for nearby z BOTH before and after z_*, contradicting
minimality. Thus its rank is less than two. Rank zero is impossible: the
two ambient source gradients 2(v_*-R) and -2I are nonzero orthogonal vectors
and cannot both be normal to the same real two-dimensional tangent plane.
The rank is exactly one. A nonzero real linear combination of v_*-R and I
is normal to the source wall. Equivalently,

    nu_D(v_*).[(v_*-R) cross I]=0.                    (6.2)

This is only real-cycle tangency. The complex-linear differential of q on
the complexified REAL tangent plane is nonzero: otherwise both real and
imaginary parts of Y-v would be parallel to the same real normal, contrary
to (6.1). This linear-algebra statement makes no claim that smooth D has
been holomorphically complexified. It certainly does not identify chi(Y)
with a source characteristic condition.

For Q=I the incidence equations reduce explicitly to

    v2+v3=0, v=(x,t,-t),
    (x-z)^2+2(t-zL/sqrt(2))^2=z^2 L^2.

There is no quartic equation on v here: these are the ACTUAL competitor's
sources, which lie on Gamma_D. Imposing P(v)=0 would change the object.

## 7. Hostile tests, dependency boundary and first open arrow

The central result does not assume D contains the origin. The quadratic
minimum in (3.1) uses the whole real ball, so cavities of that source set,
arbitrary smooth shape, and all directions delta are covered. The field
is continued using D's actual density and full plane-source compensation.
Analyticity at the starting wall is interior analyticity of u_D, fully
paid by b in G_D; it is not an analytic-boundary theorem for u_K or D.

The contact necessity is not, by itself, the missing specifically sound-soft
argument. A compact representation surface with BOTH actual trace terms
also has a bounded-angle O(1/z) tail whenever a full nonincident source
chain is paid. A hypothetical absence theorem for every smaller interior
representation surface would therefore contradict the analytic-collar
hostile test once its regularity premise is paid. We assert no such absence
theorem. The actual zero trace on D justifies (1.3), but the remaining
source-period problem must use more than this geometric contact necessity.

For an arbitrary equal-data pair the required visible patch may fail.
In particular the theorem cannot be applied to D=K: b is then on the actual
source wall, not in G_D, and diagonal incidence is present at the start.
For closure(D) contained in K, visibility is paid, but source incidences
can occur. No deformation within an arbitrarily small collar is asserted
to remove them. Rank-one first contact is not a nondegenerate fold theorem,
and no actual branch singularity follows from it. Additional period data
or cancellation may matter.

Only C048 Appendix F is imported as a physical theorem. The coordinator's
central note supplied the proposed estimate, which sections 2-4 derive and
check independently. The source-incidence and primary-source-screen notes
are diagnostic context, not imported analytic-continuation theorems. All
new carrying reasoning is displayed here; no unarchived regularity source,
Fredholm determinant expansion, geometry scan or symbolic computation is
required. No global literature novelty is asserted.

The first open arrow for arbitrary CB is now concrete: continue or otherwise
control the ACTUAL physical germ through its required real-source incidences
while also paying visibility when the reference wall is hidden. Neither
step is supplied here. T_Q1 and general CB remain UNRESOLVED.

# theorem T_central_Q1 and T_visible_source_contact

## statement

The two intermediate statements are exactly CENTRAL_STATEMENT_WORKING.md.
They restrict the scope of these results explicitly and do not alter T_Q1.

## proof

Sections 1-4 prove the central exclusion. Sections 1-2 and 4-6 prove the
necessary source contact and its first-contact condition. Section 7 records
the limitations. Independent review is a coordinator-owned later gate.
