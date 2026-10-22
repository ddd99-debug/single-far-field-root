# MAIN22 — local vortex cost for the original response and the ENTIRE resonance space

Main personal derivation,2026-10-14. AUTHOR_UNVERIFIED, no submission.
Scope: an ACTUAL compact regular rank-two interior zero arc of the SAME U.
No existence of such an arc in every matching pair is asserted. This is
not N exclusion or an outer nonradiation estimate.

## 0. Overlap and the specific extension

MAIN07 and current N02 already calculate the fixed C1-vector punctured-tube
coefficient pi(a1/b1+b1/a1), and N02 retains the filled-regulator core.
That coefficient is NOT new here. Their bounded mu-source response must
not replace the original f_a response. Accepted ddd197d425ff2446 now gives
the latter local H1 and h(1+|log h|) modulus, and its whole-shell leading
1/epsilon minimum. Rank-two interior curves carry no sigma mass in that
leading theorem, so it does not determine this logarithmic local cost.

The extension below uses precisely that ORIGINAL response regularity,
then proves the localized minimum over all epsilon-dependent E vectors,
with its kernel and boundedness rather than an assumed exchange of limit
and minimum. It gives a local curve-image criterion, not a physical reason
why that criterion holds. No novelty claim from this overlap screen.

## 1. Geometry and the proposed complete assertion

Keep all physical hypotheses and notation of ddd197. Let C be a smooth
compact interior arc of {U=0} on which rank d(Re U,Im U)=2. Work in a
slightly larger embedded tubular chart disjoint from the physical walls
and all other zeros. An immersed arc is not substituted for such a chart.
Use arclength s, a smooth orthonormal normal frame and coordinates
x=gamma(s)+y1 e1(s)+y2 e2(s); r=|y|. On this chart

  U(s,y)=A(s)y1+B(s)y2+O(r²),
  G(s)=D(s)^T D(s)>0,
  D(s)=[[Re A,Re B],[Im A,Im B]].                         (22.1)

G is uniformly positive on the fixed compact interval; no smooth choice
of eigenvectors at repeated eigenvalues is needed. Let eta>=0 be smooth,
compactly supported in the arc interval and positive on a nonempty open
subinterval. Let zeta(r)>=0 be smooth radial, compactly supported in the
tube and equal1 near r=0. Put chi(s,y)=eta(s)zeta(r), extended by zero.
Its nonnegative support is wholly inside the ORIGINAL shell. Define

  gamma_C(s)=pi tr G(s)/sqrt(det G(s)) >=2pi,
  dnu_C=eta(s)gamma_C(s)ds,
  E_e^chi(w)=int chi rho_e² |grad(w/rho_e)|²,
  P_e^chi(w)=int chi V_e |w|²,
  rho_e=sqrt(rho²+e²), V_e=(Delta rho_e+k²rho_e)/rho_e.    (22.2)

Let w be H1 on the tube and satisfy the uniform transverse modulus

  |w(s,y)-w(s,0)|<=C r(1+|log r|).                       (22.3)

In particular the ACTUAL original v_a has (22.3), by ddd197, and has
a continuous trace w_C(s). This is not an all-H1 curve trace theorem:
general H1 functions have no such codimension-two trace.

Let E be the ENTIRE smooth complex shell eigenspace, including every
multiplicity. For small e>0 the localized energy has a unique minimizer
z_e in E. The assertions proved below are

  E_e^chi(w)=log(1/e)||w_C||²_L2(nu_C)+O(1),
  P_e^chi(w)=log(1/e)||w_C||²_L2(nu_C)+O(1),             (22.4)
  ||z_e||_E=O(1),
  min_E E_e^chi(w+z)=log(1/e) dist²(-w_C,Tr_C E)
                                      _L2(nu_C)+O(1). (22.5)

All constants depend on the FIXED actual chart/field/w. Units inside
the logarithm only change O(1). In particular bounded local optimized
energy is equivalent to w_C belonging to the finite-dimensional image
Tr_C E. The same condition is equivalent to the existence of a FIXED
z in E with locally finite unregularized rho-quotient energy under chi.
No mode outside E is introduced or used to match the trace.

## 2. Full coefficient and uniform O(1) error for the potential form

