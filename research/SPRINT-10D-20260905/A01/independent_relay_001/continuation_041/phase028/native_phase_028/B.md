# Executed inner-degeneration test with actual plane scattering

This is a complete additional candidate, initially author research outside req1. It is not an original same-data pair. It tests a precise attempted extension of req1: using its analytic-field argument at a degenerating INNER wall without first obtaining inner regularity. All incidences in this test are the original SAME coefficient-one plane, and all smooth approximants are genuine admissible obstacles. The limit itself has cusps and is NOT an admissible original obstacle.

## B1. Exact geometric family

Fix Q=1/2, L=10/k and
 Psi_s(w)=L[w+s Q^3/(2w^2)], 0<=s<1.
For |z|,|w|>=Q,
 [Psi_s(z)-Psi_s(w)]/(z-w)
    =L[1-(sQ^3/2)(z+w)/(z^2w^2)].                    (B1)
The modulus of the correction is at most s, and strictly smaller than1 when s=1 and z!=w (if one radius exceeds Q the radius bound is strict; if both equal Q, |z+w|<2Q for distinct points). Thus Psi_s is univalent on the closed exterior of the inner circle for s<1, and Psi_1 is still injective there as a map of sets, although its derivative vanishes at three inner-circle points. The derivative is
 Psi_s'=L[1-sQ^3/w^3].
On |w|>=1 both the derivative and every chord quotient have modulus at least L(1-Q^3)=7L/8. Upper bounds for Psi_s',Psi_s'' hold on every fixed annulus Q exp(-eta)<|w|<exp(eta), uniformly in s. At w=Q the inner derivative is L(1-s), so no uniform positive inner bound holds as s->1.

The inner upper meridian has
 Im Psi_s(Qe^(i theta))=LQ sin(theta)[1-s cos(theta)]>0, 0<theta<pi.
For any radius r>=Q the analogous factor is r sin(theta)[1-s(Q/r)^3 cos(theta)]>0. The axis derivatives are positive for s<1. The circles at Q and1 bound nested smooth analytic meridian disks, whose revolutions give smooth bounded one-sided analytic obstacles E_s and a smooth trial outer obstacle H_s with connected exteriors. The exterior univalent map also shows that the limiting inner curve is a Jordan curve; its only singularities are the three map-critical points on |w|=Q. Its revolution E_* is a bounded topological solid with connected exterior, smooth and analytic except for the positive-axis tip and one off-axis circular cusp ring (the lower meridian cusp revolves to the same ring). It has nonempty interior. It is not C-infinity and is explicitly excluded as an original counterexample.

For zeta=exp(2pi i/3), the off-axis cusp expansion is exact:
 Psi_1(Q zeta exp(i t))
   =LQ zeta[3/2-(3/2)t^2+(i/2)t^3+O(t^4)].          (B2)
The quadratic and cubic directions have nonzero real determinant -3/4 before the nonzero scale/rotation. At the positive axis the same expansion with zeta=1 gives a tip tangent to the axis. The inner_check.py/json computation supplies only a finite exact check of(B2); the geometry and field assertions are proved analytically here.

Uniform convergence of the closed Jordan meridians implies convergence of their filled disks in Hausdorff distance and compact inclusion of interiors/exteriors. To verify this, any point off the limiting curve has stable winding number under the uniform convergence; it is eventually on the same side, and a compact subset of either side has positive distance from the curve. The disks all lie in a fixed compact ball. Rotation gives the same compact-interior/exterior and Hausdorff convergence for the solids E_s to E_*.

## B2. The actual Dirichlet spaces and the cusp set

Choose a fixed ball B_R enclosing every closure(E_s), including E_*, with a common positive gap. Let
 V_s={v in H1(B_R;C): v=0 a.e. on E_s},
 V_*={v in H1(B_R;C): v=0 a.e. on E_*}.
These are closed subspaces. The function represented in V_s is the TOTAL field extended by zero into the obstacle; we do not assert that this extension solves Helmholtz across its surface. The source jumps are encoded in this Dirichlet space and in the variational equation below.

