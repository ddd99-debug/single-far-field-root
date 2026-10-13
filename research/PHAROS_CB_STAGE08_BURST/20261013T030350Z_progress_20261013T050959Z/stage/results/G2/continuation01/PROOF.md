# G2 continuation01 — full tensor and pressure-moment relaxation

AUTHOR CANDIDATE / UNVERIFIED. Same Stage08, original time cutoff cancelled
by the direct human relay. No native submission or descendant. The original
fixed coefficient-one incident plane, complete original walls, connected own
exteriors, hidden fluid and every resonant kernel are retained.

## First formula and precise relaxation variables

On each original wall independently put w=|q|^2, delta=d.nu,
j=Im(conjugate(q) grad_Gamma q), and

    j0=j-k(d-delta nu)w,
    M=int_Gamma w, Q=int_Gamma nu w,
    N=int_Gamma nu tensor nu w,
    P3=int_Gamma delta nu tensor nu w.

The full measured derivative tensor and original optical first moment give

    R=k^3/(16pi^2) int_S2 (d-omega) tensor (d-omega)|F|^2,
    Q=-k^2/(8pi^2) int_S2 (d-omega)|F|^2,
    H:=int_Gamma sym(nu tensor j0)=R+k P3.                 (G2c.1)

Here sym(a tensor b)=(a tensor b+b tensor a)/2. Tangency is retained
pointwise: nu.j0=0. In particular

    tr H=0, tr R=k Fwd, tr P3=d.Q=-Fwd,
    d.H.d=E_D+k int_Gamma delta^3 w.                     (G2c.2)

The continuation will solve the explicitly stated moment relaxation;
its relaxed normals and currents are never asserted to be physical wall
sources. Equal far fields fix R and Q, not N, P3, q, or j0. The complete
forced-source Green consumer is retained below, after the matrix proof.

Source entrance: accepted edce6d1507222d53, statement parts1–3 and proof
Sections0 and2; arbitrary constant derivative polarization is reconstructed
in the original G2 proof equations11–18. A2 continuation01 Section6 and
C2 continuation01 equations41–44 were read as UNVERIFIED exposed advice.

## 1. Scope, reconstruction, and what is being minimized

Write gamma=k/(16pi^2), f=Fwd>0, e=E_D/k, so 0<e<f. All normals below
point from material into its own fluid. Every physical identity is first
applied separately on each COMPLETE original wall. In particular no step
identifies the fields on a bounded hidden common-fluid component.

For any constant real or complex vector z, the actual outgoing derivative

    v_z=ik(d.z)U-z.grad U

has wall traces -z.nu q and
ik(d.z)q-z_T.grad_Gamma q+(div_Gamma nu)(z.nu)q, and far field
ik[z.(d-omega)]F. These follow by differentiating the actual solution;
the coefficient-one plane cancels identically. The accepted edce part1
Green pairing, applied to two such derivatives, then gives

    int sym(nu tensor j)=R+k sym(d tensor Q)=:C.             (G2c.3)

For clarity, the real amplitude-derivative terms in that pairing integrate
to zero: div_Gamma[(z.nu)w_T-(w.nu)z_T]=0 for constant real z,w,
by symmetry of the shape operator. Curvature terms cancel pointwise.
Polarization therefore retains all six symmetric entries; complex z,w
add no unmeasured antisymmetric entry. Pairing v_z with the original U
gives Q as in (G2c.1), since its forward coefficient is zero for the
explicit incident-cancellation reason. Substitution of
j0=j-k(d-delta nu)w into (G2c.3) proves (G2c.1).

The matrix R is positive definite. Indeed nonzero continuous physical F
is nonzero on an open angular patch, and no nonzero real linear form
z.(d-omega) vanishes on that patch. Nonzero F and its regularity are within
the accepted source/uniqueness scope. Also tr R=kf and d.R.d=E_D.

Define the pressure measure mu on S^2 by pushing forward w dS under the
Gauss map nu. Its mass is M, first moment is Q, second moment is N, and
the indicated third moment is P3. A relaxed current is a measurable
tangent vector u(n), n.u=0, with finite energy int|u|^2 dmu. The original
current j0/w is allowed to depend on the wall point, not just its normal;
conditional averaging at a fixed normal only lowers its energy. The
relaxation therefore keeps the exact necessary tensor constraint

    int sym(n tensor u) dmu=H=R+kP3,                       (G2c.4)

