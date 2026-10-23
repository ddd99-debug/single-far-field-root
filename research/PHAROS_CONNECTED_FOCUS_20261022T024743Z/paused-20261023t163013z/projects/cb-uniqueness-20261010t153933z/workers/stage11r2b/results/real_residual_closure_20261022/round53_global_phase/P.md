# Complete proof attempt: physical phase circles, optical source, occupied gap

execution_backend: PHAROS. AUTHOR_UNVERIFIED, R53.
All new steps below are internal to this one object. The direct native
inputs are fact_id 9c6765dbbdd8695f, edce6d1507222d53 and
ac6edaca56e3ddfa at the scopes identified below. R51, R52 and helper
advice are not predecessors. No mathematical computation is used.

## 1. Complete operators, observations and source conventions

Native 9c6765dbbdd8695f, Part I §§0–4, supplies the full real-frequency
outgoing exterior inverse, smooth boundary regularity, reciprocal
Dirichlet Green kernel, physical-area Poisson representation, complete
FF4 kernel and outgoing DtN symbol. Its Part II supplies the fixed-space
pullback, original load and finite C6 forward/conormal estimates. These
statements concern each complete exterior, including all its fluid
branches. We never invert a Dirichlet operator on the shell Ω or remove
a shell eigenspace. Every use is on a smooth legal material in S.

For clarity, the weak realization on K_E=B_(45/k)\closure(E) has
V_E={u in H¹(K_E):u|Γ_E=0} and the exact outgoing sphere map Λ_45.
For an ambient map Φ equal to the identity outside |x|<44/k, put
F=DΦ, j=det F and A_Φ=jF^-1F^-T. The full pulled form is

 B_Φ(u,v)=∫K_E[A_Φ∇u·∇conjugate(v)-k²j u conjugate(v)]
           -<Λ_45 Tr u,Tr v>,
 ell_p(v)=<∂r p-Λ_45p,Tr v>.                              (P1)

The load is fixed. The total pulled field is B_Φ^-1 ell_p. No incident
derivative or additional physical experiment is introduced. Λ_45 retains
all spherical harmonics; its inverse argument does not assume an
interior or shell nonresonance condition. The annular and FF4 observation
of an outgoing difference is a bounded map of its S_45 trace. Its
angular derivatives through order two are obtained by differentiating
the separated free-space representation outside S_45. The constants
are finite because Aplus is separated from S_45 by 1/k.

The same native Green convention is

 G_E^+(x,y)=G_E^+(y,x), L G_E^+(.,y)=-δ_y,
 E_E^+g(x)=∫Γ_E ∂ν_yG_E^+(x,y)g(y)dS_y.                  (P2)

In its source variable the kernel has zero Dirichlet trace. Its full
FF4 in the observation variable is U_E(y;-ω); differentiating gives
Q_E(ω,y)=∂ν_yU_E(y;-ω). This is an indexed mathematical kernel,
not additional measured incidence. The smooth family of original
weak inverses proves all finite source/observation derivatives used
in (S4). In particular a_E is smooth on the complete wall, with

 ||a_E||C^j≤K_E,j e,
 K_E,j=sup of the corresponding differentiated column X norms,          (P3)

up to fixed finite atlas constants. The norms in (P3) include both
components of the master X. Equation (S4) follows by interchanging
the smooth separated kernels and the Hilbert products.

Native edce6d1507222d53, one-obstacle part 1, in the uncentered FF4
convention gives for every smooth outgoing Dirichlet field v=E_E^+g

 ∫Γ_E g conjugate(q_E)=F_v(d)-2iγ∫S² F_v conjugate(F_E),
 ∫Γ_E[conjugate(f)Λ_E^+g-g conjugate(Λ_E^+f)]
                         =2iγ∫S² F_g conjugate(F_f).       (P4)

Its actual original optical law is Im F_E(d)=γ||F_E||²_2.
The source identity is F_E(ω)=-∫Γ_E exp(-ikω·y)q_E(y)dS_y,
with the whole material-zero extension satisfying L U_tilde=q_EδΓ_E.
The material, boundary and exterior in S satisfy precisely the native
one-obstacle hypotheses. No two-obstacle same-data premise is imported.

Transpose reciprocity ∫fΛ^+g=∫gΛ^+f and (P4) imply that
(Λ^+-Λ^{+*})/(2i)=γℱ_E^*ℱ_E. Reciprocity also identifies Λ^{+*}
with the incoming map Λ^-: both have the conjugate of the symmetric
outgoing kernel. Thus its entrywise real and imaginary kernels are
real symmetric. The imaginary kernel is the full smooth radiation Gram,
proving (S2). The real part is an order-one operator with principal
symbol -|ξ|_g by native 9c I.4. Its proof uses a local left parametrix,
not invertibility of a possibly resonant single layer. These distinctions
will matter in the second variation.

If F_E vanished identically, outgoing uniqueness would give s_E=0 on
G_E, and then p would vanish on its nonempty wall, although |p|=1.
Thus ||F_E||_2>0 and ||S_E||_X>0. Similarly F_R=0 would make the
outgoing difference vanish on G_B and hence R=0. This proves
0<P≤e² and all nonzero denominators used below.

