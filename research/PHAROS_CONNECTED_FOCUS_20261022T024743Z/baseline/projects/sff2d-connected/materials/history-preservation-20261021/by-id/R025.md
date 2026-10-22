# Complete selected-field higher-flux obstruction

This proof concerns the EXACT family constructed in PROOF_B.md, with all definitions and the complete seed in DEFINITIONS_AND_INTERFACES_B.md and EXACT_SEED_B.md. It is not a new assumed family. Fix tau>0 exactly as in B, before choosing epsilon. Denote the real continued eigenfields by u_epsilon and z_epsilon, and put v_epsilon=u_epsilon-i tau z_epsilon. The same actual A_epsilon,B_epsilon and their full higher modes are retained. The claim is that for all sufficiently small positive epsilon, no nonzero complex scalar multiple of partial_nuB v_epsilon equals the actual original-plane normal q_Bepsilon[p].

The polynomial-flux identity and finite Cauchy-jet principle are old standard tools (explicitly also reconstructed in C087 higher-order follow-through). The current step is the signed test on this exact positive-first-matrix family. No theorem of arbitrary-shell or full-eigenspace exclusion is claimed.

## 1. Original-plane necessity and complete boundary identification

For any fixed finite real polynomial R in three variables set
D_R=R(-i grad)-R(e3). It commutes with Delta+1 and annihilates p=exp(iz). For the actual complete exterior response U=p+s, D_R U=D_R s is outgoing. Every fixed derivative of a smooth outgoing Helmholtz field has its differentiated farfield expansion; this follows directly by differentiating its fixed-enclosing-sphere Green representation. With s=exp(ir)F(omega)/r+O(r^-2), the leading coefficient is [R(omega)-R(e3)]F(omega).

On the entire material wall define, with the material-outward normal,
G_R(U)=Im integral conjugate(D_R U) partial_nu(D_R U) dS.
Green on the exterior truncated by a large sphere has inner orientation -nu. Taking its imaginary part and the outgoing expansion gives
G_R(U)=integral_S2 |R(omega)-R(e3)|^2 |F(omega)|^2 d omega >=0.       (C1)
All wall jets and the entire surface are retained. No uniform estimate in degree R is used.

Suppose q_B[p]=c partial_nu v_epsilon for some c !=0. Both U_B[p] outside B and c v_epsilon in a true shell collar inside B have zero value and the same derivative in the SAME material-outward direction on B. Define the piecewise field using these two genuine fluid fields. Equality of value gives H1 regularity across the interface; equality of derivatives cancels the distributional interface source in Green's formula. Thus it solves Delta+1=0 weakly on a collar crossing B. Interior elliptic regularity makes it smooth, so every finite boundary jet agrees on both sides. This is a mathematically defined Cauchy gluing, not evaluation of an unknown physical field in solid. Consequently G_R(U_B[p])=|c|^2 G_R(v_epsilon), where the latter uses shell-side jets. A negative value forbids the proposed normal equality. This also covers an epsilon-dependent nonzero scalar.

## 2. The exact seed and its complete Eulerian derivative

From the fixed physical L2 gauge, spectral correction and scaling of B,
v_0=phi0(r)-i tau phi3(r)P3(mu).
The COMPLETE Eulerian derivative is
v_1=-gamma g1(r)P1(mu)
       +i tau gamma[(3/7)g2(r)P2(mu)+(4/7)g4(r)P4(mu)],              (C2)
where gamma=-a^-2 and
g_l(r)=[j_l(r)y_l(b)-y_l(r)j_l(b)]/[-phi_l(b)], l=1,2,4.
These are real functions with g_l(a)=1, g_l(b)=0. Nonresonance at these degrees and the removed axial kernel components in B prove (C2); it is not a truncation of an unknown derivative. Both v_0 and v_1 are explicit finite Bessel fields on r>0 and vanish on the WHOLE sphere r=b.

Only these explicit seed fields are continued to large r for the calculation below. The actual v_epsilon is used solely on its actual shell and its boundary. No outgoing or whole-space extension of v_epsilon is assumed.

