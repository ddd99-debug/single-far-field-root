# Proof and actual-source test

Status: AUTHOR_UNVERIFIED. This is the full evidence for the bounded
NONLOCAL_SOURCE_SCHUR probe, not an accepted fact. Established inputs
are cited by fact_id. Routine calculations below are internal to this
one audit and are not proposed as separate facts.

## 1. Inputs and the three distinct resonant spaces

Fact edce6d1507222d53 supplies the complete own-wall source identity,
the exterior Poisson/DtN source formula, the whole-space single layer,
and the FF4 Green convention. In the notation of STATEMENT.md,

    P_j p_j=-s_j=S_j q_j in G_j,
    S_j q_j=p in D_j,      U_j^0=p-S_j q_j,
    L U_j^0=q_j delta_Gamma_j.                            (1.1)

Here S_j is convolution with Phi_k(x)=exp(ik|x|)/(4pi|x|).
In particular q_j=partial_nu_j p-Lambda_j p_j is the actual source,
not a parameter to be varied.

Fact 4cd51a75ed22d09d supplies equality only on E, compactness of W,
the complete hidden-fluid decomposition, and the variational spectral
framework on every bounded open set. We retain three different possible
Dirichlet eigenspaces:

* E_j on A_j=B_R\closure(D_j), arising when the outer trace is prescribed;
* E(D_j) inside the material, arising in a bare single-layer equation;
* E(O_j) on O_j=G_j\closure(E), arising after actual matching.

No one of these is substituted for another. The proof below keeps
E_j explicitly, explains the entire E(D_j) ambiguity, and retains the
physical members of E(O_j), including their hidden-fluid portions.
In particular the absence of exterior Dirichlet resonances does not
license deletion of an interior or filled-domain eigenfunction.

All operators in this audit concern the same fixed geometries and k.
There is no deformation, new incidence, prescribed density, or finite
mode approximation.

## 2. Full resonant boundary relation on the enclosing sphere

Choose R with closure(D_1 union D_2) strictly inside B_R. The sphere is
an artificial interface in each complete own fluid; its choice does not
alter the problem. The sets A_j have smooth disjoint boundary components
Gamma_j and S. No assumption k^2 not in spec(-Delta_Aj) is made.

Choose a smooth lifting H_j u with zero inner trace and outer trace u.
It may be chosen in the obstacle-free collar of S. The spectrum and
reduced inverse in STATEMENT.md exist by the variational framework in
fact 4cd51a75ed22d09d. In particular the entire eigenspace E_j is finite
dimensional and the distance to the rest of the spectrum is positive.
G_j^red is defined on the complement only, with both signs of
k^2-lambda_l retained.

Direct calculation gives

    gamma_S K_j u=u,  gamma_Gammaj K_j u=0,  Pi_j K_j u=0,
    L K_j u=Pi_j L(H_j u)=C_j u.                          (2.1)

If v solves Lv=0 with these traces, v-H_j u belongs to H_0^1(A_j).
Pairing its equation with every e in E_j gives C_j u=0. The complete
spectral solution is then

    v=K_j u+e_j,                         e_j in E_j.       (2.2)

Conversely (2.2) solves the Dirichlet problem whenever C_j u=0.
This proves both necessity and sufficiency, including every homogeneous
mode. If another lifting is chosen, the two zero-E_j components of a
solution have the same traces and their difference is both in E_j and
orthogonal to E_j, hence zero. Thus K_j on its compatible trace domain
is intrinsic.

For clarity about the normal signs, the outward normal of A_j is
radial on S and -nu_j on Gamma_j. If v is H^1 with Lv in L^2, its
complete weak outward conormal is defined by

    <gamma eta,partial_n v>
       = integral_Aj [conjugate(eta)Lv
                     +grad conjugate(eta).grad v-k^2 conjugate(eta)v].

