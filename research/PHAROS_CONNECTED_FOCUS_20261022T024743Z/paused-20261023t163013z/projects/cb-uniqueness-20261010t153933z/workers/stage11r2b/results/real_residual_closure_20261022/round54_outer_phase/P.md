# R54 complete proof and actual-field diagnostic

execution_backend: PHAROS. AUTHOR_UNVERIFIED.
All new reasoning is internal to this whole object. Numerical output is
kept in P8 as evidence only and is not used to prove P1–P7.

## P1. Exact physical source and the symmetries that survive radiation

We use fact_id edce6d1507222d53, parts 1–4, for complete outgoing
uniqueness, original source/FF4 identities and the Green radiation
normalization. Fact_id 9c6765dbbdd8695f supplies the complete exterior
inverse, scalar physical conormal calculus and radiation kernel.
Fact_id ac6edaca56e3ddfa fixes B0, the actual profile, original source,
parameter order and first finite output. Fact_id 60541c9bdc0832e4 is
used only for local analytic dependence of this exact fixed profile.
Native b0d83d237e1e7fff is context for continuation, not a claim about
zeros. No author result is an input.

The scattered field is exactly -E0^+(P0). Taking its normal derivative
and adding ∂ν0 p=ik sinθ P0 gives (S1). This uses the full outgoing
map on the complete own exterior. In particular it is not an
interior Dirichlet inverse, a principal-symbol approximation or the
incident conormal alone. The corresponding full source and far field
are

 s_B0(x)=-∫Σ0 Φ_k(x-y)q0(y)dS_y,
 F_B0(ω)=-∫Σ0 exp(-ikω·y)q0(y)dS_y,  all ω∈S².          (P1)

Every rotation about e3 preserves the obstacle and the prescribed
plane. Rotating U_B0 gives another solution of the same complete
outgoing problem; uniqueness identifies it with U_B0. Hence q0
depends only on θ. Analyticity at the analytic torus follows from
the actual analytic collar in native ac6/be009. If q0 vanished
identically, the zero Dirichlet and normal traces would give a zero
extension across a wall patch solving Helmholtz distributionally.
Interior regularity and analytic continuation on the connected own
exterior would force U_B0=0, contrary to p+s with outgoing s and
coefficient-one p. Thus q0 is not identically zero.

At each zero its convergent one-variable complex Taylor series has a
first nonzero coefficient. It isolates the zero on the real meridian.
An infinite zero set on the compact circle would have an accumulation
point and force every Taylor coefficient there to vanish. Therefore
the zero set is finite, with finite orders. Since ∂φq0=0, the real
surface derivative of (Re q0,Im q0) has rank at most one at every
point, including every zero.

Let S_z be reflection in x3=0, acting on wall traces by θ↦-θ.
The domain and the outgoing radiation condition are invariant under
S_z, so S_zΛ0^+=Λ0^+S_z. Complex conjugation, however, interchanges
outgoing and incoming solutions:

 conjugate(Λ0^+g)=Λ0^- conjugate(g).                    (P2)

Applying S_z to (S1), and separately conjugating (S1), gives

 S_zq0=-ik sinθ conjugate(P0)-Λ0^+conjugate(P0),
 conjugate(q0)=-ik sinθ conjugate(P0)-Λ0^-conjugate(P0).

Subtracting proves (S2). From the complete Green identity of
edce and the same-normal incoming/outgoing convention,

 <g,T_rad g>_L2(Σ0)=γ||ℱ0g||²_L2(S²).                  (P3)

If the right side vanished for g=conjugate(P0), complete Rellich
uniqueness would make E0^+g zero on the exterior, hence give g=0
on the wall, contradicting |P0|=1. This proves the strict positivity
in (S2) and shows that conjugate reflection is not an exact symmetry.
We have not replaced the original illumination by conjugate(p);
that function enters only in this identity of known operator traces.

The half-turn T preserves p and B0 and shifts φ by π. The meridional
half-turn θ↦θ+π is not an ambient Euclidean symmetry of this torus:
its cylindrical radius changes from R+r cosθ to R-r cosθ.
No parity in θ is inferred from T.

Scaling x to kx and using e3=d reduces U_B0 to the coefficient-one
solution at k=1 for the dimensionless radii 32 and 8. Thus
q0(θ)=k qhat0(θ); the zero set, phase, degree and phase reversals of
the base conormal are those of one fixed dimensionless scattering
problem. No microscopic n,h parameter occurs in this problem.

## P2. Complete physical shape response and its finite Fourier structure

