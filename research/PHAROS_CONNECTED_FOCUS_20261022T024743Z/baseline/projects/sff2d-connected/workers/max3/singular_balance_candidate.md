# Same-original-disk singular balance for the full two-phase source

Status: complete author candidate, **UNVERIFIED**. No fact id is assigned and no native verification turn is held. This is one source-balance theorem, with the analytic reductions internal to its proof. It does not prove the original obstacle uniqueness theorem. In particular it does not say the common singular measure vanishes.

## Statement

Let D be the bounded interior of a C-infinity embedded Jordan curve Gamma in the complex plane. Put G=C\closure(D), and Gstar={conjugate(z):z in G}. Fix k>0, a real angle alpha, a point a0 in D, and rho>0 such that the closed Euclidean disk of center a0 and radius rho is contained in D. Fix a complex density q in C-infinity(Gamma). In the intended application q is the original material's actual normal derivative for the one coefficient-one incident plane wave; the density is fixed throughout this theorem.

Set lambda=(ik/2)exp(-i alpha), eta=(ik/2)exp(i alpha), and

    p(z,w)=exp(lambda z+eta w),          (z,w) in G x Gstar.

For a in Gamma let l_a(z) be the single-valued holomorphic logarithm of (z-a)/(z-a0) on G normalized to tend to zero at infinity. Let lstar_a(w)=conjugate(l_a(conjugate(w))). Define h_j=sum_(ell=1)^j 1/ell for each integer j>=1, and let gamma_E denote Euler's constant. Define the entire functions

    J(t)=sum_(j>=0) (-k^2 t/4)^j/(j!)^2,
    E(t)=[i/4-(log(k/2)+gamma_E)/(2pi)]J(t)
         -(1/(2pi))sum_(j>=1) (-1)^(j+1)h_j(k^2 t/4)^j/(j!)^2,
    Ec(t)=E(t)-(i/2)J(t).

For t_a=(z-a)(w-conjugate(a)), use ordinary positive arclength ds_a on Gamma and define

    H(z,w)=-integral_Gamma J(t_a)q(a) ds_a,
    Hsharp(z,w)=-integral_Gamma J(t_a)conjugate(q(a)) ds_a,
    V(z,w)=p(z,w)-integral_Gamma E(t_a)q(a) ds_a
           +(1/(4pi))integral_Gamma J(t_a)[l_a(z)+lstar_a(w)]q(a) ds_a,
    Vsharp(z,w)=p(z,w)^(-1)-integral_Gamma Ec(t_a)conjugate(q(a)) ds_a
           +(1/(4pi))integral_Gamma J(t_a)[l_a(z)+lstar_a(w)]conjugate(q(a)) ds_a.

Let S be a connected Riemann surface and let n=(z,w):S -> G x Gstar be a nonconstant holomorphic map. The intended S,n are the same normalization and coordinate map of the irreducible determinant component selected by the physical outer-wall germ, not a newly selected component. Assume precisely the following source-normalization conditions:

1. (VHsharp-Vsharp H) o n is identically zero, and H o n is not identically zero.
2. There are s0 in S, a connected open neighborhood O of s0, and a holomorphic function ell on O such that w(s0)=conjugate(z(s0)),

       exp(ell)=(z-a0)(w-conjugate(a0)) on O,
       ell(s0)=log|z(s0)-a0|^2,
       V o n=(H o n)ell/(4pi),
       Vsharp o n=(Hsharp o n)ell/(4pi) on O.

   Thus O is the given physical common-zero germ on its physical sheet.
3. The given based universal covering is pi:Delta -> S, pi(0)=s0, where Delta is the unit disk. This is the original disk covering; it is not replaced in the conclusion.

The meromorphic quotient R=4pi(V o n)/(H o n) extends holomorphically over S and agrees with ell on O. Put Z=z o pi, W=w o pi, and calR=R o pi. Choose any beta in R with exp(i beta)=(Z(0)-a0)/|Z(0)-a0|. Let Lz and Lw be the unique holomorphic logarithms on Delta satisfying

    exp(Lz)=(Z-a0)/rho,       exp(Lw)=(W-conjugate(a0))/rho,
    Lz(0)=log(|Z(0)-a0|/rho)+i beta,
    Lw(0)=log(|Z(0)-a0|/rho)-i beta.

