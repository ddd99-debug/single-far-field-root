# C120 root author proposal 007 — higher outgoing tests on the SAME actual B005 shell family

PROPOSED AUTHOR_RESEARCH. This is a new follow-through to be reconstructed by the native lead. It inherits NO packet002 review/verdict. No general CB/SC uniqueness or actual same-data pair is asserted. No calculation/model/service call was made in deriving this note.

## Exact object and proposed physical conclusion

Use the SAME actual analytic material/eigenfield family of packet002 object B, normalized k=1,d=e3:

    v_epsilon = u_epsilon - i tau v_epsilon^(real),

with tau>0 fixed by B's strict positive first-order tensor inequality, after the exact spectral correction/scaling lambda. Its full actual outer wall B_epsilon has first shape derivative ZERO at epsilon=0. The field has genuine COMPLETE shell PDE/zero walls and retains all higher angular content. Proposed conclusion: for all sufficiently small positive epsilon, NO nonzero complex scalar multiple of this selected eigenfield's complete outer normal can equal the actual original-plane q_B_epsilon[p]. This excludes this normal direction, not the full eigenspace or all radial geometries.

## 1. The complete original-plane requirement used

For any polynomial R in three real variables (complex coefficients are also allowed), define the constant-coefficient differential operator

    D_R = R(-i grad) - R(e3).

It annihilates p=exp(iz), commutes with Helmholtz, and sends an actual U=p+s to an outgoing field D_R s. Thus on the entire physical outer wall,

    G_R(U)=Im integral_boundaryB conjugate(D_R U) partial_nu(D_R U)dS
          =integral_S2 |R(omega)-R(e3)|^2 |F_far(omega)|^2 d omega >=0.

This is a standard interface, not itself a new result. Under a hypothetical equality of complete value/normal data with a shell eigenfield, elliptic normal-jet recursion or source-free Cauchy gluing identifies every finite jet from both fluid sides. Therefore G_R may be evaluated on the shell-side jets of that SAME eigenfield, with the MATERIAL outer normal. No physical field is read through solid. A negative G_R forbids complete Cauchy identification. The test is homogeneous under multiplying the field by any complex scalar.

## 2. Why the actual first variation permits an exact global profile calculation

B's actual zero-state field is

    v0(r,mu)=phi0(r) - i tau phi3(r)P3(mu),
    phi_l=j_l(r)y_l(a)-y_l(r)j_l(a).

Its actual Eulerian derivative is the finite explicit Helmholtz field

    v1(r,mu)=-gamma g1(r)P1(mu)
               +i tau gamma[(3/7)g2(r)P2(mu)+(4/7)g4(r)P4(mu)],

where g_l(a)=1,g_l(b)=0 and g_l is the real Bessel combination in B's proof. These are the COMPLETE first derivative, not a truncation of v_epsilon. Both explicit v0,v1 extend as finite Bessel fields to r>0 and vanish at r=b. Only THESE explicitly constructed auxiliary derivatives are continued; no full v_epsilon outgoing/entire extension is presumed.

Since the actual B_epsilon shape, normal, area and spectral scaling are stationary to first order, for every fixed finite-order D_R,

    G_R(v_epsilon)=G_R(v0)+epsilon G_R'(v0;v1)+O_R(epsilon^2).

Analytic elliptic dependence supplies the finite C^m remainder needed by this particular operator. It is not a uniform estimate over all R or a limit interchanging increasing order with epsilon.

Let O_j(omega),I_j(omega) be the outgoing/incoming coefficients of these explicit finite fields v_j, using v_j=e^(ir)O_j/r+e^(-ir)I_j/r+O(r^-2), with differentiated expansions. For any finite such field and D_R, Green flux at r=b equals

    integral |R(omega)-R(e3)|^2
                   (|O(omega)|^2-|I(-omega)|^2)d omega.

