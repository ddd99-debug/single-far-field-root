# A006 — reconstructed low jets and the exact degree step

AUTHOR derivation, J037 high-band source route. The low-jet argument is reconstructed here rather than treating M003 as a premise. The final application is explicitly conditional only on the complete own-wall comparison estimate in section 7, being developed by B. This is not yet a complete accepted finite-root theorem.

## 1. Actual variables and source

Dimensionless a=n pi, b=a+pi, original coefficient-one plane exp(i d.y). A_l= k F_l/(4pi), with F_l the FF4 Legendre coefficient. The outer actual sphere response is held fixed. On the inner sphere write

    q_l=(2l+1)(-1)^l exp(-ia)/(a H_l(a)),
    H_l(a)=sum_(s=0)^l (l+s)!/[s!(l-s)!] (i/(2a))^s.

This q is the ENTIRE actual material-normal derivative, not a density chosen for the argument. All actual/constructed fields below retain the full outgoing spherical series.

Fix lambda targets 0,pi/2,pi,3pi/2. Let j0=0 and j_i be a nearest integer to the positive solution of j(j+1)=2a lambda_i. Set

    f_z=sum_(i=0)^3 (-1)^(j_i+1)z_i P_(j_i), rho=|z|_1, J=max j_i.

For sufficiently large a, J<=4sqrt(a). All z are real. Define H_l(z)=A_l(D_(a+f_z))-A_l(B_b) and G(z)=(H0(z),a[H1(z)+3H0(z)]) in C^2, identified with R^4. This is the NEW family K_four(a), not B003's exponential coefficient ball. Section 9 explains when a is fixed and its protection.

## 2. Positive Gaunt estimate and honest reverse paths

Write P_j P_s=sum_L C_(js)^L P_L. Exact Gaunt coefficients are nonnegative (the usual factorial formula for an admissible triangle is a positive constant times a square, and all other coefficients vanish). Evaluation at 1 gives sum_L C_(js)^L=1. Symmetry of the triple integral gives

    C_(js)^L/(2L+1)=C_(jL)^s/(2s+1).

Consequently sum_s C_(js)^L(2s+1)=2L+1. For the weighted coefficient norm ||v||_*=sup_l |v_l|/(2l+1), multiplication by P_j has norm at most one. Multiplication by f_z has norm at most rho; products of height polynomials have Legendre l1 norm at most the product of their l1 norms.

The exact positive squared-Hankel polynomial proves |H_l(a)|>=1 (B004 section 4 also reconstructs this identity from its radial ODE). Therefore ||q||_*<=1/a.

A final low output L and a word with at most m height multiplications of degrees <=J can only receive paths whose EVERY intermediate index is <=L+mJ. This follows by tracing backwards from L and using |l-l'|<=J at each multiplication; diagonal radial operations never change degree. The forward field is NOT truncated. Restricting the diagonal bounds to this reverse-path band is exact for this output alone.

## 3. Uniform diagonal bounds and a source gain valid across the entire band

For c_l=l(l+1)/2 and lambda=c_l/a,

    H_l(a)=sum_s (i lambda)^s/s! product_(r=0)^(s-1)(1-r(r+1)/(2c_l)).

The product is between 0 and 1 for the terms s<=l. Thus for lambda<=L0,

    |H_l'(a)/H_l(a)| <= L0 exp(L0)/a.                 (3.1)

The same finite-polynomial differentiation bounds every fixed higher derivative of H_l divided by H_l by an explicit exponential-polynomial constant times a^-s. Since h_l(a)=(-i)^(l+1)exp(ia)H_l(a)/a,

    T_l:=h_l'(a)/h_l(a)=i-1/a+E_l,
    |E_l|<=L0 exp(L0)/a.                             (3.2)

For each fixed s<=4, |h_l^(s)(a)/h_l(a)| is bounded by a constant depending only on s,L0. The total sphere field has zero value and normal q; its radial ODE gives partial_r^s U0(a)_l=B_(s,l)q_l, with B_1=1, B_2=-2/a and the next finite B's bounded uniformly on the same band. No simple-eigenvalue hypothesis occurs.

Here is a uniform O(1/a) source gain that avoids a false fixed-l asymptotic. Put t_l=1/H_l and E_l=H_l'/H_l. The exact recurrences give

    H_(l+1)/H_l=1+i(l+1)/a-iE_l,
    H_(l-1)/H_l=1-il/a-iE_l.                         (3.3)

For large a with l^2/a bounded, both perturbations on the right have magnitude <1/2. Expand 1/(1+u)=1-u+u^2/(1+u), and take weights l/(2l+1),(l+1)/(2l+1). The weighted linear perturbation is i/a-iE_l, and the weighted quadratic error is O((l^2+1)/a^2+|E_l|^2)=O(1/a). Thus

    [l t_(l-1)+(l+1)t_(l+1)]/(2l+1)=t_l+O_L0(1/a).

Also t1=1+O(1/a). Combining with the exact physical derivative formula gives

    |D A0[P_l]|<=1,
    |D(A1+3A0)[P_l]|<=C_gain(L0)/a.                 (3.4)

