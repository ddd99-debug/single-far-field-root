# C142 reference fields: nonseparation and compact component fragments

Execution backend: PHAROS. Author: stage11b, continuation round 8.
Status: **AUTHOR_UNVERIFIED**. This is one complete conditional proof probe.
No fact submission is authorized or made; no new fact_id is claimed.

## Physical setting and the unchanged reference hypotheses

Fix \(k>0\) and \(d\in\mathbb S^2\), chosen before the obstacles, and use
only \(p(x)=e^{ikd\cdot x}\), with coefficient exactly one. For the reference
CB obstacle \(K\), let
\[
 G_K=\mathbb R^3\setminus\overline K,\qquad U_K=p+s_K,
\]
where \(U_K\) is the actual sound-soft total field on the entire connected
\(G_K\), solves \((\Delta+k^2)U_K=0\), and has zero trace on the entire
\(\partial K\). The scattered field \(s_K\) is outgoing. The far-field
normalization remains FF4:
\[
 s_K(r\theta)=\frac{e^{ikr}}{4\pi r}F_K(\theta;d,k)+O(r^{-2}).
\]
In particular the actual scattered field is \(O(|x|^{-1})\) uniformly
at infinity.

The following objects and C0–C4 are reproduced verbatim from §1 of the
fixed C142 TRANSFERABLE_CRITERION.md. References within this reproduced
text to sections of the criterion refer to that original file, archived
in sources/C142/ beside this statement. They do not refer to sections
of the present proof.

---

Fix the original real k>0 and unit d, with coefficient-one plane p(x)=exp(ik d.x). A CB obstacle means a nonempty bounded path-connected open material with compact embedded one-sided C-infinity connected full boundary and connected own exterior. Fix a reference CB obstacle K. Set Q={omega in C^3:omega.omega=1}, with bilinear dot and Hermitian norm. No assumption in this criterion refers to an unknown competing obstacle's symmetry, analyticity, convexity, star shape, size, nesting or containment of the exceptional set.

**C0 — actual coordinates and reference geometry.** Supply sigma>=0, a compact exceptional set Sigma contained in one real affine plane, and a real analytic diffeomorphism

    X:(sigma,infinity) x S^2 -> R^3\Sigma.

Supply b0>sigma such that partial K=X({b0} x S^2), Sigma is inside K, and dist(partial K,Sigma)>0. The inverse coordinates are denoted z(x),omega(x). Their real Jacobian is invertible everywhere off Sigma, so their local complexifications are biholomorphic near real points. The CB assumptions on K include connected material and exterior, which will select its material once full boundary equality is obtained. These are properties of the reference geometry, not of a competitor. If another exceptional geometry is proposed, the accessible-wall facts proved below must be paid afresh; planarity is a concrete sufficient condition here.

**C1 — the actual continuation, with its equation.** Let Omega_sigma=C\[-sigma,sigma], interpreting sigma=0 as C*. Supply a single-valued holomorphic function W on Omega_sigma x Q and a real normalization phase theta0 such that

    U_tilde(x)=exp(i theta0) W(z(x),omega(x))

is a real analytic Helmholtz solution on ALL R^3\Sigma and agrees on the actual exterior G_K with the total field of K for the original p. In particular W(b0,omega)=0 for real omega. A formula which merely solves a formal separated equation, or agrees only with chosen modes, does not meet C1. The real Helmholtz equation throughout this continuation domain is required; complex holomorphy alone would not imply it.

**C2 — full same-plane phase and actual response control.** Supply q>0, a fixed real unit vector v, and a holomorphic phase Phi on Omega_sigma x Q, real on real coordinates, satisfying

    Phi(z,omega)=k d.X(z,omega)-theta0

for real z>sigma, omega in S^2. Thus Phi is the original incident phase in these coordinates; v is its certified leading angular direction, not a newly chosen incidence. Define on the WHOLE product, before any line restriction,

    S=exp(i Phi)-W,
    W^sharp(z,omega)=conjugate(W(conjugate(z),conjugate(omega))),
    S^sharp(z,omega)=conjugate(S(conjugate(z),conjugate(omega))),
    A=exp(-iqz)S,    A^sharp=exp(+iqz)S^sharp.

Require Phi^sharp=Phi and supply fixed certified C>=1, B>=0, C_Phi>=0 and Z>=max(1,sigma+1) for which, for EVERY omega in Q and |z|>=Z,

    max(|A|,|A^sharp|)<=C exp(B(1+||omega||))/|z|,           (C2a)
    |Phi-qz v.omega|<=C_Phi(1+||omega||).                  (C2b)

