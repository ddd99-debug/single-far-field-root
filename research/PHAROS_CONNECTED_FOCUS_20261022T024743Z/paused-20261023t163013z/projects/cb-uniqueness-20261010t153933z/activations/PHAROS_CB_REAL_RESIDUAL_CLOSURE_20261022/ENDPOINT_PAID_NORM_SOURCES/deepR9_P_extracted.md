# Proof proposed for the entire R9 statement

execution_backend: PHAROS. AUTHOR_UNVERIFIED. Every new geometric
lemma below is internal to this one whole proof. Accepted imports are
428d11a65fe08077 (literal family, complement, controls, value transfer,
legality), be009316fe50f7a8 (the exact smoothing convention and cavity
data), and 60541c9bdc0832e4 (only the stated local common W). R8 is
not imported as a fact. Its observation assertion is the explicitly
conditional HC1 used only in the final comparison.

## P1. What is fixed and what actually varies

All spatial calculations until the last conversions use z=kx.
The finite data in S1 are held fixed on J before h is selected.
For each row, differentiating its actual Euclidean norm gives
 σ'=ξ·r',
 σ''=(|r'|²+r·r''-(σ')²)/σ,
 ξ'=(I-ξξ^t)r'/σ,
 ξ''=r''/σ-2r'σ'/σ²-rσ''/σ²+2r(σ')²/σ³.             (P1.1)
These are finite bounds with the ACTUAL minimum of σ in the denominator.
They are not n-uniform estimates. The same rule with further product
derivatives gives every fixed order needed to make the charts smooth.

The prescribed angular field has disjoint supports. For its spatial
derivatives of order j, one can take a constant consisting of the
fixed cutoff derivative sums times
 (1+δ_ang^-1)^j (1+ε_c^-1)^j
 max_p |ξ_p'|,
with a fixed geometric factor for the cavity radius and the radial
cutoff collar ε_c. Increasing this to the finite sum over p is also
valid. Parameter derivatives additionally contain the displayed
ξ derivatives. Let these actual bounds be V_j. The flow and its inverse
have first-derivative bound exp(|J|V_1). The higher derivative recurrence
is the differentiated ODE: for order j≥2, multiply the integral of
 Σ_(partitions π, |π|≥2) V_|π| Π_(blocks E of π) B_|E|
by exp(|J|V_1), where B_l are the already computed lower flow bounds.
This is a finite geometric calculation, with no scattering inverse.

Near each inlet the cutoff is exactly one, so the field is a
skew-symmetric linear field Ω_p(a)(z-z0), Ω_pξ_p=ξ_p'. It is an exact
rotation there and preserves the cavity defining function. It is zero
at the fixed housing outlets. Let γ_p(a,t)=Φ_aγ_p(0,t). With w=γ_t,
u=w/|w|, its actual length derivatives are
 ℓ'=∫u·w_a dt,
 ℓ''=∫[(|w_a|²-(u·w_a)²)/|w|+u·w_aa]dt.             (P1.2)
The positive speed and the whole-J margins are part of the finite
data. In particular (P1.2) is not zero merely because Φ is a smooth
isotopy or because it is a rotation at the inlet.

The exact calibration derivatives are
 β'=μ^-1(σ'/σ-3ℓ'/ℓ),
 β''=μ^-1[σ''/σ-(σ'/σ)²-3ℓ''/ℓ+3(ℓ'/ℓ)²],
 R'=hℓ'(1+hβ)+h²ℓβ',
 R''=hℓ''(1+hβ)+2h²ℓ'β'+h²ℓβ''.                   (P1.3)
They give uniform fixed-data bounds on R'/R and R''/R, but not on
R'/R². Translation or rotation of an entry is not divided by R in
these formulas.

For use below choose h_geo smaller than all native428 thresholds and
the following explicit geometric tests: h max|β|≤1/2; 3hℓ_max/2 is
below a fixed fraction of every route tubular/nonlocal/mutual margin,
the outlet separation, the straight collar length, the control
separation and the cavity/housing clearance; and ε/R_min is below
the fixed constants required in P3 and P5. This is a positive threshold
for each fixed n. It need not have a useful lower bound as n grows.

## P2. Exact transports on a radius-sized band

First construct a macroscopic velocity carrying the centerlines while
preserving Euclidean distance from each of them. Use normal tubular
coordinates
 z=γ_p(a,t)+E_p(a,t)y,
where E_p is an orthonormal normal frame and t is a longitudinal
coordinate. Choose its correspondence to be fixed arclength from the
inlet on the straight inlet collar and fixed arclength from the outlet
on the straight outlet collar. On a sufficiently small a interval,
positive longitudinal derivative permits a smooth interpolation in
the interior. Compactness covers J by finitely many such intervals,
with their sizes independent of h. This avoids an artificial axial
stretch on the straight end collars.

At fixed (t,y) the velocity is γ_a+E_a y. It transports the exact
Euclidean normal fibers with |y| unchanged. On a fixed tubular radius
smaller than the supplied route reach, it and all fixed spatial
derivatives have finite h-independent bounds. At an inlet it agrees
with the exact local rigid rotation Ω_p(z-z0), and at an outlet with
zero. Extend it on the cavity by the given angular flow and glue off
the routes with cutoffs in fixed positive clearances. These extensions
preserve the fixed cavity and housing as sets and are identity on the
control patch. Denote this macroscopic velocity by V_c. It transports
dist² exactly in the tube charts, before the calibrated radius change.
Its spatial Cj bounds are controlled by the row/route data of P1; for
each fixed j they are bounded by a finite data constant times
max_p|ξ_p'|. The construction is a transport of the specified paths,
not a replacement of γ_p(a).

Away from a mouth add the normal-fiber dilation (R'/R)y. On the tube
wall it has exactly the required normal speed R'. The whole sharp
wall is transported, but on a rounded junction it is insufficient:
it multiplies G_p by R'/R rather than keeping its unscaled value.
The smoothing width ε is fixed, so that distinction cannot be erased.

Here is the corrected local construction. In a straight normal mouth
collar write r for distance to its line, e_r for its radial unit vector,
and e_ax for the line direction. Work only in the annulus R/2<r<2R
and |G_wall|<cR. The two gradients ∇G_wall and ∇G_p are independent
there for a fixed small c. After subtracting V_c their required
transport equations are
 ∇G_wall·V_R=0,
 ∇G_p·V_R=R'(1+r²/R²)/2.                            (P2.1)
At a cavity inlet V_c preserves the spherical G_wall by rotation;
at an outlet V_c=0, so these equations are exact in both cases.
Since ∂_ax G_wall has a fixed nonzero lower bound, one explicit
solution has
 V_R·e_r=R'(r²+R²)/(2Rr),
 V_R·e_ax=-(∂_rG_wall/∂_axG_wall)(V_R·e_r),          (P2.2)
with zero azimuthal component. The curved-wall derivatives and their
fixed spatial jets are retained. At a normal end ∂_rG_wall=O(R),
but only its boundedness and the nonzero axial component are needed.

Put cutoffs in r/R and G_wall/R, not in G_wall/ε or G_p/ε. The entire
two-active rounding strip lies in the region where (P2.1) is exact,
because ε/R is small. Where only a wall is active, extend the field
tangentially to that wall. Where only the tube is active, blend with
the fiber dilation: both have the same normal speed on G_p=0. Where
neither zero set occurs, extend smoothly without an equation. Core
r<R/2 extensions use the smooth linear dilation and remove the 1/r
coordinate singularity. Partitions preserve the required linear
transport equation on each of these loci. Their supports and derivative
bounds are fixed in the radius-scaled coordinates.

On the two-active locus the material defining function is exactly
F=m_ε(G_wall,G_p), since every other argument is inactive. Equations
(P2.1), together with V_c, give
 ∂aG_wall+VG_wall=∂aG_p+VG_p=0.
Hence ∂aF+VF=0 for the ORIGINAL convolution at the ORIGINAL ε.
On single-active pieces this identity follows from the one preserved
face. The flow therefore carries exactly the specified complete
rounded wall and its positive side. It does not declare a transported
elliptic cross-section to be a new circular tube.

Direct differentiation of (P2.2) and its radius-scale cutoffs gives
 ||V_R||C0≤C_n|R'|,
 ||DV_R||≤C_n |R'|/R,
 ||D²V_R||≤C_n |R'|/R².                             (P2.3)
All inverse-gradient-angle factors are included in C_n. There is no
ε^-1 loss in these ambient bounds. In the tube interior the dilation
and its fixed-radius extension have bounded C2 norms controlled by
|R'|/R. Together with V_c this proves the untuned form of (5).

We also need parameter jets of the first spatial derivative, rather
than raw Eulerian time derivatives of a moving cutoff. In a fixed
reference annulus the local unscaled-G_p correspondence is explicit:
 r_a=[R_a²+2R_a G_p(a0,r_0)]^(1/2).                  (P2.4)
The housing coordinate G_wall is kept fixed, and the rim angle is
carried in the endpoint frame. Solve for the axial coordinate by
the fixed nonzero ∂_axG_wall. After removing the exact inlet rotation,
these formulas use only R_a/R_a0, r_0/R_a0 and the fixed wall functions.
All spatial first derivatives and their first two a derivatives
are bounded by the positive radius-ratio bounds and (P1.3).
Use reference cutoffs of radius-scale width for the chart transitions.
Equivalently integrate the residual vector field in these carried
coordinates. It has size O(R), with all first-spatial/second-parameter
jets bounded after division by R. Its transition equations are the
same single/two-face linear equations just used. This gives exact
material charts satisfying (6) before the controls. It also explains
why differentiating a moving inlet cutoff at a fixed Eulerian point
can give spurious losses not present in (6).

More explicitly, pull the residual radius velocity back by the
macroscopic fiber map. Its annulus centers and endpoint frames are
now fixed. Call that velocity W_h. In the shrinking transition bands
W_h=O(R), DW_h=O(1), D²W_h=O(R^-1), and
∂a DW_h=O(1): differentiating r/R or G_wall/R at a fixed carried
point introduces R'/R, while differentiating the amplitude introduces
R''/R. Both are bounded by (P1.3). Thus
D²W_h W_h=O(1). The formula
∂aa DΦ=[∂a DW_h+D²W_h W_h+(DW_h)²]∘Φ DΦ
proves the uniform second-parameter bound directly. In the remaining
fixed-size tube region all these derivatives are bounded without
rescaling. Composing with the macroscopic map and the finite interval
overlaps preserves the bounds. No Eulerian mixed derivative at a
translated shrinking patch is estimated in isolation.

Higher spatial derivatives are finite and priced by the same formulas;
for the radius correction order j costs at most C_n,j |R'|R^-j.
No claim of h-uniform higher spatial regularity is made.

## P3. A lower bound that allows every tangential gauge

The proof uses one fixed housing outlet, so no entry-motion or
large-field argument is involved. Its straight normal end has a
fixed line. In fixed local coordinates (x,w), x∈R² is projection onto
the plane normal to that line and w=G_wall is the exact housing
defining function. The inverse axial coordinate exists with uniformly
bounded derivatives through order three on a fixed neighborhood.
The tube function remains exactly
 g_R(x)=(|x|²-R²)/(2R),
independent of w. Consequently the actual local wall is
 m_ε(w,g_R(x))=0.                                   (P3.1)
These coordinates are independent of a, since the housing and line
are fixed. The pushed vector field \widehat V has C2 norm at most a
fixed multiple of the physical ambient V's C2 norm. We now prove a
lower bound for \widehat V using only the transport equation on (P3.1).

Let X,Y be the two independent centered marginal smoothing variables,
in ε units, and put Z=X-Y. Their difference has an even compactly
supported smooth probability density. Put M(t)=E|t-Z|. Then exactly
 m_ε(u,v)=[u+v-ε M((u-v)/ε)]/2.                     (P3.2)
This identity uses the zero mean of X+Y and does not assume an
unspecified rounding profile. Let b be the upper endpoint of the
support of Z. On the zero arc define
 U(t)=(M(t)+t)/2, W(t)=(M(t)-t)/2,
 A(t)=(1-M'(t))/2, B(t)=(1+M'(t))/2.
Thus (u,v)=ε(U,W), and (m_u,m_v)=(A,B).
At t=0, U=W=M(0)/2>0 and A=B=1/2. For t→b from inside the support,
 W(t)=E[(Z-t)_+], A(t)=P(Z>t),
 0≤W(t)/A(t)≤b-t.
Therefore B(t)W(t)/(A(t)U(t)) tends to zero along such t. Choose once
a t_* with A(t_*)>0 and this ratio below 1/2. The two rows
 (A(0)U(0), B(0)W(0)),
 (A(t_*)U(t_*), B(t_*)W(t_*))                        (P3.3)
form an invertible fixed 2×2 matrix. Its inverse norm is a mollifier
constant. This is the step that fails for a hypothetical globally
hyperbolic rounding invariant under reciprocal anisotropic scaling;
that is not the compact convolution used here.

Write α=R'/R and let M_2 be the supremum of second derivatives of
\widehat V on a small full coordinate neighborhood including the
axis. Choose a fixed large c_0 depending only on the smoothing support.
On the untouched cylinder r=R,w=c_0ε the radial velocity is R' for
every angle θ. On the untouched wall w=0,r≥R+c_0ε the w component
is zero. Let C_θ=(Re_θ,0), and put
 d_θ=e_θ·D_x\widehat V_x(C_θ)e_θ,
 b_θ=∂_w\widehat V_w(C_θ).
Taylor's formula from the untouched pieces gives
 \widehat V_r(C_θ)=R'+O(M_2 ε²),
 ∂_w\widehat V_r(C_θ)=O(M_2 ε),
 \widehat V_w(C_θ)=O(M_2 ε²),
 ∂_r\widehat V_w(C_θ)=O(M_2 ε).                      (P3.4)
For example the first two estimates follow by differentiating the
identity \widehat V_r(R,θ,w)=R' in the cylinder's open straight piece
and moving a distance at most c_0ε to C_θ. The wall estimates follow
from its identically zero w component in an open wall piece.

At either of the two rounded-arc points in (P3.3),
 w=εU, r=(R²+2RεW)^(1/2)=R+εW+O(ε²/R).
The exact normal transport equation is
 A \widehat V_w+
 B[(r/R)\widehat V_r-R'(1+r²/R²)/2]=0.               (P3.5)
Substitute (P3.4) and Taylor-expand only over O(ε) distances. After
division by ε, (P3.5) becomes
 AU b_θ+BW d_θ
 =O(M_2 ε+(|d_θ|+|α|)ε/R).                          (P3.6)
The terms containing R' to first order cancel exactly:
(r/R)R'-R'(1+r²/R²)/2=-R'(r-R)²/(2R²).
This cancellation prevents a false ε^-1 ambient lower bound.

Invert (P3.3) and take ε/R small enough to absorb its |d_θ| term.
For every θ,
 |d_θ|≤C M_2 ε+C|α|ε/R.                             (P3.7)
To relate d_θ to radius change, at w=c_0ε define
 f(r)=(2π)^-1∫ e_θ·\widehat V_x(re_θ,c_0ε)dθ.
Then f(0)=0, f(R)=R', and |f''(r)|≤M_2. Thus
 f'(R)=α+O(M_2R).
Moving the derivatives from w=c_0ε to w=0 changes the angular mean
by O(M_2ε). Hence
 (2π)^-1∫d_θ dθ=α+O(M_2R).                          (P3.8)
Combine (P3.7),(P3.8); absorb C|α|ε/R again. This gives
 |R'|/R²≤C M_2.
Uniform equivalence of the fixed outlet chart norms proves (8).
It used only the prescribed physical normal motion; the vector field
need not preserve the sharp wall or tube functions away from the
physical wall. All outlets are untouched by the six controls.
Taking the maximum over p and integrating proves the lower side of (9).

## P4. The six roots do not introduce a hidden geometry inverse

Here the uniform first-spatial/second-parameter chart bound (6) is
enough. It does not require the ambient C2 bound to be uniform.
Pull the native weak form and the moments through the untuned chart
Ξ_h. Put s_j=φ_j∘Ξ_h and
 L_i(a)z=∫_(K0) φ_i(Ξ_h(x))z(x)det DΞ_h(x)dx.
The modes are the actual three normalized degree-one cavity modes,
zero extended. Exact change of variables gives L_i s_j=δ_ij.
Both their derivatives and those of the densities are generally
order one. In particular
 ∂a(φ_i∘Ξ det DΞ)=(∇φ_i∘Ξ·Ξ_a)det DΞ
                           +(φ_i∘Ξ)∂a det DΞ,
and the second derivative contains the Hessian term and both mixed
product terms. They are retained, not set to zero.

The pulled form coefficients are J F^-1F^-t and J, where
F=D(T_u∘Ξ_h), with the same complete outgoing sphere DtN. Since
the charts are identity on the control patch, the coefficients and
moments have bounded first two a derivatives and fixed mixed u jets
on a common small u neighborhood. Native428 supplies the full
complementary inverse. A moment right inverse is supplied by s_j.
Decomposing a saddle solution into that right inverse and ker L
therefore gives a uniform saddle inverse M, without the small Schur
inverse. For example, if the form norm is b_0, right inverse norm r_0
and complementary inverse W, an admissible bound is
 M=(1+r_0b_0)[W+r_0(1+Wb_0)]+r_0.

Write w_j=s_j+e_j. Before differentiation, physical integration by
parts in the cavity gives the exact seed residual
 r_j(a,0)[z]=B(a,0)(s_j,z)
           =∫_(inner caps) q_cav Y_j(ω)z^phys dS.     (P4.1)
Its volume terms cancel by the cavity eigenfunction equation.
At u≠0 the additional residual is supported in the fixed protected
control patch, is independent of a in these charts, and is O(|u|)
with bounded u derivatives. Each carried cap has area O(h²); its
density and first two material parameter derivatives are bounded.
The fixed smooth-sphere H1→L4 trace bound and Hölder give
 ||∂a^j r_j(a,0)||_(H1)'≤C_n h^(3/2), j=0,1,2.       (P4.2)
This estimate includes the whole rounded aperture and its actual
surface density. The cap is fixed in the carried coordinates, so
there is no derivative of an unknown moving-edge trace.

The exact saddle equation is
 T(a,u)(e_j,Z_.j)=(-r_j,0),
 T=[B,-L^t;L,0].                                   (P4.3)
On |u|≤c h² the control residual still fits the h^(3/2) bound.
Differentiating (P4.3) once and twice, with all L derivatives, gives
 E_0=M R_0,
 E_1=M(R_1+T_1E_0),
 E_2=M(R_2+2T_1E_1+T_2E_0),                         (P4.4)
as bounds for h^-3/2||∂a^j e_j||H1. These constants contain no h.
Differentiation in u gives bounded e_u,e_uu,e_au.

Let D_ij(u)=B(a,u)(s_i,s_j). Physical change of variables and the
fixed control support make D independent of a, and D(0)=0. Symmetry
and the moment constraints give exactly
 Z_ij=D_ij(u)+r_i(a,u)[e_j(a,u)].                    (P4.5)
It follows from (P4.2)–(P4.5) that
 Z_a,Z_aa=O(h³), Z_au=O(h^(3/2)), Z_uu=O(1).         (P4.6)
For instance Z_a=r_i'[e_j]+r_i[e_j']; each product has two small
factors. A u derivative can remove one such factor, as recorded in
the mixed estimate. The protected quadratic Gram in native428 gives
||J_6^-1||≤2||L_control^-1|| at the same small root.

Retain all derivatives of the actual full matrix (3). They are bounded
before h because G has its positive margin, ρ is bounded away from
zero, and the source kernels and row derivatives are fixed. For example
 G'=F'^*F+F*F',
 G''=F''^*F+2F'^*F'+F*F'',
 ρ'=(N'-kρE')/(kE),
 ρ''=(N''-kρE''-2kρ'E')/(kE), N=-Im(c0*b_load).
There is no deletion of b_load,3,G_13,G_23 or the third physical
coefficient. Exact differentiation of the six root equations yields
 u_h'=J_6^-1[t_h² A_mat'-Re Z_a],
 u_h''=J_6^-1[t_h² A_mat''
          -Re(Z_aa+2Z_au[u_h']+Z_uu[u_h',u_h'])].     (P4.7)
Since t_h is independent of a and t_h²≤h^6, these equations prove (7).
The complete tuned transport is
 Θ_h(a,0)=T_u_h(a)∘Ξ_h(a,0)∘T_u_h(0)^-1.
The controls are smooth on a fixed patch with all fixed spatial
derivatives bounded, so their Cj velocity costs are O(h³), j fixed.
They do not affect the mouth lower bounds. This completes (5),(6).

The flow equations give the remaining map estimates directly:
 ||DΘ||≤exp(∫||DV||),
 ||D²Θ||≤exp(∫||DV||)∫||D²V|| ||DΘ||².
Subtract identity at a=0 and use (5). Reverse time or
D²Θ^-1=-DΘ^-1 D²Θ[DΘ^-1,DΘ^-1] gives the same inverse estimates.
Thus the upper side of (9) and the stated C2 displacement bounds hold.

## P5. The intrinsic scalar normal cost and complete reach

The material is the positive set of F, so its actual normal on the
untuned wall is ν=-∇F/|∇F|. The geometric scalar speed is exactly
 v=V·ν=F_a/|∇F|.                                   (P5.1)
It is unchanged by adding any tangential velocity. On the unchanged
sphere outside its aperture it is identically zero, including all
tangential derivatives. On a single-active straight inlet tube at
 z=z0+(z1+l)ξ_p+R_p e_θ,
the rigid entry motion has radial component
 (z1+l)ξ_p'·e_θ,
and the radius adds R_p'. Consequently
 |v|=|R_p'+(z1+l)ξ_p'·e_θ|                          (P5.2)
on that tube; the material normal reverses the radial sign only.

Choose a tube point just beyond the rounded strip, with G_wall a
fixed large multiple of ε. Its l is O(R_p²)+O(ε), uniformly in θ.
For small h, z1+l≥z1/2. Choosing e_θ parallel to ξ_p' when R_p'≥0,
and opposite when R_p'<0, gives
 |v(x_T)|≥|R_p'|+(z1/2)|ξ_p'|.                      (P5.3)
When ξ_p'=0 any θ suffices. The two defining coordinates have a
uniform inverse on a meridian. The entire rounded arc, with short
single-active pieces attached, therefore gives a boundary curve of
length at most C_n ε from x_T to a point x_H in the open fixed-sphere
piece. At x_H, v=0 and ∇_Σv=0.

The induced complete surface distance between these two points is
at most C_n ε. A shortest surface path exists by compactness and
arclength compactness in this smooth compact boundary; first variation
in local charts makes it a unit-speed geodesic. Along it,
 (v∘c)'=∇_Σv·c',
 (v∘c)''=∇_Σ²v(c',c').
Integrating from x_H, once and twice respectively, proves
 ||∇_Σv||∞≥c_n ε^-1(|R_p'|+z1|ξ_p'|),
 ||∇_Σ²v||∞≥c_n ε^-2(|R_p'|+z1|ξ_p'|).              (P5.4)
The value bound is (P5.3). Taking the maximum proves the lower half
of (10), without choosing a transport gauge or assuming a PDE inverse.

For the upper half use (P5.1) on the original two-active band. The
scaled convolution and the independent original gradients give
 |D^jν|≤C_n ε^-j, j=0,1,2,
in the rounded charts, with all curvature and defining-function terms.
After factoring the rigid entry rotation, the parameter derivative
of F has size bounded by C_n(z1|ξ_p'|+|R_p'|); its spatial derivatives
through order two have the corresponding ε^-j bounds. The gradient
of F has a fixed positive lower bound there. The quotient rule gives
the desired estimate for v. On a tube-only piece its angular curvature
cost is at most C_n R^-j, which is bounded by C_n ε^-j for small h.
The R8 route velocity everywhere is bounded in each fixed spatial
norm by the actual entry speed times its fixed cutoff/flow constants,
as in P2. Fixed housing and cavity pieces have zero speed except for
the protected controls, whose Cj costs are O(h³) by P4. This proves
the upper half of (10) on the ENTIRE material boundary.

The area and vector-normal identities (11) are exact change-of-variable
identities for an orientation-preserving ambient map. Formula (6)
and differentiation of the inverse matrix and determinant give their
first two parameter C0 bounds. In particular
 ∂a log J_S=(div_Σ V)∘Θ,
 ∂a(ν∘Θ)=-(I-νν^t)(DV)^tν∘Θ.                       (P5.5)
The first right-hand side is bounded by 2||DV||, not by separately
bounding a normal-only curvature term and discarding its tangential
cancellation. A normal-only labeling has different area-density
derivatives; it does not change physical surface area or (10).
Differentiating (11) once spatially and subtracting its value at
F=I gives
 C_n[||DΘ-I|| ||∇_Σν_0||+||D²(Θ-id)||]
as a bound for the displayed C1 differences. Native428's complete
curvature bound is C_n h^-2 in z units. The map bounds from P4 now
give (12). It is only a sufficient bound.

For reach, native428 supplies c_n h²/k and full separation, not just
a curvature estimate. To see that the h² scale is also necessary,
choose in (P3.2) a t where the difference density is positive and
A,B are strictly positive. Such a t exists for a nonzero smooth
probability density. At the corresponding rounded point,
 D²F=m_u D²G_wall+m_v D²G_p
       -[M''(t)/(2ε)](dG_wall-dG_p)⊗(dG_wall-dG_p).   (P5.6)
There is a unit tangent to F=0 on which the last covector has modulus
bounded below, because the two original gradients are independent.
The first two Hessian terms are O(1/R)+O(1), while M''(t)>0 is fixed.
Thus some principal curvature has modulus at least c_n/ε for small h.
For a smooth embedded hypersurface, its reach cannot exceed the
reciprocal of a principal curvature: along the corresponding normal
line the squared distance to neighboring surface points has expansion
t²+(1-tκ)s²+o(s²), so the normal nearest-point property fails by its
focal value 1/|κ| (or at an earlier cut point). The nearest-point
property along that line persists below the reach, by uniqueness
and continuity from t=0. This proves the upper side of (13).
The protected controls leave that mouth unchanged. Every physical
length is the dimensionless length divided by k.

The explicit transports exist over all of J. Their first derivatives
are bounded; native428 preserves the complete connected material,
boundary and exterior, positive channels and nesting gap. A local
normal-graph chart can be guaranteed by taking displacement below a
fixed fraction of the actual reach and its C1 change below a fixed
constant. Equations (5),(13) give a sufficient subdivision length
c_n h² and at most C_n(1+|J|h^-2) pieces. This is a chart estimate,
not a restriction on the full physical parameter interval.

## P6. Exact scale diagnostics and initial feasibility

From (P1.3), without discarding either length or strength,
 R'/R²=ℓ'/[hℓ²(1+hβ)]+β'/[ℓ(1+hβ)²].              (P6.1)
Subtract ℓ'/(hℓ²). Under h|β|≤1/2 the absolute difference is at most
 2|β||ℓ'|/ℓ²+4|β'|/ℓ.
The difference between maxima of finitely many absolute values is
bounded by the maximum of their differences. Integration proves
(14), then (15). If the first nonzero length jet has order q, Taylor's
formula gives L_n(t) between positive constants times t^q for small
t≥0. In (15) the t and D_n(t)=O(t) terms vanish at t~h^(1/q), while
L_n(t)/h remains of order one. This proves the claimed local budget
radius. If every length is constant, only the β' term in (P6.1)
remains, and P2 is an h-uniform ambient C2 construction. No conclusion
that the actual R8 lengths ARE constant is drawn.

Integrating (10) gives the scalar-normal costs with the ACTUAL
intrinsic norm. In particular
 ∫_0^t m_h(a)da≥z1 X_n(t),
 ∫_0^t ||v_h||C2 da≥c_n h^-4 X_n(t).                (P6.2)
The upper bound is the same h^-4 multiple of ∫m_h, plus C_n t h³.
The exact R' in m_h includes hℓ' and h²ℓβ', so this also prices
radius changes when their entry term happens to vanish. If ξ' is
nonzero at the starting parameter, the local scalar-normal C2 budget
radius is of order h^4, up to fixed data constants. Higher-order entry
stationarity and simultaneous radius terms must be checked from (10),
not replaced by this order-one example.
For an explicit sufficient upper majorant define
L_speed(t)=∫_0^t max_p|ℓ_p'|da and
B_speed(t)=∫_0^t max_p ℓ_p|β_p'|da. Then (P1.3) gives
∫_0^t ||v_h||C2 da
 ≤C_n[h^-4 X_n(t)+h^-3 L_speed(t)+h^-2 B_speed(t)+t h³].
This is an upper certificate. The necessary statement keeps m_h
itself or the unconditional entry lower term (P6.2).

It remains to compare with the observation hypothesis, rather than
mistake observation normalization for a geometry estimate. For
F_h=S_h-S_mod and a∈[-A,A], the centered Bochner difference gives
 ||F_h'(a)||≤E_n(h)/q+K2_n q/2, 0<q≤A.
Taking q=min(A,δ1/K2_n) proves that (16) suffices for derivative
error at most δ1, under HC1. This is a conditional algebraic
consequence of the supplied observation bound. It does not prove HC1.
Native428 supplies E_n explicitly from its cap-mass error, the full
background, original load and full Gram. It supplies no quantitative
n-dependent rate for that error, and no derivative estimate alone.

Under the supplied R8 initial angle estimate,
 (1-ε_ang)s²ell≤e≤(1+ε_ang)s²ell,
 (R,V)_R≥ηev/2,
the number a_R=τ(R,V)_R/v² obeys (17), using Cauchy–Schwarz for its
upper bound. A sufficient geometry budget must therefore cover t_+;
a necessary one already covers t_-. Applying (15) gives (18),(19).
If an independent class also bounds the current scalar-normal C2
profiles, it must separately satisfy
 necessary: c_n ε^-2∫_0^(t_-) m_h(a)da≤B_N,2,
 sufficient: C_n[ε^-2∫_0^(t_+) m_h(a)da+t_+h³]≤B_N,2. (P6.3)
One cannot substitute the cheaper ambient-map norm for that norm.

For every fixed n the value convergence gives some positive accuracy
window h_acc(n). It proves no relation between this window and the
positive lower thresholds in (19) or (P6.3). In fact for any fixed
traverse with L_n(t)>0, indefinitely reducing h improves the value
modulus but eventually violates every fixed ambient budget. If
X_n(t)>0, the same statement holds for the normal-profile budget,
even in a length-stationary case. These are statements about THIS
prescribed traverse and those explicit budgets. They are not an
impossibility result for a different controller or an initially
chosen moderate h.

Taking n larger does not resolve the issue by logic alone. The angular
flow uses δ_ang, the actual nonzero row minimum, all route margins and
the small protected control Gram. The reduced row at a=0 can be at
most of order s^8, whereas its cell increment has scale at most s²;
the actual ratio in (P1.1), not either separate size, governs its entry
motion. No lower bound on that minimum or alignment is supplied as
n grows. K2_n and h_acc(n) are also design dependent. Thus one must
prove the simultaneous intersection (18) and any demanded (P6.3),
with all pre-n tests, for ONE n,h. Independent finite constants do
not establish it. Failure of a particular sufficient accuracy window
to meet (19) would not, by itself, prove the exact accuracy set empty.

For clarity about the requested row displacement scale, the partition
into physical-area cells gives the exact bound
 Σ_p|r_p(a)-r_p(0)|
 ≤|a|∫_(∂C_b) sup_(u∈J)|g_u'|dS.
Its right side has a pre-n continuum constant. Thus an a=O(e)
traverse does have at most O(e) aggregate real-row displacement.
Passing from that small row displacement to ξ_p and then to the actual
rounded wall still incurs σ_p^-1, the route/angle costs, and the
physical norm prices just proved. Row normalization is not a paid
material motion.

Finally, no lower bound above used t_h^-2, a scattering resolvent norm,
a mode gauge, or a rescaling of the physical parameter a. The complete
whole-fluid inverse from native428 is still a separate finite physical
field cost and may be exponentially large. The geometry statements
neither improve that inverse nor use it to exaggerate a geometry
obstruction. The original coupled tracking law and its absence of
an order-e contraction on an order-e traverse are unchanged.


