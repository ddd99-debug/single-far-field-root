# Complete derivation and one exact angular countermodel

This is a scoped AUTHOR diagnostic, not a physical counterexample and not a fresh-verifier result. The standing hypotheses and normalization are those in STATEMENT.md. Angular distributions are complex-linear functionals; conjugation and pullback define the antilinear isometry Rg(ω)=conjugate(g(-ω)). H g(x)=〈g,e^(ik x·ω)〉. Surface S_j and angular scattering S_j below are distinguished explicitly by the words “layer” and “scattering”; formulas use L_j for the layer after Section 1.

## 1. Standard physical interface and exact signs

The only standard physical PDE inputs are existence/uniqueness and smooth-boundary regularity of the exterior sound-soft problem for smooth boundary data, exterior Rellich uniqueness, and unique continuation for constant-coefficient Helmholtz solutions. H g is entire for every finite-order distribution on the compact sphere, so its boundary values are smooth. These inputs therefore apply to every g∈D′(S²). Dependence on g is linear; F_jg is smooth (indeed analytic) in the observation direction.

Write L=Δ+k² and Φ(x,y)=e^(ik|x-y|)/(4π|x-y|), so LΦ=-δ. If q_{j,g}=∂ν_j U_{j,g}, with ν_j pointing from the obstacle into its exterior, the zero extension T_{j,g} satisfies

    L T_{j,g}=q_{j,g} δ_{∂D_j},
    T_{j,g}=H g-L_j q_{j,g},
    L_j q_{j,g}=H g in D_j.                              (1)

Here L_j q=∫_{∂D_j}Φ(x,y)q(y)dS_y. For the sign, Green's identity in the exterior uses outward boundary normal -ν_j and U=0, giving +q_{j,g} against the test function. The difference of the two sides of the second identity solves L=0 globally and is outgoing outside a ball, hence is zero. This last standard consequence can also be proved by integrating the imaginary part of the flux for an entire solution on large balls, applying the radiation condition to obtain zero far field, and then using Rellich and unique continuation. Formula (1) holds in distributions and pointwise off the source surface.

The far field of -L_jq is

    F_jg(ω)=-(4π)^(-1)∫exp(-ikω·y)q_{j,g}(y)dS_y.           (2)

The exact kernel identity

    Im Φ(x,y)=k/(16π²)∫_{S²}exp(ikω·(x-y))dS_ω

follows by rotating x-y to a polar axis and integrating exp(ik|x-y|t) from t=-1 to 1. Consequently, if f=F_jg, then

    (L_j-conjugate(L_j))conjugate(q_{j,g})=-ia H(Rf),
    conjugate(U_{j,g})=H(Rg-ia Rf)-L_j conjugate(q_{j,g}),
    a=k/(2π).                                             (3)

The conjugate here applies to the fundamental-solution kernel, not to its argument density. Indeed the Fourier transform of conjugate(q) on the frequency sphere is -4π Rf; multiplication by 2i times the displayed imaginary-kernel constant yields -ia H(Rf). Thus the right scattered part in (3) is outgoing and has far field Rf. Its total field has zero boundary values because it is the conjugate of U. Exterior uniqueness proves, with h=Rg-ia Rf,

    U_{j,h}=conjugate(U_{j,g}),
    q_{j,h}=conjugate(q_{j,g}),  F_jh=Rf.                  (4)

The same h works for both obstacles whenever g∈K. Applying (4) twice gives h↦g: directly Rh=g+ia f and hence Rh-ia R(Rf)=g. Therefore τg=R(I+iaF_1)g is an antilinear involution on K. No assumption of individually time-reversal-invariant illumination was made.

For g=δ_d, f cannot vanish. Otherwise Rellich gives zero scattered field in the connected exterior; the total field would be exp(ik d·x) and would have to vanish on a nonempty obstacle boundary, although this exponential never vanishes. Therefore h_s=-ia Rf is smooth and nonzero.

## 2. The whole common-incidence kernel injects into the mismatch eigenspace

The geometry E and C depends only on the fixed obstacles, not on g. For every g∈K, Rellich and continuation give U_{1,g}=U_{2,g} in E. They need not agree in bounded components of the common exterior.

Every boundary point of Ω_j=G_j\closure(E) is either on ∂D_j, where U_{j,g}=0, or is inside G_j on ∂E. In the second case it lies on ∂D_ell: if it were inside G_ell, a small ball in G_1∩G_2 meeting E would connect it to E. Approaching the point through E and using continuity of U_{ell,g} gives U_{j,g}=0 there. Each component C of Ω_j has boundary contained in ∂Ω_j, by local connectedness of balls in Ω_j. C is bounded, since the complement of a sufficiently large ball belongs to E.