The constants must be obtained from given reference formulas and actual-source/operator estimates, not defined by an unknown norm of the desired continuation. A usable independent certificate is an all-mode construction with explicit summable bounds and fixed physical trace norms, as in C142. A bounded-angular Green estimate alone does not certify (C2a) on all of Q. Replacing (C2a)-(C2b) by another sufficient curve estimate would require a new stated proof, not a renamed condition.

**C3 — legal slicing interface.** The complex manifold is the actual Q in C1, its real form is S^2 in C0, and near every real point the complexification of X has nonzero Jacobian. For omega0 in S^2 other than +/-v and any real orthonormal tangent pair u1,u2 at omega0, use BOTH full lines

    ell_+=u1+i u2, ell_-=u1-i u2,
    omega_+(mu)=omega0+ell_+(mu-v.omega0)/(v.ell_+),
    omega_-(mu)=omega0+ell_-(mu-v.omega0)/(v.ell_-).          (C3)

They lie in Q, their denominators are nonzero, and ||omega_+/- (mu)||<=a_line+b_line|mu|. These facts follow from the stated geometry and reality of v, and are proved below. C3 is made explicit to prevent substitution of an arbitrary complex slice, one real wall parameter, or a conjugate line in place of the full reflected function on the same line. It adds no analyticity hypothesis on a competitor.

**C4 — separate whole-layer exclusion certificate.** For each real b>sigma, b!=b0, independently establish

    integral_S2 |W(b,omega)|^2 dOmega >0.                   (C4)

This is only about the explicit one-parameter family of entire coordinate layers. It is not an assumption that arbitrary second real zero surfaces do not exist. C0-C3 will force a regular unknown accessible wall to one of these layers; C4 then chooses which one. Section 4 below gives the exact full energy certificate that verifies C4 for ellipsoids, and identifies which separated tools it uses. A proposed reference without a proved C4 has not met this criterion. Neither smooth forward solvability nor a calculation at finitely many angles establishes C4.

---

## Proposed conclusion

Assume exactly the C0–C4 conditions above, with their independent
certificates. Define the physical complex zero and nonzero sets
\[
 Z_K=\{x\in G_K:U_K(x)=0\},\qquad
 O_K=\{x\in G_K:U_K(x)\ne0\}.
\]

1. \(Z_K\) is relatively closed in \(G_K\) and is contained in a
   countable union of images of \(C^1\) maps from compact real intervals
   into \(\mathbb R^3\). Consequently
   \(\mathcal H^2(Z_K)=0\) and its three-dimensional Lebesgue measure
   is zero. This is a covering assertion, not a claim that the curves
   equal the zero set, that they are locally finite, or that zeros
   are simple.

2. \(O_K\) is open, polygonally path connected, and contains the entire
   exterior of a sufficiently large ball. It therefore has no bounded
   connected component.

3. Let \(M\subset O_K\) be any union of complete connected components
   of \(O_K\). Let \(w\in H^1(\mathbb R^3;\mathbb C)\) have compact
   essential support, vanish almost everywhere in the full material
   \(K\), and satisfy on the **entire** physical exterior \(G_K\)
   \[
       w=\mathbf1_M U_K,\qquad
       \nabla w=\mathbf1_M\nabla U_K
       \quad\text{almost everywhere}.                         \tag{F}
   \]
   Then \(w=0\) as an \(H^1\) element. In particular such a fragment
   cannot have \(\|w\|_{L^2(G_K)}>0\).
   This also covers an element of \(H_0^1(B_R)\), for a fixed enclosing
   ball \(B_R\), extended by zero to \(\mathbb R^3\), when it has
   exactly these material and full-exterior identities.

The proof uses the exact reviewed C142 compact-cut/sliced-common-germ
input as an explicit external reference. Its full statement and the
specialization needed here appear in PROOF.md §1. The new zero-set
interface and polygonal-path argument are proved within this one
candidate; no unverified sibling result is a predecessor.

For any subsequent weak-limit application, complete component selection,
both identities (F), nonzero exterior mass, material-side zero, and
compact support remain inputs to be established in that application.
This proposition supplies none of the capacity convergence or competitor
classification assigned elsewhere. It does not establish C0–C4 for a new
reference geometry or prove general CB uniqueness.

