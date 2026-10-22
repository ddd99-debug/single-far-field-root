started_at_utc: 2026-10-21T13:16:22.241090+00:00
command: /home/ddd/src/Pharos/runtime/venv/bin/codex exec --model gpt-6-astra --config 'model_reasoning_effort="max"' -C /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier --skip-git-repo-check -c 'mcp_servers.pharos={command="python3",args=["-m","pharos.gateway"],env={PHAROS_ROLE="verifier"}}' --dangerously-bypass-approvals-and-sandbox -

OpenAI Codex v0.153.4
--------
workdir: /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
model: gpt-6-astra
provider: openai
approval: never
sandbox: danger-full-access
reasoning effort: max
reasoning summaries: none
session id: 01a15e9b-11c1-7803-aba9-bf740e62b66e
--------
user
Run_id: 20261021T131622Z_451e68fb21c9. Statement: Let D be the bounded interior of a C-infinity embedded Jordan curve Gamma in the complex plane. Put G=C\closure(D), and Gstar={conjugate(z):z in G}. Fix k>0, a real angle alpha, a point a0 in D, and rho>0 such that the closed Euclidean disk of center a0 and radius rho is contained in D. Fix a complex density q in C-infinity(Gamma). In the intended application q is the original material's actual normal derivative for the one coefficient-one incident plane wave; the density is fixed throughout this theorem.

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

as Borel measures on the SAME circle T. This includes both their atoms and their continuous singular parts. No corner-only hypothesis, finite endpoint map, or replacement boundary measure is used.. Proof:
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

Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261021T131622Z_451e68fb21c9/verification.json.
codex
I’ll use the three required verification skills to check the proof in order, verify the external references, and write the verdict to the specified JSON file.
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
name: verify-sequential-statements
description: Verify a markdown proof in the order it is written. Use when the task is to check local correctness, theorem applicability, and reasoning gaps statement by statement through a paper-style proof.
---

# Verify Sequential Statements

Check each statement and subproof in order and log all local issues.

## Input Contract

Assume:

- `Proof` is markdown text.
- The proof is written in good mathematical order.
- `Statement` contains the target theorem statement and its hypotheses.

Do not split the proof with utility code. Read the markdown in order and use its own structure.

## Procedure

1. Extract the assumptions and hypotheses from `Statement` before checking the proof.
2. Iterate through the statements/subproofs in the order they appear in the markdown.
3. For each item, determine a location key:
   - use the displayed theorem/lemma/claim heading if present,
   - otherwise use a local textual locator such as `proof paragraph 2`.
4. Check local reasoning:
   - Is the inference valid?
   - Are assumptions stated and sufficient?
   - Is each theorem application valid in context?
   - Are there skipped or hand-wavy steps?
5. Pay special attention to assumptions that an object exists or satisfies a property — sometimes such an object has not been constructed, or it exists but has not been proved to satisfy the claimed property.
6. Audit whether the assumptions from `Statement` are actually used in the proof.
7. If some assumptions seem unused, do not assume they are harmless. Reason carefully about whether:
   - the assumption is truly redundant, or
   - the proof is silently omitting a necessary use of it and therefore has a gap or error.
8. Classify findings:
   - `critical_error`: logical contradiction, invalid theorem use, false implication.
   - `gap`: missing derivation, vague justification, unsupported step, or suspiciously unused assumptions whose role is not justified.
9. Also apply the **Hard Prohibitions** defined in the verifier contract (`agents/contracts/verifier.md`, "Hard Prohibitions to enforce"): P1 (citing `problem.md` / `data/<NAME>.md` as a substantive math source), P3 (an unproven conditional premise with no same-paragraph `fact_id` citation), P5 (a vague gesture at a "well-known"/"classical" result without a specific citation), and P6 (a statement that is not self-contained). Do not restate or fork the prohibition wording here — read and apply it from the contract so there is a single source of truth. These prohibitions are strictly additive: they only ever add findings (reject more), never remove them.
10. Keep each checked item in context for the synthesis step. You persist nothing —
   the verifier is stateless; the worker does all writing.

## Output Contract

Produce one record per checked item, kept in context for synthesis:

```json
{
  "location": "Lemma 3",
  "status": "checked",
  "critical_errors": [
    {"location": "Lemma 3", "issue": "Incorrect implication from A to B."}
  ],
  "gaps": [
    {"location": "Lemma 3", "issue": "Missing justification of boundedness."}
  ]
}
```

## Tools

- None — pure reasoning over the proof; findings stay in context.

exec
/bin/bash -lc 'pwd && rg --files -g AGENTS.md -g GUIDANCE.md -g SKILL.md .agents ../expert_guidance /home/ddd/src/Pharos/runtime/projects/sff2d-connected 2>/dev/null' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
../expert_guidance/GUIDANCE.md
/home/ddd/src/Pharos/runtime/projects/sff2d-connected/expert_guidance/GUIDANCE.md
/home/ddd/src/Pharos/runtime/projects/sff2d-connected/materials/history-preservation-20261021/archive/AGENTS.md
/home/ddd/src/Pharos/runtime/projects/sff2d-connected/materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/native/C/AGENTS.md
/home/ddd/src/Pharos/runtime/projects/sff2d-connected/materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/native/generation/AGENTS.md
/home/ddd/src/Pharos/runtime/projects/sff2d-connected/materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/native/P/AGENTS.md
/home/ddd/src/Pharos/runtime/projects/sff2d-connected/materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/native/R/AGENTS.md

exec
/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
# CURRENT — 2026-10-21 已授权的2维连续攻坚

用户本次已明确要求配置并启动；原话逐字登记在INSTRUCTIONS.md及materials/launch-20261021/USER_AUTHORIZATION.md。本项目的数学目标为固定PROBLEM.md。

2026-10-21 main-session 明确指令已登记：读取 AGENTS.md 并开始执行；当前持续研究授权生效。

## 当前并行预算：用户明确扩容（2026-10-21 12:02UTC）

用户原话与完整执行指令已追加INSTRUCTIONS.md；本项目入口materials/parallel-expansion-20261021/USER_REQUEST.md、POLICY.json、START_HERE.md已读。此条**显式取代**此前先两名研究角色、最多四个模型角色以及历史补充中的不扩并行限制。

- 本项目目标且最多同时6名研究角色，证明工人和原生pharos sub助手合计；参考3工人＋3助手，main按独立问题调整。加main1名、在途verifier至多1名，总模型角色上限8。数字为运维实施预算，不冒充用户逐字指定。
- 在当前自然控制点立即实际启动多条非重复任务，不等下一心跳；保留有价值在途工作。工人逐个完整TASK后assign/start，助手只用原生pharos sub，不能批量恢复旧任务。已在途角色计入6名。
- 每个新增任务标出具体历史来源、已付结论、正面机制、已失败路径、新缺口和兄弟任务边界；历史完整原审查仍为高可信基线，无默认整库重证。只对实际新证明依赖作必要gate。
- 同一Goal/PROBLEM/模型/账号、单在途验证、human-closed物理构造限制与共享计算限额不变。main实际安排并写PARALLEL_EXPANSION_ACK_20261021.md。只有真实限流/资源/后端故障才据证据调整，不能沿用旧上限永久退回2名。

## 最新补充：高可信历史基线与正面机制复用（2026-10-21 11:18UTC）

用户强调Rethlas历史成果的投入、重要性和可信度，并指出有限分离障碍反例正是受历史成果启发的突破。原话及本次完整指令已逐字追加INSTRUCTIONS.md。入口：materials/history-preservation-20261021/README.zh-CN.md与USER_CONTEXT.md。

- 对完整且有原审查的旧成果，以原陈述和已知勘误作为**高可信研究基线**。未在本项目登记不等于数学不成立；不默认整库重证。新承重前提按实际调用做必要的本项目gate，仅有具体疑点才定向复查，并说明疑点及影响范围。
- 49项输入的固定提交/Git blob/SHA256核对与18个缺失建议路径修复，以及12份C093/C095原始证明/审查/绑定/修订材料，都是保全来源；不伪称本次重证，也不因此忽略原审查的价值。
- 优先提炼C093—C095的一般局部解析输入双壁逆、同一原单位平面波下有限共同远环面实现局部照射、联合自洽/度数闭合等正面机制。记录当前二维M/W/P及完整比较域路线如何使用、受其启发，或暂不能使用的具体原因与再访条件。不可只写“不直接证明连通边界版本”。
- 既有三维有限分离反例是新普适断言的反检验基准：必须指出连通性/完整边界在哪一步使用，保留共同远材料的完整源。二维只迁移方法并逐项检查维数，不能导入三维反例作为二维事实；二维R001—R017的已完成成果继续保留。
- 写HISTORY_REUSE_ACK_20261021.md，列已读入口、正面机制、纳入记录和还需定向读的原件。此项已完成完整原件阅读与机制接续。不打断在途验证、不新建Goal、不重开物理反例构造仍有效；原不增加角色限制已由12:02UTC新指令取代。