Let Ψ_a be the native ambient extension of Y_a, identity near the
fixed weak sphere |x|=45/k. On the fixed complete fluid truncated by
that sphere set F_a=DΨ_a, j_a=det F_a and
M_a=j_a F_a^-1 F_a^-T. The complete variational operator is

 A_a(u,v)=∫(M_a∇u·∇bar v-k²j_a u bar v)
                    -<Λ45 Tr u,Tr v>,                  (P4)
 ℓ_p(v)=<∂r p-Λ45(p|S45),Tr v>.

The entire spherical outgoing operator is retained, with every
spherical harmonic. The load is independent of a because the map
is the identity near the sphere. Native 9c Part II supplies the
fixed inverse and H4 collar bounds. Reducing a0 if necessary gives
a common complete inverse bound and uniformly bounded coefficients
through the finite orders needed below. No inner inverse is
substituted into this outer estimate.

The physical normal and physical area are

 ν_a(Ψ_a y)=F_a^-Tν0/|F_a^-Tν0|,
 dS_a(Ψ_a y)=j_a|F_a^-Tν0|dS0.                         (P5)

For w_a=U_Ba∘Ψ_a, the exact scalar pullback is

 Q_a=|F_a^-Tν0| ∂ν0 w_a.                              (P6)

There is no area factor j_a in (P6). From the inverse identity,
smooth coefficient dependence, the complete H1 bound and the
zero-wall collar estimates, a↦w_a is differentiable in H4 on a
smaller complete collar. Native 9c equations R18–R29 give its
C1 conormal continuity, quadratic first-order remainder and
Lipschitz derivative. Along the one fixed smooth polynomial f,
all higher fixed parameter and spatial derivatives follow by
repeated differentiation of A_a w_a=ℓ_p on successively smaller
fixed collars. At each fixed order the only terms are derivatives
of the coefficients multiplied by already bounded derivatives
of w_a; A_a^-1 applies to the resulting complete load. There is
no changed physical load or omitted complementary field.

One may take, on a closed smaller interval,

 C_q=max(1,sup_|a|≤a0 ||∂aQ_a||C1),
 C_2=max(1,(1/2)sup_|a|≤a0 ||∂a²Q_a||C1).              (P7)

These are finite constants obtained from (P4)–(P6). Alternatively
native 9c's quadratic remainder directly bounds C_2 at a=0.
Taylor's integral formula proves (S3). All constants depend on
the actual complete B0 inverse, f, its full derivative norms,
fixed collars and physical normal transport before n,h.

For the first derivative, let u1 be the Eulerian derivative of
U_Ba at zero. The complete boundary trace differentiation gives
u1|Σ0=-f q0, hence u1=-E0^+(f q0) by outgoing uniqueness.
Differentiating the scalar normal trace gives

 Q_1=∂ν0 u1+f ∂νν U_B0-∇Σf·∇ΣU_B0.

The tangential gradient vanishes on the zero wall. In Fermi
coordinates the boundary Helmholtz equation gives
∂νν U_B0=-H0q0. This proves the full formula in (S3), including
its curvature term and the physical scalar convention.

Rotational covariance of the complete inverse makes each azimuthal
Fourier subspace invariant. Applying that inverse to the finite sum
f q0 proves (S4). Although its azimuthal sum is finite at first
order, Λ_m acts on the complete meridional function and includes
the whole outgoing condition. Its real and imaginary parts both
matter; in particular Λ_-m=Λ_m does not make Λ_m commute with
complex conjugation. Real f implies f_-m=conjugate(f_m), but the
source f_m q0 is still complex.

Since T Y_a(θ,φ)=Y_-a(θ,φ+π), uniqueness and normal transport give
Q_a(θ,φ+π)=Q_-a(θ,φ). Native 60541 supplies a local holomorphic
parameter disk for this exact fixed f and all its physical fields.
Differentiating the displayed symmetry gives parity (-1)^j at
order j. The boundary Taylor recurrence for the Eulerian field
multiplies lower coefficients by powers of f; at order j the
total degree in f and its angular derivatives is j. Complete
rotational inverses do not change azimuthal frequency. The same
holds for evaluation on Y_a and the matrix/normal factors in
(P5)–(P6). By induction every order-j coefficient has |m|≤jM.
We use this only as an exact description of the local series,
not as a finite truncation of Q_a or as occupancy of a frozen a_H.

The derivative of the full FF4 is -ℱ0(f q0), and the exact source
formula (P1), with B_a's own q_a and physical dS_a, holds at every
actual a. Thus none of the phase calculations cancels radiation.