It is independent of the extension eta by the distributional equation.
All normal rows below can be understood in this sense. With e in E_j,
Green's formula gives

    (e,L H_j u)_Aj=-integral_S u conjugate(partial_r e).   (2.3)

Thus C_j u=0 retains every orthogonality condition
integration_S u conjugate(N_j e)=0. These conditions are not optional
rows of a singular DtN map.

Outside S the total field with prescribed trace u and original incident
p must be

    p+P_out(u-p|S).

Its radial derivative on S is Lambda_out u+b_p. Matching this derivative
to (2.2) gives exactly system (S). The forcing is b_p, not zero.
Each full two-boundary Cauchy relation is multi-valued in its normal
trace through N_j E_j; the augmented system retains that full relation.

## 3. Safe elimination and exact equivalence to matching

First consider either single-obstacle part of (S). Given its solution
(u,e_j), use (2.2) in A_j and p+P_out(u-p|S) outside S. Equal Dirichlet
and normal traces glue these fields into a distributional Helmholtz
solution on all G_j. It has zero trace on all Gamma_j and has outgoing
scattered part. The complete exterior uniqueness in the accepted
Poisson/source framework identifies it with U_j.

Conversely the actual U_j restricted to A_j has the representation
(2.2), with u=gamma_S U_j and e_j=Pi_j(U_j|A_j), and solves its forced
single-obstacle system. This proves that both u and the entire kernel
coefficient e_j are determined by the original field. No local block
has been inverted.

By (1.1),

    gamma_S U_j=p|S-Z_j,       Z_j=gamma_S P_j p_j.        (3.1)

The joint system (S) is therefore solvable precisely when Z_1=Z_2.
Equality of those traces gives equality of the two outgoing scattered
fields outside S by exterior uniqueness for a sphere, and hence equality
of their FF4 far fields. Conversely equal far fields imply equality
outside S and on E by the accepted Rellich/continuation entrance.
Consequently

    (S) solvable
      <=> Z_1=Z_2
      <=> gamma_S(S_1 q_1-S_2 q_2)=0
      <=> F_1=F_2,     with q_j fixed by (Q).              (3.2)

This is the actual Schur elimination. It is an equality of full solution
sets, not a proof that its zero set is empty. It uses the unchanged
one-column right-hand side and supplies no additional incident column.

The homogeneous single-obstacle augmented system is injective: its
reconstruction is an outgoing zero-wall solution on G_j, hence zero.
This is a property of the complete glued system. It does not imply
injectivity of T_j, of a local interface block, or of a bare layer map.

## 4. The missing modes in a bare layer inverse

Here is an explicit check of why using V_j^(-1) would change the
problem at an interior eigenvalue. Let V_j=gamma_Gammaj S_j. If a
smooth density r satisfies V_j r=p_j, outgoing uniqueness gives
S_j r=P_j p_j in G_j. Set

    e=(S_j r-p)|D_j.

Then e belongs to the entire Dirichlet eigenspace E(D_j). Inside D_j,
S_j q_j=p by (1.1), so S_j(r-q_j) equals e inside and zero outside.
For the material-outward normal,

    L(e^0)=-(partial_nu_j e)delta_Gammaj,
    L S_j(r-q_j)=-(r-q_j)delta_Gammaj.

Hence

    r=q_j+partial_nu_j e,                 e in E(D_j).     (4.1)

Conversely, Green's identity gives
S_j(partial_nu_j e)=e in D_j and zero in G_j, so every density in
(4.1) satisfies the same boundary equation. The full affine solution
space is retained.

The actual physical identity has e=0 because its interior layer equals
the original p throughout D_j. The own-exterior formula (Q) already
selects this physical density. It does not accomplish this selection
by inverting V_j or by asserting that E(D_j) is empty.

## 5. Hidden traces and their complete transmission