Their real parts are positive, and Lz+Lw=calR-2log rho. Define the finite positive Herglotz measures sigma_z,sigma_w on T=boundary(Delta) by

    L_j(zeta)=i Im L_j(0)+integral_T (xi+zeta)/(xi-zeta) d sigma_j(xi),
    j in {z,w}.

Let m=dtheta/(2pi) be normalized arclength on T, and let sigma_j^s be the singular part of sigma_j relative to m. Then

    sigma_z^s = sigma_w^s

as Borel measures on the SAME circle T. This includes both their atoms and their continuous singular parts. No corner-only hypothesis, finite endpoint map, or replacement boundary measure is used.

## External analytic results, exact scope and provenance

Only two external boundary-measure results carry the proof. Neither is a historical project fact.

(P) A. G. Poltoratskii, *The Boundary Behavior of Pseudocontinuable Functions*, author English manuscript dated 24 April 1992, Lemmas 1.2 and 1.3. Journal records: Algebra i Analiz 5:2 (1993), 189-210; English translation St. Petersburg Math. J. 5:2 (1994), 389-406. Source: https://people.math.wisc.edu/~poltoratski/CLARK.dvi . Local paper_id: poltoratski-1993-boundary-author; no arXiv id found.

Here is the complete positive-measure scope used. If nu is a finite nonzero positive Borel measure on T and f belongs to L1(nu), then

    P(f nu)(zeta)/Pnu(zeta) -> f(xi)

non-tangentially for nu-almost every xi. If mu,nu are mutually singular finite positive measures on T and nu is nonzero, then Pmu/Pnu ->0 non-tangentially for nu-almost every xi. The convention is Pnu(zeta)=integral_T (1-|zeta|^2)/|xi-zeta|^2 dnu(xi). These are the positive cases of the two manuscript lemmas, whose proofs were read: measure differentiation first gives the radial ratio, and positive-harmonic Harnack comparison extends it to each fixed cone. The mutually singular statement follows by applying the first statement with the Radon-Nikodym derivative dnu/d(mu+nu). No normalized *complex* Cauchy-transform ratio is used below.

(JP) P. W. Jones and A. G. Poltoratski, *Asymptotic growth of Cauchy transforms*, Ann. Acad. Sci. Fenn. Math. 29 (2004), 99-120, Theorem 1.2 with n=2. Source: https://www.acadsci.fi/mathematica/Vol29/jones.pdf . Local paper_id: jones-poltoratski-2004-asymptotic; no arXiv id found.

Here is the complete scope used. Let nu be a positive Borel measure on R satisfying integral_R (1+|t|)^(-1)dnu(t)<infinity. For y>0 define

    Pnu(x+iy)=integral_R y/[(x-t)^2+y^2] dnu(t),
    Qnu(x+iy)=integral_R (x-t)/[(x-t)^2+y^2] dnu(t).

If Sigma is Borel and Qnu/Pnu tends to zero non-tangentially at nu-almost every point of Sigma, then nu restricted to Sigma is absolutely continuous with respect to Lebesgue measure. The definitions and all of section 3 were read. Its planar argument combines the boundary-integral obstruction on a union of cones with a positive superharmonic expression in the harmonic gradient; the narrower-cone extension uses a normal-family argument. The radial-only Theorem 1.1 has a different conclusion and is not used.

The local file 2005.02897v2, Liaw-Martin-Treil, section 2, was read to cross-check conventions and singular Poisson divergence. It is not needed as a third carrying result: divergence follows directly from (P) in the proof. Targeted theorem-search queries did not recover the old non-arXiv JP theorem; the exact journal original supplies its grounding. Targeted web correction searches found no correction notice, without claiming such a search proves none exists.

## Proof

### 1. The given germ fixes the global sheet and both zero equations

All source functions in the statement are holomorphic on G x Gstar: on each compact product the compact source curve is separated from both coordinate projections, and the kernel, parameter logarithms, and each fixed-order derivative are uniformly bounded there. Their integrals therefore admit differentiation under the integral sign.

Write h=H o n and v0=V o n. Since h is not identically zero on the connected Riemann surface, its zeros form a discrete set D0. The quotient R=4pi v0/h is holomorphic on S\D0 and meromorphic on S. Removing a closed discrete set from a connected surface leaves a connected surface: a path between two points can be perturbed in finitely many small coordinate disks around the discrete points it meets. On O\D0 we have R=ell, so

    exp(R)=(z-a0)(w-conjugate(a0))                      (1)

