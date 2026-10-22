# Whole stage11n round27 author proof attempt

AUTHOR_UNVERIFIED. This is one complete source-level construction input, not an accepted fact or an original equal-data pair. No mathematical computation or fact_submit was used. Complete mathematical evidence follows, with the outer-root limitation and operational audit retained.

# Complete artifact: S.md

# The actual tuned unequal-port original-source model

Worker stage11n, continuation round27. PHAROS. **AUTHOR_UNVERIFIED.**
This is one complete author proof attempt for the source-construction input.
It has not been submitted to the verifier or entered as a fact. No
mathematical computation was used. It does not establish an original
equal-far-field obstacle pair. The complete argument is P.md.

## Fixed physical data and actual geometry

Fix the original k>0, d in S² and p_d(x)=exp(ik d·x), with coefficient one.
Let R0 be the first positive zero of j1, L0=R0+1, R=R0/k and L=L0/k.
Fix a compact box K_beta in R^6. Write its parameters as beta_{j,sigma},
j=1,2,3 and sigma=+1,-1. Select a fixed beta with at least one unequal
opposite pair. For 0<h<h_* set a_{j,sigma}=h exp(h beta_{j,sigma}) and
delta=h²/100. If a parameter for every epsilon>0 is needed, use
h=h_* epsilon/(h_*+epsilon).

Fix an even nonnegative smooth density rho supported in (-1,1), of integral
one. For eight arguments let
m_delta(t)=integral min_i(t_i-delta u_i) product_i rho(u_i) du.
Fix a smooth nondecreasing zeta, zero below R0/4 and one above R0/2. Put

    g_in=(|z|²-R0²)/(2R0),       g_out=(L0²-|z|²)/(2L0),
    g_{j,sigma}=(|z|²-z_j²-a_{j,sigma}²)/(2a_{j,sigma})
                  +2L0(1-zeta(sigma z_j)),
    Dhat_{h,beta}={m_delta(g_in,g_out,g_{1,+},g_{1,-},
                         g_{2,+},g_{2,-},g_{3,+},g_{3,-})>0}.

Fix a smooth chi, one for s<=R0+1/4 and zero for s>=R0+1/2. For a small
real symmetric 3-by-3 matrix B and O in SO(3) define

    T_B(x)=x+chi(k|x|)Bx,
    D_{h,beta,B,O}=O T_B(k^{-1} Dhat_{h,beta}).

This map moves the entire inner tube portions and their mouths, as well as
the cavity. It is identity on the outer half of the shell and for |x|>=L.
No closed-eigenvalue=k² constraint is imposed on (I+B)B_R.

A complete geometric outer candidate is the radial wall
Sigma_eta={r=rho0+eta Q(omega)}, rho0=L+pi/(2k),
Q=(5/2)sum_j omega_j^4-3/2, with 0<|eta|<pi/(16k). Its interior is the
outer body. This candidate will not be assumed to be a zero wall.

## Full source objects and the determined limit columns

Let phi_j=c j1(kr)omega_j, c>0, be real L²(B_R)-orthonormal functions,
extended by zero. Set q=c k j1'(kR), so partial_nu phi_j=q omega_j on S_R.
For a fixed T>L, before rotation, set

    V_h={u in H¹(B_T):u=0 a.e. on k^{-1}Dhat_{h,beta}},
    ell_j(u)=integral_{B_R}phi_j u,       W_h=V_h intersect ker ell,
    J_B=det DT_B,       A_B=J_B DT_B^{-1}DT_B^{-T},
    B_B(u,v)=integral(A_B grad u·grad v-k²J_B uv)
                           -<Lambda_k Tr_{S_T}u,Tr_{S_T}v>.

Lambda_k is the complete outgoing sphere Dirichlet-to-Neumann operator;
B_B is bilinear. Define w_j-phi_j in W_h by B_B(w_j,t)=0 for every t in W_h,
and Z_ij=B_B(w_i,w_j). Write w_j^phys=w_j composed with T_B^{-1} and let
f_j be its ordinary far field, with outgoing term exp(ikr) f_j/r.
The FF4 far field is 4pi f_j. Let F_h a=sum_j a_j f_j and G_h=F_h^*F_h.

Let D be the unit disk, with its complete Dirichlet eigenbasis psi_n,
first positive normalized eigenfunction psi_1, and mu=sqrt(lambda_1).
On X=H^{1/2}_{00}(D), let D0=sqrt(-Delta_D) and let Lambda be the positive
half-space Dirichlet-to-Neumann form for disk traces extended by zero to
the plane. Define the full cell data

    f_in=(D0+Lambda)^{-1}1,          A_in=<f_in,psi_1> >0,
    f_out=(D0+Lambda)^{-1}(2mu psi_1),
    M_out=<1,f_out>=2mu A_in,
    gamma=-(q/k³)A_in M_out=-(2mu q/k³)A_in² !=0.              (S3)

These are full energy operators, including every transverse and planar
mode. Let P_y(x) be the outgoing Dirichlet Poisson kernel of the exterior
of B_L, normalized with surface measure dS_y, and let p_y^infinity be its
ordinary far field. With y_{j,sigma}=sigma L e_j and
c_{j,sigma}=exp(mu beta_{j,sigma}), put

    t_h=h³ exp(-mu/h),
    H_j=gamma(c_{j,+}P_{y_{j,+}}-c_{j,-}P_{y_{j,-}}),
    h_j^infinity=gamma(c_{j,+}p_{y_{j,+}}^infinity
                                -c_{j,-}p_{y_{j,-}}^infinity),
    G_ij=integral_{S²}conjugate(h_i^infinity)h_j^infinity,
    Bload_j(e)=4pi h_j^infinity(-e).

H denotes the operator with columns H_j. No column is a finite multipole
truncation. V_e denotes the filled-ball total field for the original
unit plane of direction e, extended by zero inside B_L.

## Supporting author conclusions

1. For every sufficiently small positive h, the material is connected, its
entire boundary is a connected compact embedded one-sided smooth surface
of genus five, and its own fluid is connected. All six positive passages
remain. The actual T_B is a global diffeomorphism for a fixed small B ball
and preserves containment in B_L. The radial outer body is legal and has
distance at least 7pi/(16k) from B_L.

2. The full cavity eigenspace at k² is exactly the three phi_j. The entire
complementary form on W_h has a uniform inverse in a fixed small B ball.
At B=0,

    ||w_j-phi_j||_{H¹}<=C h^{3/2},       ||Z(h,beta,0)||<=C h³,
    D_B Re Z[H]=-(2k²/5)(2H+tr(H)I)+O(h^{3/2})||H||.

The second B derivative is bounded uniformly. For any real symmetric M_h
with ||M_h||<=C0 h³, a real contraction produces an actual B_h(M_h) with
||B_h||<=C1 h³ and Re Z(B_h)=M_h exactly. Moreover
||B_h(M)-B_h(N)||<=C||M-N||. All orders of the real Schur shift are paid.

3. At these geometries the actual total field obeys the full decomposition

    U_{h,e} composed with T_B=w alpha+v_{h,e},
    Z alpha=b_h(e),       b_{h,j}(e)=4pi f_j(-e),
    -Im_H Z=kG_h,
    -(Delta+k²)w_i^phys=sum_j Z_ij rho_j,
    rho_j=J_B^{-1}phi_j composed with T_B^{-1}.

All cross terms and the actual volume forcing are retained. The complete
complement has ||v_{h,e}-V_e||_{H¹(B_T)}<=C h^{3/2}; the same order holds
in every fixed exterior collar H^m and in C^m scattered far field.

4. The relative aperture interface is established in P §10A at the same
real tuned geometry. If g_{h,j}=Tr_{S_L}w_j^phys and E_{p,h} is its p-th
actual aperture cap, then

    ||g_{h,j}||_{L¹(S_L)}<=C t_h,
    t_h^{-1}integral_{E_{(i,sigma),h}}g_{h,j}dS
          ->gamma sigma delta_ij exp(mu beta_{i,sigma}).      (AP)

The proof uses positivity of the real exterior energy on its actual
receiving solutions, an exponential tube weight with rate mu/h-C, full
entrance/exit energy limits and all-mode spectral separation. It retains
the actual curved smoothed junctions and all exterior port interactions.
An auxiliary holomorphic complex B ball of radius c h² gives
||D_B(column)||<=C t_h/h², both in full collar/far-field norms and in
the aperture L¹ trace norm. Thus the actual O(h³) real tuning changes
these columns by O(h t_h). Complex B is only an analytic auxiliary device;
every asserted physical body uses real B.

5. For any bounded real symmetric A, at B_h(t_h²A) the complete columns satisfy

    t_h^{-1}w_j^phys -> H_j in every fixed exterior collar H^m,
    t_h^{-1}f_j -> h_j^infinity in C^m(S²) and L²(S²),
    t_h^{-2}G_h -> G>0.

G is real symmetric. The further t_h²A tuning changes B from the zero root
by O(t_h²) and columns by O(t_h²), hence only O(t_h) after normalization.
All these convergence statements are uniform on the compact beta box and
bounded A sets. In particular the smallest radiation eigenvalue is at
least (lambda_min G)t_h²/2 for sufficiently small h.

6. Independently of the asymptotic expansion, the zero-real-part root has
G_h>0 and the exact original-source identities

    integral_{S²}||F_h alpha(e)||² de=48pi²/k²,               (S1)
    integral_{S²}||Pi_ev F_h alpha(e)||² de
        =16pi² tr(G_h^{-1}F_h^*Pi_ev F_h)/k².                (S2)

Here Pi_ev f(theta)=(f(theta)+f(-theta))/2. These identities use unit-plane
loads, never freely selected modal amplitudes.

## Main author source conclusion and outer-wall interface

For every fixed selected beta with an opposite imbalance, and every fixed
bounded real symmetric A, the original unit-plane total field at the actual
geometry B_h(t_h²A) satisfies, before rotation,

    U_{h,e} -> V_e+H(A-ikG)^{-1}Bload(e)                     (S4)

in every full fixed exterior collar H^m, uniformly in e. If eta_W and eta_F
are the relative column errors just established, the error is bounded by
C[h^{3/2}+eta_W+eta_F+t_h], with eta_W,eta_F->0. Thus no absolute error
is multiplied by an uncontrolled resonant coefficient.