These spaces have the following two convergence properties as s->1:
 (i) any weak H1 limit of v_n in V_sn lies in V_*;
 (ii) every v in V_* is the strong H1 limit of v_n in V_sn along any s_n->1.
Property(i) follows from compact inclusion of each interior compact subset of E_* in E_sn: its L2 pairing with v_n is zero, so that with the weak limit is zero; exhaust E_*.

For(ii) we prove the needed density statement rather than assuming a uniform Lipschitz constant at the cusp. The exceptional set Z of the limiting boundary is a smooth compact circle and one point. A tubular cutoff near a smooth circle may be chosen zero within distance epsilon^2, one beyond distance epsilon, and equal to log(r/epsilon^2)/log(1/epsilon) between, with harmless smooth endpoint modifications. In tube coordinates dV<=C r dr dtheta dl, whence
 int |grad cutoff|^2 <= C/log(1/epsilon),
and the volume where it differs from1 tends0. A cutoff near the isolated point has gradient energy O(epsilon). A product of these finitely many cutoffs therefore removes a neighborhood of Z with arbitrarily small H1 cost on any bounded H1 function. For a general H1 function first truncate its real and imaginary parts at height T. The truncations converge in H1 as T->infinity; for fixed T the product estimate is controlled by T times the cutoff-gradient norm, and the gradient term on the shrinking tube tends0 by absolute continuity. This proves that vectors in V_* can be approximated in H1 by vectors vanishing near Z.

Away from Z, the boundary is smooth and a V_* function has zero trace from its exterior side: its H1 extension is zero on the interior side, so the two traces on a smooth flattened interface agree and are zero. Such functions can be approximated by smooth functions vanishing on a neighborhood of closure(E_*). Here is the local density construction: flatten a boundary patch to {x3=0}, the solid to {x3<0}, extend the function by zero there, translate it a small positive distance in the x3 argument of its support so it vanishes for x3<delta, and mollify at scale less than delta/2. Translation and mollification are continuous in H1. Patch a finite collection of charts with a partition of unity, leaving functions supported away from the boundary unchanged; the prior cutoff removes the exceptional set. At the fixed outer sphere use an ordinary H1 extension and smoothing; there is no imposed outer Dirichlet trace. A diagonal sequence gives the asserted density in V_*.

Any one of these approximating functions vanishes in an open neighborhood of the compact closure(E_*). Hausdorff convergence makes it vanish on E_sn for all sufficiently large n. Taking a diagonal sequence proves(ii). Thus the ACTUAL zero-extension spaces converge in the sense of Mosco, with both conditions verified. No screen theorem or arbitrary replacement domain is used.

## B3. Full outgoing sphere operator, including every radial mode

For completeness we construct the exact sphere DtN required for the variational problem, including its compactness and sign. Let Y_lm be an orthonormal spherical harmonic basis. The outgoing solution with boundary value f on S_R has radial factors h_l^(1)(kr)/h_l^(1)(kR). Thus the DtN eigenvalue is
 T_l=k h_l'(kR)/h_l(kR).
All denominators are nonzero on the positive real axis. Here are sufficient complete radial identities. With D_l=(2l-1)!! and D_0=1,
 h_l(z)=e^(iz) sum_(j=0)^l i^(j-l-1) (l+j)!/[2^j j!(l-j)!] z^(-j-1)
       =-i D_l z^(-l-1)e^(iz) B_l(z),                (B3)
 B_l(z)=sum_(m=0)^l (-i z)^m/m! product_(h=0)^(m-1) [2(l-h)/(2l-h)].
The first formula follows by substituting e^(iz) times an inverse-power polynomial into z^2h''+2zh'+[z^2-l(l+1)]h=0. Equating adjacent powers fixes the displayed factorial recursion, and the leading outgoing coefficient is (-i)^(l+1)/z. The second formula is just reversal of the finite sum. No incoming term is dropped in a limiting approximation.

Writing h_l=j_l+i y_l on positive real z, the two real solutions have the Wronskian
 j_l y_l'-j_l' y_l=z^-2.