## 2. The physical Hessian and the undivided sign, reconstructed

For smooth independent normal graphs y+t f_E(y)ν_E(y), differentiating
the zero boundary trace gives U'_E=-E_E^+(q_Ef_E). Because the original
incident load is fixed, the Eulerian derivative is outgoing. A mixed
second differentiation of the same trace gives

 U''_E;f,g|Γ_E=-f_E∂ν U'_E;g-g_E∂ν U'_E;f
                         -f_Eg_E∂νν U_E
 =f_EΛ_E^+(q_Eg_E)+g_EΛ_E^+(q_Ef_E)+H_Eq_E f_Eg_E.         (P5)

Here Δ=∂νν+H_E∂ν+ΔΓ at the wall and the entire wall trace of U_E is
zero, so ∂ννU_E=-H_Eq_E. Normal transport is
dotν=-∇Γg; its scalar product with ∇U_E=q_Eν is zero. Therefore
dot q_E=-Λ_E^+(q_Eg_E)-H_Eq_Eg_E.

These differentiations are justified by (P1): matrix products,
determinants and inverses are smooth on a small C1 coefficient ball,
the complete inverse is given locally by a convergent Neumann series,
and smooth data admit the fixed-order boundary estimates of native9c.
For each pair of smooth velocities the same argument applies twice
with finitely many higher norms. We need no regularity claim for a
relaxed nonsmooth minimizer.

There is a useful check on the physical area and adjoint. If g_E is the
current normal velocity and a boundary test v is held fixed after
pullback, the solution with that trace has Eulerian derivative
-E_E^+(g_EΛ_E^+v). Differentiate
<R_t,O_E,t v_t>_X=∫Γ_E conjugate(a_E,t∘X_t)v J_t dS.
The area derivative is dot J=H_Eg_E. Complex duality gives

 dot a_E=O_E^*Lg-Λ_E^{+*}(g_Ea_E)-H_Eg_Ea_E.               (P6)

Lg contains both physical walls. This check retains the area transport
and the cross-wall residual variation. Combining (P5) with J=e²/2
gives precisely (S5), and polarization gives its full bilinear form.
At a stationary point the second derivative in any other smooth chart
differs only by a first-variation acceleration term, which vanishes.
Thus these normal tests are legitimate physical tests.

Here is the necessary sign without relying on R52. On one wall write
q=u+iv, a=s+it and c=su+tv=Re(q conjugate(a)); u,v,s,t are real.
Write C for the real part of Λ, T for its full radiation part, and M_b
for multiplication by a real function. Direct multiplication gives

 M_s C M_u+M_u C M_s+M_t C M_v+M_v C M_t
 =M_c C+C M_c+[M_s,[C,M_u]]+[M_t,[C,M_v]].                (P7)

This is an exact identity of operators on smooth real functions.
If c=0 everywhere, the whole first pair on the right vanishes.
The curvature term Hc in (S5) vanishes too. Consequently the order
one and real order zero terms both cancel, including any real
subprincipal symbol. Radiation has not been discarded: its exact
quadratic contribution before multiplication by σ_E is

 2∫ f[t T(uf)-s T(vf)]dS.                                (P8)

The other retained term is ||Lf||²_X. Both (P8) and this term have
smooth kernels for tests on one wall, by the complete separated
Poisson/FF4 representations. They are small at high tangential
frequency, but are present at every finite frequency.

To identify the remaining sign, use the local symbol convention
Op(p)f(x)=(2π)^-2∫exp(i(x-y)·ξ)p(x,ξ)f(y)dy dξ.
For an order-one symbol p with principal part p_1=-|ξ|_g,
Taylor expansion of u(y) at x in the composition with multiplication
gives [C,M_u] with leading symbol (1/i)∂ξp_1·du.
The next commutator with M_s has leading symbol
Σ_ij(∂ξ_iξ_j p_1)(∂_i s)(∂_j u). The signs can be checked
directly from its kernel factor (s(x)-s(y))(u(y)-u(x)).
Each multiplication difference reduces the order by one. The
order-zero remainder of C therefore contributes order at most -2.
For a smooth chart all differentiated Taylor remainders have the
symbol bounds needed here. These facts also follow from the finite
layer expansion established in native9c I.4, and introduce no new
global inverse or exterior sign assumption.

Let Π_ξ project tangent vectors perpendicular to ξ^sharp. The real
stationary diagonal operator, including the wall sign, has symbol

 h_-1(x,ξ)=-σ_E |ξ|_g^-1
       [∇s·Π_ξ∇u+∇t·Π_ξ∇v].                            (P9)

For f_N=χ cos(Nψ) supported in one smooth chart with dψ≠0, substitution
of the two exponentials in the local Fourier representation gives

 Q_J[f_N on E]=(2N)^-1∫χ² h_-1(x,dψ)dS+o(N^-1).           (P10)