For a centrally symmetric full collar let E=Pi_ev H. Its j-th column is
gamma(c_{j,+}-c_{j,-})(P_{y_{j,+}}+P_{y_{j,-}})/2. Hence E!=0.
Writing M=A-ikG and g_*=lambda_min G, the linked source obeys

    integral_{S²}||E M^{-1}Bload(e)||² de
       =16pi² tr(E M^{-1}G M^{-*}E^*)
       >=16pi² g_* ||E||_{HS}²/||M||² >0.                  (S5)

There is a fixed physical direction e with limiting even-correction norm
at least sqrt(4pi g_*)||E||_{HS}/||M||. A fixed proper rotation Oe=d
then preserves the original k,d, unit amplitude and complete FF4 data.
The actual even full-collar correction has a positive lower bound and a
finite upper bound for all small h. The positive lower bound depends on
the selected imbalance; it is not uniform as the imbalance tends to zero.

For a complete legal wall Sigma in this collar the remaining residual is
the entire complex trace

    R_0=Tr_Sigma[V_e+H(A-ikG)^{-1}Bload(e)].

The actual trace differs from R_0 by the proved error in (S4). No wall has
been shown to make R_0 zero or small enough for a complete nonlinear
repair. P §11 gives the full real wall derivative and a quantitative
inverse/radius margin such a repair would require. This is a source-level
construction input, author-unverified, with the outer-root problem open.


# Complete artifact: P.md

# Complete author source argument and the outer-wall interface

AUTHOR_UNVERIFIED. One internally developed source probe; zero fact_submit.
Definitions and quantifiers are those in S.md. No new assertion below is a
fact-graph predecessor. The historical source calculations are reconstructed
at their used interfaces rather than promoted from a past verdict.

## 1. Ambient topology of the specified finite positive body

Work first in dimensionless coordinates. Concavity of min and the zero mean
of rho give m_delta(t)<=min_i t_i. Also |m_delta(t)-min_i t_i|<=delta.
The partial derivatives of m_delta are nonnegative and sum to one; only
indices within 2delta of the minimum can have nonzero derivative. If the
minimum is separated from every other entry by more than 2delta, integration
of its affine expression gives m_delta=min_i t_i exactly.

Thus the material is contained in R0<|z|<L0. Its unsmoothed version is this
shell with six disjoint radial cylinder holes removed. On the shell, a tube
constraint can be close to zero only near its own signed axis. If
sigma z_j<=R0/4, its cutoff term is 2L0 and its first term is at least
-a_{j,sigma}/2, so the constraint is bounded positively. In the transition
range R0/4<=sigma z_j<=R0/2, the transverse squared distance on |z|>=R0
is at least 3R0²/4, while a_{j,sigma}<=2h; the first term is then much
larger than delta. Near
the corresponding axis zeta=1. Distinct signed-axis neighborhoods have
fixed separation, so only one tube constraint can be active at a point.
The two sphere constraints cannot both be active since their spheres have
fixed separation one.

At a spherical/cylindrical edge the sphere normal has an axial component
bounded away from zero, while the cylinder normal is transverse. Their
scalar product is O(h); neither a convex combination nor their two-vector
span degenerates. For sufficiently small h these statements remain true
through the entire O(delta) smoothing neighborhood. Hence grad m_delta is
nonzero on its zero set: either a single constraint is active, or a convex
combination of these two independent normals is active. The whole boundary
is a regular compact level set with a definite material side. This proves
smooth embedded one-sided boundary, including every junction.

Here is also the topology, rather than just a picture of it. At fixed
r in [R0,L0], the unsmoothed material section is a sphere minus six disjoint
open caps with radii arcsin(a_p/r). Choose disjoint fixed larger cap charts.
Inside each chart a smooth radial angular change, identity at its outer
edge, sends arcsin(a_p/r) to a fixed small reference radius. Its dependence
on r is continuous and smooth away from the corners. This trivializes the
unsmoothed shell as F times [0,1], where F is a sphere minus six disks.
F is connected. Its double, obtained by joining the two copies along their
six boundary circles, is connected and has Euler characteristic
2 chi(F)=2(2-6)=-8, hence genus five.

Rounding does not change this topology. In each of the twelve disjoint
edge collars, use the two active constraint values as transverse coordinates
(s,t); their independent gradients justify these coordinates. Translation
in direction (1,1) increases both min(s,t) and its smoothed version at unit
speed. For each line parallel to (1,1), the equations min=0 and m_delta=0
have one intersection, displaced by at most delta. Sending these graph
intersections to one another, with an interpolation to the identity outside
the edge collar, is a local homeomorphism of the material with its rounding.
The charts are disjoint and the rest of the boundary is fixed. This supplies
the required topology identification without a singular limit obstacle.

The unsmoothed fluid consists of the ball, six tubes and the outer fluid;
every piece connects through an open tube. Rounding only enlarges this
fluid by the connected corner collars just described, and creates no extra
component. Thus the complete own exterior is connected. The complete
material remains connected by the topology identification.

For small fixed ||B||, ||DT_B-I||_infinity<=C||B||<1/2.
Injectivity follows from the Lipschitz estimate for T_B-I. For each target
y, x=y-(T_B(x)-x) is a contraction equation, proving surjectivity. The
inverse function theorem gives a global smooth inverse. In particular the
map moves the *whole* inner tube and its junction, not just a cavity wall
with disconnected interface data. It is affine on |x|<=R+1/(4k), and
identity for |x|>=R+1/(2k). Its support is separated from S_L; by shrinking
the B ball it maps its supported region into B_L. All topology and the
fixed positive separation from any enclosing wall outside B_L follow.

For the specified Sigma_eta, sum omega_j^4 lies in [1/3,1], hence
|Q|<=1 and its radius is at least L+7pi/(16k). A positive smooth radial
graph is an embedded one-sided sphere; radial segments connect its
interior, and outward radial paths connect its exterior. Thus this is a
complete legal outer body with an explicit positive gap, independently of
any unproved field-matching assertion.

## 2. Full ball kernel and outgoing functional framework