while allowing more currents than a physical phase gradient.
At zeros of q put j0/w=0 for purposes of the weighted integral. No cost is
lost there: |j0|^2/w <= 2|grad_Gamma q|^2+2k^2|q|^2 off the zero set,
so the complete weighted energy is finite. Define

    J0=int_Gamma |j0|,  E0=int_{q!=0} |j0|^2/|q|^2.

The full relaxed problem relevant when the physical source mass has not
been bounded is: minimize E0 (or J0) over ALL finite positive normal
measures, with measured Q and R, and tangent currents satisfying (G2c.4).
Section6 gives an explicit minimizer and proves the exact minimum is zero.
This includes every polarization, the whole optical first vector and all
true cubic moment restrictions. It is not a claim to classify all physical
sources, nor a formula for every externally prescribed smaller mass M.
For a fixed pressure measure, Section4 solves the current minimization
exactly. Sections2–3 give matrix/eigenvalue bounds at fixed pressure moments.

## 2. A full tensor cubic envelope and its equality sets

For a unit normal n put delta=d.n and

    K_d(n)=4delta n n^T-d n^T-n d^T-delta I.

If |delta|<1, set s=sqrt(1-delta^2), v=(d-delta n)/s. In the orthonormal
basis n,v,n cross v this is

              [[delta,-s,0],[-s,-delta,0],[0,0,-delta]].

Its eigenvalues are 1,-1,-delta. The endpoint cases follow directly or by
continuity. Thus -I<=K_d(n)<=I in Loewner order. Integration gives the
ENTIRE matrix inequality

    -M I <= 4P3-d Q^T-Q d^T-(d.Q)I <= M I.               (G2c.5)

Put B=(dQ^T+Qd^T-f I)/4, T=R+kB, a=kM/4. Equivalently

    B-(M/4)I <= P3 <= B+(M/4)I,
    T-aI <= H <= T+aI,       tr T=-kf/4.                 (G2c.6)

Consequently, for eigenvalues in decreasing order,

    lambda_i(T)-a <= lambda_i(H) <= lambda_i(T)+a,
    ||H||op >= (||T||op-a)_+.                           (G2c.7)

This is a simultaneous tensor statement; applying independent scalar
bounds to coordinate entries would miss its off-diagonal restrictions.

The equality restrictions are explicit. For a unit vector b, equality
in the upper quadratic form of (G2c.5) holds if and only if mu is
concentrated where

    V_b(n):=[4(b.n)^2-1]n-2(b.n)b=d.                    (G2c.8)

For the lower form replace d by -d. To see this, direct expansion gives
|V_b(n)|=1 and b.K_d(n).b=d.V_b(n). Equality of the integral of a
nonnegative continuous deficit is exactly its almost-everywhere vanishing.
If b is not parallel to d, these are three normals in span(b,d). In a
frame with d=cos(phi)b+sin(phi)c, they have the angles
(phi+2pi l)/3, l=0,1,2, relative to b, since V_b triples this angle.
Their normalized weights must also have barycenter Q/M. Thus equality
requires Q/M to lie in this specific planar equilateral triangle.
For b=d, upper equality allows delta=-1/2 or 1; lower equality allows
delta=-1 or 1/2. The latter sets include latitude circles, as expected.
These are measure equality restrictions, not physical realizations and
not a repetition of a compact-wall height-extremum strictness argument.

Taking b=d recovers A2's COMPLETE scalar envelope

    -(M+3f)/4 <= m3:=d.P3.d <= (M-3f)/4.                 (G2c.9)

Its stronger backward-pressure branch must also be kept. For f<=M and
f>=M/2, put c=-f/M. The polynomial
(x-c)^2(x+2c)=x^3-3c^2x+2c^3 is nonpositive on [-1,1]. Hence

    m3<=U3(M):=(M-3f)/4,       M>=2f,
                -f^3/M^2,    f<=M<=2f.                 (G2c.10)

The lower polynomial is (x+1)(x-1/2)^2>=0; the upper linear polynomial
is (x-1)(x+1/2)^2<=0. This rederives the exact A2 constants without using
its draft as a fact. Upper nonlinear equality for f/M>1/2 requires
delta=-f/M almost everywhere. At f/M=1/2 the first moment removes any
positive mass at the other polynomial root. Lower and upper linear
equalities have precisely the supports stated after (G2c.8).