Abel's equation gives a constant times z^-2, and the constant is1 from the large-z leading sine/cosine terms of(B3). Consequently h_l(z) never vanishes there and
 Im T_l=1/[kR^2|h_l(kR)|^2]>0.                      (B4)

For l>=1, the reversed coefficient product lies in[0,1]. Its difference from1 is at most sum_(h<m) h/(2l-h)<=m(m-1)/(2l) for m<=l. The same bound dominates the missing coefficient1 for m>l. It follows on every fixed complex disk that
 |B_l(z)-exp(-iz)| <= |z|^2 exp(|z|)/(2l).
Cauchy's formula on a slightly larger disk gives the same O(1/l) derivative estimate. In a neighborhood of the fixed positive kR the limiting exp(-iz) is nonzero, so(B3) gives
 T_l=-(l+1)/R+O(1/l).                               (B5)
The finitely many small l remain as their exact nonzero-denominator values. This proves boundedness T:H^(1/2)(S_R)->H^(-1/2)(S_R), and compactness of T+N_R where N_R has eigenvalues(l+1)/R. Indeed the latter diagonal multipliers divided by(l+1) tend0, so finite harmonic projections approximate it in that operator norm. Spherical harmonic completeness and(B3) also justify the outgoing continuation and the Rellich argument used below.

The trace H1(B_R)->H^(1/2)(S_R) is bounded. This can be seen directly by spherical harmonic expansion in a collar of S_R and the one-dimensional fundamental theorem/Cauchy--Schwarz estimate with weight l+1; conversely a radial extension decaying as exp[-(l+1)(R-r)/R] and cut off in that collar has H1 square bounded by C sum(l+1)|f_lm|^2. Thus the usual trace/right-inverse facts used here involve a fixed smooth sphere only. Compactness H1(B_R)->L2(B_R) follows from bounded extension to a slightly larger ball, Fourier truncation and the uniform high-frequency H1 tail bound.

## B4. The actual full-plane variational problem and convergence

On H=H1(B_R;C), with conjugation in the second argument, define
 a(u,v)=int_(B_R)(grad u dot grad bar v-k^2 u bar v)
                  -<T gamma u,gamma v>_(S_R),
 f(v)=<partial_r p-T(p|S_R),gamma v>_(S_R).          (B6)
Find U_s in V_s with a(U_s,v)=f(v) for every v in V_s; use V_* for the limit. On the open exterior inside B_R this is Helmholtz, on the inner boundary it is the whole Dirichlet condition (at the limit in the zero-extension sense), and at S_R it is exactly
 partial_r U_s - T gamma U_s=partial_r p-T gamma p.
Therefore s_s=U_s-p extends as a genuinely outgoing Helmholtz field outside S_R. We do not make the total field outgoing or discard p.

The form
 b(u,v)=int(grad u dot grad bar v+u bar v)+<N_R gamma u,gamma v>
is coercive, bounded and positive on H and on all V_s. By(B5) and the volume compact embedding, a=b+c with c compact on H. The restrictions have zero kernel. In fact the imaginary part of a(v,v)=0 gives
 sum_(l,m) Im(T_l)|gamma v_lm|^2=0.
All summands are nonnegative and each multiplier is strictly positive by(B4), so the entire outer value vanishes. Its normal trace also vanishes by the homogeneous DtN relation. The exterior outgoing extension is zero outside S_R; analytic unique continuation in the connected exterior of E_s (or E_*) makes it zero throughout that exterior. It is zero in the solid by membership in V_s. Hence v=0. Coercivity plus compactness then proves existence and bounded invertibility by the finite-rank Fredholm argument supplied in section1 of P. This applies to the cusped solid as well: no smooth-boundary integration is used at its cusps, only the H1 zero-extension space and a fixed smooth sphere.