The real and imaginary parts v of U_{j,g}|C belong to H¹(C), are continuous on its compact closure, and vanish on ∂C. Bounded first derivatives follow from regularity on the original smooth boundary, not from any regularity of ∂C. For ε>0 the truncation sign(v)(|v|-ε)_+ has compact support in C and belongs to H¹₀(C) by zero extension and mollification. Its gradient is 1_{|v|>ε}∇v. These truncations converge to v in H¹: ∇v=0 almost everywhere on {v=0}, and dominated convergence applies. Thus v∈H¹₀(C). The classical Helmholtz equation on C gives the weak eigenvalue equation first against compactly supported smooth tests and then against H¹₀ tests by density.

Accordingly the linear map

    J_C:K→E_C^C,  g↦U_{j,g}|C                             (5)

is defined on ALL of K. If its value is zero, unique continuation in the connected original exterior gives U_{j,g}=0 throughout G_j. Hence H g=-u^s_{j,g} is outgoing outside a ball. H g is an entire Helmholtz solution, so the entire outgoing uniqueness argument in Section 1 gives H g=0. Finally the Herglotz map is injective on distributions. For completeness, pairing its spherical-harmonic expansion with each Y_lm gives a nonzero constant times j_l(kr)g_lm, zero for every r>0. The analytic function j_l is not identically zero, so every coefficient g_lm vanishes. Smooth spherical-harmonic convergence and continuity of a distribution imply g=0. This proves injectivity of (5).

No injectivity across a missing obstacle sector was used. C is an open subset of one connected physical exterior; all continuation in this argument stays in that exterior.

## 3. Dimension two, the antipodal obstruction, and the actual real basis

Suppose dim_R E_C=2. Then its complexification has dimension two, so (5) gives dim_C K≤2. Both δ_d and

    h=δ_{-d}+h_s,  h_s=-ia Rf                             (6)

belong to K. They are independent: d and -d are distinct points of S², and a smooth function cannot cancel a nonzero atom at either point. Thus

    K=span_C{δ_d,h}.                                      (7)

In particular any smooth or L² element of K is zero, by comparing its two atomic coefficients in (7). Since h_s is nonzero and smooth, h_s∉K. Since h∈K, also δ_{-d}∉K. This explicitly identifies the invalid step in the attempted third-field argument: the summands of a kernel element do not separately belong to the kernel. Under the rank-two hypothesis they provably do not.

More generally, if equal far fields were available for both δ_d and δ_{-d}, the nonzero smooth h_s=h-δ_{-d} would also lie in K. The three elements δ_d,δ_{-d},h_s are independent. Injectivity (5) would give dim_R E_C≥3 for EVERY nonempty component C. This is a conditional consequence about an extra measurement, not a way of obtaining that measurement from the original data.

The τ-fixed real basis of K is

    g_1=(δ_d+h)/2,   g_2=(δ_d-h)/(2i).                    (8)

Their physical total fields are Re U_j and Im U_j. The atomic parts of (8) are respectively (δ_d+δ_{-d})/2 and (δ_d-δ_{-d})/(2i). The smooth parts are h_s/2 and -h_s/(2i). Thus g_1+i g_2=δ_d exactly; a two-dimensional real form permits the antipodal atom to cancel. The involution preserves the space, not every complex vector in it.

Independence can also be checked without angular distributions. A real relation A Re U_j+B Im U_j=0 on C continues through G_j. For a unit e perpendicular to d, the physical asymptotics on te and te+πd/(2k) give U_j→1 and U_j→i respectively, hence A=B=0. This uses the original fixed plane and outgoing O(1/r) asymptotics and works on every component.

## 4. What the real source sheets add, and what conjugation does not add

For the original q_j=q_{j,δ_d}, (1) says L_jq_j=p_d throughout D_j. Conjugating this interior equality and using (3) yields, pointwise throughout the SAME D_j,

    L_j conjugate(q_j)=p_{-d}-ia H(Rf)=H h.               (9)

Hence the conjugate reproduction is an automatic consequence of the original reproduction and the common radiation pattern. It is not an independent third support constraint. In particular replacing its right side by p_{-d} discards the nonzero entire correction Hh_s; that replacement is false because H is injective and h_s≠0.

