# Integration of the two complete internal proofs

This text is Part III of P.md. All references to forward/consumer sections
mean the complete verbatim internal proofs in Parts I and II of that same
document. GM4073a37711d6f732 and GM0fb75f26c94b6b34 identify their authorship
and frozen evidence only; neither is a mathematical predecessor.
No acceptance is inferred from their self-audits or from advisory reading.

## III.1. Fixed geometry, source order and the one physical material

Fix the data in S.md. In Part I set a_f=a=f, and use the same original
k,d,c,xi_0 as in Part II. A real orthogonal coordinate change used to
write d=e_3 in Part I does not change the physical direction or remove
the factor exp(ik d·c). Both parts keep p(x)=exp(ik d·x).

Choose R_c=2f>f. Let epsilon_043(k,R_c)>0 be any threshold supplied by
exact C043 phase031(B). Part II §1 proves, in the energy convention
cap_N(C)=inf integral |grad phi|^2 over compact smooth real phi>=1 near C,

    cap_N(K_b)=8 pi f/log((b+1)/(b-1)),
    K_b=closure({x:xi(x)<b}).

The right side tends to zero as b decreases to 1 with f fixed.
Choose, once, 1<b_c<min(xi_0,R_c/f) so that this capacity is strictly
less than epsilon_043(k,R_c). Then choose

    xi_*=(1+b_c)/2,    L=xi_0+1,
    K=X([xi_*,L] x S^2).

Thus 1<xi_*<b_c<xi_0<L, the entire core K_bc is contained in
B_Rc(c) and compactly inside E, and K is the WHOLE fixed confocal
shell. These choices depend only on the fixed data, before g and B.

To identify the physical domain precisely, use the inverse in S.md,
proved in Part II §1. Off Sigma, X is a diffeomorphism of the whole
real product (1,infinity) x S^2. If
||g||_S<(xi_0-b_c)/2, the material specified in S.md contains the
open confocal core N_bc, is open at every point of Sigma, and has
the exact graph as its complete boundary. Every material point
outside the core can be joined to it by decreasing xi at fixed omega;
the material is path connected. Every point exterior to its closure
can be joined by increasing xi to a common complete outer leaf;
the exterior is connected and unbounded. The wall is a smooth
embedded one-sided image of S^2. Its complementary sets are exactly
this material and its connected exterior, because every off-segment
point has precisely one xi,omega pair, and Sigma lies inside the
material. Consequently the bounded interior in Part I is exactly
the Sigma-union-subgraph definition in Part II and S.md.

This equality is also realized by the two global maps used internally.
For either cutoff used in Parts I or II, t_g(s,omega)=s+chi(s)g(omega)
is strictly increasing, equals s near 1 and near infinity, and sends
xi_0 to xi_0+g(omega). Each ray interval (1,xi_0) therefore maps
onto (1,xi_0+g(omega)); both maps fix a whole neighborhood of Sigma.
Their entire image of E is the same D_g. Equality of the two maps
away from the wall is unnecessary: both construct or estimate the
unique physical sound-soft field of that very same material.

## III.2. Independent forward supply on the whole shell

Apply the complete Part I argument to the fixed K just selected.
It gives a finite S_F>0, positive tau_F and epsilon_F, and a finite
nonnegative C_F, all chosen before g or any matching assertion.
Enlarge C_F to at least 1 if necessary and set S=S_F.

For every allowed real-on-S^2 g with ||g||_S<epsilon_F, its actual
same-p field has a single-valued holomorphic Helmholtz continuation
H_g^F on all T_tauF(K), and

    sup_(T_tauF(K)) |H_g^F-H_0^F| <= C_F ||g||_S,
    H_g^F(x)=U_(D_g)(x) for every real x in G_(D_g) intersect T_tauF(K).

These assertions are the conclusion of the internal construction,
not a new premise. In particular Part I §§3–6 first solve the full
physical weak problem with the unchanged load
a_f P(b)(partial_xi-D_b)p_b. The outgoing reconstruction uses the
difference of the two total traces, w_g(b)-w_0(b).
Part I §§7–8 then continue that full difference to the fixed whole
shell and identify it on all real exterior points. This order
precludes inferring an unknown trace norm from a proposed continuation.