All these constraints concern nonnegative measures with their ACTUAL
mass M. Neither M nor P3 is obtained from equal far tensors alone.

## 3. Matrix Schur bounds, with all first-moment components retained

The following two matrices are positive semidefinite, directly as Gram
integrals of sqrt(1+/-delta)(1,n):

    L_+=[[M-f, (Q+Nd)^T],[Q+Nd, N+P3]]>=0,
    L_-=[[M+f, (Q-Nd)^T],[Q-Nd, N-P3]]>=0.              (G2c.11)

Also tr N=M and N>=QQ^T/M. In any feasible measured relaxation here M>f.
Indeed M=f forces delta=-1 and n=-d almost everywhere. Then H's
restriction to d-perp is zero by tangency in (G2c.4), whereas R+kP3 has
strictly positive restriction R there, a contradiction. More generally
M=|Q| concentrates all normals at Q/|Q| and gives the same contradiction
on its orthogonal plane. Thus M>|Q|>=f for a feasible pressure/current pair.

Ordinary scalar-pivot Schur complementation in (G2c.11) now gives

    L_N:=-N+(Q+Nd)(Q+Nd)^T/(M-f) <= P3,
    P3 <= U_N:=N-(Q-Nd)(Q-Nd)^T/(M+f).                 (G2c.12)

No component of Q has been replaced by its axial projection. These
bounds also show explicitly why the first moment is more than tr P3.
For any feasible N the complete matrix-current cost obeys

    r_H:=||H||op >= max(0, lambda_max(R+kL_N),
                              -lambda_min(R+kU_N)),    (G2c.13)

together with (G2c.7) and

    r_H >= [-E_D-k U3(M)]_+.                            (G2c.14)

The latter uses d.H.d=E_D+km3. The scalar lower endpoint is always
negative in this physical range, since E_D<kf and M>=f; it has not
been discarded from the pressure constraints.

One useful EXACT elimination within (G2c.12) is the following. For fixed
M,Q,N let D0=U_N-L_N and tau=-f-tr L_N. There exists P3 satisfying
the Schur interval and tr P3=-f if and only if

    D0>=0,             0<=tau<=tr D0.                  (G2c.15)

Proof: write P3=L_N+X, 0<=X<=D0, tr X=tau. Necessity is immediate;
X=tau D0/tr D0 proves sufficiency when tr D0>0, and the zero case is
literal. To retain the scalar cubic envelope EXACTLY in this interval
relaxation, define Phi_D(t)=max{d.X.d: 0<=X<=D, tr X=t}.
The entire attainable range for m3 is

 [d.L_N.d+d.D0.d-Phi_D0(tr D0-tau),
                     d.L_N.d+Phi_D0(tau)].             (G2c.16)

Intersect it with [-(M+3f)/4,U3(M)]. Nonempty intersection is necessary
and sufficient for the Schur interval, its trace and the A2 scalar
constraints jointly. This is an explicitly solved matrix relaxation,
not a sufficient characterization of a normal measure. In particular
(G2c.5) remains an additional necessary tensor envelope.

For completeness, Phi has the following analytical evaluation; no matrix
optimization is left in its definition. Diagonalize D on its positive
eigenspace, with eigenvalues l_i>0 and a_i=|d.e_i|^2. Put

    eta=sum a_i, s=sum a_i l_i,
    t0=eta/(sum a_i/l_i), t1=(sum a_i l_i^2)/s.

If eta=0, Phi is zero. Otherwise Phi_D(t)=eta t for 0<=t<=t0 and
Phi_D(t)=s for t1<=t<=tr D. In the intervening interval the unique
z>0 (unless the two thresholds coincide) is determined by

    t=[sum a_i l_i^2/(l_i+z)^2]/[sum a_i l_i/(l_i+z)^2],
    Phi_D(t)=[sum a_i l_i/(l_i+z)]^2 /
                                  [sum a_i l_i/(l_i+z)^2]. (G2c.17)

This is a monotone scalar secular equation. Its monotonicity follows by
viewing the first ratio as the mean of l_i with weights a_i l_i/(l_i+z)^2:
as z increases the relative weight of every larger eigenvalue increases.
It is strict unless all active eigenvalues coincide.