The order ≤-2 remainder contributes o(N^-1); the mixed exponential
terms have nonstationary phase 2Nψ and are integrated by parts.
Smooth off-diagonal, radiation and observation kernels give the same
smaller remainder. Every field/source in the exact formula survives;
only this necessary high-frequency test takes a limit. A negative
symbol at a point remains negative on a sufficiently small chart,
and then (P10) is negative for sufficiently large finite N. Each such
test has a sufficiently small legal deformation interval of its own.

On a two-dimensional wall every tangent line is perpendicular to some
ξ^sharp. Nonnegative physical Hessian for all real smooth tests therefore
implies (S6) at every point, including q=0. No estimate is obtained by
dividing by q at its zeros, and there is no elliptic lower bound.

## 3. The circle argument, including the radial direction

On q≠0, stationarity gives a=i bq with
b=Im(a conjugate(q))/|q|², a single-valued smooth real function.
Expanding its derivative in real and imaginary parts yields

 Re[(∂_v conjugate(a))(∂_v q)]
                    =db(v) Im(conjugate(q)dq(v)).          (P11)

Thus (S6) is -σ db(v)j^flat(v)≥0 for all tangent v,
j^flat=Im(conjugate(q)dq)=|q|²α and α=Im(dq/q).
This one-form is globally defined on q≠0. Locally it is the derivative
of a local argument; it is closed, and its integral on a closed loop
is 2π times the winding of the actual nonzero function q along that
loop. This asserts no global argument.

For nonzero covectors B,J, if -σ B(v)J(v)≥0 for every v, then
B=μJ with -σμ≥0. To prove it, take v0 in ker J and v1 with
J(v1)≠0. If B(v0)≠0, the products at v0+t v1 have opposite
signs for small positive and negative t. Hence B annihilates ker J,
which proves proportionality; evaluation at v1 gives its sign.
The conclusion includes B=0. Applying this at j≠0 gives

 db=μ |q|²α, -σμ≥0.                                    (P12)

At a transverse zero, the actual map q to C is a real local
diffeomorphism. Restrict it to the inverse image of a small round
disk and write q=r exp(iθ) on its puncture. On each circle r>0,
α(∂θ)=1 and j^flat(∂θ)=r². Hence -σ∂θb≥0.
The function b is single-valued and periodic, so its integral
derivative is zero; continuity and the one sign force ∂θb=0
at every point of that circle. Equation (P12), with r²>0, now forces
μ=0 and therefore db=0 there in BOTH tangent directions. All circles
fill the punctured disk, which is connected, so b is one constant.
This step removes a possible radial b(r); angular monotonicity alone
would not do so. Continuity gives a=i bq also at the central zero.