For clarity the five earlier counterpressure issues are paid inside
Part I, not by the CP1–CP5 card. Section 3's trace lifts and weak
conormal bound prove |mu_nm|<=C_b(n+1). Sections 6 and 8 retain
the original load and the outgoing DIFFERENCE. Section 1 gives a
distance-only factorial-square envelope for every normalized row,
column and inverse basis change, including |m|=n and both low tails.
Sections 4–5 use the same-sign weighted forcing space Y_t and the
negative-weight adjoint identity on finite arrays before completion.
Section 2 and (5.4) explicitly convert geometric width with sinh
and asinh, paying coefficients once while preserving the same solution
weight through the Neumann series. The full radial m^2/P term, all
2n+1 azimuthal multiplicities, and the real axes remain included.

## III.3. A common tube and identity of the actual reference fields

Part II §2 constructs a fixed tau_geom>0 on which its reference
H_0^C is holomorphic on a neighborhood of closure(T_(2tau_geom)(K)).
This uses only the same reference geometry and K, not the perturbation.
Choose

    tau_plus=(1/2) min(tau_F,tau_geom)>0.

The two reference functions H_0^F and H_0^C are single-valued
holomorphic on the connected common domain T_tauplus(K).
Its connectedness follows since K is connected and the domain is
the union of the open Euclidean complex balls of radius tau_plus
centered on K. Overlapping balls along any path in K connect the union.

They are the SAME function there for the following concrete reason.
The nonempty real open shell
{X(xi,omega):xi_0<xi<L, omega in S^2} is contained in K and in the
actual exterior of E. On that shell both reference functions equal
the actual U_E for the same coefficient-one p, by Part I §8 and
original C140 Lemma 4.1 as used in Part II §2. In a complex
polydisk about a real point in this shell their difference is
holomorphic and zero on a real three-dimensional open box.
The one-variable identity theorem in each of its three variables
makes it zero on the polydisk. The holomorphic identity theorem
on connected T_tauplus(K) makes it zero throughout that tube.

This argument does not identify them by notation or by a choice of
a separated basis. It also checks the branches: on the tube both
use the square roots of (z-c∓fd)·(z-c∓fd) with positive real part,
and the branch of sqrt(xi^2-1) positive on the real shell.
They agree there and are single-valued on the chosen common domain.
No loop around an individual focus or slit endpoint is introduced.
The C140 translation phase exp(ik d·c) is retained in both.

Write their common restriction as H_0, and define
H_g=H_g^F restricted to T_tauplus(K). Restriction preserves
holomorphy, the homogeneous complex Helmholtz equation, the
pointwise physical identity at EVERY real exterior point of the
smaller tube, and the error bound C_F||g||_S. The reference
reflections also agree, since this tube is invariant under
coordinate conjugation.

## III.4. Consumer domains, fixed ambient balls, and the final epsilon

Apply the construction of Part II to precisely this fixed
S=S_F and 0<tau_plus<=tau_geom. It accepts every such finite
S and positive width. It chooses b_-,b_+, the radial stadiums
and bounded quadric products, the finite reference common-zero
cover, and constants epsilon_C>0, delta_C>0 as in its (77).
These choices are functions of only the fixed data, S and
tau_plus. They are made before g,H_g or B. In particular (24)
shrinks the product widths to fit inside the already supplied
tube around K; it does not ask tau_plus to reach the core from
a neighborhood of the known wall.

The reference (W) used by that construction is certified for
this exact E in Part II §7. It verifies every C142 C0–C4 premise
with the original C140 full field, both correlated phases on
the whole quadric, both legal rulings, and the separate C048(A)
whole-layer exclusion, before applying accepted fact
f0504a2b98a31670 part 4. This yields the precise exterior
nonzero-component condition (W) for E. It is not a claim of
(W) for arbitrary reference geometries or for every D_g.