The outer graph, normal, surface measure and eigenvalue scaling have zero first variation at epsilon=0. To justify derivatives of order higher than those displayed in B, use its actual uniformly elliptic mass-and-energy pullback. For each fixed integer m, a resolvent off the isolated spectral cluster maps the fixed H^m data to H^(m+2) Dirichlet solutions with uniform bounds for small epsilon; local boundary elliptic estimates follow by flattening the smooth boundary and differentiating the equation. The analytic coefficient dependence, resolvent identity, and these fixed-order estimates make the finite-rank spectral fields analytic in every prescribed finite Sobolev order. Equivalently successive parameter derivatives solve the same uniformly elliptic boundary problems with differentiated coefficients. There is no limit m->infinity, no uniform radius in m, and no analytic-width claim.

In a fixed pulled-back outer collar this gives a second-order Taylor remainder in C^(m+1) for any prescribed finite m, after choosing sufficiently high Sobolev order. Because the outer diffeomorphism and all its first spatial derivatives have zero epsilon derivative at zero, the first derivative of each physical boundary jet is its Eulerian derivative from (C2). All higher surface/normal/transport terms enter the O_R(epsilon^2) remainder for a FIXED R. Hence
G_R(v_epsilon)=G_R(v_0)+epsilon G_R'(v_0;v_1)+O_R(epsilon^2).       (C3)
The actual analytic family rather than a formal series supplies this remainder.

## 3. Incoming and outgoing profiles, with the essential antipodal sign

An explicit finite Bessel field w has
w=exp(ir)O(omega)/r+exp(-ir)I(omega)/r+O(r^-2)
with the corresponding differentiated expansions, uniformly on the sphere. Applying D_R multiplies O by R(omega)-R(e3) and I by R(-omega)-R(e3). Radial Green flux is constant between the sphere b and every larger sphere. The mixed oscillatory leading terms in conjugate(w) partial_r w are real: they have the form i z-i conjugate(z). Thus
G_R(w)=integral_S2 |R(omega)-R(e3)|^2
                  (|O(omega)|^2-|I(-omega)|^2) d omega.           (C4)
The change omega->-omega in the incoming term is indispensable.

Put h_l=j_l+i y_l. For phi_l=j_l(r)y_l(a)-y_l(r)j_l(a), the outgoing and incoming coefficients of its P_l mode are
O_l=(-i)^(l+1)[y_l(a)+i j_l(a)]/2,
I_l=i^(l+1)[y_l(a)-i j_l(a)]/2.
Since y+i j=i conjugate(h) and y-i j=-i h, these equal (-i)^l conjugate(h_l(a))/2 and i^l h_l(a)/2, respectively. Including the actual seed coefficients 1 and -i tau and the parity of P3 gives
O_0(omega)=[conjugate(h0(a))+tau conjugate(h3(a))P3(mu)]/2,
I_0(-omega)=[h0(a)+tau h3(a)P3(mu)]/2=conjugate(O_0(omega)).
(The subscript 0 here labels v_0, not a sole angular degree.)
Therefore |O_0|^2-|I_0(-omega)|^2=0 pointwise and G_R(v_0)=0 for EVERY R.

Let O_1,I_1 be the actual profiles of the explicit v_1 in (C2), and define
m(omega)=2 Re[conjugate(O_0)O_1-conjugate(I_0(-omega))I_1(-omega)]. (C5)
This is a real polynomial restricted to S2 of degree at most seven, since the two fields have maximal degrees three and four. Its coefficients are fixed by the exact Bessel data and tau; no free incoming data have been inserted. Formula (C4) gives
G_R'(v_0;v_1)=integral |R(omega)-R(e3)|^2 m(omega)d omega.          (C6)

For every real s, the explicit finite field v_0+s v_1 has zero trace on the entire sphere b. Its ordinary total imaginary flux there is zero. Conservation and its two-sided spherical expansion imply
integral (|O_0+s O_1|^2-|I_0(-omega)+s I_1(-omega)|^2)=0.
Differentiating this finite expression at s=0 proves integral m=0 exactly. This statement uses the unmodified field, not the zero operator D_1.