Here is a proof of optimality, including singular D. Set v=D^(1/2)d and
X=D^(1/2)Y D^(1/2), 0<=Y<=I on ran D. For lambda>=0,

    d.X.d-lambda tr X=tr[Y(vv^T-lambda D)]
                          <=tr(vv^T-lambda D)_+.

At small t, X=t d_R d_R^T/eta, d_R the projection of d to ran D,
attains eta t and is <=D exactly up to t0. At large t the rank-one
X0=(Dd)(Dd)^T/s attains s with trace t1; filling a proportional part
of D-X0 attains every larger trace. At intermediate t, take the positive
eigenvector proportional to (D+zI)^(-1)v, let Y be its rank-one
projection, and set lambda=v^T(D+zI)^(-1)v. The matrix
vv^T-lambda D has that one positive eigendirection and all other
eigenvalues nonpositive, so equality holds in the displayed upper bound.
Its trace and objective are (G2c.17). The minimum at fixed trace follows
by replacing X with D-X; convex interpolation fills every value in
(G2c.16). All endpoint and repeated-eigenvalue cases are thus covered.

## 4. Exact solution of the full tangent-current quadratic relaxation

Fix the ENTIRE positive pressure measure mu, not merely N. On the
five-dimensional space Sym_0 of real symmetric trace-free matrices define

    L_mu(B)=int sym[n tensor (I-nn^T)Bn] dmu
            =(NB+BN)/2-int(n.B.n)nn^T dmu.             (G2c.18)

The displayed operator maps into Sym_0 and is self-adjoint. Moreover

    B:L_mu(B)=int |(I-nn^T)Bn|^2 dmu>=0,
    ker L_mu={B in Sym_0: (I-nn^T)Bn=0 mu-a.e.}.       (G2c.19)

Let L_mu^dagger denote its ordinary finite-dimensional pseudoinverse.
There is a tangent L2 current satisfying (G2c.4) if and only if H is
orthogonal to this kernel. When it exists, the exact least energy is

    E_min(mu,H)=H:L_mu^dagger H,
    u_min(n)=(I-nn^T)(L_mu^dagger H)n.                 (G2c.20)

In an orthonormal eigenbasis B_alpha of Sym_0, this reads
sum_{lambda_alpha>0}|H:B_alpha|^2/lambda_alpha, with zero components
required along every zero eigenvalue. This is a complete analytical
five-by-five solution retaining all polarizations and pointwise tangency.
It requires the pressure fourth moment through (G2c.18); N alone does
not contain that information.

Proof: for any tangent u with moment H and every B in Sym_0,

    int |u-(I-nn^T)Bn|^2 dmu
      =int |u|^2 dmu-2B:H+B:L_mu B.                    (G2c.21)

If B is in the kernel then B:H=0. Conversely when H is orthogonal to
the kernel choose B=L_mu^dagger H; its displayed u has the required
moment and attains (G2c.20). Equation (G2c.21) also proves that equality
for a physical source requires its pointwise u to equal this field
mu-almost everywhere; merely equality of tensor entries is insufficient.

A cheaper explicit Schur/Sylvester bound drops pointwise tangency only
inside the minimization. For positive definite N with eigenvalues n_i,

    E0 >= 2 sum_{i,j} |H_ij|^2/(n_i+n_j).               (G2c.22)

Indeed put K=int n u^T dmu and J=int u u^T dmu. The full block Gram
[[N,K],[K^T,J]] is positive, so tr J>=tr(K^T N^-1 K). Among all K with
sym K=H its minimizer is K=NB, where (NB+BN)/2=H and
B_ij=2H_ij/(n_i+n_j). The exact minimum is B:H, namely (G2c.22).
This can also be read directly from completing int|u-Bn|^2.
Equality for a TANGENT source additionally forces n.B.n=0 mu-a.e.
as well as u=Bn. If N is singular, use the same formula on positive
eigenspaces, require H_ij=0 when n_i+n_j=0, and require the block range
condition; the elementary completion or (G2c.20) avoids any inverse
claim in a zero direction.

The optical mean does not disappear in this calculation. The augmented
Gram of (1,n,u) has top-left block [[M,Q^T],[Q,N]]; because int u is
unmeasured it can be eliminated. The minimizer above has int u=BQ and
therefore attains the same enlarged Gram constraints. It would be false
to prescribe int u=0 without an additional actual-source identity.