For the alternative phase entry, orient a smooth embedded closed loop
so α(γ')>0. Since a material wall is orientable, a small tubular
neighborhood of that loop is an annulus. Its parallel closed curves
retain the strict inequality by compactness and C1 continuity. Along
each curve (P12) again gives a one-sign derivative of a periodic b.
It vanishes, then μ=0 and db=0. Thus b is constant on the entire open
annulus. Merely knowing a nonzero integral of α without this strict
sign would not justify this argument.

## 4. Actual Green lift and complete-wall propagation

For any bounded complex-linear functional λ_C on X define in the
source-free region G_E∩{|x|<45/k}

 Z_E,λ(x)=conjugate(λ_C(Obs_y G_E^+(y,x))).                (P13)

The observation is separated from this region. Both the annular
derivatives and the entire FF4 part of Obs_y remain in (P13).
Boundedness of λ_C and the smooth kernel family justify every local
derivative in x. Reciprocity and (P2) imply LZ=0 there, zero Dirichlet
trace on all Γ_E, and ∂ν_E Z=a_E when λ_C=<R,.>_X.
The field may have sources in the observation region and incoming
behavior outside it. No outgoing condition on Z through those sources
is asserted or needed.

If the phase argument gives a=i bq on a wall patch, then
Z_E,λ-i bU_E has zero Dirichlet and conormal Cauchy data there.
Extend it by zero through a smaller patch. For a compact smooth test
the distributional boundary terms are its trace and normal derivative;
both vanish. The extension is a weak homogeneous constant-coefficient
Helmholtz solution in a ball. Local regularity and analyticity, in the
precise continuation scope of native edce/9c, make it zero in that
ball, since it vanishes on its interior-side open subset.

The truncated exterior is connected. Indeed closure(E) lies strictly
inside |x|<44/k. A path in its connected full exterior from any point
to infinity, stopped at its first crossing of a sphere between 44/k
and 45/k, stays inside the larger ball. The free enclosing annulus
connects all such crossings. Analytic interior continuation therefore
propagates Z_E,λ=i bU_E throughout the truncated exterior. Its complete
wall conormal gives a_E=i bq_E on all Γ_E, including every other zero,
handle and boundary region. This is physical continuation, not
analytic continuation of a possibly nonanalytic boundary quotient.

We will also use connectedness of Ω. For any point of Ω, a path in
G_D to infinity must first exit B through Σ. Just before exit it is
in the inward collar of Σ. Positive wall separation makes that whole
collar disjoint from D; connected Σ makes the collar connected.
Every point of Ω connects to it, proving the claim without deleting
any bounded part of the physical fluid.

## 5. Optical identification on every outer observation and the source gap

For any outgoing observation V define

 ℓ_E,C(V)=-iF_V(d)-2γ∫S² F_V conjugate(F_E),
 ℓ_E(V)=Re ℓ_E,C(V).                                     (P14)

Point evaluation is bounded in H²(S²): for example, in the full
spherical-harmonic expansion Cauchy–Schwarz pairs the H² weights with
the convergent sum Σ_l(2l+1)(1+l(l+1))^-2. The specified covariant
norm is equivalent to these weights on the fixed unit sphere.
Consequently ||ℓ_E||≤C_ev+2γ||F_E||_2 in the unchanged X. Multiplying
the first identity (P4) by -i gives

 ℓ_E,C(O_Eg)=∫Γ_E g conjugate(iq_E),
                       O_E^*ℓ_E=i q_E.                  (P15)

In particular the globally constant a_D from §4 implies that the
bounded functional δλ_C=λ_C-bℓ_D,C has zero inner adjoint.
We must still prove it vanishes on every outer observation, rather
than assuming inner controllability or a free complex actuator.

For smooth inner trace g, put T_DB g=(E_D^+g)|Σ. Complete outgoing
uniqueness on G_B gives O_D=O_B T_DB. The corresponding adjoint
relation is

 a_D(y)=∫Σ conjugate(P_D,y(x)) a_B(x)dS_x.                 (P16)

Let δη be the outer adjoint of δλ_C and construct
z_δ(x)=∫Σ G_D^+(x,y)conjugate(δη(y))dS_y. This field is outgoing,
has zero trace on Γ, and its inner normal derivative is the conjugate
of the zero inner adjoint by (P16). It is homogeneous throughout Ω.
The zero-Cauchy continuation just used, and connectedness of Ω, give
z_δ=0 there. The surface layer is continuous, so its complete outer
Dirichlet trace is zero. Outgoing uniqueness on G_B gives z_δ=0 in
the entire outer exterior as well. Its exact jump is
[∂ν_Bz_δ]_(out-in)=-conjugate(δη), so δη=0. This proves (S7)
for every smooth complex outer trace. Smoothness of all adjoint
densities follows from their separated column formulas (P3).

On G_B the actual two total fields satisfy
U_D=U_B+E_B^+τ, τ=U_D|Σ. Thus R=-O_Bτ is an allowed test.
Let C_R=∫S²F_R conjugate(F_D). The two original optical laws give

 Re ℓ_D,C(R)=Im F_R(d)-2γ Re C_R
 =γ(||F_B||²-||F_D||²-2Re C_R)=γP.                       (P17)

Because λ_C(R)=<R,R>=e² is real and positive, (S7) gives
b=e²/(γP)>0. The imaginary part is
0=-b[Re F_R(d)+2γ Im C_R], proving the full condition (S8).
This condition is additional to the two real optical laws; taking
only a real dual pairing would miss it.

The complete field s_D is outgoing and smooth on G_B, because D is
strictly inside B. It is E_B^+(s_D|Σ), so it is another legitimate
test in (S7). Its optical functional is

 ℓ_D,C(S_D)=-γ||F_D||²_2-i Re F_D(d).                     (P18)

Equations (P17)–(P18) prove the entire complex equality (S9).
Writing A_D=||F_D||²_2 and M=||S_D||_X, Cauchy–Schwarz gives
eM≥(e²/P)A_D. Since e,M>0 this is P≥e A_D/M=eρ_D.
Combined with P≤e² it gives e≥ρ_D and, more sharply,
e≥(e²/P)ρ_D. Positivity of ρ_D was proved in §1. The norms in this
comparison are the actual complete observed scattered field and
the full angular L² norm; no boundary source-mass surrogate enters.

Only inner physical stationarity, its full all-tangent sign and the
inner phase entry were used. All conclusions therefore apply to any
joint physical second-order stationary candidate with those properties.

## 6. Actual transmission, incoming radiation and the remaining outer cone

Take η=O_B^*R and z in (S11). The physical Green source equation gives
Lz=-conjugate(η)δΣ on G_D, zero Γ trace, continuity at Σ and jump
-conjugate(η). It is a smooth layer on each side and locally H¹ across
Σ. Its inner conormal is conjugate(a_D) by (P16).

The full Green FF4 kernel in (P2), evaluated at observation -d,
is precisely the original U_D(y;d). Therefore

 F_z(-d)=∫Σ U_D(y)conjugate(η(y))dS_y
         =∫Στ conjugate(η)=-λ_C(R)=-e².                  (P19)

This is a complex identity for the actual residual, not only a real
source inequality. It needs no first-order stationarity. In particular
this source has not been set to zero by a homogeneous-energy or trace
argument.

Under the inner constant, ∂ν_Dz=-i b conjugate(q_D). The two
homogeneous shell fields z and -i b conjugate(U_D) have identical
zero Dirichlet and conormal traces at Γ. Connected-shell continuation
gives the shell part of (S12). Continuity gives z|Σ=-i b conjugate(τ),
and outgoing uniqueness gives the stated exterior field.

The outgoing conormal of U_D at Σ is q_B+Λ_B^+τ. Its conjugate uses
the incoming map: ∂ν_B conjugate(U_D)=conjugate(q_B)+Λ_B^-conjugate(τ).
Hence the exterior-minus-interior derivative of z is

 -i b(Λ_B^+-Λ_B^-)conjugate(τ)+i b conjugate(q_B)
   =2b T_B conjugate(τ)+i b conjugate(q_B)
   =-conjugate(η).                                      (P20)

The last conjugation uses the real kernel of T_B. Thus
η=i b q_B-2bT_Bτ. Since F_(E_B^+τ)=-F_R, the full radiation identity
gives t=T_Bτ=-γℱ_B^*F_R and <τ,t>=γP. These are (S10).
One can check the same sign without jumps: ℓ_D,C-ℓ_B,C is
2γ∫F_V conjugate(F_R), so O_B^*ℓ_D=i q_B+2γℱ_B^*F_R.
Multiplication by b reproduces (P20).

If the outer ordinary equation holds, substitution of η and b>0
gives Re(q_B conjugate(t))=0. In its undivided symbol the constant
i b q_B term has zero real derivative product, while

 -Re[(∂_v conjugate(η))(∂_v q_B)]
           =2b Re[(∂_v conjugate(t))(∂_v q_B)].            (P21)

This proves (S13) even at every outer zero. Off zeros set t=i c q_B.
The derivative product is dc(v)j_B^flat(v), by the same calculation
as (P11). The sign and proportionality in S follow from §3.
At j_B=0 there is no new gradient control from this quotient test;
at arbitrary q_B=0 the original undivided tensor remains the test.
No real source-density selection is available: t is fixed by (S10).

Finally, for an inner-only real f, write u=q_Df. At a_D=i bq_D,
the curvature term is zero and
Re∫conjugate(a_D)fΛ_D^+(q_Df)=b Im∫conjugate(u)Λ_D^+u
=bγ||ℱ_Du||². The inner sign σ_D=-1 gives (S14), including its
factor two and both complete terms. For example, the real translation
speed f=d·ν_D gives E_D^+(q_Df)=-(ik-d·∇)U_D, with full FF4
-ik(1-d·ω)F_D, which is nonzero. This is a concrete test direction
at a smooth unrestricted state. It is not automatically feasible
through an active auxiliary cap. Neither its ratio nor the full
mixed-wall Hessian is claimed positive just from (S13).

## 7. Two complete constants give an exact contradiction

If the outer phase entry also holds, §§3–4 give a single real b_B
with a_B=i b_Bq_B on the complete Σ. Directly from (P15),
λ_C(V)=b_Bℓ_B,C(V) on every outgoing outer observation.
The outer optical law similarly gives Re ℓ_B,C(R)=-γP.
Consequently b_B=-e²/(γP), while b_D=b=e²/(γP)>0.

Subtract the two complex functional identities. For every smooth
outgoing field V on G_B,

 -i(b_D-b_B)F_V(d)
 -2γ∫S²F_V[b_D conjugate(F_D)-b_B conjugate(F_B)]=0.        (P22)

Choose a point x0 strictly in the material B. Outgoing finite
spherical multipoles about x0 have their only singularity inside B,
and hence are smooth legitimate homogeneous exterior tests. Their
FF4 functions are nonzero degree-dependent constants times
exp(-ikω·x0)Y_lm(ω). All finite complex combinations are allowed.
The constants can be divided out in a mathematical test. Complete
spherical-harmonic approximation is dense in H²(S²); multiplication
by the displayed smooth nonvanishing plane factor is a bounded
invertible map there. Thus their far fields are dense in H².

Both terms of (P22) are continuous in H², so (P22) holds for every
smooth sphere function F. Take a smooth bump F_ε with F_ε(d)=1,
supported in a geodesic disk of radius ε, bounded by one. Its L² norm
tends to zero. The integral in (P22) tends to zero by Cauchy–Schwarz,
and the point evaluation stays one. Therefore b_D=b_B, a contradiction.
The H² norms of the bumps may diverge; this is harmless because the
identity is exact for each bump. No uniform control norm or physical
realization of these complex tests is being inferred.

This proof uses all angular modes. A finite angular truncation would
not distinguish a point evaluation from a smooth angular density.
It supplies no outer phase-entry occupancy; that remains a separate
actual geometry/source test.

## 8. Paying the source gap at a NEW initial finite physical instance

We now distinguish a construction from a condition. The previously
fixed R51/R52 member has no recorded strict comparison e_old<ρ_Dold.
The following selection is new initial data, not a subsequent operation
on that member. The use of native ac6 is its actual parameter-selection
proof §8 and its finite first-use rule, not a claim of arbitrary renewal.

Fix the original k,d and its torus B0. Its smooth full scattered field
has finite M0, and §1 gives m0>0. Thus Ecap in (S16) is positive and
depends only on that macroscopic reference and the original master norm.
In particular it is fixed before n, route clearances, h or the inner
inverse norm. This independence is the reason the selection below is
a genuine simultaneous qualification rather than a circular accuracy
request whose threshold shrinks with a later microscopic inverse.

Retain the initial construction of native ac6: its actual original
phase point θ*, real finite T-odd Fourier profile f, small fixed
continuation gap δ, housing Cδ, and complete original continuation
gδ=W0|Γδ. Its three physical trace columns are
(Re gδ,Im gδ,cosφ), with c0=(1,i,0)^T. Let Hδ0 be their full outgoing
Dirichlet fields on G_Cδ, and write H∞ for ordinary far field, FF4/(4π).
For such a three-column map set b(H)=4πH∞(-d) and G(H)=(H∞)*H∞.
At the accepted removed-row point yδ the source map and its full
passive correction are

 Dδ=Jδ(θ*+π)Pδ,yδ fδ(θ*+π,π)^T,
 Eδ0=||Hδ0∞c0||²>0,
 rδ=[-Im(c0* b(Dδ))-2k Re<Hδ0∞c0,Dδ∞c0>]/(kEδ0),
 L=Obs[Dδc0+rδEδ^+gδ].                                  (P23)

Thus ell=||L||_X>0, and η>0 is the accepted correlation with the
actual once-selected outer physical response. In particular (P23)
keeps the load derivative, all Gram cross terms and the passive
background. It is not a free removed-row density.

Native ac6 §8.1 proves, from its full physical source construction,
an eventual even-n threshold N_affc and a finite C_R, for this fixed
macroscopic choice, such that

 R_src=s²L+ε_src, ||ε_src||Yplus≤C_R s³, s=2π/n.            (P24)

Its source restrictions include the shifted complete real quadrature,
the O(s^8) real row perturbation, the actual nonzero feedback row and
its contraction, the full positive three-column radiation Gram,
the passive scalar and strength bounds, the two-column balancing
determinant, and all actual source-zero chart margins. The same proof
states that these and the original inequalities

 n≥max(8,N_affc), n even, s≤1,
 max(1,C_R)s≤ell η/32, max(1,C_R)s≤ell/64,
 s²ell≤e_*/8                                             (P25)

hold for every sufficiently large even n. All right-hand constants
precede n. Adding s²ell<Ecap/64 therefore leaves a nonempty eventual
set of even integers. Select one such finite n, then fix every source
row, all endpoints, disjoint finite routes, protected patches, route
clearances and the compact strength/root boxes. This is precisely the
accepted choice order with one additional macroscopic tolerance.
The original specification selecting a first eligible integer does
not identify it with the earlier frozen integer after this refinement.

For this fixed finite design the actual channel radii are
r_p(h)=ell_p h(1+hβ_p) in dimensionless coordinates, physical radii
r_p(h)/k, and rounding has physical scale h²/(100k). The six real
protected cavity-wall controls solve

 Re Z(h,β,u_h)=t_h² A_mat, |u_h|≤C_A h³,
 t_h=h³ exp(-μ_ch/h),                                    (P26)

on the accepted unique contraction branch. A_mat is the real symmetric
three-mode tuning target, not the observation annulus. All mouths,
rounded junctions and complete complementary fields are retained.

Here is the full transfer estimate used, so that its microscopic cost
is visible. Let μ_h,j be the normalized actual aperture measure of
each of the THREE full lifts. At this fixed design write M_TV for their
uniform total variation bound, e_mass(h)→0 for their full mass error,
and d_ap(h)→0 for their actual aperture diameter. Let K_0^+,K_1^+
bound the complete Yplus Poisson kernel and its first source derivative.
Let G be the full limiting ordinary-far-field Gram, g_K>0 its lower
bound on the finite parameter box, b_load the linked original load,
c=(A_mat-ikG)^-1b_load, C_c=sup|c| and H_K=sup||H||Yplus.
For the actual complete lift far fields F_h (ordinary normalization)
and actual load b_h retain

 G_h=F_h*F_h, Z=Re Z-ikG_h, b_h=4πF_h(-d),
 Z α_h=b_h, U_D=w_h^phys α_h+v_h^phys,
 Δ_b=sup||t_h^-1b_h-b_load||,
 Δ_G=sup||t_h^-2G_h-G||,
 e_c=2(Δ_b+kΔ_G C_c)/(k g_K),
 e_H^+=sqrt(3)[K_0^+e_mass+K_1^+d_ap M_TV],
 Eplus(h)=C_bg K_0^+h³+e_H^+C_c+(H_K+e_H^+)e_c.           (P27)

Every error in (P27) tends to zero at this same fixed design. The
background v_h^phys, actual third coefficient, original linked load,
entire Gram and all outgoing modes appear. No norm of an arbitrary
chosen density has replaced the actual solution. The estimate is
used only for initial C0-in-parameter field transfer, not differentiated
to manufacture a shape-response bound.

Keep every native geometric, full complementary-inverse, same-root,
mouth-clearance and conormal-transfer condition. In particular choose
one positive h for which the native E_q,1,E_q,2 moduli pay its actual
transverse-zero stability margins, the feedback mouth fits its cap,
h max|β_p|≤1/2, Δ_G≤g_K/2, and

 Eplus(h)≤min{s²ell η/32,s²ell/64,d_n/4}.                  (P28)

d_n>0 is its native finite source-box separation reserve, not a
new endpoint statement for a moved outer wall. All of these thresholds
are strictly positive after n and routes are fixed; the accepted
eventual inverse/root bounds and vanishing error moduli leave an
interval of positive h. A positive dyadic in this interval specifies
one physical instance. No relative decay of e_mass to a power of h
is presumed. No mathematical limiting material at h=0 is taken.

Combining (P24)–(P28) gives
R_seed=s²L+ε with ||ε||Yplus≤s²ell η/16. Since 0<η≤1,

 (15/16)s²ell≤e_seed≤(17/16)s²ell<Ecap/32.                (P29)

The accepted finite outer rule applied once leaves D† fixed and produces
the actual B† with 0<e†≤e_seed. All strict first-use and first-output
eligibility, complete geometric/field costs and inner-zero margins are
those of native ac6 for the newly selected parameters. Its output has
positive separation, positive reach, positive channels and original
smooth legal topology. The earlier old output remains unchanged.

Because D† was not altered in that outer step,
||S_D†-S_B0||_X=e_seed. Therefore the full actual external scattering
norm of D† stays close to the fixed nonzero B0 field although its
internal conormal/inverse may be large. Equations (P29) and (S16)
give the reference source margins needed below. This is the payment
of the source-gap occupancy, not merely an assertion that e is small.

## 9. Full physical neighborhood, source bounds and regularity costs

After the preceding one selection, freeze D†, B† and every physical
source, root, route, positive h and reference constant. Let g† be
their positive wall separation. Fix complete disjoint reference collars
for the two walls within |x|<44/k. For each E† choose a smooth cutoff
and extend a real smooth reference height h_E by
H_E,h(y+rν_E†)=χ_E(r)h_E(y)ν_E†(y), and zero outside its collar.
Let Φ_E,h=I+H_E,h. Only this map is applied to E†. There is no demand
that the two independently defined maps coincide in the intervening
space. Denote the finite extension constants by
||H_E,h||C^j≤A_E,j||h_E||C^j, for each fixed j.

Choose first a positive geometric radius r_geo,E in C6 using the
finite atlas of the entire reference wall, its tubular radius, its
marked channel tubes and its enclosing-ball clearance. Require
||DH_E,h||<1/4 and displacements less than a strict fraction of g†.
The global inverse follows by solving x=x'-H_E,h(x) by contraction.
The actual normal and area are

 ν_E(Φ y)=DΦ^-Tν_E†/|DΦ^-Tν_E†|,
 dS_E=det(DΦ)|DΦ^-Tν_E†|dS_E†.                            (P30)

Local tubular charts remain injective with singular values bounded
away from zero under sufficiently small C2 perturbation. For pairs
outside these local chart neighborhoods the compact reference wall
has positive separation; shrinking the C0 displacement preserves it.
Applying this also to the complete reference tubes proves a reach
bound at least half the recorded reference reserve. Each marked
channel remains an embedded tube with at least half its chosen radius
reserve. Decrease the two displacement bounds so their sum is <g†/2.
This proves the full nesting and gap bounds. Smooth ambient isotopies
preserve material, entire-boundary and own-exterior connectedness.
The enclosing-ball and observation separation are retained. These are
full geometry conditions, not just estimates on protected patches.

Let K_E=||B_E,0^-1|| on the complete space V_E of (P1). Include the
extension constants in C_op,E so that
||B_E,h-B_E,0||≤C_op,E||h_E||C1. For

 K_E C_op,E r_E≤1/4                                      (P31)

the complete perturbed inverse is ≤4K_E/3, and hence ≤2K_E.
Its exact difference from the reference solution is
(B_E,h^-1-B_E,0^-1)ell_p. If C_obs,E bounds the fixed outgoing
sphere-to-X observation map, the inverse identity gives

 ||S_E(h)-S_E(0)||_X≤C_S,E||h_E||C1,
 C_S,E=(4/3)C_obs,E K_E² C_op,E||ell_p||.                 (P32)

Increasing this finite constant accommodates fixed norm/trace choices.
The same construction gives a finite Yplus constant. There is no
unpaid deep continuation: the observation map is outside S_45.

Native9c Part II's local H4 pullback and scalar-conormal estimates,
or their difference equation with the coefficients in (P1), give

 ||q_E(h)∘Φ_E,h-q_E†||C1≤C_q,E||h_E||C6.                (P33)

C_q,E contains the complete inverse, original load, fixed chart/trace
constants and the finite coefficient derivatives. It is not claimed
uniform in the new design or h. Formula (P30) converts the conormal
to the current scalar normal; no hidden area density is substituted.
More explicitly, on fixed nested fluid collars the pulled difference
w=u_h-u_0 has zero wall trace and satisfies
L_h w=-(L_h-L_0)u_0. The right side has H² norm bounded by
C||h||C6||u_0||H4, by the finite coefficient product rule in native9c
R15. Its H¹ norm is already controlled by the full inverse identity.
The native local Dirichlet estimate R13 therefore gives an H4
difference bound. The scalar normal pullback is
q_h∘Φ=|DΦ^-Tν_0|∂ν_0u_h, because the tangential trace of u_h is
zero. Its H^(5/2) surface bound embeds into C1 on this two-dimensional
smooth fixed wall. This proves (P33), with the normal coefficient
variation and complete collar constants included.
On a fixed smooth member every higher derivative is finite by the
same physical regularity. A C6 ball does not bound all higher
derivatives uniformly, and no such bound is used in §§2–7.

To specify an actual zero margin, take one reference transverse zero
in a smooth chart Q*(s)=(Re q_D†,Im q_D†), Q*(0)=0. Let λ*>0 be the
smallest singular value of A*=DQ*(0). Choose a disk |s|≤r* with
||DQ*(s)-A*||≤λ*/4. Set

 ε_q=min{λ*/8, λ*r*/16}.                                (P34)

If a pulled Q differs in C1 by <ε_q, then
s↦s-(A*)^-1Q(s) has derivative norm ≤3/8 and center displacement
≤r*/16. It maps the closed disk of radius r*/2 into itself and is
a contraction. Its zero lies in that disk and its derivative has
smallest singular value ≥5λ*/8. This is an actual q zero, not a
transported label of the old zero. Coordinate norm constants can be
included in C_q,D. Every other zero remains in the equations; we
require only one protected transverse entry.

Choose positive r_D,r_B satisfying (P31) and the geometric bounds,
with additionally

 C_q,D r_D<ε_q/2,
 C_S,D r_D<min{m0/8,1/8}.                               (P35)

All quantities on the right and all cost constants have now been
fixed before any candidate graph is selected. For instance half the
minimum of the finitely many displayed positive ratios, with 1 added
to each denominator if needed, is a definite valid choice. No
minimizer or future correction is used in choosing these radii.

By (P29), (S16), (P32) and (P35), every smooth graph in these radii has

 ||F_D||_2≥m0-e_seed-C_S,D r_D>m0/2,
 ||S_D||_X≤M0+e_seed+C_S,D r_D<M0+1.                     (P36)

Its complete inverse, geometry and transverse-zero conditions are
also paid, as shown above. Define C_gap by (S20), using these already
chosen radii and the original master residual. The reference pair is
strictly in it because e†>0 and e†<Ecap/32. Continuity from (P32)
even supplies a nonempty open neighborhood of that pair inside C_gap.
We do not shrink the declared class to a list of successful updates
or impose a sign on an already known descent direction.

For every member (P36) implies ρ_D≥m0²/[4(M0+1)]≥8Ecap.
Thus §§3–5 exclude positive inner physical second-order stationarity
throughout this occupied class. It follows that there is no positive
physical local minimum in its smooth open interior: every fixed real
smooth wall velocity has a sufficiently small legal two-sided interval
there, so such a minimum would satisfy DJ=0 and Q_J≥0. The argument
supplies no uniform size or cost for a descent direction. At an actual
stationary point a negative symbol test may need high frequency, and
the available deformation interval may be arbitrarily small.

## 10. What this does and does not settle

The general global implication is proved under the physical equations
in S, and those equations are derived for a smooth unrestricted
physical second-order stationary point. Its occupied strict-gap use
is paid for one newly selected initial design, with all parameter
choices in the required order. The exclusion concerns hypothetical
stationary candidates inside that occupied class; it does not assert
that any such candidate exists.

For the old frozen first output the remaining test is exactly
e_old||S_Dold||_X<||F_Dold||²_2 (or a violation of the stronger
complex/radiation identities). No supplied constant comparison pays
this old-state inequality, so it is not claimed. Adding (S17) changes
the initial selection; it cannot be imposed retrospectively on its
old fixed n,h. The old accepted outer descent already rules out
physical stationarity of that particular state, for a different reason.

If an artificial cap G(h)≤0 is active, the minimum equations are
DJ+λ DG=0 and positivity of the constrained Lagrangian on its critical
cone. They do not imply DJ=0 or positivity of the physical Q_J on all
smooth velocities. In particular a positive Sobolev multiplier can
dominate the negative-order test in §2. Contact reactions have the
same issue and must retain their own first/second terms. Thus nothing
here applies a reaction-free sign to R52's constrained minima.

C_gap is an open smooth class, not a compact relaxation. A sequence
can leave its graph/source/zero margins, reach an artificial boundary,
or lose required regularity. No boundary escape mechanism, compact
minimizer or zero-multiplier inner regularization has been proved.
No fixed-factor new correction, source-control price, safe uniform
step, renewed invariant class, summable path or exact equal-FF4 pair
follows. Outer phase-cycle occupancy remains an additional unpaid
test for the stronger no-smallness theorem. This whole new result is
an author proof attempt awaiting independent verification.