there. The identity theorem extends (1) throughout S\D0. Its right-hand side is holomorphic and nonvanishing on S. If R had a pole of order r>=1 at a point of D0, then in a local coordinate its leading term c t^(-r), c!=0, would have real part tending to positive infinity along a suitable ray, so exp(R) would be unbounded near that point. This contradicts (1) and local boundedness of the right-hand side. Thus every singularity of R is removable. It equals ell throughout O, including zeros of h.

The identity V=HR/(4pi) on S follows from the quotient and continuity. Where h!=0 the determinant identity gives Vsharp=Hsharp R/(4pi). Continuity extends the latter identity across D0. Both identities concern this one R.

The nonvanishing coordinate functions on the simply connected disk have holomorphic logarithms with the stated base values. Since Z lies in G and the closed rho disk lies in D, |Z-a0|>rho; the reflected assertion gives |W-conjugate(a0)|>rho. Hence u=Re Lz>0 and v=Re Lw>0. By exponentiating and using (1), Lz+Lw-calR+2log rho is a constant in 2pi i Z. Its value at zero is zero, so

    A:=Lz+Lw=calR-2log rho.                            (2)

This proves that the log used in every subsequent estimate is the actual global sheet, not a pointwise principal logarithm of the coordinate product.

For clarity, the Herglotz representations require no growth hypothesis. For any positive harmonic function u on the disk, the measures u(r xi)dm(xi) have constant total mass u(0). A weak limit as r tends to one exists, and the Poisson formula on smaller disks identifies u with the Poisson integral of that limit. Fourier coefficients make the measure unique. The analytic kernel has this real part, and fixing its imaginary value at zero gives the displayed representation for each L_j.

### 2. Uniform control of the complete original source

Choose A0>=1 exceeding |a0| and all |a| for a in Gamma, and put

    T(z,w)=(|z|+A0)(|w|+A0).

For x>=0, comparison of binomial coefficients yields

    sum_(j>=0) (x^2/4)^j/(j!)^2 <= cosh x <= exp(x).

Also, for b>=0,

    sum_(j>=1) j b^j/(j!)^2
      = b sum_(ell>=0) b^ell/[ell!(ell+1)!]
      <= b sum_(ell>=0) b^ell/(ell!)^2.

Using h_j<=j and the exact definitions of E and Ec therefore gives constants depending only on k with

    |J(t)| <= exp(k sqrt|t|),
    |E(t)|+|Ec(t)| <= C(1+|t|)exp(k sqrt|t|).          (3)

We also need the fixed-geometry bound

    sup_(z in G) integral_Gamma |l_a(z)| |q(a)| ds_a < infinity.       (4)

Here is its justification, including the branch. The winding number of any closed loop in G about a in Gamma equals its winding number about a0: the entire connected set closure(D) lies in one component of the complement of the loop, and the winding number is constant there. Thus the ratio (z-a)/(z-a0) has zero winding on every loop, and its normalized logarithm exists. For sufficiently large |z| its logarithmic series gives l_a(z)=O(1/|z|) uniformly in a. On bounded z sets, Re l_a(z)=log|z-a|-log|z-a0|. The second term is uniformly bounded since a0 has positive distance from G. A compact embedded smooth curve admits finitely many uniform graph charts, implying

    length(Gamma intersect B(z,r)) <= C r

for all sufficiently small r>0 and all z. Layer-cake integration of log^-(|z-a|) is therefore uniformly finite. The positive logarithmic part is bounded on any fixed bounded z set.

The imaginary parts of the normalized l_a are uniformly bounded on those bounded z sets. Away from the compact boundary diagonal z=a the family extends continuously to the exterior closure. This extension is local analytic continuation at points with z!=a and z!=a0; the normalization at a fixed large z and zero winding fix its branch continuously in a. Near a boundary diagonal point, rotate a sufficiently small smooth graph chart so its slopes have absolute value less than, for example, 1/4. If a is in the source subarc and z is on the exterior side of the graph, z-a omits a fixed cone pointing to the interior side. The vectors thus lie in a sector of aperture strictly less than 2pi, on which a bounded argument branch exists. A bounded local argument for z-a0 exists as well. The difference between this local logarithm and the normalized one is a constant multiple of 2pi i on the connected exterior-chart times source-subarc parameter set. Finitely many charts cover the compact diagonal; off-diagonal compact sets are handled by the continuous extension. This gives a uniform bound. Multiplication by the bounded density q proves (4). Replacing z by conjugate(w) gives the identical integral bound for lstar_a(w) with either q or conjugate(q), since their moduli agree.