Define the actual cross traces

    x_1=gamma_Gamma1 U_2^0=p_1-gamma_Gamma1 S_2 q_2,
    x_2=gamma_Gamma2 U_1^0=p_2-gamma_Gamma2 S_1 q_1.        (5.1)

They are unknowns if one tries a boundary-only system, but they are
not free functions. Formula (5.1) determines them from the entire
original opposite-wall sources. On the complete original walls,

    gamma_Gamma1 W=-x_1,        gamma_Gamma2 W=x_2.         (5.2)

On an exposed wall portion adjoining E, matching makes the cross trace
zero. On a wall buried in the other material it is zero by zero
extension. On a hidden common-fluid interface it can be the other
field's nonzero trace. Common-wall points also have zero total traces.
No value on a hidden interface is replaced by an E value.

The exact Poisson elimination, for example in G_1, is

    P_1 x_1-(S_2-P_1 gamma_Gamma1 S_2)q_2
       =P_1 p_1-S_2 q_2
       =U_2^0-U_1.                                      (5.3)

The operator in parentheses is the zero-own-trace Dirichlet correction
of the complete opposite-wall single layer. Its source in G_1 includes
all of Gamma_2 lying in that own fluid. Equation (5.3) includes the
hidden boundary data x_1 and has far field F_2-F_1. Thus eliminating
x_1 returns exactly (3.2), not a new zero-source condition.
The analogous formula on G_2 has the interchanged indices.
This also identifies the overlap with the historical C088 interface
recorded in X_HISTORY_AUDIT.md; no novelty for that identity is claimed.

The filled-domain modes provide a useful independent check. By
fact 4cd51a75ed22d09d, u_j=U_j|O_j lies in the full E(O_j).
Let u_j^0 denote its zero extension within G_j. On the actual matching
pair, the weak transmission condition is

    L(1_E U)+L(u_j^0)=0 in distributions on G_j.           (5.4)

The zero extensions are understood through
1_E U=U_j-u_j^0 in G_j, so (5.4) needs no Lipschitz boundary or finite
number of hidden components. On a smooth internal face, it says the
complete two conormals cancel. All members of E(O_j) remain available
in this relation; the actual member is fixed by transmission.
On H, u_1 and u_2 are different own-field restrictions, and (5.4) is
applied separately. The sphere formulation solves each complete G_j,
so it retains, rather than discards, these filled-domain modes.

## 6. What the full energy and radiation rows actually give

For v_j=U_j|A_j, Green's identity and zero inner trace yield

    integral_Aj (|grad v_j|^2-k^2|v_j|^2)
       = integral_S conjugate(u)[Lambda_out u+b_p].       (6.1)

The left side is real. Thus the full imaginary relation is

    Im integral_S conjugate(u)Lambda_out u
       =-Im integral_S conjugate(u)b_p.                  (6.2)

The left side is the nonnegative outgoing radiation norm in FF4.
The original right side is present; it is not an unspecified error.
For a matching pair both complete own domains give the same equation.

The real difference in (6.1) is also exactly accounted for. Decompose
A_j into E intersect B_R and O_j, as in fact 4cd51a75ed22d09d.
The E contributions cancel, and

    integral_Oj (|grad u_j|^2-k^2|u_j|^2)=0               (6.3)

because u_j is a Dirichlet eigenfunction at k^2. Its one-material and
hidden-fluid integrals are retained inside this zero total. The real
difference is therefore 0=0. This proves neither a sign for a mixed
real source pairing nor a bound on a localization commutator.

The failure is not a choice of an unfortunate eigenbasis. It occurs
before any basis is chosen and preserves the entire resonant spaces.

## 7. Localizing the actual complete source relation

Let h be a real compactly supported smooth function on physical space.
It is a test, not an incident field. Direct product differentiation gives

    L(hU_j)=C_h U_j,       gamma_Gammaj(hU_j)=0,
    partial_nu_j(hU_j)=h q_j.                            (7.1)