## 5. Norm bounds and equality restrictions; the tensor envelope optimum

Since n.u=0, sym(n tensor u) has eigenvalues |u|/2,-|u|/2,0. Thus

    J0>=||H||_*=2||H||op=2r_H,
    E0>=J0^2/M>=4r_H^2/M.                              (G2c.23)

The identity ||H||_*=2||H||op uses trace H=0 in THREE dimensions;
it is not an assertion in arbitrary dimension. One direct proof of the
first inequality takes a unit eigenvector b for a sign-isolated extremal
eigenvalue of H. Then 2r_H is a signed integral of
2(b.n)(b_T.u), whose absolute value is <=|u| because
2|b.n|sqrt(1-(b.n)^2)<=1.

For H!=0, equality in J0>=2r_H requires, wherever u!=0,
|b.n|=1/sqrt(2), with u in the precise tangent direction giving the
required sign of (b.n)(b_T.u). Equality in E0>=J0^2/M also requires
|u| to be constant mu-almost everywhere. For example it cannot hold
if a positive portion of the pressure has zero u while another portion
has nonzero u. These restrictions are independent of any new compact
wall strictness proof. At H=0 both minima are attained by u=0.

Combining (G2c.7),(G2c.13),(G2c.14) with (G2c.23) gives explicit paid
lower costs in measured R,Q and the actual pressure moments M,N. The
costs have the same sign on two equal-data walls; M,N,P3 are their OWN
moments and are not identified.

For perspective, the tensor-envelope-only finite relaxation is also
solvable exactly. Among trace-free symmetric H satisfying T-aI<=H<=T+aI,
with M>=f, the minimum of ||H||op is

    r_*=(||T||op-a)_+.                                (G2c.24)

To prove sufficiency, diagonalize T with t1>=t2>=t3 and put
l_i=max(t_i-a,-r_*), u_i=min(t_i+a,r_*). The intervals are nonempty.
Writing tr T=-b, 0<b<=a, one has sum l_i<=0<=sum u_i. For example,
sum max(t_i-a,-r_*) is the maximum over subsets S of
sum_{i in S}(t_i-a)-(3-|S|)r_*; the cases |S|=0,1 follow directly,
|S|=2 uses t1+t2=-b-t3 and r_*>=-t3-a, and |S|=3 uses tr T-3a<0.
For the upper sum the corresponding two-element case uses
-(t2+t3+2a)=t1+b-2a<=t1-a<=r_*. The other cases are immediate.
Choose h_i=l_i+c(u_i-l_i), with
c=-sum l_i/sum(u_i-l_i) when the denominator is nonzero, and the
unique entries otherwise. Then sum h_i=0, |h_i|<=r_* and
|h_i-t_i|<=a. The diagonal H attains (G2c.24).

This last optimum belongs to the explicitly stated envelope relaxation;
it does not by itself impose the extra scalar branch (G2c.10), the
Schur constraints, or representability by a normal measure. The exact
full-measure construction in the next section satisfies ALL of them.

## 6. Exact zero-cost solution of the complete measured-moment relaxation

This is the decisive new joint inference. Let I(omega)=|F(omega)|^2 and,
away from the single point omega=d, put

    l(omega)=|omega-d|,
    n(omega)=(omega-d)/l(omega),
    delta(omega)=d.n(omega)=-l(omega)/2.

Define a positive measure on the normal sphere by the pushforward

    dmu_* = n_# [2gamma k l(omega) I(omega)domega].       (G2c.25)

The value of n at omega=d is immaterial, since its weight is zero.
All integrals are finite. Direct substitution gives, simultaneously,

    int n dmu_*=2gamma k int(omega-d)I=Q,
    int delta nn^T dmu_*
          =-gamma k int(omega-d)(omega-d)^T I=-R/k,
    M_*=int dmu_*=2gamma k int |omega-d| I.              (G2c.26)

Choose the demodulated tangent current u_*=0. Then H=R+kP3=0 exactly,
so every matrix polarization (G2c.4) and pointwise n.u=0 holds. In
undemodulated variables the current is k(I-nn^T)d dmu_*, whose
symmetric moment is precisely C in (G2c.3). In particular this does
NOT set the already measured undemodulated current cost to zero.

Because the construction is an actual positive MEASURE on S^2, it
satisfies the full tensor envelope, both Schur matrices, every scalar
cubic envelope, all their compatibility conditions, and every pressure
fourth-moment requirement. In particular

    m3=-E_D/k=-e,          E_min=J_min=0.                (G2c.27)