For y=r v(phi), write g(s,phi)=v^T Gv. Smooth Taylor expansions in the
true metric, including its Jacobian 1+O(r), give uniformly

  rho²=r²g+O(r³),
  |grad rho|²=(v^T G²v)/g+O(r),
  mu=|grad U|²-|grad rho|²=det G/g+O(r).                 (22.6)

The last equality uses the two-by-two Cayley-Hamilton identity
(trG)G-G²=(detG)I. Tangential derivatives of U vanish on C and cost O(r).
Metric/frame corrections contribute O(r) to these leading scalar terms;
they are not another order-zero source. Uniform ellipticity gives
c(r²+e²)<=rho²+e²<=C(r²+e²).

The exact V_e from the accepted regulator identity is

  mu/(rho²+e²)+e²|grad rho|²/(rho²+e²)²+k²e²/(rho²+e²).

The second term has uniformly bounded transverse integral because
int_0^r0 e²r/(r²+e²)² dr<=1/2. The last term is also uniformly
integrable and tends to zero. Taylor errors in the first term, including
the O(r³) denominator perturbation and the Jacobian, have uniformly
bounded integral: their absolute radial majorants are constants times
r²/(r²+e²) and r4/(r²+e²)². Both integrate boundedly on [0,r0].
By (22.3), replacing |w(s,y)|² by |w_C(s)|² has a uniformly bounded
error, with majorant C r²(1+|log r|)/(r²+e²). The compact arc trace is
bounded. The radial cutoff's part away from C is uniformly regular.

The complete leading radial integral is therefore

  int_0^r0 [detG/g] r/(r²g+e²) dr
       = (detG/g²)log(1/e)+O(1),                       (22.7)

uniformly in s and phi. Diagonalizing the positive two-by-two matrix
by an orthogonal change in the angular integral, eigenvalues lambda1,
lambda2>0 give

  int_0^2pi detG/[lambda1 cos²phi+lambda2 sin²phi]² dphi
       =pi(lambda1+lambda2)/sqrt(lambda1 lambda2).      (22.8)

For a direct check, split into quadrants, put t=tan phi and then
t=sqrt(lambda1/lambda2)u. The two needed integrals of (1+u²)^-2
and u²(1+u²)^-2 are both pi/4, giving (22.8). Thus the entire
potential estimate in (22.4) follows, with no singular-value frame
assumption. It agrees with the previously known fixed-vector coefficient.

## 3. Exact localized Green identity; no C1 response assumption

For fixed e the regulator is smooth and positive. Weak integration by
parts, justified first for smooth w and then by H1 approximation, gives

  E_e^chi(w)-P_e^chi(w)
    =int chi(|grad w|²-k²|w|²)
      +int |w|² grad chi dot grad log rho_e.            (22.9)

There is no wall or tube-boundary term because chi is compactly supported.
The second integral is uniformly bounded in e. On the radial transition
support r is separated from zero. Where zeta=1, grad chi is the lifted
tangential derivative of eta. In the true tubular metric
grad s dot grad rho=O(r), so its product with rho/(rho²+e²) is bounded
by C r²/(r²+e²). Cross metric coefficients are O(r) and give the same
bound. This proves uniform boundedness directly, rather than using an
unavailable C1 estimate on w. The first integral is finite by H1.
Together with Section2, (22.9) proves the energy estimate in (22.4).

Polarization proves the corresponding sesquilinear estimate for ANY
two fixed vectors satisfying H1 and (22.3). Smooth E functions satisfy
the stronger transverse O(r) estimate. In particular, for a fixed E
basis, all energy matrix and w-column entries equal their logarithmic
curve-trace forms plus O(1), with a uniform bound on that finite set.
This assertion uses the WHOLE local energy, not only the singular term.

## 4. The trace-invisible subspace and its genuine positive limiting form

Let K=ker(Tr_C:E->L2(nu_C)), and choose a fixed Hilbert complement H.
An element z in K vanishes pointwise on every arc where eta>0, by
continuity; uniform finite-dimensional smooth estimates give z=O(r)
there. Near any point where eta=0 all expressions carry zero chi; a
finite cover of the closed support can use the same estimate by continuity
of the trace on its closure. Equivalently, restrict initially to a compact
subarc containing supp eta where vanishing holds, or use the smooth trace
function's zero on the open positivity set and its closure. The estimate
is uniform on that set, and the integral outside it is zero.