Define the full source corrections on S, with the values pulled back to the disk when desired, by

    s=V-p-HR/(4pi)
     =-integral_Gamma E(t_a)q ds
       +(1/(4pi))integral_Gamma J(t_a)[R+l_a(z)+lstar_a(w)]q ds,
    ssharp=Vsharp-p^(-1)-Hsharp R/(4pi)
     =-integral_Gamma Ec(t_a)conjugate(q) ds
       +(1/(4pi))integral_Gamma J(t_a)[R+l_a(z)+lstar_a(w)]conjugate(q) ds.

All terms of the actual source are retained. The inequality |t_a|<=T, estimates (3)-(4), and compactness of Gamma imply, for a fixed C>=1,

    |s|+|ssharp| <= C(1+T)(1+|R|)exp(k sqrt T).        (5)

The identities proved in step 1 give s=-p and ssharp=-p^(-1) on this same lifted curve. Consequently both signs of Re(lambda z+eta w) are bounded, and on the original disk

    |Re(lambda Z+eta W)|
       <= k sqrt T+log C+log(1+T)+log(1+|calR|),
    T=(|Z|+A0)(|W|+A0).                               (6)

The constants may depend on the fixed material and full source. No uniformity over obstacles is asserted. Inequality (6) is the full two-phase estimate of historical M001, rederived here rather than assumed as a native fact.

### 3. An absolutely continuous majorant for the actual sheet term

Since Re A>0, the function chi=Log(1+A), with the holomorphic logarithm on the right half-plane, satisfies |Im chi|<pi/2 and Re chi=log|1+A|>=0. This choice of Log acts on 1+A; it does not replace calR.

Write chi(zeta)=c0+sum_(n>=1)c_n zeta^n. Orthogonality on each circle gives

    integral_T |Re(chi(r xi)-c0)|^2 dm
      =integral_T |Im(chi(r xi)-c0)|^2 dm
      =(1/2)sum_(n>=1)|c_n|^2 r^(2n).

Boundedness of Im chi makes these sums uniformly bounded. The coefficients are square summable, and their L2 boundary sum chi_b satisfies chi(r xi)->chi_b(xi) in L2(m). Thus Re chi=P(h0 m), where h0=Re chi_b belongs to L2(m) and is nonnegative almost everywhere. The representation follows either by the Fourier coefficients or by taking the L2 limit in the Poisson formula on smaller disks.

Put c=2log rho. From (2), calR=A+c and |1+A|>=1, so

    1+|calR| <= (3+|c|)|1+A|.

Therefore the positive harmonic function

    B=log(3+|c|)+Re chi=P(b m),
    b=log(3+|c|)+h0 in L2(m),                          (7)

satisfies log(1+|calR|)<=B on the whole disk. Its representing measure is absolutely continuous. This reproduces C005's actual-sheet estimate inside the present proof.

### 4. One joint exceptional set for both singular densities

Set tau=sigma_z+sigma_w, and write tau=tau_ac+tau_s relative to m. If tau_s=0 the conclusion follows. Otherwise choose a Borel carrier N of tau_s with m(N)=0. Let f_z=d sigma_z/d tau and f_w=d sigma_w/d tau, choosing Borel representatives such that 0<=f_j<=1 and f_z+f_w=1 tau-almost everywhere. Then

    sigma_j^s=f_j tau_s.                              (8)

Indeed f_j tau_ac is absolutely continuous and f_j tau_s is singular; uniqueness of Lebesgue decomposition proves (8).

Use (P) with denominator tau to obtain

    u/Ptau -> f_z,       v/Ptau -> f_w                 (9)

tau-almost everywhere in each fixed non-tangential cone. Use its mutually singular version with denominator tau_s and numerators tau_ac, m, and b m. On a tau_s-full subset of N it gives

    Ptau_ac/Ptau_s ->0,
    1/Ptau_s ->0,
    B/Ptau_s ->0.                                    (10)

In particular Ptau ->infinity and B/Ptau ->0. Take the intersection of the full sets for these finitely many statements and for integer apertures M>=2 of the regions

    Gamma_M(xi)={zeta in Delta: |zeta-xi|<M(1-|zeta|)}.