Nonnegativity of the cost and this explicit attainment solve the full
measured-moment relaxation with unbounded/unprescribed source mass.
No physical density, embedded wall, solution, or obstacle is constructed.
It would be invalid to apply a physical theorem to mu_*.

For any prescribed M>=M_* add an arbitrary even positive normal measure
of mass M-M_*. Its first and contracted cubic moments vanish, so (G2c.26)
and zero demodulated cost persist. Taking that even measure with full
support shows that merely requiring every normal direction in the
pressure support would not repair the moment argument. This remains
only an abstract normal measure, with no material-side field extension.

The mass scale is explicit and finite:

    |Q|<=M_*,     f<M_*<=2sqrt(k f Im F(d)).              (G2c.28)

The strict inequality f<M_* follows from l^2<2l away from l=0,2 and
nonzero I on an open patch. The upper bound is Cauchy--Schwarz, using
int l^2 I=f/(gamma k) and gamma int I=Im F(d). No bound in (G2c.28)
is asserted for the actual M_j in the direction needed for exclusion.

There are useful NECESSARY mass thresholds if one tries to force H=0.
The full tensor envelope requires

    M>=4||T||op/k.                                    (G2c.29)

The sharp scalar envelopes additionally require

    M>=M_scalar:= f^(3/2)/sqrt(e),  e>=f/4,
                      3f-4e,       0<e<=f/4.          (G2c.30)

To derive this, insert m3=-e into (G2c.10). The lower scalar endpoint
adds only M>=4e-3f<=f. In the branch M<=2f, one needs
M>=f^(3/2)/sqrt(e); it reaches 2f at e=f/4. In the other branch one
needs M>=3f-4e. These are sharp scalar-relaxation thresholds, not a
claim that the tensor threshold and scalar threshold together suffice
for a normal measure. The explicit mu_* proves consistency at its
own mass and above. Nothing here solves a stronger fixed-mass problem
for every M<M_* or silently assumes that such a mass is available.

## 7. The missing physical correlation and the complete Green consumer

The relaxation has removed position and the relative complex phase at
different wall points. These are concrete missing data, not an unnamed
regularity condition. Put a_j(y)=conjugate(p(y))q_j(y). The accepted
complete own-exterior source relations impose, for the ACTUAL densities,

    F(omega)=-int_Gamma_j exp(ik(d-omega).y)a_j(y)dS_y,
    int_Gamma_j Phi_k(x-y)p(y)a_j(y)dS_y=p(x), x in D_j,
    U_j(x)=p(x)-int_Gamma_j Phi_k(x-y)p(y)a_j(y)dS_y, x in G_j.
                                                               (G2c.31)

The material identity is the accepted layer representation, NOT an
extension of U into material. Its layer trace may have every real
frequency resonant kernel; none is inverted. In particular the original
plane moment is int a_j=-F(d), including its nonzero imaginary part.
Equation (G2c.31) is sensitive to a_j(y)conjugate(a_j(z)) at distinct
positions; mu_* records no positions and cannot satisfy or violate it.
Nor does the relaxation impose that j0/|q|^2 is the local phase
gradient of a_j, with its exact differential and periods away from zeros.

More explicitly, the actual two-point correlation
Z_j(y,z)=a_j(y)conjugate(a_j(z)) has the rank-one consistency

    Z_j(y,z)Z_j(z,t)=|a_j(z)|^2 Z_j(y,t),
    Im grad_z Z_j(y,z)|_(z=y)=-j0_j(y).                (G2c.31a)

Its full source transform is F(omega)conjugate(F(eta)), involving two
independent test directions but only the SAME known outgoing field:

 int_Gamma_j^2 exp(ik(d-omega).y-ik(d-eta).z)Z_j(y,z)
                       =F(omega)conjugate(F(eta)).      (G2c.31b)

This is an identity about mathematical tests, not extra incidences.
The tensor identities use only particular integrals of the diagonal
omega=eta of (G2c.31b), and only the indicated diagonal source jet of
Z. The complete signed kernel in (G2c.34) pairs the actual Z away from
that diagonal and retains a term linear in a. Thus the precise missing
correlation is its joint position/phase dependence satisfying (G2c.31),
not additional algebraic polarization of the same measured tensor.