We give the full varying-space stability argument in this actual setting. If inverse norms were unbounded along s_n->1, there would be v_n in V_sn with H1 norm1 and sup_(w in V_sn,||w||=1)|a(v_n,w)|->0. A weakly convergent subsequence has limit v in V_* by B2(i). For each w in V_* choose w_n in V_sn converging strongly by B2(ii); passage to the limit gives a(v,w)=0. Thus v=0. Compactness gives c(v_n,v_n)->0, while the assumed residual gives a(v_n,v_n)->0; hence b(v_n,v_n)->0, contradicting its coercivity and ||v_n||=1. The inverses are uniformly bounded.

For the fixed functional f in(B6), U_sn are therefore bounded. Every weak subsequential limit belongs to V_* and solves its actual limit equation by the same test approximation, so it is the unique U_*. For strong convergence, take w_n in V_sn converging strongly to U_* and set r_n=U_sn-w_n. Then r_n converges weakly to0 and
 a(r_n,r_n)=f(r_n)-a(w_n,r_n)->0.
Compactness gives c(r_n,r_n)->0, and coercivity gives ||r_n||H1->0. Thus the ACTUAL TOTAL fields extended by zero converge strongly in H1(B_R). On every compact exterior subset of E_* the fields solve the same constant-coefficient Helmholtz equation, so cutoff Fourier elliptic estimates and Sobolev embedding give convergence with every fixed derivative. Their outgoing continuations and far fields converge as well: on S_R the traces converge in H^(1/2), and the full expansion with factors1/h_l(kR), using(B3), maps these traces continuously into smooth far fields. This is not a finite-mode convergence assertion.

This functional argument is the standard coercive-plus-compact Mosco stability mechanism. Exact primary source: S.N.Chandler-Wilde, D.P.Hewett, A.Moiola, J.Besson, 'Boundary element methods for acoustic scattering by fractal screens', Numer.Math.148(2021),785--837, DOI10.1007/s00211-021-01182-y, paper_id=CHMB2021, Lemma2.5; no arXiv identifier is used here. Its complete statement is: for Mosco-convergent closed subspaces W_j->W in a Hilbert space, a bounded sesquilinear form that is coercive plus compact and invertible on W is eventually uniformly invertible on W_j, and the solutions for each fixed bounded functional converge in norm. Their definitions and full proof were retrieved and read. B2--B4 verify all premises for this DIFFERENT solid-obstacle problem and reproduce the argument; no planar-screen scattering result is imported. This abstract mechanism itself is not counted as new mathematics.

## B5. The actual cusp field is not analytically removable

The weak limit is nontrivial and has nonzero outgoing scattering. If s_*=0, then U_*=p in the exterior, but on any regular open patch of boundary(E_*) its trace must be0, impossible since |p|=1. Axisymmetry follows by rotating the unique variational solution. Its real part cannot vanish on an exterior open set, by analytic continuation and the original plane asymptotics at infinity.

Let y be a point on the off-axis cusp ring. Suppose U_* had a real analytic extension through y agreeing with the actual exterior solution. By analyticity the Helmholtz equation, initially true on an open exterior subset, would hold on the whole extension neighborhood. The extension is axisymmetric: the infinitesimal rotation derivative is analytic and zero on an exterior open subset, hence zero throughout a smaller rotation chart; equivalently rotations about the axis give the same continuation on overlaps. Restrict to a meridian plane and take the real part. This is a nonzero analytic solution of(10) in P, with rho_y>0, zero on the two regular cusp branches by their Dirichlet traces and hence on the limiting analytic parametrized cusp.

Its first nonzero homogeneous polynomial is a two-dimensional harmonic P_m. Substitute the exact curve(B2), translated by its cusp point, with independent leading vectors v t^2+w t^3. The coefficients of orders2m and2m+1 require
 P_m(v)=0, grad P_m(v) dot w=0.
Terms of degree m+1 of the field start at order2m+2 and cannot alter this conclusion. A nonzero homogeneous harmonic polynomial has a simple angular zero at v, so its gradient there has a nonzero component perpendicular to v; w has such a component. These two conditions are impossible. Thus the ACTUAL limiting original-plane field has no analytic extension across that cusp. The outgoing field also has no such extension since p is entire.