Retaining the complete Poisson response gives the exact splitting

    hU_j=(hp-P_j(hp_j))+(P_j(hp_j)-hP_jp_j)
         =w_j(h)+z_j(h).

Both terms have zero wall trace. Outside a compact set they are
outgoing Poisson fields, so their outgoing character is legitimate,
but neither is generally homogeneous:
Lw_j(h)=C_h p and Lz_j(h)=-C_h P_jp_j.

Taking the entire own-wall normal trace yields

    h q_j
      = [partial_nu_j(hp)-Lambda_j(hp_j)]
         -p_j partial_nu_j h+[Lambda_j,h]p_j.             (7.2)

The square bracket is the normal trace of the forced field w_j(h).
It is not the measured source for a second Helmholtz incidence.
The final two terms are the normal trace of z_j(h), the complete
outgoing response to -C_h P_jp_j. In particular assigning those terms
zero would change the complete original response.

The incorrect shortcut “zero trace plus outgoing implies hU_j=0”
would omit C_h U_j in (7.1). Exterior uniqueness applies to the
homogeneous equation, not to that compact forcing. The same defect
appears in every weighted source test, regardless of whether its
notation uses a DtN map, a Poisson map, or a Schur complement.

## 8. Direct whole-domain evaluation of the polarized source skew

Keep the constant phase, real measures, and H_h in STATEMENT.md.
The real kernel C_k is the real part of Phi_k and satisfies
L C_k=-delta, so

    L H_h=-h sigma_I.                                    (8.1)

Its surface potentials and their pairings are absolutely defined:
a smooth compact surface has area O(r^2) in a ball of radius r,
and summing dyadic annuli bounds its integral of 1/|x-y|.
Each potential is continuous and locally H^1, including at intersections
of the two walls. In particular no integration over a fictitious smooth
boundary of H is needed.

For either j, zero extension and the original weak source formula give

    L(h V_j^0)=h a_j delta_Gammaj+1_Gj C_h V_j.            (8.2)

Pair (8.2) with H_b. The compact factor hV_j^0 allows integration by
parts without a term at infinity. Equation (8.1) then gives

    <h a_j delta_Gammaj,H_b>
       =-integral_Gj H_b C_h V_j-<h V_j^0,b sigma_I>.      (8.3)

This identity can also be obtained by smooth regularization and passage
in H^1 and continuous surface traces. The own-wall part of the last
pairing is zero because V_j^0 vanishes on Gamma_j. The opposite-wall
part retains V_j in its own fluid, including hidden interfaces.

Set h=a in (8.3), then interchange a and b and subtract. The two entire
surface products are the identical product ab V_j^0 sigma_I and cancel,
without imposing any zero trace on the opposite wall. The first-order
operator C_h has formal adjoint -C_h. Its boundary term on Gamma_j
vanishes because V_j=0 there. Hence

    <a a_j delta_Gammaj,H_b>-<b a_j delta_Gammaj,H_a>
       =integral_Gj V_j(C_a H_b-C_b H_a).                 (8.4)

Subtract the j=2 identity from j=1. This proves (B) exactly.

Writing F_ab=C_a H_b-C_b H_a, its full domain content is

    B(a,b)= integral_M1 V_1 F_ab-integral_M2 V_2 F_ab
                       +integral_H (V_1-V_2)F_ab.        (8.5)

The E contribution cancels by the actual equality there. The H term
does not cancel unless its actual two fields make it do so.
Every integral is finite because F_ab is supported where the weights
or their derivatives are supported.

Now substitute the complete relation Q, or equivalently
V_j=Re(exp(-i phi)(p-P_jp_j)), into either side of (8.4).
It remains the same identity. Thus the new full-domain implementation
does not replace the signed volume expression by zero. This is the
explicit compensation equivalence sought in the assignment.