Choose a Borel tau_s-full subset E of that intersection, also enforcing f_z+f_w=1 there. All subsequent assertions at a point of E hold throughout every fixed finite-aperture cone. The same E serves both coordinates. No uniform convergence rate across different points of E is used.

### 5. Any imbalance forces a finite angular imaginary limit

Let E_z={xi in E:f_z(xi)>f_w(xi)}. Fix xi in E_z and an integer M>=2. Equations (9)-(10) imply u->infinity and

    v/u -> r0=f_w(xi)/f_z(xi)<1,
    B/u ->0

throughout Gamma_M(xi). Choose a fixed r with r0<r<1. On a sufficiently short tail of this cone, v<=r u. The exact coordinate moduli give

    |Z-a0|=rho exp(u),
    |W-conjugate(a0)|=rho exp(v),
    |Z|+A0 <= C1 exp(u),       |W|+A0 <= C1 exp(v),
    T <= C1^2 exp(u+v),       log(1+T) <= C2+u+v.      (11)

The constants in (11) depend only on the fixed data. In (6) isolate Re(lambda(Z-a0)); the extra terms are bounded by |eta||W|+|lambda||a0|. Divide by |lambda|rho exp(u), which is nonzero because k>0. Equations (7), (11) show that the resulting right-hand side is bounded by a fixed sum of

    exp(-(1-r)u/2), exp(-(1-r)u),
    (1+u)/exp(u), B/exp(u).

Every term tends to zero. Since Z-a0=rho exp(Lz), this proves

    cos(Im Lz+arg lambda) ->0                         (12)

throughout the cone. A fixed choice of arg lambda is enough; it is a constant.

For epsilon>0 the truncated region Gamma_M(xi) intersect B(xi,epsilon) is nonempty and convex: the defining condition is |zeta-xi|+M|zeta|<M, a strict sublevel set of a convex function, intersected with a disk. Choose epsilon small enough that the absolute value in (12) is less than 1/2 throughout this region. The continuous real function Im Lz+arg lambda then takes values in the disjoint union

    union_(j in Z) (pi/3+j pi, 2pi/3+j pi).

The image of the connected region lies in one of those intervals. Every smaller truncated region is nonempty and contained in it, so the integer j cannot change as the tail shortens. Equation (12) now implies convergence to the unique zero pi/2+j pi in that interval. Thus Im Lz has a finite limit on this cone. The radial tail belongs to every Gamma_M(xi), so these limits agree for all M. Every finite aperture is contained in one integer-aperture cone. Hence Im Lz has a finite non-tangential limit at xi.

Define E_w={xi in E:f_w(xi)>f_z(xi)}. At such a point (9)-(10) give v->infinity, u/v->f_z/f_w<1, and B/v->0. Isolate Re(eta(W-conjugate(a0))) in (6), divide by |eta|rho exp(v), and use (11) with u and v interchanged. This yields cos(Im Lw+arg eta)->0. The same convex-tail and shared-radius argument proves a finite non-tangential limit of Im Lw at every point of E_w. This uses the same joint set E, not an independently selected exceptional set.

### 6. The localized circle-to-line exclusion

We prove the precise implication needed to finish. Let F be holomorphic on Delta with Re F>0 and Herglotz representation

    F(zeta)=i b0+integral_T (xi+zeta)/(xi-zeta) d sigma(xi),

where b0 is real and sigma is finite positive. Let Aset be a Borel set on which Im F has a finite non-tangential limit. Then

    sigma_s(Aset)=0.                                 (13)

If sigma_s=0 there is nothing to prove. Otherwise choose a Borel m-null carrier Ns of sigma_s. By (P) applied to m and sigma_s, P sigma_s ->infinity sigma_s-almost everywhere. Thus Re F=P sigma also tends to infinity there. Remove the sigma_s-null exceptional set, retaining the Borel set A_good inside Aset intersect Ns on which this divergence and the finite imaginary limit both hold. It is enough to prove sigma(A_good)=0.

Choose a closed circle arc I and a smaller closed arc J contained in the relative interior of I. Take a Cayley pole outside I. A finite collection of such smaller arcs J can cover T; the argument below is applied to each. Rotate the disk so the chosen pole is 1. Rotation changes neither normalized-arclength null sets nor non-tangential convergence, and the Herglotz kernel transforms by rotating its two arguments together.