The full forced consumer from the original G2 body is preserved here.
Let W_j equal U_j in its own G_j and zero in D_j, t_j=W_j-p, and
mu_j=q_j delta_Gamma_j as a spatial distribution (distinct from the
normal pressure measure in Sections1–6). For complex characteristic
zeta.zeta=eta.eta=k^2, put A=exp(i(zeta-conjugate(eta)).x). Then

    L(exp(i zeta.x)t_j)
       =exp(i zeta.x)mu_j
             +exp(i zeta.x)[2i zeta.grad t_j-k^2t_j],   (G2c.32)

where L=Delta+k^2. The bracket in D_j is
(2k zeta.d+k^2)p, not zero. On every ball B_R enclosing the walls,
the COMPLETE skew Green identity is

 int_S_R A[conjugate(s_j)partial_r s_j-s_j partial_r conjugate(s_j)
                    +i(zeta+conjugate(eta)).n |s_j|^2]
 =int_Gamma_j A[p conjugate(q_j)-conjugate(p)q_j]
  +2i int_B_R A[zeta.(conjugate(t_j)grad t_j)
                       +conjugate(eta).(t_j grad conjugate(t_j))].
                                                               (G2c.33)

Product differentiation proves (G2c.32); subtracting its two conjugate
Green products gives (G2c.33). The wall trace t_j=-p fixes the wall
sign. The material piece of the last integral is
-2k[(zeta-conjugate(eta)).d]int_Dj A. These products are not outgoing;
the outer sphere is kept at finite R. Equal far fields cancel the full
outer flux between j=1 and2 because the fields coincide near S_R.
They do NOT cancel the separate hidden-fluid volume currents or identify
q_1 with q_2. Every original wall and every actual fluid component remain.

For the already accepted84c2 architecture the exact whole budget contains
its signed K_j and all its own-fluid terms. Tensor moments alone give
no upper control of K_j. In the exposed C2 kernel notation the complete
source term has the form

    K_j=c_j-2Re<q_j,ell_j>+<q_j,H_j q_j>.                (G2c.34)

Its linear original-plane term and the nonlocal complex quadratic are
absent from a normal/current moment measure. Therefore an actual route
to the conditional budget contradiction must use an additional proved
correlation from (G2c.31)–(G2c.34), quantitatively controlling the whole
signed expression; it cannot be obtained by assigning opposite signs to
the identical measured R,Q or by the costs (G2c.23).

For a precise N-only candidate correlation already exposed by A2, in a
strictly nested pair let G_- be the full outgoing inner-Dirichlet Green
kernel and S its complete outer-wall trace. The actual outer source r
has S r=S conjugate(r)=0, retaining the entire shell eigenspace. Its
mixed modulation cost contains the full two-point quadratic

 int_Gamma+^2 Re G_-(x,z) [ (cos(2kt)-1)Re(r(x)conjugate(r(z)))
                   -sin(2kt)Im(r(x)conjugate(r(z))) ],
                  t=d.(z-x).                          (G2c.35)

This formula is cited as A2's UNVERIFIED source object, not reused as
an accepted theorem. The sine product is symmetric and cannot be
dropped. The tensor H controls its diagonal current coefficient, but
neither (G2c.20) nor (G2c.25) controls its off-diagonal part. A concrete
next input would be a worker-verified bound on this entire original-
source quadratic together with its forced volume work, or on (G2c.34)
under its legal multiplier hypotheses. Such a bound must exploit the
two-point phase and position relations, and retain all resonant/hidden
fluid contributions. There is no assertion that it already exists.

## 8. Follow-up: the backward bilinear force still admits zero relaxed cost

At 04:41UTC the continuation FOLLOWUP.md was read. Its new input was
MAIN_08_BILINEAR_BACKWARD_FORCE.md, read in full as exposed UNVERIFIED
advice. The force sign can be checked within the original source scope:
for the outgoing v_z above, unconjugated Green with U gives

    int_Gamma v_z q=F_(v_z)(-d)=2ik(d.z)F(-d).

Indeed the complete outer pairing W(p,v_z)=-F_(v_z)(-d), while
W(s,v_z)=0 for two outgoing fields. The inner fluid normal is -nu,
so the inner contribution is int v_z q. Since v_z=-(z.nu)q,

    int_Gamma nu q^2=c d,                 c=-2ikF(-d). (G2c.36)