This is an actual source/field countertest to unproved INNER analytic removability, not an arbitrary source load. The approximants E_s are all original admissible smooth obstacles; E_* is a nonadmissible cusped limit used only to examine the compactness boundary. The trial outer H_s stays uniformly regular but has NOT been shown to be a zero wall for any of these fields. No same-data pair or physical degeneration of the known coefficient-free continuum is inferred.

## B6. Result of the attempted repair and remaining physical implication

The req1 outer argument depends on a field analytic in a neighborhood of the proposed outer limit, which follows from separation from a regular inner obstacle. The explicit actual one-wall test shows that this analytic-neighborhood step cannot simply be asserted at a degenerating inner cusp. Strong H1 convergence, a genuine outgoing limit, original plane incidence and a uniform regular trial outer geometry do not supply that analytic extension. No field blowup or failure of H1 convergence is asserted; in this test convergence is proved.

This does NOT prove that a TWO-zero-wall relation can reach such a cusp. That stronger question requires the actual complete outer zero trace and may exclude it by another mechanism. The first unsupported line in the attempted automatic-inner-bound extension is precisely inferring analytic extension through the limiting inner cusp (or a positive inner chord bound) from the currently retained physical data. The countertest keeps actual single-plane scattering but lacks the second zero wall; its scope must not be widened.

The next useful original physical test would have to combine a degenerating inner Dirichlet source with its ACTUAL whole outer zero trace, rather than importing a one-wall cusp as a same-data counterexample. This phase has not supplied a global coefficient-free endpoint sequence, a global inner bound, or full uniqueness. All original physical conditions remain required.


## Complete exact finite diagnostic source

```python
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import json
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
out=[]
for n in range(8):
 a,b=[(1,0),(0,1),(-1,0),(0,-1)][n%4]
 c=(F(1)+F((-2)**n,2))/factorial(n)
 out.append({'n':n,'real':str(a*c),'imag':str(b*c)})
assert out[0]['real']=='3/2' and out[1]['imag']=='0'
assert out[2]['real']=='-3/2' and out[3]['imag']=='1/2'
d={'status':'EXACT_FINITE_TAYLOR_DIAGNOSTIC_ONLY','normalized_series':'exp(i*t)+(1/2)*exp(-2i*t)','coefficients':out,'cusp_direction_determinant':'-3/4','Q':'1/2','uniform_outer_chord_lower_over_L':'7/8','inner_derivative_at_Q_over_L':'1-s','actual_physical_field':'Defined by the full outgoing variational problem in B.md, not by this computation.','no_second_zero_wall_claimed':True}
(p/'inner_check.json').write_bytes(json.dumps(d,indent=2).encode());print(json.dumps(d))

```

## Actual finite diagnostic output

```json
{
  "status": "EXACT_FINITE_TAYLOR_DIAGNOSTIC_ONLY",
  "normalized_series": "exp(i*t)+(1/2)*exp(-2i*t)",
  "coefficients": [
    {
      "n": 0,
      "real": "3/2",
      "imag": "0"
    },
    {
      "n": 1,
      "real": "0",
      "imag": "0"
    },
    {
      "n": 2,
      "real": "-3/2",
      "imag": "0"
    },
    {
      "n": 3,
      "real": "0",
      "imag": "1/2"
    },
    {
      "n": 4,
      "real": "3/8",
      "imag": "0"
    },
    {
      "n": 5,
      "real": "0",
      "imag": "-1/8"
    },
    {
      "n": 6,
      "real": "-11/240",
      "imag": "0"
    },
    {
      "n": 7,
      "real": "0",
      "imag": "1/80"
    }
  ],
  "cusp_direction_determinant": "-3/4",
  "Q": "1/2",
  "uniform_outer_chord_lower_over_L": "7/8",
  "inner_derivative_at_Q_over_L": "1-s",
  "actual_physical_field": "Defined by the full outgoing variational problem in B.md, not by this computation.",
  "no_second_zero_wall_claimed": true
}
```