There is a second useful check that retains the SUM case. Put
p_I=Im(exp(-i phi)p), let K_im=Im Phi_k, and set

    sigma_A^lambda=a_1 delta_Gamma1-lambda a_2 delta_Gamma2,
    Z_lambda=Im(exp(-i phi)U_1^0)
                         -lambda Im(exp(-i phi)U_2^0).

Taking imaginary parts of (1.1) gives, with no local approximation,

    C_k*sigma_I=(1-lambda)p_I-Z_lambda
                              -K_im*sigma_A^lambda.     (8.6)

For lambda=-1 the first term is 2p_I. Z_lambda contains
2 Im(exp(-i phi)U) on E and the actual SUM on H; it is not compact.
For any weight h,

    H_h=h[(1-lambda)p_I-Z_lambda-K_im*sigma_A^lambda]
                                    +[C_k*,h]sigma_I.   (8.7)

In B(a,b), the three h-multiple terms cancel as the same product
ab sigma_R. The nonlocal commutators remain. This is a cancellation
of explicit equal terms, not permission to discard the plane,
the incoming correction, or hidden-fluid data before the calculation.

## 9. Why radiation positivity does not sign this commutator

On the abstract disjoint union of the original walls, C_k induces a
real symmetric layer matrix C. Multiplication by a real weight is a
real self-adjoint operator M_a. The operator in the skew is

    J_ab=M_a C M_b-M_b C M_a,      J_ab^*=-J_ab.           (9.1)

B(a,b) pairs two different real source columns against J_ab. There
is no nonnegative quadratic form in (9.1). An imaginary DtN radiation
identity is a different form.

Here is a minimal algebraic stress test of the inference
“positive imaginary part controls the sign of the real weighted skew.”
Let c be any real number and, on C^2, put

    A_c=[[0,c],[c,0]],   Lambda_c=A_c+i I,
    M_a=diag(1,0),       M_b=diag(0,1),
    r=(1,0)^T,          t=(0,1)^T.

The imaginary Hermitian part of Lambda_c is I>0 for every c, while

    r^T(M_a A_c M_b-M_b A_c M_a)t=c.                      (9.2)

Both signs and zero occur with the same strict imaginary positivity.
This refutes only the proposed algebraic implication. These matrices
are not claimed to be obstacle DtN maps, and r,t are not asserted to
be physical source columns. It does not refute a future estimate
using additional CB/X-specific information. No physical construction
has been made.

The full boundary derivation in Sections 2–8 supplies no such additional
estimate. Its energy test returns (6.2)–(6.3), and its localized test
returns (8.4). This, rather than (9.2) alone, is the reason the present
probe has not paid the source debt.

## 10. Exact interface with the two actual origins

Use the complete geometric source definitions of fact 19b5305b7bbd1e8b.
In that notation w=exp(2 psi), rho_j=w^j/tau,
I_R=wJ has I_R'=rho_1 R, and the based periodic functions satisfy

    J_nm=(D9/2)J5+12D1 T7,
    p_nm=integral_0^L I_R' J_nm ds.

All functions here are determined by the original finite recurrence.
The original R_nm includes the fifth-wall source, seventh-wall
difference and all the lower-state contributions; it has not been
replaced by a freely specified remainder.

Let h_n,h_m be the accepted actual leading normalizations, and set
c_0(s)=(h_n h_m |tau|)^(-1/2),
A(s)=c_0 I_R, B(s)=c_0 J_nm.
These names are test weights, not new wall parameters.
Since tau has a constant sign on the closed circle and both based
primitives are periodic, direct integration gives

    integral h_n h_m tau(A B'-B A') ds
      =sign(tau) integral(I_R J_nm'-J_nm I_R') ds
      =-2 sign(tau) p_nm.                                (10.1)

This is only an internal substitution into the accepted definitions;
it is not a new fact or a new higher-period calculation.

