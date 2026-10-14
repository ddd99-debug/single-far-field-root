# Exact zero-order flux branch and corrected novelty boundary

Author research after packet 001 was frozen. The three packet files are unchanged. Main target remains T_N on the full geometry class. No author-side verifier was dispatched.

## History correction

The exact phase059 statement and proof sections 0--5 (plus its contextual source section) were read from commit 300c05cab76134b847b0c228190a816cc3d50f32, as bound by SOURCE_BINDINGS_003.json. Its rotational chamber result already forces alignment and dim_R E_0>=2 for the actual original plane, independently of total multiplicity. Consequently constructing a rotational shell with only the m=+/-1 pair and E_0=0 would only apply that old theorem. The proposed spectral splitting application has been abandoned as a novelty route. No old acceptance is inherited, and it is not a premise of packet 001.

## Carrying question

Can exact two-field Green flux, on BOTH full walls with correlated q/r, force the atom determinant to vanish? The following calculation pays the complete flux identity and identifies the first missing implication. It is not claimed as a new optical theorem.

Let alpha_i in K_d, f_i=H alpha_i, e_i in E_ent, i=1,2. Write alpha_i=a_i delta_d+b_i delta_-d+h_i with smooth h_i. Let F_i be their common complete FF4 far field and U_i^-=f_i-S_-q_i, U_i^+=f_i-S_+r_i their actual fields. These fields and normals belong to one fixed geometry; no approximation or projection is used. Use a distribution pairing linear in the test function as in H. Define

    B_ij=<alpha_i, conjugate(F_j)>.

The whole-wall correlation gives exactly

    B_ij=-integral_Gamma+ f_i conjugate(r_j)
        =-integral_Gamma- f_i conjugate(q_j).                 (1)

Proof: F_j(omega)=-integral_Gamma+ exp(-ik omega.y)r_j(y)dS_y, and the same formula with q_j holds at the inner wall. Pair the conjugate formula with alpha_i and interchange a compact distribution with a smooth compact surface integral. Alternatively, the equality between the wall integrals follows directly from Green identity for f_i and conjugate(e_j) on the FULL shell: both solve Helmholtz, e_j has zero trace, and the shell outward normals are nu_+ and -nu_-. This is the line using both complete walls and their correlated derivatives. Since f_i=S_+r_i on the outer interior and f_i=S_-q_i on the inner interior, it is also the exact equality of the two associated single-layer quadratic forms. It is not positivity of either form.

For R containing D_+, put

    W_R(u,conjugate(v))=
      integral_|x|=R [partial_R u conjugate(v)-u partial_R conjugate(v)].

All incident-incident terms satisfy W_R(f_i,conjugate(f_j))=0 EXACTLY for every R, because both fields are entire Helmholtz solutions. In particular the a_i,b_i plane-plane terms do not leave an area-sized or logarithmic residue.

Write s_i=-S_+r_i. Its global distributional equation is (Delta+k^2)s_i=r_i delta_Gamma+. Integrating the divergence defining W, or using Green identity separately on both sides of the wall, gives

    W_R(f_i,conjugate(s_j))=B_ij,
    W_R(s_i,conjugate(f_j))=-conjugate(B_ji).

The outgoing expansion s_i=e^(ikR)F_i(omega)/(4pi R)+O(R^-2), with its differentiated expansion, gives

    lim_R W_R(s_i,conjugate(s_j))
       = i k/(8pi^2) integral_S2 F_i conjugate(F_j).

The whole zero boundary trace of U_i^+ implies W_R(U_i^+,conjugate(U_j^+))=0. Therefore the exact two-field optical identity is

    B_ij-conjugate(B_ji)
      +i k/(8pi^2) integral_S2 F_i conjugate(F_j)=0.           (2)

For a single unit plane this reads Im F(d)=k||F||_2^2/(16pi^2), checking the FF4 constant and sign. Applying the same argument outside D_- gives the SAME identity (2), because of (1); it does not supply a second independent sign condition.

## First unpaid arrow and hostile test of that inference

In (2),

    B_ij=a_i conjugate(F_j(d))+b_i conjugate(F_j(-d))
         +integral h_i conjugate(F_j).

No positive expression |a_1 b_2-a_2 b_1|^2 has been isolated. The false algebraic inference would be that (1)--(2), without additional geometric information, force that determinant to vanish. Setting F_1=F_2=0 makes (2) hold for arbitrary two atomic columns, including the identity matrix. This is a hostile test of the claimed inference from the displayed flux equation ONLY, not an actual two-wall construction with those profiles. No membership in K is asserted for that algebraic example. Packet 001 supplies an actual exact-kernel countertest for a different, order-one, stronger inference, and must not be used to fill this order-zero gap.

## Correctness, novelty, and T_N contribution

Correctness: (1)--(2) use actual compatible fields, both normal sources and all radiation terms; no angular limit or spatial regularization is interchanged. Novelty: the optical theorem itself is standard; neither it nor the phase059 application is counted as new N coverage. Contribution: the direct two-wall flux route has been reduced to its genuine first missing line: an additional geometric constraint beyond the repeated flux identity that controls order-zero atomic rank or the pure-delta coset. This checkpoint does not establish that constraint.

Next branch: investigate the exact phase/current obstruction on a whole chamber and determine whether its zero-order asymptotics force a nontrivial vortex/cohomology term, rather than silently imposing a global phase lift or a guaranteed regular nodal arc.