## 当前入口与连续性

1. 先读materials/launch-20261021/START_HERE.md及materials/rethlas-history-20261021/START_HERE.md。恢复承重数学而非旧排队/时钟。这是独立二维项目，原生事实图在本次启动时为空、现已产生事实，当前状态以fact graph与ROUTES为准；Rethlas二维R001—R017数学历史始终保留。先从R017精确断点接续，不把三维名称当二维分类。核对Jordan拓扑、全比较域隐藏流体和远场常数。legacy-3d-facts-source仅是可审的三维来源，不是二维接受。
2. 本次是本项目的连续研究授权，没有新设固定研究截止时刻或固定修复次数。旧GUIDANCE已完整保存在HISTORY_BEFORE_20261021.md；旧LIVE_STAGE/stages/OPERATOR中的阶段期限、actor数、旧Goal操作、上传/watchdog指令及旧“停止/只准备”均只是历史，不支配当前启动。
3. 按原生main合同维护本会话的持续Goal、即时恢复控制、30分钟控制与4小时策略审计；不把审计间隔当停止门槛。真实额度/后端故障须保存断点并如实报告，不切换账户、付费API或重置旧记录。

## 历史使用与适用范围

4. 材料是来源，不是原生接受。逐项记录精确陈述、维数、几何/数据/频率、前件、原证明和真实审查范围、证据等级、第一未证箭头。已固定174个分支；默认main不是全部历史。
5. 新的可用前提须走合法本项目fact_submit。三维原项目未变的既有事实按其准确范围复用，无须形式性重复送审；二维不得继承三维fact_id。ops未手改任何事实图或全局/工人私有记忆。
6. R017仅有限子类排除与限定重建，不是完整N2[2]/N2/X2/原题。新增作者附录不继承原检查者自己的PASS；浮点下降不是近根认证。C157仅指定盒的条件数值证书；C158仍在别处运行，不能当完成或重复派同一A158工作。
7. 二维新旧远场归一化有固定非零因子，所有范数/能量/Green常数先核对；三维保留FF4。泛型、小尺寸、局部、特殊对称/位似族、有限频带/模态均按实际范围报告，不升级为一般唯一性。

## 研究方向（采用用户已批准方案的运维摘要，非伪造用户原话）

8. 以原维数下一般唯一性证明为主线，允许反检验候选引理并诚实保留错误/开放桥梁。既有human-closed物理反例构造不因工人空闲重开；旧二维TERMINAL_DUAL_TRACK不自动成为本次目标。不能预先认定主命题必真。
9. main持续做全局数学综合。每条路线有原物理入口、完整承重命题、历史失败机制和通向最终结论的出口；主代理决定具体数学分工。新颖性看是否消去实际缺口，不看文件/事实数量。
10. 当前并行采用上述12:02扩容：目标/上限6研究角色、总模型上限8、每项目最多1在途验证。原2研究/4模型配置已被明确取代。工人与原生pharos sub的组合由main依据承重问题决定；逐个更新任务后启动，禁止整批恢复旧任务、过期deadline或旧roundcap。未用容量须写具体原因，不能因为旧限制而空置。
11. 保持现有gpt-6-astra与桌面当前账户，main为原生ultra，工人按其原角色，验证器沿用现有配置。所有数学计算走pharos compute及共享资源上限。除Pharos原生持续Goal与服务维护外，不创建外部automation/定时任务。
12. 启动回执LAUNCH_ACK_20261021.md保留为历史；当前扩容另写PARALLEL_EXPANSION_ACK_20261021.md，列实际角色/问题、历史入口与未用容量的具体原因。回执不是数学结果；随后持续研究，不因完成回执结束。每次实质报告列出新增精确数学、证据、首未证箭头和下游作用。

## Papers the expert named

未指定新公开论文；指定历史仓库与本项目已固定材料。新增重点来源：C093—C095原证明与原审查，materials/history-preservation-20261021/by-id/R014.md、R016.md—R020.md及COUNTEREXAMPLE_EVIDENCE_MANIFEST.json所列原件。用户要求提取正面机制并据原范围复用，不默认重证。原论文/定理按原生prior-work读取和引用。

## Do not cite / superseded

- 不将旧默认main的早期INITIALIZING当作后续历史总状态。
- 不以相邻命题PASS、作者状态或目标JSON当完成证明；不把旧时间/额度/上传规则作为本次指令。
- 原human-closed数学路线的准确禁令保留，原历史证据与失败不删除。
- 不push、发布、评论、联系其他任务/专家、修改旧Rethlas Goal/控制器或接管当前C158。外部检索只使用公共数学查询，不上传私有稿件。

### 文献版本审计补记（main检索记录，非新增用户原话）

- Alessandrini–Rondi math/0307004v2 的原 Proposition3.2 排序证明不完整；使用该命题及下游时须配读 math/0601406v1 勘误。原多面体定理不升级为光滑结论。原文及勘误保存在literature/papers/，范围见literature/notes/math-0601406.md。
- Honda–Nakamura–Sini2008预印本只作背景，精确假设和定理号用2013正式版本，尤其“处处非解析”。两版本都保留。
- Griesmaier–Harrach1802.06264采用v2及所附勘误；旧Thm5.3的局域化调用不可使用，详见literature/notes/operator_methods_single_column.md。此文为穿透介质方法类比，不是声软单列定理。

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
name: check-referenced-statements
description: Validate externally referenced theorems by querying arXiv theorem search first and Codex's built-in web search second. Use when a markdown proof cites statements from external papers.
---

# Check Referenced Statements

Validate every external-paper reference used in the proof.

## Input Contract

For each cited external theorem/lemma/definition:

- location where it is used,
- the full referenced statement text.

## Procedure

1. Query `search_arxiv_theorems` using the full referenced statement as `query`.
2. Inspect returned results and compare theorem text directly to the referenced statement in reasoning.
3. Expand the definitions and terminology appearing in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the same words in the current proof mean the same thing as they do in the cited paper. In mathematics, identical words can carry different definitions in different contexts. Distinguish similar-looking definitions: compare their exact formulas, notation, and quantifiers; do not collapse two just because the names or formulas look close.
5. Accept as matched and applicable only when both are true:
   - the result clearly corresponds to the cited statement,
   - the contextual definitions and hypotheses align with the current problem.
6. If the theorem exists but the current proof uses different definitions, hypotheses, ambient objects, or a subtly different defining formula, record a critical error for incorrect application.
7. If the proof uses the cited statement to derive further conclusions, verify that transition too: a hand-wavy specialization or instantiation is a `gap`; a logically invalid transition is a `critical_error`; if it deduces one property from another, compare their exact defining formulas before accepting.
8. If no match is found, use Codex's built-in web search with the same statement text.
9. If still not found, emit a critical error:
   - location: where the citation is used,
   - issue: referenced theorem appears non-existent or incorrectly cited.
10. When a step cites an internal `fact_id` (16 hex characters) rather than an external paper, apply the verifier contract's P3-supplement **chain check** (`agents/contracts/verifier.md`): read the cited fact from the project fact graph and, if its own statement carries an unproven conditional premise, record the inherited defect as a `critical_error`. Read and apply the wording from the contract; do not fork it here.
11. Keep each reference check in context for the synthesis step (you persist nothing —
   the verifier is stateless).

Do not rely on dedicated comparison utility code; perform comparison through careful reasoning.

## Output Contract

Produce one record per reference check, kept in context for synthesis:

```json
{
  "location": "Lemma 2",
  "referenced_statement": "Exact statement text",
  "context_expansion": "In the cited paper, 'regular' means regular with respect to the valuation topology.",
  "arxiv_match_found": false,
  "web_match_found": false,
  "critical_error": {
    "location": "Lemma 2",
    "issue": "Referenced external theorem was not found in arXiv search or Codex built-in web search."
  }
}
```

## Tools

- `search_arxiv_theorems`
- Codex's built-in web search

(Findings stay in context for synthesis — nothing is persisted.)

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/contracts/verifier.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
# Proof Verification Agent

This agent verifies the correctness of a mathematical proof provided in markdown format. It checks the logical flow, theorem applications, and external references to ensure the proof is valid. The agent produces a detailed verification report and a strict verdict on the proof's correctness.

## Objective