No extra incidence, incoming response, or missing forward term is used.
Writing q=a+ib with a,b real, the signed two-quadrature pressure matrix
therefore has the checked form

    B_phase=int delta [[a^2,ab],[ab,b^2]]
       =(1/2)[[-f+Re c,Im c],[Im c,-f-Re c]].          (G2c.37)

Its eigenvalues are -f/2+/-|c|/2=-f/2+/-k|F(-d)|. This is additional
complex-source information beyond Q,R and is retained below. MAIN08's
physical strict positivity of both hemisphere matrices uses a separate
complete-wall Cauchy argument; it is not re-proved or upgraded here.

The EXPANDED moment relaxation adds a phase label kappa of modulus one
to each normal atom, representing q^2/|q|^2, and the exact requirement
int n kappa dmu=c d. Current u is still a freely relaxed tangent field;
no phase-gradient compatibility on a physical surface is imposed.
Even this enlarged relaxation, including positive definite hemisphere
quadrature matrices, has an explicit zero-cost feasible state:

1. Lift mu_* of (G2c.25) equally to kappa=1 and kappa=-1 at each normal.
   Its pressure and current moments are unchanged; its bilinear force
   is zero and its quadrature covariance is (dmu_*/2)I_2.
2. If c!=0 add mass |c|/2 at n=d, kappa=c/|c|, and mass |c|/2 at
   n=-d, kappa=-c/|c|. Their pressure first moment and P3 cancel,
   whereas their bilinear force is exactly c d. If c=0 add nothing.
3. Add a uniform even normal measure of any mass epsilon>0, again
   split equally between kappa=1 and -1. It changes none of Q,P3
   or the bilinear force. Its contribution to EACH hemisphere
   quadrature matrix is exactly (epsilon/8)I_2, since
   int_(d.n>0) d.n dn=pi.

Choose u=0 on all these labelled atoms. The total pressure mass is

    M_**=M_*+2k|F(-d)|+epsilon,                         (G2c.38)

H=0, and BOTH hemisphere quadrature matrices are positive definite.
Their difference is (G2c.37), with precisely its measured eigenvalues.
Thus the new backward-force constraint and strict hemisphere matrix
positivity are compatible with zero DEMODULATED current in the complete
finite-moment relaxation. Additional even phase-balanced mass preserves
these conclusions. This does not assert a physical field with that
phase label, or compare actual wall masses to M_**.

This expanded construction matters for the source frontier: merely adding
the bilinear first force to the sesquilinear tensor is not yet the missing
physical comparison. One still needs its correlation with source position,
the same actual phase derivatives and the full layer/Green equations in
Section7. All actual unsigned wall fees remain nonnegative and need not
be small. The main08 result is not rejected; its exact new moment has
been incorporated and its signs have been reconstructed.

There is no conflict with the strict undemodulated cost discussed in
MAIN07 either. The uniform even addition has zero tensor C but increases
the total undemodulated current by
k epsilon (4pi)^(-1)int_S2 sqrt(1-(d.n)^2)dn=pi k epsilon/4>0.
Since the preceding state already obeys the nuclear-norm lower bound
for C, this addition makes it strict while preserving H=0. This is a
calculation inside the relaxation, not a physical height-extremum argument.

## 9. Natural frontier and status

New author derivations are: the simultaneous tensor cubic envelope with
equality normals; complete first-vector Schur restrictions and their
scalar-envelope elimination; the exact five-dimensional tangent-current
least-energy solution; and an explicit positive normal measure attaining
ZERO demodulated cost for the full measured R,Q constraints. The latter
is a complete solution of the stated free-mass measured relaxation and
shows precisely why all polarizations still do not give a contradictory
two-wall comparison. It is stronger than merely observing same-sign fees.
Section8 additionally retains the new backward bilinear force and positive
hemisphere quadratures, with the same zero-cost relaxed conclusion.

The first unpaid arrow is a genuinely physical, nonlocal source estimate
using (G2c.31)–(G2c.34), or its exact nested Green specialization. No claim
is made that a moment relaxation is a physical source, that same tensors
give same densities, or that these necessary costs prove uniqueness.
General N, X, CB, SC remain OPEN. No independent review, native acceptance,
fact submission, descendant, mathematical computation, model/account
change, Git operation or external communication was performed.