For such z, |grad z| and |z grad log rho_e| are uniformly bounded on
the active tube, since |grad log rho_e|<=C r/(r²+e²)<=C/r. Dominated
convergence yields the finite form

  M_K^0(z,z)=int chi rho²|grad(z/rho)|²,
  E_e^chi|_K -> M_K^0                               (22.10)

as matrices in a fixed basis. This limiting form is POSITIVE DEFINITE
on K. If it is zero, z/rho is constant on a connected punctured open
subtube where chi>0. There mu>0 near C, hence a=mu/rho>0, and Lrho=a.
Since Lz=0, z=c rho implies c a=0, so c=0. Then z vanishes on an
open fluid set and continuation in the connected shell makes z=0.
This does not assume positivity of the entire shell Helmholtz form.
Finite-dimensionality now supplies a fixed positive lower eigenvalue
for M_K^0, and for E_e^chi|_K when e is small.

For every e>0 the full E energy matrix is positive definite as well.
Zero energy gives z=c rho_e on an open active subtube. Here
Lrho_e=rho_e V_e>0 (k>0,e>0), while Lz=0; again c=0 and z=0.
Thus the actual localized minimizer exists uniquely for every e.

## 5. Matrix proof for epsilon-dependent minimizers

Let ell=log(1/e). In fixed bases of H and K, write the energy matrix
and its linear column against w as

  M_e = [[ell G_H+O(1), O(1)],
         [O(1),          B_e]],     B_e -> B_0>0,
  b_e = [ell b_H+O(1), O(1)]^T,
  c_e = ell c_C+O(1).                                  (22.11)

Here G_H is the POSITIVE DEFINITE full curve Gram on H, b_H is its
trace pairing with w_C, and c_C=||w_C||². The O(1) off-diagonal blocks
and K-column follow from Section3, since their trace factors vanish.
No term involving an invisible E mode was discarded.

Eliminate the K block using its uniformly bounded inverse. The resulting
H Schur matrix is ell G_H+O(1) and the linear column ell b_H+O(1).
Its inverse is ell^-1 G_H^-1+O(ell^-2), by the finite Neumann-series
identity after factoring ell G_H. Consequently the H minimizing
coefficients converge to -G_H^-1 b_H and are bounded; the K equation
then bounds all K coefficients. Substitution gives

  min E_e^chi(w+z)=ell(c_C-b_H^*G_H^-1 b_H)+O(1).        (22.12)

The parenthesis is exactly the squared distance to the ENTIRE E trace
image. If H=0, its matrices are empty and the distance is c_C; if K=0,
the K elimination is absent. All other degeneracies are covered by the
definition of K. This proves (22.5) for ACTUAL e-dependent minimizers,
not by interchanging a fixed-vector limit and a minimum.

If the curve distance is zero, a fixed z0 in E matches -w_C. Then
w+z0=O(r(1+|log r|)), grad(w+z0) in L2, and
(w+z0)grad log rho=O(1+|log r|), square-integrable in the transverse
disk. Its unregularized quotient energy is finite, and the regularized
energies are uniformly bounded by the same estimates. Conversely a
fixed z with nonzero curve trace has the strictly positive logarithm
in (22.4), and its unregularized quotient energy diverges. This proves
the stated local equivalences.

## 6. Exact physical use and limits

Apply to w=v_a ONLY because accepted ddd197 supplies its original-source
H1 and uniform local logarithmic modulus. No bounded mu-source response
or C1 assertion has been substituted. For any family z_e in ENTIRE E,
the whole nonnegative shell energy dominates this local energy when
0<=chi<=1, which can be arranged. Thus a hypothetical global
min_E E_e(v_a+z)=o(log(1/e)) would force the additional curve-image
condition in (22.5) on every such fixed chart. A bounded whole energy
would in particular force it. The accepted leading 1/e condition alone
does NOT do so: log(1/e)=o(1/e), and these curves have zero sigma mass.

The optimal LOCAL coefficients being bounded does not prove boundedness
of the WHOLE-shell minimizers from ddd197, whose global trace-invisible
coefficients may still grow. No uniform chart radius through critical or
wall-divisor strata, no complete global second-order asymptotic and no
existence of regular vortex arcs in every pair is claimed. Main N05's
wall half-vorticity is a different geometry. No outer trace is set to zero,
and no inner-return sign is obtained. This pays a precise further local
source/domain comparison while leaving the physical N implication OPEN.