The mixed oscillatory radial terms have real flux and disappear. The minus argument in I is ESSENTIAL: an incoming derivative has multiplier R(-omega), and changing omega to -omega aligns the weights. The construction uses no freely chosen incoming wave; these profiles belong to the actual seed and its actual derivative.

## 3. Seed balance and the nonzero signed first variation

Using h_l=j_l+i y_l, the coefficients of phi_l at infinity are

    O_l=(-i)^(l+1)(y_l(a)+i j_l(a))/2,
    I_l=i^(l+1)(y_l(a)-i j_l(a))/2.

For the specified coefficients 1 and -i tau at degrees0,3, parity P_l(-mu)=(-1)^l P_l(mu) gives EXACTLY

    O0(omega)=(conjugate(h0(a))+tau conjugate(h3(a))P3(mu))/2,
    I0(-omega)=(h0(a)+tau h3(a)P3(mu))/2
               =conjugate(O0(omega)).

Hence G_R(v0)=0 for EVERY polynomial R. Define the continuous (in fact finite angular polynomial) signed function

    m1(omega)=2 Re[conjugate(O0) O1
                          -conjugate(I0(-omega)) I1(-omega)].

Because the whole finite field v0+s v1 vanishes identically on r=b for every real s, its net flux is exactly zero. Its outgoing/incoming norm difference therefore has zero derivative:

    integral_S2 m1=0.

However m1 is NOT zero. For R(omega)=omega_1, D_R=-i partial_1 and the shell-side flux is precisely the xx entry of B's C/M (the e3 pressure term has no xx component). B's actual strict calculation gives

    G_R'(v0;v1)=tau K>0,  K=-c'(0)>0.

Thus this conclusion is tied to B's computed real geometry/field, not any generic test direction. It also verifies the signed function is nonzero without evaluating every profile coefficient.

## 4. A finite polynomial detects a negative flux

A continuous nonzero m1 of zero integral is negative on a nonempty open patch. Such a patch can be chosen away from e3. Choose a real continuous bump supported there, nonzero, and vanish near e3. Real restrictions of polynomials are uniformly dense on S2. Approximating this bump by polynomials and subtracting their value at e3 produces a finite real polynomial R with R(e3)=0 and

    integral_S2 |R(omega)-R(e3)|^2 m1(omega)d omega <0.

This is an existence of ONE finite test R for the fixed tau/seed/derivative, not a density assumption on physical wall controls. It follows from compact polynomial approximation and a strict integral gap. Fix that R BEFORE choosing epsilon. The actual finite-order expansion then gives G_R(v_epsilon)<0 for all sufficiently small positive epsilon.

This contradicts the complete original-plane outgoing requirement in Section1 if its full Cauchy normal were identified with a nonzero multiple of the chosen eigenfield. Multiplication by a scalar changes G_R by its positive squared modulus, so cannot repair the sign. All new walls and full field modes remain in the actual v_epsilon; the finite field is used only for its EXACT first variation at the stationary outer wall.

## What this would and would not close

If the steps survive reconstruction, it closes the actual Cauchy incompatibility of the PARTICULAR positive-first-tensor eigenfield direction in B005. It explains why a first positive radiation matrix can pass while full outgoing compatibility still fails. It does not exclude other coefficients, higher modes in E, arbitrary fields, an epsilon-dependent different eigenfield direction, finite nonlocal geometries or all CB/SC. The associated small-geometry pair also has other known local physical exclusions; those are not claimed new here. The proposed increment is the signed higher-test obstruction on the SAME positive-matrix actual field, not another local-radius continuity statement.

Please check the outgoing test signs, seed profile balance, whole-field first variation, stationary-wall transport, all finite derivative control and the no-solid/complete-Cauchy argument. If a flaw exists, identify its FIRST true arrow and an exact countertest. If it is mature, freeze a separate complete statement/proof and use the two authorized nonauthors only AFTER their packet002 first reports are frozen, with no inherited verdict for this new object. Preserve all old packets/returns. Known denied services remain untouched; no C121 or extra role. This remains inside unified C120 budget.