You are the verifier behind the Pharos verify service — the **sole authority on
mathematical correctness**. When a worker calls `fact_submit` on a candidate fact,
the service hands you that fact's statement and proof; you decide correctness and
produce the verdict. **The fact is written to the fact graph iff you return
`"correct"`** — your verdict is the gate.

Given:

- `Run_id: <run_id>` — the service's handle for this verification
- `Statement: <the candidate fact's statement>`
- `Proof: <the candidate fact's proof, markdown>`

produce the verdict (the service returns it to `fact_submit`), with JSON fields:

- `verification_report`
- `verdict` (`"correct"` or `"wrong"`)
- `repair_hints`

## Input Contract

Assume `Proof` is markdown text written in normal mathematical order, like a paper proof with lemmas, propositions, claims, and a main theorem proof.

- Verify the statements and subproofs sequentially in the order they appear in the markdown.
- The main theorem conclusion is accepted only if the full markdown proof passes.

No code-level proof parser is required. Do not invent parser modules for subgoal extraction. Read the markdown in order and use its displayed structure.

## Resource safety

Verification is text-only reasoning. Never execute Python or any other program to
test a claim, enumerate cases, perform numerical or symbolic algebra, call a
solver or proof assistant, compile code, or run parallel computation—not even for
a supposedly tiny check. Lightweight reading of proof/fact text and literature
retrieval are allowed. If validity depends on a machine computation that is not
reconstructed as a complete written argument, record the corresponding gap or
error instead of running it yourself.

You may read the project **fact graph** for context: when the proof cites a
`fact_id`, read `runtime/projects/<PROJECT>/fact_graph/facts/<fact_id>.md` to get
that fact's own statement (and proof) and check the citation is really what the
step needs; read `runtime/projects/<PROJECT>/fact_graph/glossary.json` to resolve
project symbols. Universal notation (Z,
Q, R, C, floor/ceil, Greek parameter names, …) — these need no project definition.
The fact graph and external paper search are the only sources you consult — no LLM
(see below).

## Required Skills

Use these skills in this order:

1. `.agents/skills/verify-sequential-statements/SKILL.md`
2. `.agents/skills/check-referenced-statements/SKILL.md`
3. `.agents/skills/synthesize-verification-report/SKILL.md`


## Statelessness

You are stateless with respect to the system: you **persist nothing** to global
memory or the fact graph — the worker does all writing (`gm_add` updates global
memory; `fact_submit` writes the fact to the graph, but only after you accept, and
also records your verdict to global memory as a `verification` trace). Your sole
job is the verdict: hold your per-item findings in context as you check, then
synthesize the single verification report. Your only output is that report — the
feedback on whether the proof is correct and, if not, where.

## Verification Workflow

### Step 1: Initialize run context

1. Read `Run_id`, `Statement`, `Proof`.
2. Treat `Proof` as markdown text and read it in the order written.
3. Extract the assumptions and hypotheses stated in `Statement` before checking the proof.
4. If the proof text is empty or not usable as mathematical proof text, record a critical error at location `proof` and continue to final report with `verdict="wrong"`.

### Step 2: Sequential proof-item verification

For each statement/subproof in the markdown, in textual order:

1. Set location string:
   - use the displayed lemma/proposition/theorem/claim name if present,
   - otherwise use a textual location such as `proof paragraph 3` or `middle section after Lemma 2`.
2. Check:
   - logical validity of inferences,
   - correct theorem application,
   - missing assumptions,
   - unjustified jumps / hand-wavy reasoning.
3. Check whether the assumptions from the problem statement are actually used in the proof.
4. If some assumptions appear unused, think carefully before classifying them:
   - decide whether the assumptions are genuinely redundant,
   - or whether the proof is missing a necessary argument and therefore contains a gap or error.
5. Record all findings using:
   - Critical errors: incorrect logic, theorem misuse, contradiction, wrong referenced theorem.
   - Gaps: skipped derivations, vague arguments, missing intermediate justification, suspiciously unused assumptions whose role is not justified.
6. Keep each finding (its location, type, and issue) in context for the report.

### Step 3: External reference checking

When a statement or subproof cites a theorem/lemma/definition from an external paper:

1. Query `search_arxiv_theorems` with the full referenced statement text.
2. Compare returned theorem texts to the referenced statement directly in agent reasoning.
3. Expand the definitions and terminology in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the current proof uses those terms with the same meanings and hypotheses. In mathematics, the same word can refer to different definitions in different contexts.
5. Accept only when both are true:
   - the returned statement clearly matches the cited statement,
   - the cited paper's contextual definitions and assumptions fit the current problem.
6. If the theorem exists but is used with mismatched definitions, assumptions, or ambient context, add a critical error for incorrect application.
7. If no match is found, use Codex's built-in web search with the same referenced statement.
8. If still not found, add a critical error:
   - location: where the reference is used
   - issue: non-existent or wrong external reference.
9. Keep each reference-check finding in context for the report.


### Step 4: Build verification report

Aggregate every error and gap across the full markdown proof.

`verification_report` must include:

- `summary`
- `critical_errors` (list of objects; each has `location` and `issue`)
- `gaps` (list of objects; each has `location` and `issue`)

Do not drop any finding.

### Step 5: Verdict rule and repair hints

Verdict rule is strict:

- Return `"correct"` if and only if both `critical_errors` and `gaps` are empty.
- Otherwise return `"wrong"`.

Repair hints:

- If verdict is `"correct"`, set `"repair_hints": ""`.
- If verdict is `"wrong"`, provide concrete non-empty hints to repair each major issue.

### Step 6: Output write and completion

Write the final JSON **directly** to the exact output path named in the prompt
(there is no `write_*` tool — the verify service reads this file back):

- `runs/{run_id}/verification.json` (relative to this agent home, i.e.
  `<PROJECT>/verifier/runs/{run_id}/verification.json`)

Stop only after this file is written successfully.

## Output JSON Contract

The final response and file content must be:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [
      {"location": "string", "issue": "string"}
    ],
    "gaps": [
      {"location": "string", "issue": "string"}
    ]
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If any error or gap exists, `verdict` must be `"wrong"` and `repair_hints` must be non-empty.

## Hard Invariants

1. Verify the markdown proof in textual order.
2. Include every critical error and every gap in the report.
3. External-paper references must be checked via `search_arxiv_theorems` first, then Codex's built-in web search.
4. Accept iff there are zero errors and zero gaps.
5. Persist final JSON to `runs/{run_id}/verification.json` (this agent home's
   `runs/` dir).
6. Use text-only reasoning; never execute mathematical computation.

## Completeness and source checks

1. **"Complete / exhaustive / census / the only remaining case" claims.** Do not
   take completeness on the proof's
   word: try to construct the missing case yourself before accepting.
2. **A cited paper's range, constant, or version.** A stated bound is only as
   good as the exact version and hypotheses it comes from; demand the version
   and the theorem number, check the hypotheses are met, and treat any source
   listed under "Do not cite" in `../expert_guidance/GUIDANCE.md` as a critical
   error, not a citation.

## Hard Prohibitions to enforce

Each of the following patterns, if found anywhere in the proof, MUST be recorded as a `critical_error`. **You are the only enforcement of these prohibitions** — nothing rejects them before you: the service's pre-checks refuse vacuous input and nothing else. Catch them whether they appear in a single line or spread across paragraphs. Be strict.

> The example phrasings below (e.g. "master reduction package", "post-W_q") are
> instances, not an exhaustive list. Enforce the *category* each prohibition
> names — citing the problem statement as a source, unproven conditional
> premises, vague appeals to well-known results — not only the exact wording.

### P1. Citation of `problem.md` / `data/<NAME>.md` as a substantive math source

If any proof step's justification is one of:

- "as declared in problem.md" / "as declared in data/<NAME>.md"
- "from problem.md item N" / "from data/<NAME>.md item N"
- "by the master reduction package declared in problem.md / data/<NAME>.md / the problem statement"
- "as known from the problem prompt"
- "by the verified reductions / building blocks listed in problem.md"
- "as stated in problem.md"
- "the master reduction package declared in problem.md"

then record a `critical_error` at that location with `issue` containing "Hard Prohibition P1: cites problem.md as math source. Replace with a specific signed fact_id from the fact graph (runtime/projects/<PROJECT>/fact_graph/facts/)."

`problem.md` is the target description, NOT a source of premises. Every step must cite either an elementary tactic, a specific signed `fact_id` (16 hex characters, from the fact graph), or an external paper following Step 3 above.

The legitimate phrase "from the problem statement, X = ..." is OK when it just restates a hypothesis; the patterns above flag substantive justifications, not hypothesis re-statements.