Under (7), every common illumination is g=Aδ_d+B h. By linearity its actual total fields and actual density pairs are

    U_{j,g}=A U_j+B conjugate(U_j),
    q_{j,g}=A q_j+B conjugate(q_j),
    L_jq_{j,g}=A p_d+B Hh  in D_j.                        (10)

Conversely every such combination is common. These are actual physical statements conditional on the assumed pair; they do not furnish new supports. With the real normal-density pairs Re q_j and Im q_j, the reproduced incident fields are (p_d+Hh)/2 and (p_d-Hh)/(2i). These incident fields need not be real even though their TOTAL fields are real: an outgoing scattered field is part of the decomposition. Assuming that real total fields must have real incident fields would be another invalid step.

The full unknown remains the existence or exclusion of two different smooth supports with BOTH original equations L_jq_j=p_d and equal radiation. The nonradiating difference, q_1δ_{∂D_1}-q_2δ_{∂D_2}, and the dimension-two identities do not solve these simultaneous equations. The following model tests the angular-operator consequences only.

## 5. One full-sphere operator model, retaining analytic kernels and exact rank two

Everything from this point is an angular countermodel, not a claimed obstacle. It is useful because it retains more than a finite matrix or a dimension count. Rotate angular coordinates so d=N=(0,0,1), and put S=-N. Rotation back works for every fixed d. Use ordinary area measure, of total mass 4π, on S². Define H_0=e^(Δ_{S²}) spectrally by

    H_0 Y_lm=e^(-l(l+1))Y_lm.

This defines a positive, self-adjoint, injective operator from distributions to real-analytic functions; its kernel is jointly real analytic. The last assertion follows directly from Gaussian coefficient decay in the spherical-harmonic series, which converges on compact subsets of the complexified angular variables. The addition identity Σ_m|Y_lm(N)|²=(2l+1)/(4π) follows from rotation invariance and integration. R commutes with H_0.

Let x,y be the first two coordinate functions and define

    A_0=M_x H_0 M_x+M_y H_0 M_y.                          (11)

For a distribution g, the well-defined sesquilinear pairing satisfies

    〈g,A_0g〉=||H_0^(1/2)(xg)||²+||H_0^(1/2)(yg)||².     (12)

This follows by the spherical-harmonic series, all sums converging absolutely because distribution coefficients have polynomial growth. Thus A_0g=0 implies xg=yg=0, and the converse is immediate. The common zero set of x,y on the sphere is {N,S}. Away from it, division by one nonzero coordinate shows g=0. Near each point, x,y are local coordinates, and every smooth test function minus its value at that point is xφ_1+yφ_2. This follows by integration of its first derivatives along radial segments in the coordinate chart. A distribution annihilated by both coordinates therefore evaluates only that constant term. It is a multiple of the point mass. Consequently

    ker_D′ A_0=span_C{δ_N,δ_S}.                            (13)

The kernel contains no nonzero L² function. A_0 is positive self-adjoint and commutes with R, since R changes the signs of x and y separately and commutes with H_0.

Set B=εH_0 with ε=1/10, and let

    w=(I-iB)^(-1)δ_N=δ_N+v,
    α(ω)=(1+ω_3)/2,  β(ω)=(1-ω_3)/2,
    Wg=g+v〈g,α〉+(Rv)〈g,β〉.                             (14)

The resolvent on distributions is well defined: I-iB is invertible on L² by self-adjointness, and any distributional solution reduces to a smooth correction to its right side. Explicitly (I-iB)^(-1)f=f+i(I-iB)^(-1)Bf, with the last resolvent acting on L²; the equation then makes the correction analytic. Uniqueness follows because a homogeneous distributional solution is already smooth and hence in L².

The operator W is invertible on both L² and D′. Here is a quantitative check, not a smallness assertion left unstated. The harmonic coefficients of v are iεh_l/(1-iεh_l) times those of δ_N, where h_l=e^(-l(l+1)). Thus

    ||v||≤ε C_*,  C_*²=(4π)^(-1)Σ_l(2l+1)e^(-2l(l+1))
                    ≤5/(9π).

For the bound, l(l+1)≥l and e^(-2)<1/4, while Σ_l(2l+1)(1/4)^l=20/9. Also ||α||²=||β||²=4π/3. Hence

    ||W-I||≤2ε C_*sqrt(4π/3)≤4εsqrt(5/27)<2ε<1.           (15)

Neumann inversion proves L² invertibility. Since W-I is finite rank with analytic output functions and smooth input functionals, its L² inverse is I plus a finite-rank operator of the same kind, and extends as the inverse on D′. From α(N)=β(S)=1 and the opposite values zero,

    Wδ_N=w,  Wδ_S=Rw.                                    (16)