## P3. Exact classification at the unperturbed outer torus

Suppose first that q0 has a zero. Every connected zero-free
component of the angle torus has the form I×S¹, with I a proper
meridional interval. A nonvanishing complex function on I has a
smooth argument ψ_I. Since q0 is independent of φ, its phase
one-form there is dψ_I. Its integral on every closed curve is
zero, whereas pointwise strict positive phase speed would give
a positive integral. No strict cycle is possible.

Suppose now q0 is nowhere zero. Integrate ω0=Im(q0'/q0) on the
real cover to obtain ψ0. The identity
q0/|q0|=exp(iψ0) follows by differentiating both sides and fixing
their value at one point. Periodicity implies
ψ0(θ+2π)-ψ0(θ)=2πw0 for an integer w0.

For any closed curve γ, its phase period is 2πw0 m, where m is
the degree of θ∘γ. If γ has strictly positive phase speed,
its period is positive, so m≠0. A map S¹→S¹ of nonzero degree
is onto: if a point were missing, its image would lie in an
interval and its degree would be zero. Therefore γ intersects
every meridional fiber.

If ω0 vanished at θ*, the phase form would vanish on the entire
fiber θ=θ*, and the strict speed would fail where γ meets it.
Thus ω0 has no zero, and by continuity has one strict sign.
Compactness and |q0|>0 give (S5). Conversely, under (S5) a fixed
φ meridian, oriented by σ, is an embedded strict phase cycle.
This proves both directions without assuming the value of w0.

Along a smooth fixed loop let v(t)=Im(Q'(γ(t))/Q(γ(t))).
An orientation-preserving smooth diffeomorphism of its parameter
multiplies v by a strictly positive derivative. Its sign and its
zeros cannot change. If v>0, set the new parameter proportional
to its accumulated phase; this has a smooth positive derivative
and gives constant positive phase speed. An integral of v alone
does not assert this pointwise property.

## P4. Why a phase reversal can obstruct every nearby loop

Let m0>0 and ||Q_a-q0||∞<m0/2. Set r_a=(Q_a-q0)/q0.
The values 1+r_a lie in the disk |z-1|<1/2, so its principal
logarithm is defined globally and periodically on the torus. Put

 β_a=Im Log(1+r_a),  ||β_a||∞≤2||Q_a-q0||∞/m0.          (P8)

The inequality follows from the convergent logarithm series and
sum_{j≥1}|r|^j/j≤|r|/(1-|r|)≤2|r|. Also Q_a has no zeros.
Its lifted phase on R×S¹ is

 ψ_a(θ,φ)=ψ0(θ)+β_a(θ,φ).                             (P9)

This proves the period assertion in S3, including zero
azimuthal period. In particular w0=0 makes the phase form
globally exact and excludes positive closed cycles.

Let w0≠0 and orient t=sign(w0)θ. A positive-phase closed curve
would have positive t-degree, because its phase period is
2π|w0| times that degree. Lift such a curve and repeat it
periodically. The lifted t coordinate is continuous and
increases by a positive multiple of 2π over each repetition.
It therefore has some subarc starting at t=u+2πj and ending,
later, at t=v+2πj for the u,v in (S6).

The phase difference on this subarc, evaluated using (P9), is at
most

 ψhat(v)-ψhat(u)+2||β_a||∞
 ≤-Δ+4||Q_a-q0||∞/m0<0.

This contradicts strict positive phase speed on the subarc.
The argument does not require monotonicity of the curve's
meridional coordinate or restrict how often it winds in φ.
Thus extra azimuthal excursions cannot evade the barrier.
This proves (S7) for all closed curves.

If ω0 has a value with sign opposite to w0, continuity provides
a compact interval satisfying (S6). This shows precisely why
even a certified nonzero winding can be inadequate here.
Nothing in this proof substitutes a freely chosen q.

For the positive alternative, let κ=inf σ Im(conjugate(q0)q0')>0,
M0=||q0||∞, M1=||q0'||∞, and δa=C_q|a|. From (S3),

 |Im(conjugate(Q_a)∂θQ_a)-Im(conjugate(q0)q0')|
                       ≤(M0+M1)δa+δa².                (P10)

The conditions δa<m0/2 and (M0+M1)δa+δa²<κ/2 preserve
the strict sign on every fixed-φ meridian. All thresholds use
only B0,f and actual macroscopic margins before n,h. These
margins have not been supplied by the accepted pointwise
nonconstant-phase argument.

## P5. Splitting any finite-order original zero with the actual fixed profile

At a genuine zero θz let its order and coefficient be r_z,c
as in S4. Put a=ε^(r_z) with ε>0 and θ=θz+εt. Analyticity
of q0 and smooth parameter dependence from P2 give, on a fixed
small rectangle about (tz,φz),

 Q_(ε^r_z)(θz+εt,φ)/(c ε^r_z)
       =t^r_z+Q_1(θz,φ)/c+O(ε)                       (P11)

in C1(t,φ). The apparent division extends smoothly to ε=0:
the first term has an order-r_z Taylor zero, and the shape
remainder is O(ε^(2r_z)). For higher differentiability use the
fixed-family smooth estimates in P2, or its local analytic
parameter version. The limiting real two-vector is

 (t^r_z+v(φ),w(φ)).

It vanishes at (tz,φz) by (S8). Its Jacobian determinant there
is r_z tz^(r_z-1)w'(φz), nonzero by the last condition. The
finite-dimensional implicit function theorem, equivalently
the contraction of its linearized inverse on a sufficiently
small fixed rectangle, gives an exact zero
(t(ε),φ(ε)) converging to (tz,φz).

For clarity, the contraction uses the limiting inverse J^-1.
Shrink the rectangle so ||I-J^-1 DF_0||<1/4 there. By C1
convergence in (P11), this bound is <1/2 for F_ε, and its
value at the limiting root tends to zero. A closed smaller
ball is mapped into itself by x↦x-J^-1F_ε(x). The fixed
point is the claimed exact zero and the Jacobian is invertible.
This is an actual field zero, not a zero of only its truncation.

Returning to (θ,φ), the two derivative columns have leading
orders c r_z tz^(r_z-1) ε^(r_z-1) and
c h'(φz) ε^r_z. Taking the real determinant, which equals
Im(conjugate(∂θQ_a)∂φQ_a), proves (S9). The graph Y_a is
an immersion, so invertibility in these coordinates is
transversality on the physical wall.

The full function h uses (S4). At θz the H0 f q0 term is
zero but the nonlocal response need not vanish. Its imaginary
part w is anti-periodic in φ. Anti-periodicity alone permits
w≡0 or zeros of higher multiplicity; it supplies none of the
rank condition in (S8). Moreover, the accepted phase point
θ* is explicitly chosen away from a zero and supplies no θz.
Native generic transversality makes a zero set transverse if
present; the empty zero set is already transverse. If m0>0,
(S3) gives an entire open interval with no zeros. This
explains why a genericity claim cannot fill the occupancy gap.

Every original zero has a finite order and is covered by this
analysis if its actual coefficient and response test are known.
No assertion excludes additional zeros of Q_a elsewhere.

## P6. Parameter order, complete source, and what initial refinement can pay

We use the complete native ac6 source, including its passive term.
Here is its definition, to make the source dependence explicit.
For its previously selected δ, θ*, inner parallel housing Cδ,
trace gδ=W0|∂Cδ and entire solver Eδ, set

 fδ=(Re gδ,Im gδ,cosφ), Hδ0=Eδ fδ, c0=(1,i,0)^T,
 yδ=Yδ(θ*+π,π),
 Dδ=Jδ(θ*+π)Pδ,yδ fδ(θ*+π,π)^T.

Pδ,yδ is per unit physical area. A superscript infinity here,
only in these native source expressions, denotes FF4/(4π).
Let Fδ0=(Hδ0)^infinity, Eδ0=||Fδ0c0||²_2, b(H)=4πH^infinity(-d),
and

 rδ={-Im(c0* b(Dδ))-2k Re<Fδ0c0,Dδ^infinity c0>}/(kEδ0),
 Lδ=Dδc0+rδ Eδ gδ, L=Obs Lδ.                           (P12)

Thus the original linked load, complete Gram cross term and passive
derivative are in L. The positive pairing
(L,V0)_R=ell v0η is paid by the full profile selected in native
ac6; its positivity is not a statement about the conormal jet
at a zero or the sign of ω0 around a full meridian.

At the initial state the executed rule gives
a_H=t0(R_seed,V0)_R/v0². Native (S12) says
R_seed=s²L+ε with ||ε||Yplus≤s²ell η/16. The literal X norm
is bounded by Yplus, so

 |(ε,V0)_R|≤s²ell η v0/16.

Substituting proves both sides of (S10). In particular a_H>0
and, for new initial choices, a_H tends to zero at order s²
with constants already fixed before n. If a_test>0 is
established from the actual macroscopic field, append

 (17/16)t0 s²ell η/v0<a_test                            (P13)

to native ac6 (8.2). Every sufficiently large even n still
satisfies the finite intersection. At this one n retain all
rows, feedback, routes, root boxes and physical geometry.
Then choose one positive h using the full original native
Δb, ΔG, e_c, Eplus and conormal moduli in (8.3)–(8.5).
No enlarged envelope silently inherits the old h test.

The physical identities remain
Z=Re Z-ikG_h, G_h=F_h*F_h, b_h=4πF_h(-d),
Zα_h=b_h, U_D=w_h^phys α_h+v_h^phys.
All three coefficients, complementary field and six roots
are retained. No source error is differentiated to obtain P2.
The inner geometry stays fixed during the first outer step.

For a barrier certificate, one possible a_test is any number
below a0 and with C_q a_test<min(m0/2,m0Δ/4).
For a positive-cycle certificate use (P10).
For a zero-splitting certificate use the contraction threshold
in P5. Each threshold must be established from the ACTUAL
outer field and complete f first.

This proves a legitimate pre-n comparison method; it proves
no currently missing premise. The frozen native output has
its own immutable n,h,f,a_H. It must pass the actual numerical
or analytic comparison at that value and cannot be replaced
by a later more accurate seed. The inner q_D zeros are
properties of a different boundary problem. Since U_B depends
only on B and p, changing D cannot imply an outer q_B zero.

## P7. Exact missing certificate and a noncircular way to formulate it

The actual missing object is (S1), not a freely assignable dual
or density. For the fixed f it also includes the finite list
of full functions Λ_m(f_mq0) in (S4). Native finite inverse
bounds, local analytic continuation, and a nonzero phase
derivative at one point do not state their zero sets or
their global phase geometry.

A sufficient concrete certificate suggested by P8 is:
on the dimensionless original torus, prove

 min|qhat0|≥10^-3, w0=-1,
 ψ0(5.7)-ψ0(5.5)>1.                                   (P14)

These numerical constants are PROPOSED certification targets,
not conclusions. If (P14) is proved, apply P4 with
u=-5.7,v=-5.5 and Δ>1. Then
||Q_a-q0||∞<k·10^-3/8 suffices to exclude zeros and all strict
phase cycles. The native C_q and a newly initial choice can
pay that smallness; the frozen member needs its own comparison.
Thus the observed nonzero degree would support a robust
negative answer for sufficiently small first updates.

For a rigorous numerical approach, let Vtilde be a finite
sum of exact outgoing ring potentials with rings strictly
inside B0 and let Utilde=p+Vtilde. It solves the original
Helmholtz equation on the entire own exterior with outgoing
scattered part, but generally has nonzero boundary residual
rtilde=Utilde|Σ0. Complete uniqueness gives exactly

 U_B0-Utilde=-E0^+ rtilde,
 q0-qtilde=-Λ0^+ rtilde, qtilde=∂ν0 Utilde.             (P15)

For example an actual bound for
Λ0^+:H^(7/2)(Σ0)→H^(5/2)(Σ0) followed by the surface embedding
into C1 would convert a rigorous H^(7/2) residual bound into
a C1 conormal error. Weaker norms can suffice for the C0
homotopy/barrier test. These are ordinary source-to-solution
estimates for the whole outgoing operator, not errors on only
a finite set of receivers.

To use (P15), one must bound the full residual, ring quadrature
error, numerical coefficients and the relevant actual inverse
constant. A tiny residual at sampled wall points and an optical
balance check do not provide these bounds. In particular this
packet supplies no interval-certified inverse or continuous
residual estimate. The finite accepted existence of a norm
constant does not justify assigning it a convenient number.

An analytic proof of (S5), or a certified actual zero together
with (S8), would instead give a positive occupancy answer.
Nothing here precludes such a different result for a larger
allowed outer deformation. We do not promote the currently
missing certificate into a universal obstruction.

## P8. Bounded numerical test of the original macroscopic field

This section is explicitly computational evidence, not a proof.
Three DEFAULT pharos compute jobs were used: the original probe,
a dense phase/local-minimum refinement, and one fixed-interval
barrier readout. Scripts and complete JSON outputs are preserved.
No heavy job, arbitrary physical illumination or mathematical
computation outside pharos compute was used.

In dimensionless variables let source ring j have
ρj=32+rs cosθj, zj=rs sinθj, where rs is 6 or 6.5, strictly
less than the material minor radius 8. Its exact potential is

 K_j(x)=(1/2π)∫_0^(2π) Φ_1(x-(ρj cosφ,ρj sinφ,zj))dφ.

For a wall point (ρ,0,z), D²=ρ²+ρj²-2ρρj cosφ+(z-zj)².
The normal derivative integrand is

 exp(iD)/(4πD) (i-1/D)
        [(ρ-ρj cosφ)cosθ+(z-zj)sinθ]/D.

The coefficient vector solves overdetermined collocation of
Σ_j c_j K_j=-exp(i8 sinθ). Hence this is an approximation to
the original unit-plane boundary problem, not a chosen q.
Periodic azimuthal quadrature approximates the exact rings;
the ideal rings retain outgoing Helmholtz radiation everywhere.
Its full continuous FF4, without an angular cutoff, is

 Ftilde(μ)=Σ_j c_j exp(-iμ zj) J_0(ρj sqrt(1-μ²)),
                      -1≤μ≤1,                        (P16)

where J_0 is the Bessel function. Angular Gauss quadrature was
used only for the numerical optical check, not to redefine FF4.

The three source counts are 96,144,192, with 192,288,384
collocation points and 512,768,768 azimuthal quadrature nodes.
All three solves returned full numerical rank. Their off-grid
sampled Dirichlet residual maxima were respectively about
4.53·10^-12,1.63·10^-13,2.10·10^-13.

At 1024 evaluation points each reported winding -1, but the
largest adjacent phase step was about 2.794 radians. That
resolution was not treated as decisive. Fourier interpolation
of the smooth conormal to 65536 points reduced this to about
0.19245 radians and retained degree -1 at all three resolutions.
Direct ring evaluation with 1536 azimuthal nodes and local
scalar minimization gave the near-zero magnitude
0.001214906061 at θ≈1.220917831 for the last two solves.
The other small local minimum was about 0.002965871706 at
θ≈3.269362922. These are sampled numerical minima; they do
not assert absence of exact zeros.

The refined phase derivative ranges approximately from
-2008.8621 to 14.20004. The undivided current
Im(conjugate(qtilde)qtilde') takes values approximately
between -12.80193 and 13.66108. A robust positive-phase
interval is [5.5,5.7]: the readout gives phase rise about
1.29894, minimum sampled |qtilde| about 1.23858 and
minimum sampled phase derivative about 5.92256.
For observed degree -1, that rise gives the reverse-oriented
barrier candidate in (P14).

The FF4 optical defect
Im Ftilde(d)-(1/(16π²))||Ftilde||²_L2(S²)
is about -5.1·10^-9, compared with Im Ftilde(d)≈7474.438.
This consistency check retains the source/radiation
normalization but is not an error certificate.

The least singular values are about 1.7·10^-9,1.6·10^-12,
3.2·10^-12; coefficient norms are of order 2–3·10³.
These conditioning data are disclosed. Agreement between
resolutions does not replace the bound in (P15), nor do
FFT interpolation and floating-point minimization provide
interval enclosures. The computations therefore neither
establish the actual winding nor a physical lower bound.

The exact fixed ac6 polynomial was NOT numerically replaced
by a hand-chosen low Fourier mode. Its native selection is
an existence construction from a bump and a finite cutoff,
without a numerical coefficient table in the retrieved
packet. Accordingly no numerical Q_1 or frozen Q_aH is
claimed here. Formula (S4) states exactly what must be
computed or estimated if the actual profile is materialized.

## P9. Closing the assigned question at its honest scope

The source and symmetry calculation rules out the proposed
conjugate-reflection shortcut exactly. The phase analysis
separates nonzero degree from strict cycles and supplies a
stable obstruction on the actual source-defined field.
The zero-splitting calculation locates the precise complete
DtN data required if q0 has a zero of any finite order.
The accepted first-use source pays positive small thresholds
only after those actual tests have been certified.

Neither the literal frozen first output nor a specified
new initial member has been qualified for R53's stronger
outer phase entry in this round. The numerical evidence
points toward a zero-free, degree-minus-one, phase-reversing
base field; if certified, sufficiently small first outer
updates would have no such entry. This is not a proof that
every allowed outer state lacks an entry, and does not
alter any accepted finite H or R53's separate inner
source-gap argument.

There is no new cap/compactness theorem, cap escape,
physical descent price, renewal, exact separated pair,
verification verdict or fact. One whole author packet,
its complete computational limitations, and the required
natural report are the deliverables of this bounded task.