The l=0 case follows directly from t1^2-1. All constants in this paragraph can be obtained from (3.1) and the displayed denominator >=1/2. It covers every l<=2J, including degrees much smaller than sqrt(a). It does not assume the fixed-l asymptotic is uniform.

## 4. Hessian gain reconstructed exactly

Let W1 be the complete outgoing first field with trace g1=-f q. Its radial derivative at the sphere is -T(fq). The quadratic Taylor field W2 has trace

    g2=f T(fq)+f^2 q/a
       =i f^2 q+f (T-i+1/a)(fq).                   (4.1)

This is half of the second derivative; the factor two in a second-derivative convention is not lost. The -1/a part of T cancels the exact base-field second derivative term.

For the second term in (4.1), every reverse path to L=0,1 lies in degree <=L+2J. By (3.2) and the weighted Gaunt estimate its coefficient at L has magnitude <=(2L+1)C rho^2/a^2. The outgoing low-output multiplier (-i)^(L+1)/h_L(a) has modulus <=a. Hence this term contributes O(rho^2/a) to either A0 or A1, and O(rho^2) to scaled G.

For the first term, its farfield equals -i times the first shape derivative with height f^2. The product f^2 has degree <=2J and Legendre l1 norm <=rho^2. Apply (3.4) termwise. This gives

    |A0(W2)|+a|A1(W2)+3A0(W2)|<=C2 rho^2.          (4.2)

This is an actual source-coupled Hessian bound at the anchor, not an absolute bound losing cancellation, not a full infinite-dimensional inverse, and not an estimate only for free forcing.

## 5. Cubic and quartic jets need only a weaker bound

Define W0=U0. For m=1,...,4 define the full outgoing W_m recursively by

    g_m=W_m(a)=-sum_(s=1)^m f^s/s! partial_r^s W_(m-s)(a).

For m-s=0 use the B_(s,l)q_l described in section 3. For positive m-s use the exact outgoing radial diagonal. Each Taylor word has m height factors and finitely many radial diagonals. By reverse paths, only degrees <=1+4J enter the two low outputs. Equations (3.1)--(3.2), the finite higher radial bounds and ||q||_*<=1/a imply

    |(g_m)_L| <=(2L+1) C_m rho^m/a, L=0,1.

Thus |A0(W_m)|+|A1(W_m)|<=C'_m rho^m. For m=3,4 the sufficient bound is

    |A0(W_m)|+a|A1(W_m)+3A0(W_m)|<=C''_m a rho^m. (5.1)

At rho=O(1/a), the cubic term is already O(a^-2). No fourth-order symbolic cancellation or uniform gain for every Taylor order is needed.

For a constructive coarse ledger, take L0=200, sufficient for all degrees <=1+4J once a is large. With K=exp(1000) and a>=K^2, (3.1), finite product differentiation, the first four radial-ODE recurrences and the at-most-four-factor word count give all fixed radial constants <=K and the low-jet constants in (4.2),(5.1) <=K^6. This is deliberately enormous; it follows from finite sums of at most fourth-order exponential-polynomial moments, not an unnamed shape inverse. A final packet may retain the sharper explicit finite sums instead of this coarse ceiling.

## 6. Uniform high-band tangent and the actual Newton vector

For lambda=c_j/a bounded above and bounded away from zero, the finite product formula yields

    H_j(a)=exp(i lambda)[1+(lambda/2+i lambda^2/6)/a+O(a^-2)].

To make the remainder uniform, put S_s=s(s^2-1)/(6c_j). For s<=j, the product differs from 1-S_s by at most S_s^2/2. For s>j set the product to zero; since S_s>=1 there, its difference from 1-S_s is at most 2S_s^2. Summing the absolute errors against lambda^s/s! bounds them by (1/(18c_j^2)) sum_s s^6 lambda^s/s!, a finite exponential-polynomial moment. Inversion is safe because |H_j|>=1. This proves the asserted uniform remainder with an explicit constant.

The weighted neighboring lambdas have mean increment 1/a and second moment (2lambda/a+1/a^2). Their signed third moment and absolute fourth moment are O(a^-2). Expanding exp(-i lambda) to fourth order, and the displayed first correction to second order, gives

    [j t_(j-1)+(j+1)t_(j+1)]/(2j+1)
      =t_j[1-(i+lambda)/a]+O(a^-2).

It follows that the signed four true columns of DG(0) converge to

    v_i=(exp(-i lambda_i),3(2i+lambda_i)exp(-i lambda_i)).

Integer rounding changes lambda by O(a^-1/2), so this convergence has a specified O(a^-1/2) bound derived from the same finite moments. The j0=0 column is exact separately. The limiting real map J_infinity is invertible. Indeed, for w=(w0,w1), write v=w1-6i w0; its inverse is

    z2=-Re(v)/(3pi), z0=Re(w0)+z2,
    z1=Im(v)/(3pi)-(3/2)Im(w0),
    z3=Im(v)/(3pi)-(1/2)Im(w0).