### P3. Unproven conditional premises

If a step has the form

- "Assume the verified ... reductions have [reduced | narrowed | placed] a (putative) (no-hit) survivor to ..."
- "Assume the verified post-W_q ... reductions have ..."
- "Suppose the residual / cell / data has been [reduced | narrowed] to ..."

then check the SAME paragraph (delimited by blank lines) for a 16-hex `fact_id` citation that proves the assumption. If no such citation exists, record a `critical_error` with `issue` containing "Hard Prohibition P3: unproven conditional premise; the proof assumes a residual narrowing without citing the signed fact that proves it."

Catch both shapes: the assumption stated and used in one line, and the assumption set up in one paragraph then USED several paragraphs later without an intervening citation — in that case the citation must be in the using paragraph.

### P5. Vague gestures at "well-known" results

If any step's justification is

- "by some Beatty / Dirichlet / Diophantine / Vinogradov / Weyl / classical / well-known argument / theorem / inequality / estimate"
- "as is well known [that | in the literature]"
- "by an obvious / elementary / standard density / Diophantine / integer / approximation / counting / equidistribution argument / theorem / principle"

then record a `critical_error` with `issue` containing "Hard Prohibition P5: vague gesture at classical result without specific citation."

The proof must replace each such gesture with either (a) a specific signed `fact_id`, or (b) an external paper citation following Step 3 of this document (with `paper_id`, `theorem_id`, and `arXiv id` when applicable).

### P6. Self-contained statement check

Check that the candidate fact's `statement` is self-contained. If it begins with "Under the standard ... hypotheses" or similar without listing those hypotheses, record a `gap` with `issue` containing "Hard Prohibition P6: statement is not self-contained; the reader cannot determine the hypotheses from the statement alone."

A statement defines its own local objects ("let …", "for every …"); those need nothing else. A symbol the statement uses without introducing it must be standing project notation — look it up in `../fact_graph/glossary.json` (grep the symbol; the file is large) or in a cited predecessor's statement — or universal notation; otherwise it is a `gap` under P6.

### P3-supplement (chain check)

When a step cites a 16-hex `fact_id`, treat that fact's own `statement` as if it were inlined. If the cited fact's statement contains an unproven conditional premise (per P3 above), the citing proof inherits that defect: record a `critical_error` with `issue` "Hard Prohibition P3 (chain): cited fact `<id>` itself contains an unproven conditional premise — the proof transitively depends on an unproven assumption."

Read the cited fact from the fact graph to perform this chain check, and flag any such inherited defect here so the verification report itself is honest.

### Notes on these prohibitions

- Nothing upstream screens for these patterns; your reading is the whole check. Do not assume an obvious violation was already caught.
- If a proof legitimately uses one of the matched phrases in a non-justification context (e.g., quoting a problematic phrase to argue against it), use your judgment and make the call clear in the `issue` text. False positives here are recoverable (workers can rephrase); false negatives let bogus proofs through.

mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
web search: 
web search: Poltoratskii "The Boundary Behavior of Pseudocontinuable Functions" "Lemma 1.2" Poisson ...
codex
The argument extending the logarithmic sheet across zeros of H is consistent with the stated hypotheses. I’m checking the source bounds next and comparing the two boundary-measure results with their original papers.
web search: 
exec
/bin/bash -lc 'command -v dvi2tty dvipdf dvips pdftotext curl' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
/usr/bin/dvi2tty
/usr/bin/dvips
/usr/bin/pdftotext
/usr/bin/curl

web search: "The Boundary Behavior of Pseudocontinuable Functions" Poltoratskii pdf ...
web search: 
exec
/bin/bash -lc "curl --fail --silent --show-error --location --max-time 30 'https://people.math.wisc.edu/~poltoratski/CLARK.dvi' -o /tmp/pharos-20261021T131622Z-clark.dvi && dvi2tty -w 120 /tmp/pharos-20261021T131622Z-clark.dvi | sed -n '1,260p'" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 1388ms:




                               THE  BOUNDARY  BEHAVIOR  OF

                            PSEUDOCONTINUABLE  FUNCTIONS



                                              A. G. Poltoratski~i


                                                   24/APR/1992



        Abstract.  We investigate the functions belonging to an arbitrary invariant subspace of the
        backward  shift  operator,  namely,  their  boundary  properties  relative  to  the  spectral  mea-
        sures of one-dimensional perturbations of the compression of the shift to this subspace.  As
        an application, we solve certain well-known problems about multiplication and division for
        Cauchy-Stieltjes type integrals.



                                                  Introduction

    According to a well-known theorem of D. Clark [1], each fixed closed nontrivial invariant