The density m is NOT identically zero. Take R(omega)=omega_1, so D_R=-i partial_1. Multiplication by -i does not change flux. At the actual zero wall this flux is the xx component C_xx=M_xx, because the plane pressure term has zero xx entry. The full actual calculation in B, with stationary outer wall, gives
integral omega_1^2 m=G_R'(v_0;v_1)=tau K>0, K=-c'_(u+i z)(0).     (C7)
Every sign and geometric factor here is the computed physical coefficient of B, not a general matrix model.

## 4. A single finite polynomial with negative flux

The following explicit selection avoids an increasing-order limit. Let M=max_S2|m|>0. Since integral m=0 and m is continuous nonzero, it is strictly negative on some nonempty open patch. Choose a compact measurable subpatch P of positive area disjoint from e3, and numbers eta,kappa>0, such that
m<=-eta and 1-omega_3>=kappa on P.
Such a patch exists even if a minimum occurs at e3, because its negative neighborhood has positive area away from that single point.

For an integer N>=1 define the finite REAL polynomial
R_N(omega)=(1-omega_3)(1-m(omega)/M)^N.
Use the polynomial extension of (C5) to R3. Then R_N(e3)=0. On {m>=0}, its squared weight is at most four, since 0<=1-m/M<=1; that part of the integral is at most 16pi M. On P the contribution is at most
-eta kappa^2 area(P)(1+eta/M)^(2N).
All other negative contributions are nonpositive. Choose and FIX one finite N such that
eta kappa^2 area(P)(1+eta/M)^(2N)>16pi M.                         (C8)
Existence follows from the strictly greater than one base. No sampling, enumeration, polynomial-approximation black box or computational certificate is required. With R=R_N fixed,
A_R:=integral |R|^2 m<0.                                        (C9)
This is a test of the actual profile m from B, not a density assumption on achievable boundary controls.

## 5. Physical conclusion, order of choices and scope

Fix tau as in B, then fix m,M,P,eta,kappa,N,R as in (C5)-(C8), THEN choose epsilon>0 small enough both for the exact B family and for the fixed finite-order remainder in (C3). Equations (C3),(C6),(C9) give
G_R(v_epsilon)=epsilon A_R+O_R(epsilon^2)<0
for every sufficiently small positive epsilon. For the SAME fields, B still gives M_A=M_B>0. Thus the positive first matrix coexists with a negative higher plane-annihilator flux.

By the complete Cauchy gluing in Section1, q_Bepsilon[p] cannot equal c partial_nuB v_epsilon for ANY c !=0. This is an actual original-plane incompatibility of this selected normal direction. It is not a claim that every shell eigenfield, every epsilon-dependent different direction, or the whole complete eigenspace is incompatible. It produces no original-plane pair and no all-radial/general CB/SC uniqueness.

Under the original fixed k,d, use y=k O^T x. The normalized flux and normals scale by fixed positive factors under pullback, and the test can be written in physical coordinates as R(-i k^-1 O^T grad_x)-R(e3), which annihilates the SAME coefficient-one original p. Its negative sign and the scalar-incompatibility conclusion are unchanged. No incident direction or amplitude is retuned.

## Reproduction and dependency boundary

Reconstruct B's exact spectral family and actual first variations, including its mass, gauge, normals and all-mode remainder. Check the Bessel incoming/outgoing phases directly, the antipodal change, zero total mass, and the positive xx moment. The explicit fixed-polynomial inequality (C8) then proves a negative finite-order flux and the full Cauchy contradiction. No numerical output, historical verdict or independent-review agreement is a premise.

The old C087 polynomial-flux identity and complete jet-recursion are credited as REUSE; their general identity alone did not produce the particular signed m on this B family. Whole-corpus and worldwide firstness are UNKNOWN. The new claim adds a selected-field obstruction to B's sign-compatibility construction; it does not negate that construction and does not convert A's separate prolate theorem into a general uniqueness result.