For this rotated picture put

    phi(zeta)=i(1+zeta)/(1-zeta),
    tilde_sigma=phi_*(sigma restricted to I),
    d nu(t)=(1+t^2)d tilde_sigma(t).

The image phi(I) is a compact interval. Hence nu is finite positive, compactly supported, and satisfies the exact integrability hypothesis of (JP).

Let H_I(zeta)=integral_I (xi+zeta)/(xi-zeta) d sigma(xi). The complementary integral plus i b0 is holomorphic across a neighborhood of J and bounded there: dist(J,T\I)>0, and the complement measure is finite. Thus on A_good intersect J, Re H_I tends to infinity and Im H_I has a finite angular limit.

Write z=x+iy=phi(zeta), t=phi(xi); the inverses are zeta=(z-i)/(z+i), xi=(t-i)/(t+i). Direct substitution gives

    (xi+zeta)/(xi-zeta)
       = i t+i(1+t^2)/(z-t)
       = (1+t^2)y/[(x-t)^2+y^2]
           +i{(1+t^2)(x-t)/[(x-t)^2+y^2]+t}.

Consequently, with precisely the real-line convention in (JP),

    H_I(phi^(-1)(z))
       = Pnu(z)+i Qnu(z)+i integral_R t d tilde_sigma(t).            (14)

The final integral is finite because the support is compact. Non-tangential regions correspond under phi near each point of J. Explicitly,

    Im phi(zeta)=(1-|zeta|^2)/|1-zeta|^2,
    |phi(zeta)-phi(xi)|=2|zeta-xi|/(|1-zeta||1-xi|).

The denominators stay bounded above and away from zero near J. Hence distance to the boundary and distance to the chosen boundary point are changed by fixed local comparison constants; each cone maps into a cone, in both directions.

Equation (14) now gives Pnu->infinity and a finite limit of Qnu, so Qnu/Pnu->0 at every point of the Borel set Sigma=phi(A_good intersect J). Its Lebesgue measure is zero because m(A_good)=0 and phi is a smooth, locally Lipschitz diffeomorphism on I. By (JP), nu restricted to Sigma is absolutely continuous, and therefore nu(Sigma)=0. The positive weight satisfies 1+t^2>=1, so

    sigma(A_good intersect J)
       =tilde_sigma(Sigma)<=nu(Sigma)=0.

The finite covering by J proves sigma(A_good)=0 and (13). The larger arc restriction was essential: no integrability of a weighted pushforward of the whole circle has been assumed. No harmonic measure of an auxiliary domain or disk has been substituted for sigma.

### 7. Balance on the original circle

Apply (13) to F=Lz and Aset=E_z. It gives sigma_z^s(E_z)=0. On E_z one has f_z>1/2, so (8) gives

    tau_s(E_z) <= 2 sigma_z^s(E_z)=0.

Apply (13) to F=Lw and Aset=E_w. Since f_w>1/2 there, tau_s(E_w)=0. The complement of E already has tau_s measure zero. Thus f_z=f_w=1/2 tau_s-almost everywhere. Equation (8) yields

    sigma_z^s=(1/2)tau_s=sigma_w^s,

as measures on the original disk boundary. This completes the candidate proof.

## Scope and applicability audit

The theorem's antecedents keep the exact original source, reciprocal coefficient-one exponential phases, determinant component, physical germ, and based cover. The global quotient continuation and both lifted zero identities are proved in step 1. The full product growth bound is proved in step 2, including the normalized source-parameter logarithms and the true R term. Thus neither M001's AUTHOR status nor C005's AUTHOR status is silently upgraded to native acceptance; their relevant arguments are reproduced within the candidate.

The intended historical physical construction supplies precisely the datum S,n,O,s0,pi in the statement. This candidate does not assert, as a separately proved theorem, that every hypothetical original obstacle pair produces that datum: the existing construction/selection of the actual determinant branch and disk cover must retain its accurate historical/native status when the theorem is applied. No new failure of those stated hypotheses was found. The candidate does not need C-R, the finite-endpoint map B, source-face measure domination, finite zeros of q, or the O/W native facts.

The new proposed contribution relative to C005 is the verified-scope *application to be checked* of the localized JP theorem, joined to the relative positive-Poisson limits and the full-cone argument. Native fact_submit is still needed for this entire theorem before it is a building block. There is no claim here about vanishing common singular mass, original-m boundary half-order moments, zero Mixed mass, or the original single-plane-wave uniqueness target.