For completeness, the ambient-map entry is the map Psi_g of
Part II §8, whose support is a fixed shell a_0<=xi<=a_3,
where b_c<a_0<xi_0<a_3<b_+<L. It is identity on a full
neighborhood of Sigma and outside this compact shell and has

    Psi_g(E)=D_g,
    sup_R3|Psi_g-id|+sup_R3||D Psi_g-I|| <= C_map ||g||_S.

Here C_map is fixed from finite real charts, derivatives of X
on an enlarged support shell, and the Cauchy bound supplied by
the already fixed S. It contains no norm of an unknown field.
Use the distinct origin-centered radii

    mathsf R=|c|+fL+1,
    mathsf S=mathsf R+1,
    mathsf L=mathsf S+1.

Equation (20) of Part II bounds every material point by
|x-c|<=f xi, so closure(E), closure(D_g), and the map support
are inside B_mathsfR(0). The map is identity outside
B_mathsfS(0). Its epsilon_C includes the positive margin for
the native part 2 threshold delta_amb; this is an ordinary
global C^1 map condition, not a capacity-of-thin-difference
assumption. These are exactly the original centered-ball
and full-material hypotheses of f0504a2b98a31670 part 2.

Choose now, once,

    epsilon=(1/2) min{
        1, epsilon_F, epsilon_C, delta_C/(1+C_F),
        (xi_0-b_c)/2, (xi_0-xi_*)/2, (L-xi_0)/2 } >0.

All entries are finite positive constants previously chosen
from the fixed data. Any additional source-domain, coefficient
or legality margin in Part I is already in epsilon_F, and
every such margin in Part II is already in epsilon_C.
Thus this final choice preserves all strict hypotheses.

Given any g in S.md with ||g||_S<epsilon, the forward construction
applies and the consumer's shape condition is satisfied.
Moreover

    sup_(T_tauplus(K))|H_g-H_0|
          <= C_F||g||_S
          < C_F delta_C/[2(1+C_F)]
          < delta_C.

This supplies every line of Part II (11) with its strict
inequality and correct physical field. Neither a new choice
of tube nor an unknown continuation norm is needed.

## III.5. The complete competitor argument and conclusion

Only at this stage fix an arbitrary B in FIB_(k,d)(D_g).
All constants and the actual H_g are already fixed independently
of B. The native reduction in Part II §§7–9, namely fact
f0504a2b98a31670 parts 4 and 2 with the certified E and actual
Psi_g, gives O_Dg empty and, if B differs from D_g,

    closure(B) compactly contained in D_g.

The filled region O_Dg here is the entire
G_Dg minus closure(E(D_g,B)), where E(D_g,B) is the unbounded
component of G_Dg intersect G_B. Its definition includes every
hidden common-fluid component. The reduction imposes no
initial size, chart, genus, topology or response bound on B.

Now the complete Part II §6 applies. Put
b_B=max_(closure B)xi, using the whole compact obstacle.
If b_B>b_c, its actual farthest confocal wall point and the
increasing-xi ray supply a connected physical fluid patch on
which U_B=H_g. Zero Cauchy data cannot hold on its whole wall
patch; a nonzero actual conormal point supplies a complex
hypersurface where H_g and its full reflection vanish.
The moving known-wall factor is a unit there because
closure(B) is strictly inside D_g. This contradicts the
fixed dimension-at-most-one bound for the two quotients
proved in Part II §§3–5, including both axis fibers and
all critical/multiple zeros. The wall box and nonzero
point may depend on B, but none sets a threshold.

If b_B<=b_c, the WHOLE closure(B) is inside K_bc, and hence
its capacity is less than epsilon_043(k,R_c), with closure(B)
inside B_Rc(c). Exact C043 phase031(B) applies with B as its
small-capacity reference and D_g as its arbitrary competitor.
The same k,d,unit p and all complex far-field data are retained.
It forces B=D_g, again contradicting the assumed strict
containment. No focal-segment containment of B was assumed.

Both cases exclude every distinct B, proving the unconditional
singleton fiber in S.md. All unknown material and original
source quantifiers have survived the argument.

This is one author proof, with the two substantial new modules
proved internally and the displayed native/historical inputs
at their exact scopes. Its new validation obligation is the
whole integrated theorem. No unverified module is offered as
an accepted predecessor, and no independent verdict is claimed.