The numerator sin x-x cos x of j1 has derivative x sin x; it is positive
through pi and strictly decreases to a negative value at 3pi/2. Its first
zero R0 is simple and belongs to (pi,3pi/2). At that zero j0=cos R0!=0,
j2=-j0, j3=-5j0/R0 and j4=(1-35/R0²)j0, none zero. The elementary bound
pi<16/5 gives R0<24/5 and R0²<30. In a spherical harmonic degree l>=5,
the radial energy identity for a Dirichlet k² eigenfunction would give

    integral_0^R (r²|u'|²+l(l+1)|u|²)dr
             =k² integral_0^R r²|u|² dr,

which is impossible since l(l+1)>=30>k²R². For l<=4 the H¹-regular radial
solution is j_l(kr), so only l=1 occurs. The complete kernel is exactly
span(phi_1,phi_2,phi_3). Compactness of H¹_0(B_R) in L², for example by
zero extension to a fixed cube and its Fourier tail estimate, gives a
positive spectral gap from the rest of the full Dirichlet spectrum.

For clarity, the outgoing facts used below involve all angular degrees.
On S_T the DtN multiplier in degree l is
lambda_l=k (h_l^{(1)})'(kT)/h_l^{(1)}(kT). The Wronskian
j_l y_l'-j_l' y_l=1/z² gives both nonzero denominators and
Im lambda_l=1/(kT² |h_l^{(1)}(kT)|²)>0. The finite radial formula

    h_l^{(1)}(z)=e^{iz} sum_{a=0}^l
      i^{a-l-1}(l+a)!/[2^a a!(l-a)!] z^{-a-1}

gives lambda_l=-(l+1)/T+O((l+1)^{-1}) at fixed kT. One way to control
the tail is to factor out -i(2l-1)!! z^{-l-1}e^{iz}; the remaining
polynomial has coefficients (-iz)^m/m! times
product_{a=0}^{m-1} 2(l-a)/(2l-a), and differs from e^{-iz} by O(1/l)
on each fixed complex disk, with the same derivative estimates by Cauchy's
formula. This also gives factorial decay of 1/h_l^{(1)}(kT).

Consequently Lambda_k-Lambda_0 is compact from H^{1/2} to H^{-1/2},
where Lambda_0 has multiplier -(l+1)/T. The form

    Q_B(u,u)=integral A_B grad u·grad conjugate(u)
                       -<Lambda_0 Tr_{S_T}u,Tr_{S_T}u>

is uniformly coercive on H¹(B_T). To see the lower bound, a sequence of
unit H¹ norm whose gradients and outer traces tend to zero has, by L²
compactness, a constant limit with zero outer trace, a contradiction.
The remaining mass form and outgoing multiplier difference are compact.
Restrictions to a closed subspace are therefore Fredholm of index zero.
This can be seen directly after identifying the subspace with its dual by
Q_B: it is I plus a compact operator, approximable by finite rank operators.

A homogeneous outgoing zero-wall solution on a connected own fluid is zero:
its imaginary energy identity gives zero positive outgoing flux, so every
outer spherical coefficient is zero, and interior unique continuation
propagates zero. For this constant-coefficient equation, unique continuation
follows from analyticity: e^{kt}u(x) is harmonic in one extra variable.
This proves fixed-geometry existence by the same Fredholm alternative.
The factorial tail proves bounded fixed-sphere maps to every C^m far-field
norm and the Rellich implication. Interior elliptic estimates on any fixed
fluid collar follow by localization and the constant-coefficient equation;
no uniform boundary estimate at a shrinking lip is used.

## 3. Uniform inverse after removing the entire resonance

Let V_0 be the functions vanishing in the whole shell R<r<L. The global
H¹ condition forces zero traces on both spheres, so

    V_0=H¹_0(B_R) direct-sum H¹_{S_L=0}(B_T minus closure(B_L)),

with zero extensions. V_0 is contained in every V_h. Every H¹-bounded
sequence u_h in V_h with h->0 has weak limits in V_0: a compact subset of
the shell away from the six axes is eventually material, uniformly for beta
in its compact box; the axes have measure zero. The ambient H¹ condition,
not a claim of continuation through the solid, retains the zero traces.

On W_0=V_0 intersect ker ell, the form at B=0 has zero kernel. Its cavity
part is orthogonal to the entire eigenspace. Testing against the excluded
phi_j gives zero automatically by their eigenfunction identity, so a
restricted null vector is a full cavity eigenfunction, and is zero. Its
exterior part vanishes by filled-ball outgoing uniqueness. Index zero gives
an inverse.

Suppose W_h inverses were unbounded. Select normalized approximate null
vectors u_n, h_n->0, whose restricted dual residuals tend to zero. A weak
limit lies in W_0; testing every fixed W_0 vector identifies it as zero.
Testing the approximate equation with conjugate(u_n), the compact part
tends to zero, while Q_0 is uniformly coercive. This contradicts unit norm.
Uniformity in beta follows by the same sequential argument. A fixed small
B ball is then handled by the Neumann series, since the pulled-back forms
change in operator norm by O(||B||), uniformly in h,beta.

The lift and complementary equations are therefore solved on the complete
W_h. Differentiating in B on this fixed space and using the uniformly
bounded coefficient derivatives proves uniform first and second lift
derivative bounds in H¹. These estimates keep every complementary mode.
There is no inverse of the entire resonant problem in this argument.

## 4. Aperture residual bounds and exact real tuning

The intersection of S_R with the fluid is contained in six caps of area
O(h²); the smoothed edge only enlarges their radius by O(h²). For t in V_h,
the trace on the rest of S_R is zero. The fixed-sphere trace embedding
H¹(B_T)->H^{1/2}(S_R)->L^4(S_R) and Holder give

    |integral_{caps} q omega_j t| <= C h^{3/2} ||t||_{H¹}.       (4.1)

The L^4 trace inequality can also be obtained in fixed flattened sphere
charts from the Fourier H^{1/2}(R²) Sobolev inequality; its constant has
no shrinking-domain dependence. Integrating phi_j by parts in B_R gives
exactly B_0(phi_j,t)=integral_{S_R}q omega_j t. Set R_j(t) equal to this
functional. If z_j=w_j-phi_j, its complete W_h equation is

    B_0(z_j,t)=-R_j(t).

Thus ||z_j||<=C h^{3/2}. Since B_0(phi_i,phi_j)=0,

    Z_ij=B_0(w_i,phi_j)=R_j(z_i),       ||Z(h,beta,0)||<=C h³. (4.2)

This is an absolute upper bound. It neither asserts a negative leading
coefficient nor uses a thin-torsion asymptotic.

Differentiation of the Schur matrix gives the exact identity

    D_B Z[H]_ij=(D_B B_B[H])(w_i,w_j),                         (4.3)

because both differentiated lifts have zero moments and their pairings
with any lift vanish. The bounded second derivatives give a uniform
quadratic Taylor remainder. At B=0 replace w_i,w_j by phi_i,phi_j in
(4.3); (4.1) makes the error O(h^{3/2})||H||.

To evaluate the limit derivative, put V(x)=chi(kr)Hx. The differentiated
volume integrand for two cavity Helmholtz functions u,v is the divergence
of

    V(grad u·grad v-k²uv)-(V·grad u)grad v-(V·grad v)grad u.

Expansion verifies this identity using Delta u=-k²u and Delta v=-k²v.
Since u=v=0 on S_R, the boundary flux is
-(V·nu) partial_nu u partial_nu v. Therefore

    L(H)_ij=-R³ q² integral_{S²}(omega^T H omega)omega_i omega_j
            =-c0(2H_ij+tr(H)delta_ij).

The fourth spherical moment is 4pi/15 times the sum of the three Kronecker
products. Evaluating the same derivative at H=I by uniform cavity scaling
gives -2k²I, hence c0=2k²/5. Its inverse is

    L^{-1}(Y)=-(5/(4k²))Y+(tr(Y)/(4k²))I.                     (4.4)

Let F_h(B)=Re Z(h,beta,B), L_h=DF_h(0). Equations (4.2)--(4.4) give
uniformly bounded L_h^{-1}, ||F_h(0)||<=C h³ and

    F_h(B)=F_h(0)+L_h B+R_h(B),
    ||R_h(B)||<=C||B||²,       ||DR_h(B)||<=C||B||.

For ||M_h||<=C0 h³ solve

    B=L_h^{-1}(M_h-F_h(0)-R_h(B)).                            (4.5)

On a ball of radius C1 h³, a sufficiently large fixed C1 makes the map
invariant, and its Lipschitz constant is at most C h³<1/2. The contraction
limit is a real symmetric B_h satisfying F_h(B_h)=M_h **exactly**. This
absorbs all polynomial and exponentially small real corrections at once.
The construction did not prescribe the closed spectrum as a second target.
At these roots, the lift bound is still C h^{3/2}, since
||w(B_h)-w(0)||<=C||B_h||.

For two targets in this ball, subtract their equations and absorb the
quadratic remainder to get

    ||B_h(M)-B_h(N)||<=C||M-N||.                              (4.6)

In particular M=t_h²A with bounded A and t_h²=o(h³) changes B from the
zero-real-part root by O(t_h²), and the full fixed-collar and C^m far-field
columns by O(t_h²), using the differentiated full-space equations.

## 5. Complete complementary field, loading and volume forcing

Let L_e(t) be the exact boundary load
<partial_r p_e-Lambda_k p_e,Tr_{S_T}t> on S_T. Define v_{h,e} in W_h by
B_B(v_{h,e},t)=L_e(t) for t in W_h. The filled-ball total field V_e, zero
extended in B_L, belongs to W_0 subset W_h. Integration in the annulus gives

    B_B(V_e,t)=L_e(t)-integral_{S_L} partial_nu V_e t.          (5.1)

T_B is identity on the support of V_e. The last integral is supported in
the six exterior caps, and partial_nu V_e is uniformly smooth in e on the
fixed sphere. The same L^4 trace estimate proves

    ||v_{h,e}-V_e||_{H¹(B_T)}<=C h^{3/2}.                     (5.2)

On fixed external collars the difference is homogeneous, so localization
gives every fixed H^m bound with the same rate. The far-field difference is
the outgoing one, since the incident planes cancel. It has the same rate
in every fixed C^m norm via a fixed outer sphere.

Every t in V_h has t-sum_j ell_j(t)phi_j in W_h. Consequently

    B_B(w_i,t)=sum_j Z_ij ell_j(t).                           (5.3)

In physical coordinates this says, with rho_j=J_B^{-1}phi_j composed with
T_B^{-1}, supported in (I+B)B_R,

    -(Delta+k²)w_i^{phys}=sum_j Z_ij rho_j.                   (5.4)

Thus a lift is an outgoing zero-wall *volume-forced* function. It is never
called a homogeneous total field. Moment decomposition of the actual total
solution and (5.3) give

    U composed with T_B=sum_i alpha_i w_i+v_{h,e},
    Z alpha=b_h(e),       b_{h,j}(e)=L_e(w_j).                (5.5)

Symmetry of the full outgoing form and its DtN makes the last load
integral_{S_T}(w_j partial_r p_e-p_e partial_r w_j). The exterior outgoing
representation with Phi_k=e^{ik|x-y|}/(4pi|x-y|) gives, on taking its far
field at -e,

    b_{h,j}(e)=4pi f_j(-e).                                  (5.6)

This uses only the source-free region outside S_T, so no cavity forcing
term has been silently dropped. If Z alpha=0 then w alpha is homogeneous
on the full own fluid by (5.4), hence zero by outgoing uniqueness, and its
moments give alpha=0. This proves the exact finite-h invertibility used in
(5.5), without a uniform resonant inverse bound.

Testing (5.3) against conjugate(w_j) and polarizing the radiation flux gives

    (Z_ij-conjugate(Z_ji))/(2i)
                    =-k integral_{S²} f_i conjugate(f_j).    (5.7)

Z is complex symmetric, so the matrix in this Gram identity is real
symmetric; it agrees with the usual operator Gram F_h^*F_h. All cross
terms are retained, with ordinary spherical area 4pi. In FF4 convention
the Gram coefficient is k/(16pi²).

## 6. What exact tuning already does for the original source

Set M_h=0. Then Z=-ikG_h. If G_h a=0, (5.7) gives F_h a=0 and Za=0.
The preceding uniqueness proof forces a=0. Thus G_h>0 for every positive h.
From (5.6), and the reality of G_h,

    integral_{S²} b_h(e)b_h(e)^* de=16pi² G_h.

The actual coefficients alpha=(i/k)G_h^{-1}b_h therefore satisfy

    integral alpha(e)alpha(e)^* de=(16pi²/k²)G_h^{-1}.

Taking the trace after multiplication by G_h proves (S1). The continuous
function e -> ||F_h alpha(e)||² has average 12pi/k²; since S² is connected
it takes that value somewhere. This chooses a real physical direction,
not a modal vector. Rotation O_h e_h=d retains k,d and the coefficient-one
incident plane. By (5.2), the ordinary scattered far-field difference from
the filled ball has norm sqrt(12pi)/k+o(1) at these directions. The FF4
difference is 4pi times that norm. This is actual total radiation at finite h,
independent of any proposed leakage prefactor.

Replacing G_h in the trace by G_h^ev=F_h^*Pi_ev F_h proves (S2).
Since 0<=G_h^ev<=G_h, theta_h lies in [0,3]. If theta_h>=theta_*>0, some
direction has even resonant radiation norm at least sqrt(4pi theta_*)/k.
This is a sufficient exact source criterion. This identity alone does not
verify it for the unequal ports; sections 10A--11 establish the stronger
full-column limit and an even lower bound. Nonzero theta_h at each h alone would not give a uniform
lower bound, and no claim that the average criterion is necessary for an
exceptional sequence of directions is made.

Also, a far-field lower bound only gives a lower bound for a surrounding
Dirichlet trace through the bounded trace-to-far-field map. It supplies no
upper bound for the near field. Thus (S1) is not the requested full-collar
source model and is not an outer zero-wall seed.

## 7. Full exterior Poisson reduction and exact error size

The physical lifts are homogeneous for r>L. Since T_B is identity there,
their traces g_{h,j} on S_L vanish outside six caps E_{p,h}. Their radii
are at most a_p/k+C h²/k. All higher derivatives of the filled-ball Poisson
kernel in its boundary variable are bounded in H^m(K) for any fixed full
exterior collar K. For a real orthonormal spherical harmonic basis the
kernel and its ordinary far field are

    P_{L omega_a}(r omega)=L^{-2} sum_{l,m}
      [h_l^{(1)}(kr)/h_l^{(1)}(kL)]Y_lm(omega)Y_lm(omega_a),
    p_{L omega_a}^infinity(theta)=(kL²)^{-1} sum_{l,m}
      [(-i)^{l+1}/h_l^{(1)}(kL)]Y_lm(theta)Y_lm(omega_a).

The first series converges with all needed derivatives on r>=L+c, the
second factorially. These are complete kernels, not truncated fields.
Uniqueness of the exterior Dirichlet problem yields the exact integral
formulas in S.md. Since phi_j has zero S_L trace, (4.1)--(4.5) and the
fixed trace theorem give ||g_{h,j}||_{L^4(S_L)}<=C h^{3/2} and

    ||g_{h,j}||_{L¹(S_L)}<=C h³.                             (7.1)

For any cap center y_p, use the fundamental theorem of calculus along
short sphere arcs to bound ||P_y-P_{y_p}||_{H^m(K)} by C_K h; the same
bound holds for p_y^infinity in C^m(S²) and L²(S²). Therefore, with the
actual complex masses m_{p,j},

    ||w_j^{phys}-sum_p m_{p,j}P_{y_p}||_{H^m(K)}
       +||f_j-sum_p m_{p,j}p_{y_p}^infinity||_{C^0 intersect L²}
       <=C_K h ||g_{h,j}||_1 <=C_K h^4.                     (7.2)

This supplies, in particular, ||f_j||_{C^m}<=C h³ and G_h=O(h^6)
at the tuned roots. By itself it does not supply a positive lower width or
its exponential scale; section 10A supplies the needed improvement.

The quantitative loss in trying to use (7.2) for the proposed scale is
explicit: h^4/(h³e^{-mu/h})=h e^{mu/h}->infinity. Likewise (7.1) divided
by that scale only gives e^{mu/h}. These bounds do not say the actual
remainders grow; they say these algebraic estimates do not control them.
Once (AP) is proved in section 10A, the first bound in (7.2), before replacing
||g||_1 by h³, is O(h t_h), and its masses give the desired full columns
with relative o(1) errors. This is a sufficient aperture interface; more
delicate distributional estimates could replace it.

## 8. The canonical full cells and their determined coefficient

This calculation fixes the cell constant. Its identification with the actual
finite-h trace is proved separately in section 10A. Let D be the unit disk, psi_1 its positive
normalized ground eigenfunction, and mu its square-root eigenvalue. Work
on the energy trace space X=H^{1/2}_{00}(D), understood as the traces on
the separating disk of finite-energy zero-wall functions in a half-space
joined to a half-cylinder. The transverse spectral operator D0 has form

    <D0 f,f>=sum_n sqrt(lambda_n)|<f,psi_n>|²,

and the half-space operator Lambda has form equal to the Dirichlet energy
of the harmonic extension of the zero extension of f to the plane. Both
are positive; their sum is coercive in this energy trace norm. The linear
functionals 1 and psi_1 are continuous there by the trace inequality on a
fixed unit neighborhood and the homogeneous Sobolev inequality. Thus the
two equations defining f_in and f_out in (S3) have unique real solutions.

In the entrance domain {s<0} union {|z'|<1}, the harmonic field with
linear behavior -s in the half-space and finite-energy correction has
trace f_in on the disk. The derivatives at the disk are
-1+Lambda f_in on the half-space side and -D0 f_in on the tube side.
Matching them gives (D0+Lambda)f_in=1. Its correction is the finite-energy
solution with positive disk source; testing its negative part proves
nonnegativity, and the nonzero disk source plus interior maximum principle
proves positivity in the connected cell. Hence A_in=<f_in,psi_1>>0.

In the exit cell {s>0} union {|z'|<1}, prescribe the incident growing
tube mode e^{-mu s}psi_1 for s<0 and a finite-energy reflected correction.
If its trace is f_out, the derivative from the tube equals
D0 f_out-2mu psi_1, since the reflected modes decay towards s=-infinity.
The half-space derivative is -Lambda f_out. Matching gives
(D0+Lambda)f_out=2mu psi_1. Self-adjointness of this positive energy form
now gives the exact reciprocity identity

    <1,f_out>=2mu <(D0+Lambda)^{-1}1,psi_1>=2mu A_in.          (8.1)

The half-space Poisson kernel in three dimensions is
s/(2pi(s²+|z'|²)^{3/2}). Its far expansion for compactly supported trace
has coefficient M_out=integral_D f_out. This verifies the normalization of
the candidate exterior point Poisson kernel. Since the physical incident
cavity slope is q sigma delta_ij and the unit-cell entrance is -s,
the candidate entrance factor is -q/k, and the physical mouth area adds
k^{-2}. Thus gamma=-(q/k³)A_in M_out, exactly as (S3).

No transverse mode was dropped in D0 and no planar mode was dropped in
Lambda. The scalar constant is fixed and nonzero. The uniform identification
of these cell traces in the actual six-port complex outgoing problem after
exponential transport is the content of section 10A.

## 9. Tube actions and the precise transfer problem

At B=0 there is an exact circular cylinder in each passage for
R0+2h²<s<L0-2h². Its length is ell_h=1-4h². For every unit-disk
Dirichlet eigenpair (lambda_n,psi_n), the dimensionless Helmholtz equation
has rate kappa_n=sqrt(lambda_n/a_p²-1) and its two-end DtN block is

    kappa_n [[coth(kappa_n ell_h),-csch(kappa_n ell_h)],
             [-csch(kappa_n ell_h),coth(kappa_n ell_h)]].      (9.1)

The exact operator is the infinite direct sum on the energy trace space.
For n=1,

    kappa_1 ell_h=mu/h-mu beta_p+O(h).                       (9.2)

At B_h=O(h³), T_B moves a tube centerline by O(h³) and changes its speed
and the metric of its transported transverse sections by O(h³), uniformly
along the fixed length. The min-max comparison of transverse energies
gives a relative O(h³) change of their frozen first square-root eigenvalue.
Its integral along the centerline therefore changes by O(h³/h)=O(h²).
At either junction the scaled displacement is O(h³/h)=O(h²), and the
original smoothing scale divided by h is O(h). Outer junctions are fixed.
Thus the limiting unit cells and the geometric action differences are
unchanged. This is solely a statement about the geometry/frozen action.
The deformed tube is not an exact cylinder, and (9.1) is **not** its exact
DtN after tuning.

To exhibit the complete transfer interface without suppressing any term, cut each
tube at the two transported disks corresponding to the endpoints above.
Let xi_i,xi_o denote the complete inlet and outlet traces, in all six
H^{1/2}_{00} spaces. Let T_{ab}(h,B) be the blocks of the exact DtN of
the six deformed finite tube interiors. Their bounded Dirichlet problems
are coercive for small h by transverse Poincare, also after the small
diffeomorphism. Let N_out be the complete outgoing DtN of the exterior
piece including every actual curved/smoothed outer junction; it is a full
six-by-six matrix of operators, with off-diagonal port interactions. Let
E_out map xi_o to its trace on S_L through that exterior problem. Then
flux matching gives exactly

    (T_oo+N_out)xi_o=-T_oi xi_i,
    g=E_out (T_oo+N_out)^{-1}(-T_oi)xi_i.                    (9.3)

The inverse exists at each h because the capped exterior-with-stubs has
connected fluid and outgoing uniqueness. Equation (9.3) alone supplies
no claimed uniform *exponentially normalized* norm for it. The inner traces
xi_i are those of the actual moment lifts, with the source (5.4), not
independently prescribed endpoint data. The interior moment complement
and all inner port interactions are thus still part of the problem.

To conclude (AP) one needs a uniform leading rank-one transmission in each
long passage inside (9.3), compatible with the h-scaled inlet slopes,
the common outgoing cell, and the all-mode remainder. The literal local
coefficient required is gamma sigma delta_ij exp(mu beta_p); for i!=j,
the whole cross-column contribution must be o(t_h), not merely small in
an absolute norm. The finite outer interaction is part of N_out and cannot
be omitted on the ground that the apertures are far apart.

## 10. Why the direct literature transfers are insufficient

**Attempt A: ordinary compactness, small aperture residuals and logarithmic
widths.** Sections 3--7 yield exact tuning and full algebraic error bounds.
DGM 1504.05425v1 Theorem 2.2 and Remark 2.3 give
epsilon log|Im rho(epsilon)| -> -2mu length for a single straight neck
and ground cavity mode. DGM 1709.00894v1 Theorem 2.1 gives the same
logarithmic conclusion for a simple excited cavity eigenvalue whose
junction avoids the closure of its interior nodal set. These are
complex-resonance statements, with their own normalization. The latter
paper's section 4 compares separated resolvents and cavity eigenfunctions;
the former's section 6 retains all tube modes and uses positivity to
exclude too-small transmission. Neither statement gives a relative
prefactor for the present real-frequency three-moment forced columns.
Even for an applicable simple mode, a logarithmic bound cannot determine
a polynomial factor or a finite nonzero opposite-port ratio. This attempt
does not reach (AP), as quantified after (7.2).

**Attempt B: the exact AFT prefactor and a direct port elimination.**
AFT 1302.2865v1 Theorem 1.3 is stronger than logarithmic tunnelling. In
their two half-spaces joined by one straight disk tube of length one, let
p be a real nonnegative bounded C¹ weight in L^{N/2}, with the specified
integrable derivatives, zero in a fixed neighborhood of both junctions
and throughout the tube. Assume a simple weighted eigenvalue in the
source half-space, absent from the receiving half-space spectrum, and a
nonzero first normal derivative of its real eigenfunction at the junction.
For the real normalized weighted eigenfunction u_epsilon converging to
that source eigenfunction, their theorem gives

    epsilon^{-N} exp(sqrt(lambda_1)/epsilon) u_epsilon -> C U

strongly in every exterior finite-energy space H_t^- and in C² on fixed
receiving-half-space annuli. U is the uniquely normalized singular
weighted solution there; C is the product of the entrance fundamental
projection, exit-cell singular coefficient and the source derivative.
This is an actual relative full-field result for its hypotheses.

Its proof supplies the relevant route: local entrance blow-up, normalized
transverse-mode dominance (Lemma 3.1/Corollary 3.2), exact first-mode ODE
and reflected coefficient comparison (Proposition 3.3), complete exit-cell
normalization (Propositions 3.6 and 3.8), and matching to a fixed receiving
field (Proposition 3.9). Sections 8--9 above reconstruct the cell and tube
algebra relevant here. A Helmholtz mass in a still straight tube merely
replaces mu/a by sqrt(mu²/a²-1); it is not itself a reason to reject the
mechanism.

The first step of that proof which requires a replacement for this object is the
**receiving-side energy bound after normalization by the exponentially
small tube trace**. In AFT Lemma 3.1, (53)--(58) bound that energy using
a real Almgren quotient and the receiving-side weighted spectral
separation; Propositions 3.4--3.6 retain the corresponding normalized exit
profile. The present functions are complex outgoing lifts with (5.4),
multiple coupled ports, nonzero wave number, and noncylindrical tuned
inner segments. A finite-h inverse or the unnormalized inverse in section
3 is not this normalized estimate. A bounded exterior truncation removes
infinite radiating energy, but leaves its full complex DtN and all six
port couplings in (9.3); no positive real Almgren quotient has been
established for that system. One can instead try to prove a scaled
coercive limit for its full end admittance and a relative perturbation
estimate for T_oi. That is a concrete alternative proof obligation,
not a consequence already contained in the paper.

AO 2301.11729v2 Theorems 1.3, 1.6, 2.8 and Lemma 3.4 concern bounded
Dirichlet domains with a flat attached sealed tube, including multiple
eigenvalues and torsion energy blow-up. Their method motivates the
entrance energy scale and the cell form. It does not provide the missing
outgoing receiving-side normalization. The present exact tuning did not
need its signed leading shift, and that shift is not asserted as an
imported theorem for six curved mouths.

**Stress tests.** No counterexample to (AP) for the specified actual body
has been found. The immediate logical shortcuts do have countermodels:
t_h and 2t_h have the same h-logarithm but different relative coefficients;
more generally multiplication by h^r or exp(sin(1/h)) preserves that
logarithmic limit. Opposite multipliers can cancel prescribed exp(mu beta)
weights without changing the log scale. These are scalar logical tests,
not claimed physical solutions. Also a bounded absolute B derivative is
consistent with f(B)=t_h f_0+B f_1; its O(h³) change at B_h can overwhelm
t_h. This refutes inference from that derivative bound alone, without
claiming this affine example is a radiation column of our body. Finally
nonzero finite-h even fractions theta_h=h pass pointwise nonvanishing
but fail the required uniform original-source lower bound.

Thus these two direct transfers alone leave the normalized end transfer open.
The fixed-cavity negative-Schur objection is not the obstruction in this
permitted family: section 4 actually retunes it. Nor is lack of total
original-plane excitation the obstruction: section 6 computes it exactly.
The following independent argument supplies the missing estimate; no
unproved extension of the quoted theorems is invoked.

## 10A. Receiving solutions, exponential transport, and actual relative columns

Throughout this section use dimensionless z=kx, so the equation outside the
cavity is Delta_z w+w=0. Constants can depend on the fixed k. Write
u_j(z)=w_j^{phys}(z/k) when B is real, and use the corresponding pulled-back
function when B is complex. The parameter h is still dimensionless. Fix a
number M>4 and cut each reference cylinder at axial distances Mh from its
inner pole and Mh from its outer pole. For all sufficiently small h both
cuts and an h-neighborhood of each lie in the exact cylindrical part. The
six between-cut lengths are all ell=1-2Mh. At the outer cuts T_B is identity.

### 10A.1. A uniform positive real energy on the receiving solution space

Let X_h^out be the bounded exterior portion from the six outer cuts to S_T,
including the six terminal stubs and every actual smoothed outer junction.
For any admissible H^{1/2}_{00} traces on the cut disks let u be its homogeneous outgoing solution,
zero on the material wall. Denote its full sesquilinear form by a_out. For
all sufficiently small h, uniformly in beta,

    Re a_out(u,u) >= c ||u||_{H¹(X_h^out)}².                  (10A.1)

This is an estimate on these actual solutions, not on arbitrary test
functions in the exterior. Its proof is as follows. Extend u through each
cut by reflection in a cylindrical strip of length h, and multiply the
reflected part by a cutoff vanishing one further h inward. The side-wall
Dirichlet condition and transverse Poincare inequality control the cutoff
gradient: h^{-2} integral_strip |u|² <= C integral_strip |grad u|².
Zero extension through the remaining material produces an H¹ function
on a fixed ambient ball, with norm bounded by C_M ||u||_{H¹(X_h^out)}.
The same construction bounds the extended gradient by the original
gradient. Thus gradient plus outer sphere trace controls the H¹ norm
uniformly, by the fixed ambient Poincare/trace argument of section 2.

If (10A.1) failed, normalize such solutions to H¹ norm one and take
h_n->0. Their extensions have a weak H¹ limit supported outside B_L,
with zero trace on S_L. On every compactly supported test away from the
six limiting mouth points the limit solves the homogeneous exterior
equation and its complete outgoing S_T condition. These tests are dense
in the appropriate zero-wall energy space: remove a ball of radius r
about each point by a cutoff whose squared gradient integral is O(r),
first for smooth tests and then by approximation. Hence the limit solves
the entire filled-ball outgoing Dirichlet problem and is zero.
The compact mass term and Lambda_k-Lambda_0 term tend to zero on this
sequence. The positive reference gradient/outer-trace form, however,
is bounded below by a uniform positive multiple of its unit H¹ norm.
This contradiction proves (10A.1). The compactness argument also proves
uniformity over beta sequences in their compact box. In particular it
retains every exterior interaction and every outgoing low mode.

### 10A.2. An exponential upper bound, also in a complex B neighborhood

For fixed h,beta the pulled-back complementary equation is holomorphic
in the six complex entries of symmetric B in a fixed small complex ball.
Indeed J_B and A_B are holomorphic there, and the complete W_h inverse
persists by the same norm-small Neumann series. This is an auxiliary
analytic operator family, not a family of complex physical bodies. Its
lift bound for ||B||<=c0 h² is

    ||w_j(B)-phi_j||_{H¹} <= C(h^{3/2}+||B||)<=C h^{3/2}.     (10A.2)

In a cylinder neighborhood of each inlet cut phi_j=0. Rescale this
neighborhood by h and the function by h^{-1}. Transverse Poincare and
(10A.2) bound its H¹ norm on a fixed cylinder. The rescaled complex
coefficients are uniformly strongly elliptic and have bounded fixed
derivatives, since they differ from identity by O(h²) and chi varies on
a fixed physical scale. Interior and zero-side-wall elliptic estimates on
a smaller strip bound H². Consequently the full inlet boundary flux obeys

    |integral_cut (A_B grad w_j·n) conjugate(w_j)|<=C_M h³.    (10A.3)

This includes all transverse modes. It does not assume an inlet trace is
the fundamental mode.

Choose C_* greater than mu max_{beta,p} beta_p+2, enlarging it for the
fixed coefficient constants if necessary, and put b_h=mu/h-C_*>0.
On every between-cut tube use the real weight exp(b_h s), where s=0 at
its inlet cut. On the entire receiving piece use the same constant weight
exp(b_h ell). It is a single continuous piecewise smooth weight, with
matching values at all six outlet cuts. Let v be weight times w_j.
Integrate the homogeneous pulled-back equation over the tubes and receiving
piece, with test weight² conjugate(w_j), retaining the exact outgoing
boundary form. Internal conormal terms cancel. The inlet flux is (10A.3).
For real identity coefficients the tube integrand becomes exactly
|grad v|²-(1+b_h²)|v|². For the complex metric its real part differs by
at most C||B||(|grad v|²+(1+b_h²)|v|²), by expansion of the two weighted
gradients. Transverse Poincare in the radius-a_p disk gives

    (1-Cc0h²)mu²/a_p²-(1+Cc0h²)(1+b_h²) >= c/h,             (10A.4)

for small h. In fact mu/a_p=mu/h-mu beta_p+O(h), so the positive
1/h margin is uniform; the complex metric loss in (10A.4) is only O(1).
The axial energy is nonnegative after the same small perturbation. The
receiving part has B=0 and, by (10A.1), contributes at least
c exp(2b_h ell)||w_j||²_{H¹(X_h^out)}. We conclude

    ||w_j||_{H¹(X_h^out)}<=C_M h^{3/2}exp(-mu/h),
                     ||B||<=c0 h².                         (10A.5)

The finite factor exp(C_*+2Mmu+O(h)) is included in C_M. No loss
exp(delta/h) remains. The construction of the receiver extension and the
fixed S_L L^4 trace estimate now give

    ||Tr_{S_L} w_j||_1<=C h³ exp(-mu/h)=C t_h.               (10A.6)

The complete Poisson formula gives, for every fixed collar K and m,

    ||w_j||_{H^m(K)}+||f_j||_{C^m(S²)}<=C_{K,m}t_h           (10A.7)

throughout this complex B ball. These estimates include the true smoothed
ends: they are in X_h^out, not removed from the form. The tube weighting
is applied only where the reference geometry is exactly cylindrical.

### 10A.3. Entrance normalization at B=0

Fix a mouth p=(i,sigma). Blow up about its inner pole with scale a_p,
using the axial coordinate increasing towards the exterior. At B=0,
the correction w_j-phi_j, extended through the material by zero and
across S_T by a fixed bounded extension followed by a cutoff, has squared
gradient norm O(h³), by (4.1). Dividing its value by h and rescaling space by h
therefore gives a uniformly bounded homogeneous D^{1,2}(R³) family;
the L^6 bound follows from the same scaled Sobolev inequality. Replacing
h by a_p changes these bounds by 1+o(1).

Every weak limit vanishes off the limiting entrance cell, because compact
subsets of its complement are eventually solid. The zero-wall energy
space on that cell is obtained by smooth compact tests: away from the
edge the domains converge smoothly, and a shrinking neighborhood of the
edge can be removed in the energy approximation of a fixed smooth test.
Equivalently, first use tests compactly inside the open limiting cell,
and the zero-extension characterization of D^{1,2} on this Lipschitz cell.
The actual rounding width divided by a_p is O(h), and the sphere graph
in these coordinates has C¹ size O(h) on each fixed compact set.
Thus it introduces no different limit domain or boundary trace.

The rescaled zero-extended phi_j tends to
(q/k)sigma delta_ij min(s,0). The rescaled homogeneous equation for w_j
has a mass coefficient O(h²). Its volume forcing from (5.4) tends to
zero locally: Z=O(h³) here and the smooth cavity functions vanish to
first order at the pole. Hence the limit is harmonic, with precisely
that linear half-space behavior and a finite-energy correction.
The unique cell problem of section 8 identifies it as

    h^{-1}w_j(inner pole+a_p z)
       -> -(q/k)sigma delta_ij Phi_in(z).                   (10A.8)

All unit factors tend to one since a_p/h->1. The uniqueness removes
subsequence dependence. On any fixed positive cylinder slice s=M,
compactness of the H¹ trace into L² and the fixed smooth-cylinder
elliptic estimates give convergence of the fundamental projection and
bounded complete H^{1/2} traces. In particular the first decaying-mode
coefficient, measured from the inner pole, divided by h tends to
-(q/k)sigma delta_ij A_in. No uniform boundary regularity at the rounded
lip has been invoked.

### 10A.4. All-mode transport to the receiving cell at B=0

On each actual exact cylinder the complete expansion has coefficients

    u_n(s)=A_{n,h}exp(-kappa_n s)
                     +C_{n,h}exp(kappa_n(s-1)),             (10A.9)

where s is axial distance from the inner pole and
kappa_n=sqrt(lambda_n/a_p²-1). Both endpoint traces are those of the
actual lift. The inlet scaled energy bounds and (10A.5) at the outlet
bound the coefficients in their energy-weighted sequence spaces.
Solving the two endpoint equations in (10A.9) shows that the reflected
part contributes o(h) at the inlet; its round-trip factor is exponential.
Thus (10A.8) determines A_{1,h}/h with the limit just stated.

For completeness the higher-mode control here is an operator estimate,
not termwise omission. Between two cuts separated by ell>1/2 the
off-diagonal cylinder block, after the natural energy trace scaling, has
multipliers kappa_n csch(kappa_n ell). Removing the first eigenspace,
its norm relative to the first exponential is bounded by a polynomial
in h^{-1} times

    exp(-(sqrt(lambda_2)-mu)(1-2Mh)/a_p),                   (10A.10)

which tends to zero. The energy weights cancel the extra kappa_n factors;
the remaining supremum over all n is bounded by the first available gap
for small h. The same estimate applies on every fixed scaled exit
slice. Thus every incoming growing mode at the exit other than the
fundamental has zero normalized limit. Reflected modes are not deleted.

Normalize the receiving field by h exp(-mu/h), and blow up the p-th
outer mouth by a_p. From (10A.5), its Dirichlet energy is bounded on the
whole receiving half-space and each fixed portion of its tube. A cutoff
in a fixed physical annulus beyond S_T, using its exact outgoing extension,
gives a global D^{1,2} bound for the needed receiver extensions; the
cutoff escapes to infinity under blow-up. The other five mouths escape
to infinity too. Their possible effects remain in the energy bound;
they cannot generate a nonzero zero-trace finite-energy harmonic
addition in the limiting half-space.

The local limit solves the harmonic exit-cell problem, including the
zero wall and its limiting disk. In the tube its only growing component,
by (10A.8)--(10A.10), is

    -(q/k)sigma delta_ij A_in exp(mu beta_p)
                                  exp(-mu s)psi_1(z').      (10A.11)

Here exp(-kappa_1)/exp(-mu/h)->exp(mu beta_p). Every other tube
component decays towards s=-infinity. Their finite energy follows from
the complete trace norm on one fixed slice and the decaying modal series.
The half-space component has finite Dirichlet energy by (10A.5).
Subtracting two candidate limits would therefore give a zero-wall
finite-energy harmonic function on the entire exit cell. Testing it
against itself by cutoffs proves it is zero. The unique limit is
[-(q/k)sigma delta_ij A_in exp(mu beta_p)] Phi_out.

The scaled spherical aperture trace converges in L² on fixed disks:
bounded ambient H¹ gives compact trace in L², the sphere is a C¹-small
graph, and its part beyond the limiting disk has vanishing area and a
uniform L^4 trace bound. This also handles the O(h)-scaled rounded rim.
Restoring physical surface measure gives

    t_h^{-1} integral_{E_{p,h}}g_{h,j}dS
        -> -(q/k³)sigma delta_ij A_in M_out exp(mu beta_p)
         = gamma sigma delta_ij exp(mu beta_p).              (10A.12)

Together with (10A.6), this proves (AP) at B=0. The proof used all six
columns and all ports simultaneously through the receiver estimate.
Uniformity in the compact beta box follows by taking an arbitrary beta
sequence, extracting its convergent subsequence, and repeating these
unique-limit arguments; the displayed weights vary continuously.

### 10A.5. Relative stability under the actual affine tuning

The collar and far-field maps in (10A.7) are Banach-valued holomorphic
functions of the six complex B entries. Cauchy's integral formula on
coordinate disks of radius c h², inside the complex ball above, gives

    ||D_B w_j||_{H^m(K)}+||D_B f_j||_{C^m}
           +||D_B Tr_{S_L}w_j||_{L¹}<=C t_h/h²,             (10A.13)

for real ||B||<=c h²/2; the constant includes the fixed six-dimensional
norm equivalence. Since the real root satisfies ||B_h||=O(h³), integrating
(10A.13) along its real segment from zero gives an O(h t_h) change in
the complete columns. This is the needed **relative** estimate. An
ordinary absolute derivative bound was insufficient; the shrinking
complex neighborhood and (10A.5) supply the extra information.

Apply (7.2) before its last algebraic upper bound, now using (10A.6) and
(10A.12). Uniformly at the actual root B_h(0),

    t_h^{-1}w_j^{phys}->H_j in every fixed full collar H^m,
    t_h^{-1}f_j->h_j^infinity in C^m(S²) and L²(S²).         (10A.14)

The full candidate H_j and gamma are those in sections 8 and 11. Further
bounded A tuning has B_h(A)-B_h(0)=O(t_h²) by (4.6), so either the
ordinary derivative bound or (10A.13) makes its relative effect tend
to zero. Therefore (10A.14) holds at the *same* geometry where
Re Z=t_h²A exactly. This completes the author proof of the full relative
source columns. No assumption of an exponentially normalized remainder
is left in this step; (10A.5), compact trace convergence and Cauchy's
formula establish it.

## 11. Actual limiting source field and the remaining outer-wall interface

Section 10A provides at B_h(0) the actual columns t_h H+errors with relative
operator errors eta_W in a whole fixed collar H^m and eta_F in C^0 intersect
L² far field, both tending to zero, uniformly in the fixed beta box.
The resulting six-kernel limit
has H_j=gamma(c_{j,+}P_{y_{j,+}}-c_{j,-}P_{y_{j,-}}),
c_{j,sigma}=exp(mu beta_{j,sigma})>0. Its full far-field Gram is G>0:
a zero combination would have zero far field, hence zero outgoing field,
and its boundary Dirac coefficients at the six distinct points must all
vanish. Its load is Bload_j(e)=4pi h_j^infinity(-e), also equal to
the corresponding signed weighted evaluations of partial_nu V_e.

Bounded real A is implemented by section 4 at cost O(t_h²), so
the additional relative column error is O(t_h). No separate closed-spectrum
constraint is imposed. With g_*=lambda_min G>0 and h small enough that
the relative errors are small compared with g_*, finite matrix inversion
of the exact (5.5)--(5.7) gives

    t_h alpha=(A-ikG)^{-1}Bload(e)+O(eta_F+t_h),
    ||U-[V_e+H(A-ikG)^{-1}Bload(e)]||_{H^m(K)}
           <= C[h^{3/2}+eta_W+eta_F+t_h].                   (11.1)

The constant depends on a fixed bound for A, the fixed beta box/profile,
g_* and the collar. All remainders have been divided by their scale
before multiplication by alpha. The errors tend to zero by section 10A;
no unknown absolute remainder is multiplied by a large alpha.

Even one imbalanced opposite pair makes the candidate even-column
operator E=Pi_ev H nonzero. With M=A-ikG, the linked original load does
satisfy

    integral ||E M^{-1}Bload(e)||² de
       =16pi² tr(E M^{-1}G M^{-*}E^*)
       >=16pi² g_* ||E||_{HS}²/||M||² >0.                  (11.2)

For this finite-rank calculation one can use the full far-field or a
centrally symmetric full collar Hilbert norm. It supplies a direction e
with squared limiting even-correction norm at least
4pi g_* ||E||_{HS}²/||M||². Choose that fixed e and a proper rotation Oe=d.
Equation (11.1) proves an order-one even full-collar correction of the
actual original unit-plane response for all small h. Only one imbalanced
opposite pair is needed. The entire correction also has a uniform upper
bound, since ||M^{-1}||<=1/(k g_*), H is bounded on the fixed collar and
Bload is bounded in C^0.

For any legal outer wall Sigma in the certified collar the candidate
residual is the entire complex function

    R_0=Tr_Sigma[V_e+H(A-ikG)^{-1}Bload(e)].

The available parameters are beta in its fixed compact real box, bounded
real symmetric A, e in S² and a complete real wall Sigma enclosing B_L
with positive separation. The coefficient gamma is fixed, G is determined
by those same columns and Bload is determined by e; none is an extra
amplitude, phase or loss control. In H^{m-1/2}(Sigma), for m>=1, the actual
residual estimate is ||Tr_Sigma U||<=||R_0|| plus a fixed trace constant
times the right side of (11.1). For a Newton or degree argument, its residual
would have to fall below that argument's proved radius and inverse-cost
margin. More explicitly, a supplied real wall-control map with a right
inverse of norm C_inv and derivative Lipschitz constant C_der would need a
controlled radius r, a residual smaller than r/(2C_inv), and C_inv C_der r<=1/2,
together with its full-range/right-inverse hypotheses. None is provided
by the six real Schur entries alone. The actual derivative has both full
complex terms

    E_{D_-}[-h_- partial_nu U] on Sigma
                  +h_+ partial_nu U on Sigma,

with real shape velocities and every own-wall piece retained. Point zeros,
averages and total radiation do not establish this complete equation.

No candidate full outer residual has been shown small in this probe.
Sub56's independent outer-wall classification is not assumed or duplicated.
The natural endpoint is the complete author source model (11.1), its
actual even correction, and this unresolved complete outer-wall equation.
It is an intermediate construction input, not an original equal-data pair,
and it does not settle the CB inverse problem.


# Complete artifact: RESULT.md

# Result of the tuned unequal-port source probe

stage11n round27. PHAROS. **AUTHOR_UNVERIFIED; zero fact_submit.**

The author argument now supplies the complete requested source model.
It constructs the actual smooth connected genus-five body, controls the
entire complementary inverse, and tunes the real outgoing Schur matrix
exactly with six real affine controls of size O(h³). At the same geometry
it derives the full relative leakage columns at
t_h=h³ exp(-mu/h), including the unequal finite weights exp(mu beta_p)
and the nonzero common full-cell coefficient
gamma=-(2mu q/k³)A_in².

The new step is P §10A. The receiving exterior's real energy is uniformly
positive on its actual outgoing solutions as its six input disks shrink.
Reflection extensions and compactness reduce a hypothetical failure to
filled-ball outgoing uniqueness. A tube weight exp((mu/h-C)s) then gives
the exponentially normalized receiving energy bound, retaining all six
couplings and the full outgoing sphere operator. Full entrance and exit
energy limits identify the aperture masses, with the higher incoming modes
controlled by an operator norm estimate using the transverse spectral gap.
The true curved smoothed junctions remain in these domains.

The initial O(h³) tuning could not be justified by an ordinary absolute
shape derivative: that error would exceed t_h. The argument instead proves
the exponential bound on an auxiliary holomorphic complex B ball of
radius c h². Cauchy's formula gives column derivatives O(t_h/h²), so the
actual real B_h=O(h³) changes the complete collar, far-field and aperture
L¹ traces by O(h t_h). Every physical body and wall velocity is real.
This closes the relative-error issue at the exact Schur root.

The resulting actual original unit-plane field converges, in every full
fixed exterior collar, to

    V_e+H(A-ikG)^{-1}Bload(e),

where H consists of the six complete filled-ball Poisson kernels in three
signed weighted pairs, G is their full positive far-field Gram, and
Bload_j(e)=4pi h_j^infinity(-e). All loads and loss cross terms remain
linked to these same columns. The complementary error is O(h^{3/2});
all resonant column errors are relative o(1) before multiplication by
the coefficients. An opposite aperture imbalance makes Pi_ev H nonzero.
The exact direction-averaged linked-source identity then selects a fixed
physical direction with an order-one even full-collar correction, bounded
above as well as below. Rotating the entire body by Oe=d preserves the
original k,d, unit plane and full FF4.

The literature audit preserves the real distinction between DGM logarithmic
widths and AFT's relative prefactor theorem. No direct extension of AFT's
weighted self-adjoint, one-tube, simple-mode result is assumed. Section
10A supplies a separate outgoing proof; its high-risk steps are identified
for review in SELF_AUDIT.md. No verifier has checked this new argument.

The construction does **not** supply a complete second zero wall. No legal
surrounding wall has yet been shown to make the entire limiting complex
trace small enough for a proved nonlinear repair. P §11 exposes the exact
parameter constraints, full wall derivative and inverse/radius margin.
Sub56's independent outer-wall test is not assumed or duplicated. There
is no original equal-data pair, no mechanism-wide exclusion and no claim
that the original CB problem is solved.

Continue this route: **uncertain** for the original counterpair, **yes**
as a source input subject to full proof review. The next decision should
combine an independent audit of §10A with sub56's complete outer-wall
viability result. Repeating algebraic tuning, log-width searches or phase
scans does not address that remaining interface. This is the natural
source-level endpoint authorized by TASK.md.


# Complete artifact: LEDGER.md

# Whole topology / loading / tuning / error / outer-root ledger

Every new mathematical entry is AUTHOR_UNVERIFIED, internal to one complete
proof attempt. There is no accepted new theorem or promoted intermediate fact.

| Item | Content obtained in the author argument | Scope / limitation |
|---|---|---|
| Actual material | Explicit mollified-min shell with six finite positive tubes; connected material, connected genus-five boundary and own fluid; P §1 | Every positive h is a legal complete body |
| Outer geometry | Complete radial Sigma_eta, gap >=7pi/(16k) | No zero trace or matched far field on this wall |
| Affine map | T_B moves every supported inner junction/tube point; identity from R+1/(2k) outward | Deformed inner tube is not treated as a circular cylinder |
| Entire cavity kernel | Exactly three l=1 modes; full spectral complement W_h | All remaining angular/radial modes retained |
| Complement inverse | Uniform in a fixed small real/complex B ball, by ambient compactness and Neumann series | Not a uniform full resonant inverse |
| Aperture residual | ||w-phi||=O(h^{3/2}), ||Z(0)||=O(h³) | No signed thin-torsion leading shift imported |
| Affine derivative | -(2k²/5)(2H+tr(H)I)+O(h^{3/2}); bounded Hessian | Six real affine controls, not aperture radii, supply surjectivity |
| Exact real root | Re Z(B_h)=M_h exactly for ||M_h||<=C0h³; B_h=O(h³) | Closed-eigenvalue=k² is not a second imposed constraint |
| Prescribed A | Re Z=t_h²A exactly; additional B change O(t_h²) | Bounded real symmetric A; no free complex Schur matrix |
| Lift forcing | -(Delta+k²)w_i=sum_j Z_ij rho_j, rho_j=J^{-1}phi_j composed T^{-1} | Lifts are volume-forced functions |
| Original load | Z alpha=b and b_j(e)=4pi f_j(-e) | No independent modal amplitude or port drive |
| Full radiation loss | -Im_H Z=kF_h^*F_h; FF4 coefficient k/(16pi²) | All cross terms and phases retained |
| Complementary total field | v-V_e=O(h^{3/2}) in ambient H¹, fixed collar H^m/Cauchy and C^m far field | This error is never multiplied by alpha |
| Exact finite-h radiation | Direction integral 48pi²/k² at Re Z=0 | Independent check, not the proof of the full near field |
| Receiving coercivity | Positive real energy on actual outgoing receiving solutions, P (10A.1) | Not positivity of the exterior form on all test functions |
| Sharp exponential upper bound | Receiver H¹ <=C h^{3/2}e^{-mu/h}, full trace L¹<=Ct_h | Tube rate mu/h-C retains polynomial prefactor; no exponential loss |
| Entrance normalization | w_j/h -> -(q/k)sigma delta_ij Phi_in | Cross columns vanish at this normalized scale |
| Infinite tube modes | Exact B=0 modal system; higher incoming modes suppressed in energy operator norm by spectral gap | Reflected modes all remain in exit cell |
| True end smoothing | Scaled curvature and rounding converge to full junction; zero-extension energy and compact trace identify limit | No uniform pointwise regularity at shrinking lip asserted |
| Full exit cell | f_out=(D0+Lambda)^{-1}(2mu psi_1), M_out=2mu A_in | Complete transverse and planar operators |
| Determined coefficient | gamma=-(2mu q/k³)A_in² !=0 | No freely chosen mouth amplitude |
| Relative actual masses | m_{(i,sigma),j}/t_h -> gamma sigma delta_ij e^{mu beta_p}, L¹<=Ct_h | Established by P §10A, not merely a proposed interface |
| Port interactions | Full receiver form, all ports and full outgoing DtN kept | No independent-mouth assumption |
| Tuning stability | Holomorphic B radius ch² and Cauchy bound Ct_h/h² give actual O(h t_h) column change | Complex controls are auxiliary only; real bodies retain geometry |
| Full exterior kernels | Exact Poisson integral; replacement error <=Ch||g||_1=O(h t_h) | Complete spherical harmonic series retained |
| Relative columns and Gram | w/t_h ->H in full collar H^m; f/t_h ->h∞ in C^m and L²; G_h/t_h² ->G>0 | Same parameter values as exact Re Z=t_h²A |
| Actual limiting source | U ->V_e+H(A-ikG)^{-1}Bload(e), error C(h^{3/2}+eta_W+eta_F+t_h) | Every resonant error is normalized first |
| Actual even response | Nonzero Pi_ev H plus linked load covariance selects a fixed physical direction; full correction bounded above/below | Lower bound depends on fixed imbalance; not uniform as it vanishes |
| Complete outer residual | Entire complex trace and real wall derivative given in P §11 | No complete near-root, right inverse or nonlinear repair margin obtained |

Geometry, full inverse/tuning/loading, relative transmission and actual even
source model are complete within the author argument. Complete outer-root
entrance remains unresolved and is not claimed. P §10 records why two direct
literature transfers were insufficient; §10A supplies an independent route.
The scalar shortcut countermodels are logical tests, not counterexamples
to this physical body.


# Complete artifact: SOURCE_SCOPE.md

# Sources, exact reading ranges and status

The assignment is the stage11n TASK.md whose SHA256 at the reading checkpoint
was 045502d0004abd1345d59aaea971ced983188aaadb0f1d00da461bffae07b345.
It authorizes this one unequal-port source probe, exact real affine tuning,
native GM evidence and a natural report; it forbids mathematical computation
and fact_submit. No private memory was used as a mathematical source or
written. One inadvertent final-audit read of the last eight entries of this
worker's own notes.jsonl is disclosed in SELF_AUDIT.md; no other worker's
private memory was accessed.

The two complete advice cards were read, including the unequal-card addition
defining the full static cells and identifying AFT. The unequal card changed
during the reading period; its updated cell paragraphs were explicitly read,
and the complete updated ending was read again. The exact used snapshots are
sources/UNEQUAL_CARD.md and sources/ODD_CARD.md. The final snapshot hashes
are respectively e1f1fee5fed6fed900673507d7b518b940bcffee73761ce7605d91b4aeca1dc8
and 16931920027875dd9ece89c84cbc14c93bd31bc2cca702681a1ff23e5792d5d8.
An earlier unequal-card reading checkpoint was
3ae8fe2e80a47254314b2cfcb330d4306830113638863ba137a1c153ba93cebb;
the later B5 bibliography addition was read before this final snapshot.
Neither advice card is a fact-graph predecessor.

## Historical physical successes preserved

From the existing local public source copies in
../C_RESONANT_POCKET_ORIGINAL_SOURCE/sources/:

| Source | Actually read this round | Exact use |
|---|---|---|
| C049_S2.md | Complete A--D statement | Actual same-unit-plane excitation and exterior far-field correction are historical successes; its separated material is not imported as CB |
| C049_VERIFICATION_RESULT.md | Complete report | Original A--D acceptance scope; no new Pharos acceptance inferred |
| C050_S2.md | Complete A--E statement | Full three-mode kernel, six real controls, actual linked loading and phases; its target-wall obstruction retains its original scope |
| C050_P2.md | Main source/tuning proof §§1--8; the 145--174 range and full outgoing foundation through its far-field/Rellich paragraph at lines 174--208 | Exact source, derivative, full inverse and outgoing framework reconstructed in the new P; no numerical script executed |
| C050_VERIFICATION_RESULT.md | Complete report | Original A--E correct/zero-gap scope, not certification of this new aperture family |

The current derivation does not cite an old verdict as proof. It reproduces
the used mechanisms on the new actual spaces. C049/C050's physical loading
and C050's two-phase success are not withdrawn. This probe does not re-prove
their endpoint exclusions and does not substitute the old fixed-cavity task
for the currently allowed outgoing tuning.

## Primary literature actually read

The project's do-not-cite/superseded section in expert_guidance/GUIDANCE.md
was checked. Exact already-extracted texts in literature/papers were used;
no repeated PDF extraction or numerical work was performed. Public arXiv
abstract/history pages confirmed these versions. Native theorem searches
were run first for relative tube transmission and the AFT result; returned
unrelated statements were not used. The searches do not prove absence of
other literature.

| Primary source | Read ranges in saved text | Applicability and limit |
|---|---|---|
| Duyckaerts--Grigis--Martinez, *Resonance widths for general Helmholtz Resonators with straight neck*, arXiv:1504.05425v1, Duke Math. J. 165 (2016) | 45--230 and 609--727: complete setup/Theorem 2.2, Remarks 2.3--2.4, normalization/flux and §6 proof completion | Single-neck simple ground-mode logarithmic width; complete transverse-mode proof gives exponential scale, not current relative coefficients |
| Duyckaerts--Grigis--Martinez, *Excited resonance widths for Helmholtz resonators with straight neck*, arXiv:1709.00894v1 (2017) | 1--382: §§1--4 including assumptions, Theorem 2.1, reduction and separated-resolvent comparison | Simple excited eigenvalue, junction away from interior nodal-set closure; no three-moment outgoing-lift relative theorem |
| Abatangelo--Ognibene, *Sharp behavior of Dirichlet--Laplacian eigenvalues for a class of singularly perturbed problems*, arXiv:2301.11729v2 (2023 revision) | 1--462; 1030--1127; 1280--1345: setup, Theorems 1.3/1.6, Corollaries 1.7/1.8, Theorem 2.8 blow-up and Lemma 3.4 proof | Multiple bounded-domain spectral shifts and flat sealed-tube torsion; no outgoing six-mouth prefactor. Only method comparison, not a black-box proof premise |
| Abatangelo--Felli--Terracini, *Singularity of eigenfunctions at the junction of shrinking tubes, Part II*, arXiv:1302.2865v1 (2013) | 1--556 and 923--2005: complete assumptions and Theorem 1.3, cells and entrance coefficient comparison; complete §3 including normalized tube, exit and outer transfer through theorem proof | Genuine relative epsilon^N exp(-mu/epsilon) full-field asymptotic for its real weighted self-adjoint simple-mode problem. P §10 identifies why direct import does not apply; §10A supplies an independent outgoing receiving-energy, full-cell and holomorphic-tuning argument |

The AFT text in the project is literature/papers/1302.2865.txt; its title
page identifies v1. Its half-space weight p is part of a different spectral
problem, not the original incident plane. No claim that it applies with
weight 1 on the radiating exterior is made. Part I's full proofs were not
read this round; Part II's explicit dependence on them in Lemma 3.1 and
Propositions 3.4--3.6 is retained. No unsupported direct import is made.

Public primary identifiers: https://arxiv.org/abs/1504.05425v1,
https://arxiv.org/abs/1709.00894v1,
https://arxiv.org/abs/2301.11729v2,
https://arxiv.org/abs/1302.2865v1.

## Recall and correctness boundary

Targeted gm_search recalled n25 6d7c28e1731d4664, n26 7999a53af4496fe1
and current main direction cf7aed5542091e12. These are awareness only.
Targeted fact_search queries for C050/Schur and the six-passage cavity
returned no directly usable fact for this new tuning/relative-transfer
claim. A verification-only recall found other accepted spectral/source
results, not a verification of these columns. No new proof builds on a GM
claim or on an unrelated search hit. The entire new author calculation is
internal; there are no new fact ids or verifier claims.

The mathematical procedure used query-memory, search-math-results,
direct-proving and construct-counterexamples. The task's explicit zero-gate
and no-private-memory scope overrides their default promotion/logging
suggestions. Findings are preserved in this result directory, native GM
and the mandatory report. Logical shortcut tests in P §10 are expressly
not physical counterexamples.


# Complete artifact: SELF_AUDIT.md

# Self audit of the complete author probe

Status: AUTHOR_UNVERIFIED. This audit is not a verifier verdict.

- The original k,d, coefficient-one incident plane and complete complex
  FF4 are retained. A fixed e is selected by the linked load, then the
  entire actual body is rotated by Oe=d. Alpha is never freely assigned.
- Every finite positive tube, true junction, own wall and fluid branch is
  present. The whole material and its genus-five boundary are connected.
  The geometric outer radial wall has a proved fixed positive gap.
- The topology proof distinguishes the negative-axis cutoff from the
  positive-axis transition. Its transverse-distance bound is used only
  in the latter range; a negative-axis inequality in the draft was repaired.
- T_B moves the cavity and supported tube portions together. The full
  complement inverse, derivative and bounded Hessian precede the exact
  real contraction. No closed-spectrum condition is imposed.
- W_h removes all and only the three cavity moments. Full complementary
  modes, the outgoing sphere operator and every Gram cross term remain.
  Positive radiation width at the root follows from actual uniqueness.
- Each lift's volume forcing is explicit. The complementary plane field,
  total field and outgoing forced lifts are distinct objects.
- Ordinary f means exp(ikr)f/r; FF4=4pi f, b=4pi f(-e). The exact direction
  integral is 48pi²/k², with mean 12pi/k². The limiting Gram is real by the
  exact full radiation identity and relative convergence.
- The algebraic trace estimate is h^{3/2}, not h². Its h³ Schur consequence
  is an upper bound. It is not used alone at an exponential scale.
- The crucial receiving coercivity is asserted only on actual homogeneous
  outgoing solutions with arbitrary inlet data. Extension reflection uses
  transverse Poincare to control the shrinking cutoff. The limiting field
  has zero S_L trace and is zero by full outgoing uniqueness; compact mass
  and sphere-operator terms then leave a positive energy contradiction.
- The exponential weight uses mu/h-C, with C larger than every fixed
  aperture-action offset. Its transverse margin has order 1/h. Complex
  metric errors on ||B||<=ch² cost O(1), so the estimate retains the exact
  leading exponential and polynomial normalization.
- The receiver is B-independent and contains the actual smoothed outer
  junctions. Cut-to-cut cancellation keeps all port interactions. There
  is no positive-energy assumption on the entire resonant domain.
- Entrance and exit blow-ups use homogeneous energy and L6 bounds.
  Extension across S_T is followed by a cutoff, not falsely declared
  zero extension through a nonzero outer trace. Scaled zero extensions
  enforce the actual zero wall on the limiting Lipschitz cells.
- The first-mode coefficient is identified by entrance convergence and
  exact B=0 transport. Higher incoming modes are controlled as an infinite
  operator by the transverse gap; every reflected mode is kept. Receiving
  energy supplies the full exit normalization, not just a logarithmic width.
- The cell constant includes the exit factor 2mu. Compact trace convergence
  on the scaled spherical mouth identifies its mass; the rounded rim has
  vanishing area with bounded L4 trace. The six other-field interactions
  remain bounded in the receiving energy and escape to infinity in the
  individual cell limit, where finite-energy uniqueness removes them.
- Cauchy's estimate applies to Banach-valued collar, far-field and L1
  aperture-trace maps on a holomorphic complex ball. The physical real
  tuning lies inside that ball and changes them by O(h t_h). No geometric
  action comparison is substituted for this operator estimate.
- The exact Poisson formula includes all angular harmonics and upgrades
  the relative aperture result to full collar H^m and C^m/L² far fields.
  C0 convergence is used for pointwise plane loading. No o(1)||alpha||
  error is treated as small.
- The even lower bound comes from the actual linked-source covariance,
  not arbitrary complex coefficients. It depends on a fixed imbalance.
  The full correction also has a uniform upper bound on each fixed collar.
- The AFT relative theorem is credited accurately and its different
  hypotheses expanded. It motivates the structure, but no unproved
  outgoing extension of that theorem is an input to §10A.
- No full complex outer residual is certified small. The complete wall
  derivative and a repair margin are stated, with its missing inverse/root
  hypotheses explicit. No original pair or CB uniqueness/counterexample
  theorem is claimed.
- No mathematical computation, parameter scan, fact_submit, new actor,
  Goal, model/account change, root/truth edit, other-project/C158 access
  or external publication occurred. No sub-agent was created.
- Operational deviation: one inadvertent read of the last eight entries
  of this worker's own local_memory/notes.jsonl occurred during the final
  audit, despite TASK.md's no-private-memory instruction. No private
  memory was written, no other worker's private files were accessed, and
  those entries supply no mathematical premise of this proof.
- Native full GM evidence/readback and the mandatory natural round report
  are preserved separately.

The mathematical review priorities are P §§10A.1--10A.5: receiving-solution
coercivity, the exact exponential upper bound, full exit normalization and
holomorphic stability at the actual root. They are substantive unreviewed
arguments, not verified facts. No specific unresolved source estimate is
left as an assumption in this author proof. The outer-root problem remains
unresolved, independently of the proof's eventual verification outcome.