Choose an even smooth transverse cutoff chi, equal to one near zero,
and set a_epsilon=chi(r/epsilon)A(s),
b_epsilon=chi(r/epsilon)B(s) in the actual tube, extended smoothly
with compact support. Take
lambda=-(-1)^(n/2)(-1)^(m/2) in sigma_I. Then the functional in (B)
is literally A08 SOURCE_COMPARISON (5.3), on the same actual sources,
same two phases, same complete weights and same SUM convention.
This is an equality of definitions, not an appeal to its unaccepted
asymptotic as a theorem.

For comparison only, A08 claims the coefficient

    -2 alpha beta n m M_n M_m (-1)^(n/2) sign(tau) p_nm/pi

at epsilon^(n+m+2) log(1/epsilon), where alpha>0 and beta!=0 are
the actual leading phase amplitudes and
M_j=integral_R chi(t)t^j dt. That asymptotic remains AUTHOR_UNVERIFIED
in this audit. Our exact conclusion does not depend on it.
If that coefficient is later accepted, (8.4) forces precisely the same
coefficient in the complete volume expression. The Poisson/DtN
substitution cannot remove it by algebraic elimination.

In particular no estimate
B(a_epsilon,b_epsilon)=o(epsilon^(n+m+2)log(1/epsilon))
has been derived. Even if such an estimate were later proved and the
A08 coefficient accepted, it would imply p_nm=0 and hence R_nm=0;
one would still have to show why this excludes an accepted coefficient
branch. It would not by itself exclude C0=C1=C9=0.

Without any unverified asymptotic, the accepted coefficient alternatives
can be stated exactly:

    (C0,C1,C9)=(0,0,0),                                   (10.2a)

or, for the actual distinct positive even n<m,

    C9!=0, C1=-(D1/D9)C9, C0=8C9/D9.                     (10.2b)

No calculation above adds a condition inconsistent with (10.2a) or
(10.2b). In particular it proves neither that the coefficient vector
is nonzero nor that C1 C9 has the opposite sign to (10.2b).
That is the precise failure of the proposed consumer, not a claim that
a hypothetical matching X pair exists.

## 11. Historical pressure test and exact role of the hypotheses

The elimination and commutator identities in Sections 2–9 need smooth
complete own walls and connected own exteriors. They do not use
connectedness of the whole material or whole boundary, an exposed
crossing curve, or two distinct origins. Thus they cannot by themselves
be cited as a specifically CB or X exclusion.

The C093–C095 historical result is a pertinent check of any stronger
universal assertion: the complete finite A union C/B union C pair has
the same original k,d, coefficient-one plane, full FF4 and connected
own exteriors. Its actual common-material response participates in all
the formulas above. The historical full double-wall section, full
CFIE and joint feedback/control root make this compensation physical
within that historical scope. They are used here only to test the
scope of a proposed universal argument, not as a new fact predecessor.

The entire materials and boundaries of that historical pair are
disconnected. It has no exposed X crossing circle. Accordingly it is
not a counterexample to an X-specific estimate, nor a CB counterexample,
and it does not disprove the assigned P=0 source target.

The X and two-origin hypotheses enter this audit only in Section 10,
where they identify the actual weights, lambda and accepted source
relations. No CB/topological input has been proved to constrain the
whole-domain commutator (8.4). This is exactly where an additional
mechanism would have to enter.

## 12. Outcome

The all-mode boundary system and its hidden-trace elimination were
completed. Two direct attempts to extract a further constraint were
completed: the complete real/imaginary energy rows and the weighted
own-domain Poisson/source test. They return (6.2)–(6.3) and (8.4),
respectively. Neither supplies the missing independent estimate.

This probe should not be promoted merely as a routine DtN identity,
and repeating it with renamed boundary blocks is not recommended.
A return is warranted if a genuine CB/X-specific estimate acts on
the fixed-source commutator or the complete third-period coefficient
vector and explicitly excludes at least one of (10.2a),(10.2b).
The general N, X, CB and SC questions remain open.