Under input l1 and output |w0|+|w1|, its norm is <=4. For sufficiently large a the exact J_a satisfies ||J_a^{-1}||<=8 by the ordinary finite matrix Neumann bound, with the threshold computed from the uniform column remainder. This is a paid actual four-real-coordinate inverse, not a worst-direction inverse imposed as input.

The actual anchor is

    G(0)=(0,3pi a/[(a+i)(a+pi+i)]).

Therefore the exact real Newton center z_N=-J_a^{-1}G(0) satisfies

    a z_N -> (1,0,1,0), and |z_N|_1<=3/a

for sufficiently large a. The vector is tied to the actual original-p residual. It is not a claim of nonlinear matching.

## 7. The one whole-field estimate required for the final application

The remaining input is the following precise comparison lemma, not currently inherited from an author label:

For rho<=4/a, the full series U0,W1,...,W4 converge with the derivatives needed on the collar containing the graph r=a+f. The complete trace

    E_f=(U0+W1+...+W4)|_(r=a+f)

satisfies ||E_f||_(H1(Gamma_f))<=C_wall a rho^5, where H1 uses physical surface measure and surface gradient in dimensionless y coordinates. C_wall is independent of sufficiently large a. The approximate field has the original plane plus an outgoing part, solves Helmholtz on the complete own exterior of the new graph, and has no singularity there.

This physical H1 norm is a times the scaled angular H1 norm used in A005; no extra factor a may be lost or inserted. The explicit multiplier estimate in B004 (also directly derived in A005 section 3) gives ||partial_n w||_L2<=C||E_f||_H1 for the actual outgoing error w. Green's formula and boundary area O(a^2) bound each low farfield by C a||E_f||_H1. Thus the error in G is bounded by

    C5 a^3 rho^5.                                  (7.1)

All modes occur in this wall norm and in the error problem. A finite Gaunt argument by itself cannot prove section 7.

## 8. Exact root by Brouwer, with no derivative-of-remainder requirement

IF section 7 is established, sections 4--5 give the actual continuous map expansion

    G(z)=G(0)+J_a z+R_a(z),
    |R_a(z)|<=C2 rho^2+C3 a rho^3+C4 a rho^4+C5 a^3 rho^5

for rho<=4/a, with all C's independent of a. Define the closed real l1 ball

    B_a={z:|z-z_N|_1<=1/a}.

It lies in rho<=4/a. The continuous map T_a(z)=z_N-J_a^{-1}R_a(z) satisfies

    |T_a(z)-z_N|_1
       <=8[16C2+64C3+256C4/a+1024C5]/a^2.

Choose ONCE an integer n such that a=n pi exceeds all preceding explicit/asymptotically bounded thresholds and

    a>=8(16C2+64C3+256C4+1024C5), a>=1.

Then T_a maps B_a to itself. Brouwer's fixed-point theorem gives z_*=T_a(z_*), hence EXACTLY G(z_*)=0. Since a>0, this is H0=H1=0. All retained m!=0 vanish in the actual axisymmetric fields by rotational invariance and exterior uniqueness; thus the COMPLETE degree<=1 projection vanishes. The proof requires only a continuous remainder, not a derivative estimate or a contraction claim.

The n is selected by analytic inequalities and then fixed; no numerical scan, continuation or n-to-infinity output limit is involved. Its exact numerical value need not be evaluated for the existence implication, but the inequalities and constants must be established, not assumed.

## 9. New protected family and limits

After this SINGLE n and its four degrees are fixed, take all real z with |z|_1<=4/a, paired with the fixed outer ball B_b. This K_four(a) is a compact finite-parameter family, completely different from B003's exp(j/4)(1+j)^4 coefficient ball. It is not claimed to belong to that older family.

For large a, |f|<=4/a and the inner wall lies strictly inside the outer sphere, with radial gap at least pi-4/a>=pi/2. The inner body is a smooth radial ball and its exterior is connected; both belong directly to CB and SC. The outer boundary point b omega has distance at least b-sup rho_inner>=pi/2 from the whole inner closed body, giving Hausdorff separation >=pi/(2k), with no radial-equals-Hausdorff shortcut. Support is the single finite ball of radius b/k. Every derivative of f is bounded by the fixed finite sum (4/a)max_i ||nabla^m P_(j_i)||; the constants now depend on this fixed a, as allowed. A standard explicit cutoff radial diffeomorphism, or the finite radial parameterization itself, gives C-infinity compactness with no degenerating limit. Reach can be bounded directly by the normal-chord argument of A004 after rescaling by a, since f/a has C2 norm tending to zero (using the sharp degree-squared Hessian bound, or a direct spherical derivative estimate).

This finite N=1 result, if section 7 closes, does NOT supply an original-p full-field near-root, a complete matching pair, feasibility for arbitrary N, or a uniform inverse at increasing degree. No full residual smallness is inferred from G=0. The fixed-n family must be preserved in any later N test; changing n changes its support and is not the same K.

## First open arrow at the time of this file

The complete explicit outgoing collar and physical H1 fifth-order wall estimate in section 7. Low-jet estimates and the finite-dimensional degree argument above are supplied here; they do not replace that missing whole-field estimate.