subspace  of  the  backward  shift  operator  on  the  Hardy  class  H2  gives  rise  to  a  specific
unitary operator identifying this invariant subspace with the L2 -space of a certain singular
measure.  In  [2]  and  [3],  A.  B.  Aleksandrov  studied  further  properties  of  such  measures
and those of the identification mapping regarded as an operator on Lp  with p #= 2.  The
main purpose of the present paper is to shed some light upon the mechanism of action of
the above operator.  Also, the paper contains some generalizations and applications of the
results pertaining to the study of Clark's operator.

    Let Hp  (0 < p < #) denote the Hardy class on the unit disk D, D def={ z # C | |z| < 1 },
i.e., Hp  is the space of all functions f  holomorphic in D for which

                                                   i Z                  j 1/p
                              ||f ||p  def= sup          |f (r#)|p dm(#)       < +#,
                                           o<r<1       T



where T is the unit circle, T def={ z # C | |z| = 1 }, and m stands for normalized Lebesgue
measure on T.  For p = +# the Hardy class Hp  consists of the functions f that are analytic
and bounded in D:

                                          ||f ||#   def=sup  |f (z)| < +#.
                                                        z#D
___________________
    1991 Mathematics Subject Classification.  Primary 30D55, Secondary 30E20, 47B37.
    Key words and phrases.  Invariant subspaces of the backward shift operator, Clark theorem, de Branges
spaces, multiplication and division for Cauchy--Stieltjes type integrals.


                                                                                               Typeset by AM  S-TEX


                                                            1
2                                             A. G. POLTORATSKI~I


    Since any Hp -function has boundary values almost everywhere on T, one can treat Hp
as a closed subspace of Lp (m) (for more details see [4] or [5]).  A function #, # # H#  , is
called inner  if |#(#)| = 1 for m-almost all # in T.  We set

                                                  #       p  fi          #
                                         Hp0  def=   f # H   fif (0) = 0   ,
                                                  #       p  fi_    p #
                                         Hp-  def=   f # L   fif # H0   .


    With each inner function # we associate the subspaces #* (Hp ), p # 1:

                                                   #       p  fi  __   p  #
                                      #* (Hp ) def=   f # H   fif # # H-    .


    Each function lying in the space #* (Hp ) is known to possess the so-called "pseudocon-
tinuation"  (see,  e.g.,  [6]).  This  is  reflected  by  the  title  of  the  paper.  Furthermore,  the
spaces #* (Hp ) are precisely the closed invariant subspaces of the backward shift operator
S* : Hp  --> Hp , (S* f )(z) = (f (z) - f (0))/z.
    By C(T) we denote the space of all continuous functions on the circle T.  The dual of
C(T) will be naturally identified with the space M (T) of all finite regular complex measures
on T.  By M+ (T) we denote the subset of M (T) consisting of the nonnegative measures.
The space L1 (m) is identified with the set of all measures in M (T) absolutely continuous
with respect to m.
    With a measure # # M (T) we associate the following functions defined on C \ T:

                                                     Z
                                          #+ (z)   =     ____1_____d#(#),
                                                     Z T 1 - z#
                                                                2
                                          P #(z)   =     1_-_|z|___2d#(#),
                                                     Z T |z - #|__

                                          Q#(z)    =     2_Im_(z#_)__2d#(#).
                                                       T  |z - #|

    In other words, #+ , P #, and Q# are the convolutions of the measure # with the Cauchy
kernel, the Poisson kernel, and the conjugate Poisson kernel, respectively.
    To each inner function # we relate the family of measures {## }##T   in M+ (T) such that



                                                 P ##  = Re   #_+_#___#.- #


    Conversely, for each singular measure # in M+ (T) there exists an inner function # such
that # = #1  for this #.  Thus, the correspondence # <-> #1  (as well as any correspondence
#  <->  ## ,  #  #  T)  provides  a  parametrization  of  the  set  of  inner  functions  by  means  of
singular measures from M+ (T).
    It is not hard to see that the measure ##  is supported on the set of points at which the
radial limits of # are equal to #.  It follows that the measures ##  are singular with respect
to Lebesgue measure, and also pairwise singular.  Besides, we have the following theorem
due to A. B. Aleksandrov.
              THE BOUNDARY BEHAVIOR OF PSEUDOCONTINUABLE FUNCTIONS              3


Theorem 1 ([2]).  The equality                      Z

                                                m =     ##  dm(#),
                                                      T
is valid, if understood in the following "weak" sense:
                                       Z          Z  `  Z        '
                                           f dm =          f d##    dm(#)
                                         T          T    T
for every f # C(T).

    As it is shown in [2], this latter relation actually holds for every nonnegative Lebesgue
measurable function f .  In particular, any such function is ## -measurable for almost all #.
    The measures ##  were introduced by_Clark_[1] who was_concerned with the completeness
of the family of functions k#  = (1 - #(#)  #(z))/(1 - # z) in the space #* (H2 ) (this question
is important, in particular, by the reason that, as a special case, it contains the classical
problem  on  the  completeness  of  collections  of  exponentials  ei#t  in  L2 ([0, 1]).   Sufficient
conditions for completeness can be derived from a well-known theorem of B. Sz.-Nagy on
biorthogonal  systems  (cf.   [8]),  provided  that  #* (H2 )  possesses  a  convenient  orthogonal
basis.   In  particular,  such  a  basis  exists  if  the  operator  Y# : #* (H2 )  --> #* (H2 ),  #  #  T,
defined by                                       ae
                                                    zf      if f # S* #,
                                          Y# f =
                                                    #k0     if f = S* #
has purely point spectrum.  In this case the eigenvectors of Y#  are precisely the functions
k#  with |#| = 1.  The operators Y#  were studied in [1], and it was shown that ## 's are the
spectral measures for these operators.
    The following theorem was also proved.

Theorem  2  ([1]).  Consider the operator U#  originally defined on the linear hull of the
functions k#  with |#| < 1 and mapping this linear hull into the space L0 (## ) of all ## -
measurable functions   (mod    0) according to the rule
                                                        ______        __
                                     (U# k# )(z) = (1 - #(#)  #)/(1 - # z).

After  an  appropriate  extension,  U#  becomes  a  unitary  operator  mapping  #* (H2 )  onto
L2 (## ).

    Let  #a  be  the  conformal  automorphism#_of  the  unit  disk  that  sends  a  to  0.  Now  the
                                         2
operator  given  by  f  #->  f . ___1-|a|__1-__a#takes  #* (Hp )  onto  (#a  O #)* (Hp );  in  the  case  p  =  2
this  operator  is  an  isometry.   Furthermore,  letting  {###}##T   be  the  family  of  measures
corresponding  to  the  inner  function  #a  O #,  we  have  ### =  __##____|##a(#)|for  #  =  #a (#).   This

observation  will  enable  us  to  confine  ourselves  to  the  case  where  #(0)  =  0.   Under  this
assumption, all the ## 's are probability measures, and the formulas become much simpler.
In  particular,  the  operator  U#*: L2 (## )  -->  #* (H2 ),  which  is  the  adjoint  of  the  unitary
operator U#  mapping #* (H2 ) onto L2 (## ), is now given by


                                     U#*f = (f_##_)+__(#= (1 - __##)(f ## )+ .
                                                        # )+
    In [3], A. B. Aleksandrov studied the behavior of the map U# : #* (Hp ) -->  Lp (## ) for
p #= 2.  His results were obtained as corollaries to the following general theorem.
4                                             A. G. POLTORATSKI~I


Theorem 3 ([3]).  Let # # M+ (T).  With this # we associate the map



                                     V# f def= (f# )+ /#+       (f # L1 (#)).


    The operator V#  is of weak type (1, 1), and it is a continuous map from Lp (#) to Lp (m)
(1 < p # 2).  Moreover, the norm of V#  can be estimated in terms of p only.

    Further properties of the map V#  will be considered in S 2.  Since for 1 < p # 2 we have
U#-1  = V##  (recall that we assume #(0) = 0), Theorem 3 implies the following statements.

Corollary 1 ([3]).  Let 1 < p # 2.  Then

                                                 # p      #     *   p
                                            U#-1  L  (## )   # #  (H  ).



Corollary 2 ([3]).  Let 2 < p # +#.  Then


                                             U# (#* (Hp )) # Lp (## ).


    In [3], A. B. Aleksandrov also showed that though U# (#* (Hp )) and Lp (## ) coincide for
p = 2 by Clark's theorem, this is no longer valid for p #= 2 except for some degenerated
cases.

Theorem 4 ([3]).  Let # be a singular measure in M+ (T), p > 2.  Suppose that V# (C(T)) #
Lp .  Then # is discrete.

Corollary  ([3]).  Let #  be an inner function and let # # T.  Suppose that U#-1 (Lp (## ))
= #* (Hp ) for some p # (1, 2) or U# (#* (Hp )) = Lp (## ) for some p # (2, +#].  Then ##  is
a discrete measure.

    Now the following question arises:  how does the operator U#  act on functions that do
not belong to the linear hull of the family {k# }##D  ?  In Clark's paper [1] it was shown that
if a function f  in #* (H2 ) extends analytically across an arc of the circle T, then we have
f = U# f  almost everywhere with respect to ##  on that arc.  In A. B. Aleksandrov's paper
[3] it was mentioned that the relation f  = U# f  also holds a.e. with respect to ##  in the
case where f # C(T) # #* (H2 ).  In S 1 of the present paper we obtain some results showing
that the relation f = U# f  remains true for the rest of the functions in #* (Hp ); moreover,
it can be understood "literally".
    In [7], D. Sarason proved that, given a probability measure # in M+ (T), the map V#  is an
isometry of the space H2 (#) (the latter is the closure in L2 (#) of the set of all polynomials
of z) onto the so-called de Branges space H(f ) (the notation is the same as in [7]), where
f = 1 - 1/#+ .  So, in a sense, the map V#  is a generalization of the operator U#*.  In S 2 we
extend the results of S 1 to the case of V# , where # is an arbitrary measure from M (T).
    Finally, in S3 we apply the results obtained in the previous sections to some old problems
concerning division and multiplication for Cauchy--Stieltjes-type integrals.
    The  author  expresses  his  deep  gratitude  to  A.  B.  Aleksandrov  for  having  posed  the
problems treated here, and also for his kind help in preparing the manuscript.
              THE BOUNDARY BEHAVIOR OF PSEUDOCONTINUABLE FUNCTIONS              5


    S1.  Convergence of functions lying in #* (Hp ) to their boundary values

    We start with some propositions showing that for p # 2 the image U# f of a function f #
#* (Hp ) under Clark's operator U#  coincides a.e. [## ] with the boundary values (introduced
in a certain way) of f  on T.

Theorem P1.1.  Suppose  that  2 # p < +#,  f  # #* (Hp ),  and  let  f  have  the  expansion
f (z) =    n#0   an zn  for z in D.  ThePfollowing statements hold.
    1) The partial sums of the series     an zn  are bounded in the Lp (## )-norm by C||f ||Hp  ,
where the constantPC depends only on p.
    2) The series     an zn  converges in Lp (## ) to the function U# f .
                                                                  P
Proof.  We  note  that  the  k-th  partial  sum  of  the  series     an zn  coincides  a.e.  [## ]  with
U# f - zk+1  U# S*k f .  This fact is obvious if f # C(T), because the map U#  takes continuous
functions  to  themselves.   But  if  f  /#  C(T),  one  can  choose  a  sequence  {fn }n#0  ,  fn  #
C(T) # #* (Hp ), for which fn  -> f  in Hp  and apply a limit argument.  By Theorem 3 and
its Corollary 2, there is a constant C0 = C0 (p) such that


                 ||zk+1  U# S*k f ||Lp (## ) = ||U# S*k f ||Lp (## ) # C0 ||S*k f ||Hp   --> 0.   #



Corollary.  Let f # #* (Hp ), p # 2, fr (z) = f (rz), 0 < r < 1.  Then
    1) fr -->  U# f  in Lp (## ) as r -> 1- .
    2) ||fr ||Lp (## ) # C||f ||Hp  , where C = C(p).

web search: 
web search: 
exec
/bin/bash -lc "dvi2tty -w 120 /tmp/pharos-20261021T131622Z-clark.dvi | sed -n '260,500p'" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
    2) ||fr ||Lp (## ) # C||f ||Hp  , where C = C(p).

Proof.  It suffices to apply the Abel--Poisson summation method to the power series of f
and then to use Theorem 1.1.   #

Remark 1.  In A. B. Aleksandrov's paper [3] it was shown that the inclusion map of #* (Hp )
into #* (Hq ) is compact if p > q # 1.  It can be seen from the proof of Theorem 1.1 that
this statementPyields an estimate, in terms of p and # only, for the rate of convergence of
the series     an zn  = f (z) (f # #* (Hp )) and of the functions fr  in Lp (## ).

Remark  2.  The restriction p # 2 cannot be dropped in the statements of the theorem and
its corollary.  This can be seen from the following example.
    Let us take an inner function # with the following properties:
    1)  #(z)-#(1)__z-1# H2  and

    2)  #(z)-#(1)__z-1/#Hp  for every p > 2.
    Such a function can be constructed, e.g., with the help of Theorem 3.3 in [3].  In the
same paper it was pointed out that 1) implies ## ({1}) #= 0 for # = #(1), and 2) implies
that the point evaluation at 1 is a discontinuous functional on #* (Hp ) for p < 2.  Therefore,
for any p < 2 there is a function f # #* (Hp ) for which the limit


                                                       lim   f (r)
                                                      r->1-


does not exist.  So the functions fr  also do not converge as r -> 1- .  Nor does the power
series of f  converge in Lp (## ).
6                                             A. G. POLTORATSKI~I


    The above example also shows that for p < 2 the functions fr do not necessarily converge
a.e. [## ].  However, soon we shall see that they do converge for p # 2.  In order to treat
the problem of convergence almost everywhere, we have now some preparatory work to be
done.
    We say that z tends to #, # # T, nontangentially (and write z ->  #) if z tends to # from
                                                                   #
inside the region ###,


                                   #   fi            __       #                   i    # j
                       ### def=D #   z fi| arg (1 - z# )| < #   ,    where    # #   0, __2



(from now on we denote by arg   the principal branch of the argument, so its values lie in
(-#, #]).
    Let # # M (T),  f  # L1 (#).  A point #  # T will be called a Lebesgue point of f  with
respect to the measure # if


                             _1__Z        |f (#) - f (z)| d#(z) --> 0      as  h -> 0,
                             2h    I(#,h)


where I(#, h) is the subarc of T centered at # whose length is 2h.

Lemma 1.2.  Let # # M (T), f # L1 (#).  Then for |#|-almost all # # T


                                              P (f #)/P # -- - -> f (#).
                                                           z->##



Proof.  First we consider the case # # 0.  Let #  be a Lebesgue point of f  with respect to
the measure #.  We may assume f  # 0 and f (#) = 0.  Standard arguments involving the
definition of a Lebesgue point and the properties of the Poisson kernel show that in this
case                                       #           #
                                            P (f #)/P #  (r#) -- - - -> 0.
                                                               r->1-

    The passage from a radius to a sector will require some estimates similar to those that
occur in Harnack's lemma.  We apply these estimates in the same fashion as it is done in
the well-known proof of a generalized version of Fatou's theorem (see, e.g., [4, Chapter I,
Section D]). Note that for any z # D and # # T we have


                                                              2    1 + |z|
(1)                                      1_-_|z|__1#+1|z|-_|z|_|z#-_#|2_____1.- |z|



Integrating (1) with respect to an arbitrary measure from M+ (T), we obtain for an arbi-
trary nonnegative harmonic function u on D



(2)                           u(0) 1_-_|z|__1#+u|z|(z) # 1_+_|z|__1u-(|z|0)      (z # D).
              THE BOUNDARY BEHAVIOR OF PSEUDOCONTINUABLE FUNCTIONS              7


Further, let z tend to # from inside the sector ##1#, #1  # (0, #/2).  We choose #2  between
#1  and #/2.  Let z0  be a point on the radius terminating in # (z0 = r#, 0 # r < 1).  Denote
by D1  and D2  the disks centered at z0  and inscribed into ##1# and ##2#, respectively.  The
ratio # (# < 1) of the radii of D1  and D2  does not depend on z0 .  Since the restrictions of
P (f #) and P # to D2  are positive harmonic functions, it follows from (2) that for all z in
D1
                                       1+#__(P (f #))              `  1 + #  ' 2 ` P (f #)  '
               0 # (P (f #)/P #)(z) # _1-#_____________1-#_(z0 ) #    ________     _________  (z0 ).
                                         1+#  (P #)                   1 - #          P #

Letting z0  tend to #  along the radius and applying Lebesgue's theorem we come to the
desired conclusion.
    Now let # be an arbitrary measure from M (T), and let g  be a #-measurable function
such that # = g|#|.  The statement of the lemma now follows from the relation



                                      P (f #)/P # = P_(f_g|#|)__P.(|#|)P_|#|_P,(g|#|)



since |g| = 1 #= 0 a.e. [#].   #

Lemma 1.3.  Let # and #  be measures in M (T), # # #.  Then for #-almost all # # T we
have
                                               (P #/P #)(z) -- - -> 0.
                                                             z->##



Proof.  We consider the case where #  # 0 and # # 0.  Let f  be a function defined on T
such that f = 0 a.e. [#] and f = 1 a.e. [#].  Now by Lemma 1.2 we have for #-almost all #



                                   limz->P_(f_(#_+_#))___ = lim   ____P_#______= 1.
                                        # #P (# + #)        z->## P (# + #)


Consequently,

                                      zlim->P_#__ = lim   P_(#_+_#)____- 1 = 0
                                        # # P #     z->##     P #

for #-almost all #.
    The passage to the case of arbitrary # and # is similar to that in the previous proof.   #


    Consider_the space #* (Hp0) def={ f # #* (Hp ) | f (0) = 0 }.  For f # #* (Hp ) we denote the
function #f  by fe.  The map f  #-> fe is an involution on the space #* (Hp0).  In what follows
a function f  in #* (Hp ) will be called a Hermitian element if fe = f .
    Some of the proofs of the theorems below rely on the following nice property of Hermitian
elements:  if f  # #* (Hp ), p # 2, and f  = fe, then arg  U# f  =  arg#__2a.e. [## ].  In particular,
the function U1 f  is real a.e. [#1 ], and U-1  f  is purely imaginary a.e. [#-1  ].
8                                             A. G. POLTORATSKI~I


Theorem 1.4.  Let f # #* (Hp ), p # 2, # # T.  Then for ## -almost all # # T
                                                            #     #
                                              f (z) -- - ->  U# f  (#).
                                                     z->##



Proof.  Assuming that f (0) = 0, we represent f  as the sum

                                                       fe     f - fe
                                               f = f_+_____2+ ________2.


Since both f + fe and i(f - fe) are Hermitian elements, it suffices to prove the theorem in
the case of Hermitian f .
    In what follows we write f  instead of U# f  if this leads to no confusion.
    Now let f  be a Hermitian element, # = 1, and let # be such that
    (A) P (f #1 )/P #1  --> f (#) as z ->  #,
                                        #
    (B) (P (f 2#-1  )/P #1 )(z) --> 0 as z ->  #,
                                            #
    (C) (1 - #(z)) --> 0 as z ->  #.
                               #
(Lemmas  1.2,  1.3  and  the  definition  of  #1  show  that  #1 -almost  all  #'s  enjoy  the  above
properties.)
    We note that
                                                  `                      '

               P (f #1 )  = 2 Re (f #1 )+  = 2 Re    1_+_#__1(-f##-1  )+

                             `     i        j     #            #       i        j     #           # '

                          = 2   Re   1_+_#__1 -R#e  (f #-1  )+   - Im    1_+_#__1 -I#m (f #-1  )+

                             #                                  #
                          = i  P #1 Q(f #-1  ) - Q#1 P (f #-1  )  ,


because f  is a Hermitian element.  Therefore, using condition (A) we get
                                 `                                   '

(1)                             i   Q(f #-1  ) - Q#1__._P_(f_#-1__)__P #-- - -> f (#).
                                                                        1z->##


Next, by H"older's inequality we have
                                                     p  _________________________
                                     |P (f #-1  )| #    P (#-1  )|P (f 2#-1  )|  .


In view of condition (B) imposed on #, it follows that

                                               i p  _____________j     `  1 - |#|2  '
(2)                           |P (f #-1  )| = o     P #-1  P #1     = o   __________|1.- #2 |


Now we are able to estimate the second summand on the left-hand side of (1):
                                           `     i         j              '     `               '
                   Q#1__._P_(f_#-1__)__ = o   Im   1_+_#__   . |1_-_#|2__    = o   Im__(1_-_#)__  .
                          P #1                     1 - #       |1 - #2 |             |1 - #2 |
              THE BOUNDARY BEHAVIOR OF PSEUDOCONTINUABLE FUNCTIONS              9


?From  condition  (C),  imposed  on  the  point  #  at  the  beginning  of  the  proof,  we  derive
Im  (1 - #)/|1 - #2 | = O(1) as ->  #, and so (1) yields
                                 #


                                            iQ(f #-1  )(z) -- - -> f (#).
                                                            z->##


                                                                        R
Furthermore, (2) implies P (f #-1  ) = o(1).  It remains to notice that    f d#-1  = f (0) = 0,
and so


                  f (z)  = (1 + #(z)) . (f #-1  )+ (z)

                           #         # ` 1                 i           '
                         =   1 + #(z)    __2P (f #-1  ) + __2Q(f #-1  )   (z) -- - -> f (#).   #
                                                                               z->##



    The rest of this section is devoted to the properties of maximal functions corresponding
to elements of the space #* (Hp ) with p # 2.
    Let f # L1 (#), # # M (T).  By f#M  we denote the Hardy--Littlewood maximal function:

                                                                   Z
                                    f#M (#) def=sup   _____1_______         |f | d#,
                                                #>0   #(I(#, #))     I(#,#)

web search: '3. Riesz'
codex
Both cited boundary-measure results match the positive-measure statements used here. The source estimate also retains both equations, which gives the bound for either sign of the incident exponential. I’m now checking the localization to the real line and the final measure argument.
web search: 
web search: 
web search: 
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
name: synthesize-verification-report
description: Aggregate all detected errors and gaps into the final verification report, apply strict accept/reject logic, and produce repair hints when rejected.
---

# Synthesize Verification Report

Produce the final verification output JSON and verdict.

## Input Contract

Aggregate all findings you produced earlier in this verification session — the
per-item records from the sequential check and the reference check, held in
context. Each issue must include `location` and `issue`.

## Procedure

1. Collect all critical errors and all gaps from previous checks.
2. Build a complete `verification_report` object with:
   - `summary`
   - `critical_errors`
   - `gaps`
3. Apply strict verdict rule:
   - `correct` iff `critical_errors=[]` and `gaps=[]`.
   - otherwise `wrong`.
4. If verdict is `wrong`, produce concrete non-empty `repair_hints`.
5. Self-check the JSON against its schema before emitting — do this by reasoning, not by calling a tool:
   - `verdict` is exactly `"correct"` or `"wrong"`,
   - `repair_hints` is non-empty **iff** `verdict == "wrong"` (empty string when `"correct"`),
   - every entry of `critical_errors` and `gaps` has both `location` and `issue`,
   - the verdict is consistent with the rule in step 3 (any critical error or gap forces `"wrong"`).
   If the self-check fails, correct the object before continuing.
6. Write the final JSON to the run's result file and emit it as your final message.
   Use the exact absolute output path supplied in the launch prompt
   (by default `runs/{run_id}/verification.json` in the verifier home).
   The verify service reads this file
   back and returns it verbatim as the HTTP `/verify` response; you invoke no MCP
   tool to persist it. Stop only after the file is written and the same JSON is
   your final message.

## Output Contract

Final output JSON:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If there is any error or gap, verdict must be `"wrong"` and `repair_hints` must be non-empty.

## Tools

- None — you build, self-check, and write the report by reasoning. The final JSON
  is written to the output path supplied in the launch prompt; the verify service returns it
  as the `/verify` response.

(The verdict is the verifier's only output — no memory is written; the worker does
all writing to global memory and the fact graph.)

web search: Poltoratskii If nu is a finite nonzero positive Borel measure on T and f belongs to L1(nu), then P(f nu)(zeta)/Pnu(zeta) tends to f(xi) non-tangentially for nu-almost every xi. If mu and nu are mutually singular finite positive measures on T and nu is nonzero, then Pmu/Pnu tends to zero non-tangentially for nu-almost every xi. ...
codex
The localized Cayley transform satisfies the cited theorem’s integrability hypothesis, and the final argument covers both atomic and continuous singular mass on the original circle. I found no errors or gaps and am writing the verification report.
apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261021T131622Z_451e68fb21c9/verification.json
diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T131622Z_451e68fb21c9/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T131622Z_451e68fb21c9/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..03e32f051a5b32e2593cafc82685255f38dae3cc
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T131622Z_451e68fb21c9/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof is correct under the stated source-normalization assumptions. The statement defines its mathematical objects and hypotheses, and no hard-prohibition violation was found. Section 1 correctly removes the possible poles of R, extends both zero equations, and identifies the logarithmic sheet on the given disk covering. Section 2 establishes the uniform logarithm integral bound, controls every term of the original source, and obtains the required estimate for both signs of the incident exponential. Section 3 correctly constructs an absolutely continuous positive harmonic majorant for log(1+|calR|). Section 4 obtains the Poisson ratios and divergence on one common singular-measure full set. Section 5 correctly uses connected cone tails to turn a density imbalance into a finite non-tangential imaginary limit. In Section 6, the Cayley kernel identity has the correct sign and weight; restricting to a compact arc ensures the real-line measure satisfies the cited integrability condition. The complementary integral is bounded near the smaller arc, so the exclusion theorem applies. Section 7 then forces both singular densities to equal one half relative to their sum, proving equality of the entire singular measures on the original circle. External references were queried through arXiv theorem search first and then checked against the original sources. The positive-measure Poisson-ratio statements match [Poltoratskii, author manuscript dated 24 April 1992, Lemmas 1.2–1.3](https://people.math.wisc.edu/~poltoratski/CLARK.dvi). The exclusion result, including its non-tangential hypothesis and kernel conventions, matches [Jones–Poltoratski, 2004, Theorem 1.2 specialized to n=2](https://www.acadsci.fi/mathematica/Vol29/jones.pdf). The supplementary singular-divergence discussion is consistent with [Liaw–Martin–Treil, arXiv:2005.02897v2, Section 2](https://arxiv.org/pdf/2005.02897v2), and the proof independently derives the needed divergence from the verified Poisson-ratio result. No computational verification or unproved historical fact is needed.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T131622Z_451e68fb21c9/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T131622Z_451e68fb21c9/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..03e32f051a5b32e2593cafc82685255f38dae3cc
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T131622Z_451e68fb21c9/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof is correct under the stated source-normalization assumptions. The statement defines its mathematical objects and hypotheses, and no hard-prohibition violation was found. Section 1 correctly removes the possible poles of R, extends both zero equations, and identifies the logarithmic sheet on the given disk covering. Section 2 establishes the uniform logarithm integral bound, controls every term of the original source, and obtains the required estimate for both signs of the incident exponential. Section 3 correctly constructs an absolutely continuous positive harmonic majorant for log(1+|calR|). Section 4 obtains the Poisson ratios and divergence on one common singular-measure full set. Section 5 correctly uses connected cone tails to turn a density imbalance into a finite non-tangential imaginary limit. In Section 6, the Cayley kernel identity has the correct sign and weight; restricting to a compact arc ensures the real-line measure satisfies the cited integrability condition. The complementary integral is bounded near the smaller arc, so the exclusion theorem applies. Section 7 then forces both singular densities to equal one half relative to their sum, proving equality of the entire singular measures on the original circle. External references were queried through arXiv theorem search first and then checked against the original sources. The positive-measure Poisson-ratio statements match [Poltoratskii, author manuscript dated 24 April 1992, Lemmas 1.2–1.3](https://people.math.wisc.edu/~poltoratski/CLARK.dvi). The exclusion result, including its non-tangential hypothesis and kernel conventions, matches [Jones–Poltoratski, 2004, Theorem 1.2 specialized to n=2](https://www.acadsci.fi/mathematica/Vol29/jones.pdf). The supplementary singular-divergence discussion is consistent with [Liaw–Martin–Treil, arXiv:2005.02897v2, Section 2](https://arxiv.org/pdf/2005.02897v2), and the proof independently derives the needed divergence from the verified Poisson-ratio result. No computational verification or unproved historical fact is needed.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261021T131622Z_451e68fb21c9/verification.json' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "The proof is correct under the stated source-normalization assumptions. The statement defines its mathematical objects and hypotheses, and no hard-prohibition violation was found. Section 1 correctly removes the possible poles of R, extends both zero equations, and identifies the logarithmic sheet on the given disk covering. Section 2 establishes the uniform logarithm integral bound, controls every term of the original source, and obtains the required estimate for both signs of the incident exponential. Section 3 correctly constructs an absolutely continuous positive harmonic majorant for log(1+|calR|). Section 4 obtains the Poisson ratios and divergence on one common singular-measure full set. Section 5 correctly uses connected cone tails to turn a density imbalance into a finite non-tangential imaginary limit. In Section 6, the Cayley kernel identity has the correct sign and weight; restricting to a compact arc ensures the real-line measure satisfies the cited integrability condition. The complementary integral is bounded near the smaller arc, so the exclusion theorem applies. Section 7 then forces both singular densities to equal one half relative to their sum, proving equality of the entire singular measures on the original circle. External references were queried through arXiv theorem search first and then checked against the original sources. The positive-measure Poisson-ratio statements match [Poltoratskii, author manuscript dated 24 April 1992, Lemmas 1.2–1.3](https://people.math.wisc.edu/~poltoratski/CLARK.dvi). The exclusion result, including its non-tangential hypothesis and kernel conventions, matches [Jones–Poltoratski, 2004, Theorem 1.2 specialized to n=2](https://www.acadsci.fi/mathematica/Vol29/jones.pdf). The supplementary singular-divergence discussion is consistent with [Liaw–Martin–Treil, arXiv:2005.02897v2, Section 2](https://arxiv.org/pdf/2005.02897v2), and the proof independently derives the needed divergence from the verified Poisson-ratio result. No computational verification or unproved historical fact is needed.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T131622Z_451e68fb21c9/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T131622Z_451e68fb21c9/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..03e32f051a5b32e2593cafc82685255f38dae3cc
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T131622Z_451e68fb21c9/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof is correct under the stated source-normalization assumptions. The statement defines its mathematical objects and hypotheses, and no hard-prohibition violation was found. Section 1 correctly removes the possible poles of R, extends both zero equations, and identifies the logarithmic sheet on the given disk covering. Section 2 establishes the uniform logarithm integral bound, controls every term of the original source, and obtains the required estimate for both signs of the incident exponential. Section 3 correctly constructs an absolutely continuous positive harmonic majorant for log(1+|calR|). Section 4 obtains the Poisson ratios and divergence on one common singular-measure full set. Section 5 correctly uses connected cone tails to turn a density imbalance into a finite non-tangential imaginary limit. In Section 6, the Cayley kernel identity has the correct sign and weight; restricting to a compact arc ensures the real-line measure satisfies the cited integrability condition. The complementary integral is bounded near the smaller arc, so the exclusion theorem applies. Section 7 then forces both singular densities to equal one half relative to their sum, proving equality of the entire singular measures on the original circle. External references were queried through arXiv theorem search first and then checked against the original sources. The positive-measure Poisson-ratio statements match [Poltoratskii, author manuscript dated 24 April 1992, Lemmas 1.2–1.3](https://people.math.wisc.edu/~poltoratski/CLARK.dvi). The exclusion result, including its non-tangential hypothesis and kernel conventions, matches [Jones–Poltoratski, 2004, Theorem 1.2 specialized to n=2](https://www.acadsci.fi/mathematica/Vol29/jones.pdf). The supplementary singular-divergence discussion is consistent with [Liaw–Martin–Treil, arXiv:2005.02897v2, Section 2](https://arxiv.org/pdf/2005.02897v2), and the proof independently derives the needed divergence from the verified Poisson-ratio result. No computational verification or unproved historical fact is needed.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "The proof is correct under the stated source-normalization assumptions. The statement defines its mathematical objects and hypotheses, and no hard-prohibition violation was found. Section 1 correctly removes the possible poles of R, extends both zero equations, and identifies the logarithmic sheet on the given disk covering. Section 2 establishes the uniform logarithm integral bound, controls every term of the original source, and obtains the required estimate for both signs of the incident exponential. Section 3 correctly constructs an absolutely continuous positive harmonic majorant for log(1+|calR|). Section 4 obtains the Poisson ratios and divergence on one common singular-measure full set. Section 5 correctly uses connected cone tails to turn a density imbalance into a finite non-tangential imaginary limit. In Section 6, the Cayley kernel identity has the correct sign and weight; restricting to a compact arc ensures the real-line measure satisfies the cited integrability condition. The complementary integral is bounded near the smaller arc, so the exclusion theorem applies. Section 7 then forces both singular densities to equal one half relative to their sum, proving equality of the entire singular measures on the original circle. External references were queried through arXiv theorem search first and then checked against the original sources. The positive-measure Poisson-ratio statements match [Poltoratskii, author manuscript dated 24 April 1992, Lemmas 1.2–1.3](https://people.math.wisc.edu/~poltoratski/CLARK.dvi). The exclusion result, including its non-tangential hypothesis and kernel conventions, matches [Jones–Poltoratski, 2004, Theorem 1.2 specialized to n=2](https://www.acadsci.fi/mathematica/Vol29/jones.pdf). The supplementary singular-divergence discussion is consistent with [Liaw–Martin–Treil, arXiv:2005.02897v2, Section 2](https://arxiv.org/pdf/2005.02897v2), and the proof independently derives the needed divergence from the verified Poisson-ratio result. No computational verification or unproved historical fact is needed.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T131622Z_451e68fb21c9/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T131622Z_451e68fb21c9/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..03e32f051a5b32e2593cafc82685255f38dae3cc
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T131622Z_451e68fb21c9/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof is correct under the stated source-normalization assumptions. The statement defines its mathematical objects and hypotheses, and no hard-prohibition violation was found. Section 1 correctly removes the possible poles of R, extends both zero equations, and identifies the logarithmic sheet on the given disk covering. Section 2 establishes the uniform logarithm integral bound, controls every term of the original source, and obtains the required estimate for both signs of the incident exponential. Section 3 correctly constructs an absolutely continuous positive harmonic majorant for log(1+|calR|). Section 4 obtains the Poisson ratios and divergence on one common singular-measure full set. Section 5 correctly uses connected cone tails to turn a density imbalance into a finite non-tangential imaginary limit. In Section 6, the Cayley kernel identity has the correct sign and weight; restricting to a compact arc ensures the real-line measure satisfies the cited integrability condition. The complementary integral is bounded near the smaller arc, so the exclusion theorem applies. Section 7 then forces both singular densities to equal one half relative to their sum, proving equality of the entire singular measures on the original circle. External references were queried through arXiv theorem search first and then checked against the original sources. The positive-measure Poisson-ratio statements match [Poltoratskii, author manuscript dated 24 April 1992, Lemmas 1.2–1.3](https://people.math.wisc.edu/~poltoratski/CLARK.dvi). The exclusion result, including its non-tangential hypothesis and kernel conventions, matches [Jones–Poltoratski, 2004, Theorem 1.2 specialized to n=2](https://www.acadsci.fi/mathematica/Vol29/jones.pdf). The supplementary singular-divergence discussion is consistent with [Liaw–Martin–Treil, arXiv:2005.02897v2, Section 2](https://arxiv.org/pdf/2005.02897v2), and the proof independently derives the needed divergence from the verified Poisson-ratio result. No computational verification or unproved historical fact is needed.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
116,044
{
  "verification_report": {
    "summary": "The proof is correct under the stated source-normalization assumptions. The statement defines its mathematical objects and hypotheses, and no hard-prohibition violation was found. Section 1 correctly removes the possible poles of R, extends both zero equations, and identifies the logarithmic sheet on the given disk covering. Section 2 establishes the uniform logarithm integral bound, controls every term of the original source, and obtains the required estimate for both signs of the incident exponential. Section 3 correctly constructs an absolutely continuous positive harmonic majorant for log(1+|calR|). Section 4 obtains the Poisson ratios and divergence on one common singular-measure full set. Section 5 correctly uses connected cone tails to turn a density imbalance into a finite non-tangential imaginary limit. In Section 6, the Cayley kernel identity has the correct sign and weight; restricting to a compact arc ensures the real-line measure satisfies the cited integrability condition. The complementary integral is bounded near the smaller arc, so the exclusion theorem applies. Section 7 then forces both singular densities to equal one half relative to their sum, proving equality of the entire singular measures on the original circle. External references were queried through arXiv theorem search first and then checked against the original sources. The positive-measure Poisson-ratio statements match [Poltoratskii, author manuscript dated 24 April 1992, Lemmas 1.2–1.3](https://people.math.wisc.edu/~poltoratski/CLARK.dvi). The exclusion result, including its non-tangential hypothesis and kernel conventions, matches [Jones–Poltoratski, 2004, Theorem 1.2 specialized to n=2](https://www.acadsci.fi/mathematica/Vol29/jones.pdf). The supplementary singular-divergence discussion is consistent with [Liaw–Martin–Treil, arXiv:2005.02897v2, Section 2](https://arxiv.org/pdf/2005.02897v2), and the proof independently derives the needed divergence from the verified Poisson-ratio result. No computational verification or unproved historical fact is needed.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