Moreover RW=WR: R interchanges α and β, conjugates scalar coefficients, and interchanges v and Rv. Therefore W*, its inverse, and the operator

    A=W^{-*}A_0W^(-1)                                    (17)

all have the corresponding R invariance. A is positive self-adjoint, analytic smoothing, and

    ker_D′ A=span_C{w,Rw}.                                (18)

Put C_1=B and C_2=B+A. Both are positive self-adjoint analytic smoothing operators, commuting with R. Each is injective on D′: for C_2 use the pairing as in (12); its B term is εΣh_l|g_lm|²>0 for g≠0, and its A term is nonnegative. C_1 is immediate. These arguments concern convergent distribution/smooth pairings, not a nonexistent L² norm of an atom.

Define the scattering operators by the Cayley transforms

    S_j=(I+iC_j)(I-iC_j)^(-1),  F_j=(S_j-I)/(ia).          (19)

Every I-iC_j is invertible on L² and D′ by exactly the resolvent argument used in (14). Thus S_j is unitary on L² and I plus analytic smoothing. To check JOINT analyticity of the latter kernel, C_j has matrix entries bounded by a polynomial times exp(-c(l²+n²)): multiplication by coordinates shifts degrees by at most one, and the finite-rank corrections in W and W^{-1} have Gaussian-decaying output coefficients and polynomial or Gaussian input coefficients. If Q_j=(I-iC_j)^(-1), the identity C_jQ_j=C_j+iC_jQ_jC_j bounds each matrix entry of the second term by the product of a Gaussian row norm, ||Q_j||, and a Gaussian column norm. This gives the same joint convergence, not just pointwise analytic output.

Since R is antilinear and RC_jR=C_j,

    R S_j R=S_j*=S_j^(-1).                               (20)

Writing R as antipodal pullback followed by conjugation, (20) is equivalent to the physical reciprocity relation for the kernel F_j(ω,η)=F_j(-η,-ω). Each F_j is injective on D′, since S_j-I=2iC_j(I-iC_j)^(-1) and C_j is injective there. In particular no plane is individually non-scattering in this model.

The resolvent identity gives the EXACT difference

    S_2-S_1=2i(I-iC_2)^(-1) A (I-iB)^(-1).                (21)

The outside factors are invertible on D′. Combining (18) and (21),

    ker_D′(F_1-F_2)
       =(I-iB)span{w,Rw}
       =span{δ_N,(I-iB)(I+iB)^(-1)δ_S}
       =span{δ_N,S_1*δ_S}
       =span{δ_N,R S_1δ_N}.                              (22)

In the second line, Rw=(I+iB)^(-1)δ_S. In the last line use (20). The second vector in (22) is δ_S plus a nonzero analytic function. Nonzeroness follows from injectivity of F_1 and R S_1δ_N=δ_S-ia R(F_1δ_N). Thus the kernel has exactly dimension two, with no nonzero L² vector; F_1δ_N=F_2δ_N is nonzero. S_1 and S_2 are distinct because A≠0 in (21).

Finally unitarity of S_j=I+iaF_j gives

    F_j-F_j*=ia F_j*F_j=ia F_jF_j*.                       (23)

This is normality and the optical operator identity. Since all kernels involved are smooth, their diagonal equality at N gives 4π Im(F_jδ_N)(N)=k||F_jδ_N||². Thus the nonzero common column is not achieved by dropping the optical theorem. The model satisfies the specified full-sphere angular assumptions exactly and still has the problematic single atom in an exactly two-dimensional difference kernel.

## 6. The surviving physical arrow

The countermodel has no assigned obstacles, surface normals, total Helmholtz fields, mismatch domain, or source-sheet interior reproductions. It is therefore NOT an example satisfying the complete physical hypotheses of Sections 1–4, and not a refutation of inverse uniqueness. Conversely no implication from (19)–(23) to realizability by smooth obstacles has been proved or assumed.

For the minimum-resonance route, the unresolved arrow is precisely: rule out (or construct) actual distinct smooth supports with L_jq_j=p_d throughout D_j, equal outgoing radiation, and a nonempty filled mismatch component whose weak real eigenspace is two-dimensional. The source conjugation identity (9), the two-cycle (8), unitarity, reciprocity, analytic angular smoothing, and finite-dimensionality alone do not supply such a rule. Higher multiplicities remain outside this bounded test. No general physical gap has been closed.
