# R7 — An ordinary response for an actual deep passive source

execution_backend: PHAROS. Worker closuredeep. AUTHOR_UNVERIFIED.
One whole source/initial-design consumer; fact_id=null. No gate is authorized.

## Fixed physical objects

Fix k>0 and d in S² before geometry, use an orthonormal frame with e3=d,
and retain only p(x)=exp(ik x3), with coefficient one. A legal CB material
is nonempty, bounded and path connected, has compact connected embedded
one-sided C∞ complete boundary, and has connected own exterior. U_E=p+s_E
denotes its actual sound-soft field. Normals point from material into fluid.
The complete FF4 coefficient is defined by
s_E(rω)=exp(ikr)F_E(ω)/(4πr)+O(r^-2); v∞=F_v/(4π) is ORDINARY far field.

Put R0=32/k, a0=8/k, b*=237/(50k),
C_b={(sqrt(x1²+x2²)-R0)²+x3²<b²}, B=C_a0, Σ=∂B, Γ_b=∂C_b,
Y_b(θ,φ)=((R0+b cosθ)cosφ,(R0+b cosθ)sinφ,b sinθ),
J_b(θ)=b(R0+b cosθ), and I_deep=[3799/(800k),3801/(800k)].
The actual stationary W on all G_C_b* is the accepted field of
fact_id b0d83d237e1e7fff. It equals U_B on G_B. Let P_b be the COMPLETE
outgoing Dirichlet map on C_b, with physical-area point column P_b,y;
let q_b=∂ν_b U_C_b, g_b=W|Γ_b and T_b=P_b g_b=W-U_C_b.

Use the unchanged real Hilbert observations
X=H²({50/k<|x|<52/k};C)⊕H²(S²;C),
Yplus=H²({46/k<|x|<54/k};C)⊕H²(S²;C).
Each Cartesian volume multiindex through order two is counted once. The
sphere uses the function and covariant derivatives through order two and
area 4π. Its component is the COMPLETE complex FF4. Obs denotes these
observations; field norms below mean their observed norms. The Hermitian
inner product is conjugate-linear in its first argument; ( , )_R is its
real part. All geometry/motion lies inside 44/k; the full weak sphere is
45/k. No change of norm is used in the radius argument.

Set q_B=∂ν_B U_B and A_B f=Obs P_B(q_B f) for REAL wall profiles f.
The actual outer derivative of U_B-U_D is -A_B f.

For b in (b*,a0) define the real profile triple
a_b=(Re g_b,Im g_b,cosφ), H_b^0=P_b a_b, c0=(1,i,0)^t,
F_b^0=(H_b^0)∞, G_b^0=(F_b^0)*F_b^0, E_b=||(F_b^0)c0||²_L²(S²).
For any three-column real-source map H put
bload(H)_j=4πH_j∞(-d), G(H)=(H∞)*H∞,
ρ(H)=-Im(c0* bload(H))/(k||(H∞)c0||²), when its denominator is positive.
All three columns, Gram cross terms and linked load are retained.

Keep θ* and the real finite Fourier profile f0 from the actual initial
construction of fact_id ac6edaca56e3ddfa, the same stationary outer data
used in R6. Its original-conormal selection gives
Im(conj(q_B(θ*))∂θq_B(θ*))≠0 and q_B(θ*+π)≠0.
Write θbar=θ*+π, y_b=Y_b(θbar,π). Define the ACTUAL point-row direction

D_b=J_b(θbar) P_b,y_b a_b(θbar,π)^t,
N_b=-Im(c0* bload(D_b))
       -2k Re〈(F_b^0)c0,D_b∞c0〉_L²(S²),
L_b=D_b c0+(N_b/(kE_b))T_b,                            (S1)

where L_b is used only if E_b>0. D_b is a column map, not a material.
In particular c0* bload(D_b)=J_b(θbar)conj(g_b(y_b))q_b(y_b).
No shallow expansion is inserted into (S1) at a deep radius.

## Candidate: one new jointly selected deep design

For this EXACT f0, with V0=A_B f0≠0, the real function

Φ(b)=(Obs[kE_b D_b c0+N_b T_b],V0)_R                 (S2)

is real analytic on (b*,a0) and is not identically zero. The phase
functions
Jphase(b)=Im(conj(g_b(Y_b(θ*,0)))∂θg_b(Y_b(θ*,0))),
Kphase(b)=|g_b(y_b)|²
are also analytic and their product is not identically zero.
Consequently the set

Z={b in I_deep: Φ(b)Jphase(b)Kphase(b)=0}             (S3)

is FINITE. In particular a deep b may be chosen initially outside Z.
At this b the actual continuum Gram is positive definite, E_b>0,
ρ(H_b^0)=1, and the original cavity of radius z1/k about x0=R0e1
fits strictly inside C_b. Here z1 is the first positive zero of
j1(z)=(sin z-z cos z)/z². No shell spectral hypothesis is used.

Fix that b once and set
L=Obs L_b, ℓ=||L||_X, v=||V0||_X,
f=sign(Φ(b))f0, V=A_B f,
η=|Φ(b)|/(kE_b ℓ v)>0.                              (S4)
Then η≤1 and

 (L,V)_R=η||L||_X||V||_X.                           (S5)

The profile is finite and real; P gives explicit finite bounds
F_j≥||f||_Cj(Σ) for every fixed j, all fixed before n or h. The exact
ordinary adjoint function for this source is

a_L(z)=J_b(θbar) Re[conj(g_b(y_b))q_B(z)
                  〈Obs P_b,y_b,Obs P_B,z〉_X]
       +(N_b/(kE_b))Re[q_B(z)〈Obs T_b,Obs P_B,z〉_X],  (S6)

and ∫Σ f a_L dS=(L,V)_R>0. Thus the Riesz functional of this actual L
does not annihilate the entire ordinary range. This does NOT assert
that L belongs to that range or its closure, or exclude other separating
covectors. No universal numerical lower bound for η is claimed.

## A finite stationary physical source and its actual outer amplitude

The positive angle can be occupied by ONE new finite stationary design
in the R6 deep housing architecture. For sufficiently large even n, put
s=2π/n and use nodes
θ_i=θ*+(i+1/2)s, φ_j=(j+1/2)s,
i,j=-n/2,...,n/2-1.
Use raw rows s²J_b(θ_i)a_b(θ_i,φ_j). At the far-corner index
p0=(n/2-1,n/2-1), replace that row by a tiny nonzero real row; perturb
all rows so that the total difference from the list with row p0 zero
is ≤s^8. All m=n² final rows are nonzero with distinct directions,
none at the two cavity poles. All endpoints and positive channels remain.

For the resulting complete H_n, let ρ_n=ρ(H_n) and use the full real
symmetric interpolation matrix A_n given in P. Then

G_n≥λ_min(G_b^0)I/2, 3/4≤ρ_n≤5/4,
R_src,n=Obs(T_b-ρ_n H_n c0)=s²L+Q_n,
||Q_n||_Yplus≤C_src s³.                              (S7)

C_src is finite for this chosen b and profile data; it is not uniform
over exceptional radii. These rows can be the exact a=0 rows in the R6
cell-integral law by choosing its constant row offsets accordingly.
R6 is not a premise for (S7); the proof here derives the source law.

Build disjoint normal-ended routes with their ACTUAL lengths and the
original six cavity controls. Apply fact_id 428d11a65fe08077 to this
constant compact family after P verifies all I1–I6. For every sufficiently
small positive h the SAME-root actual material D_n,h is legal, contained
in C_b, has genus m, channel radii ≥c_n h/k, complete reach ≥c_n h²/k,
and gap at least a0-b from Σ. Its full physical error satisfies

R=Obs(U_B-U_D_n,h),
||R-R_src,n||_Yplus≤E_n(h), E_n(h)→0.                 (S8)

All actual coefficients, full complement, original load, all Gram cross
terms and six roots are included in E_n. No normalized derivative of
E_n is asserted. Let ε=η/8. One INITIAL choice of n, then one INITIAL
strictly positive h, pays

C_src s³≤(ε/2)s²ℓ, E_n(h)≤(ε/2)s²ℓ.                (S9)

For that same physical R and e=||R||_X,
(1-ε)s²ℓ≤e≤(1+ε)s²ℓ and (R,V)_R≥(η/2)e v.
With t0=1/4 the actual response amplitude

a_R=t0(R,V)_R/v²
satisfies 0<t0ηe/(2v)≤a_R≤t0e/v.                    (S10)

For every fixed j, the complete outer displacement, inverse, normal,
area and physical-field costs of this step are ≤C_j e. Field costs mean
pullbacks to the complete truncated outer fluid, complete wall traces
and the full far field, in each fixed finite smooth/Sobolev seminorm.
No inward continuation norm is included in this unconditional claim.
The constants
depend on B and this selected f and on the declared fixed seminorms;
they are fixed BEFORE n,h. The inner material remains fixed during this
outer step. Its positive scales and full inverse are those of native428,
with their design dependence retained.

## Comparison with an independently supplied moving common field

Suppose the actual R6 common fields W^0_t for the EXACT ac6 profile f0
are independently supplied on all G_C_b* on an open interval I0
containing zero. They agree with U_B^0_t outside the actual normal graph
of height tf0 and have the finite mixed seminorms needed by the consumer.
Choose α_CW>0 with [-α_CW,α_CW] contained in I0. For σ=sign(Φ(b)) and
f=σf0, use W_a=W^0_(σa) and B_a=B^0_(σa). This is only an orientation
of the SAME supplied profile family. CW is not inferred from native
b0, finite jets, or unaccepted R5.

Set α=min(α_CW,α_geom,α_forward,α_source)>0. P pays the geometry and
forward constants and, from the supplied CW seminorms, α_source keeping
the continuum Gram and phase witnesses positive. These precede n,h.
Include in the INITIAL
grid selection the inequality

 (1+ε)s²ℓ≤αv/(2t0).                                 (S11)

Then the actual a_R≤α/2, so [0,a_R] is inside that supplied interval.
This is a valid joint initial comparison; no amplitude of an already
qualified ac6 or R6 member is shrunk or reselected.

For completeness P also proves a finite actual ordinary decrease on
this new design. This claim does not require CW: the full exterior
forward map supplies a quadratic constant M independent of n,h.
Let q_lin=sqrt(1-7η²/64) and q_step=(1+q_lin)/2<1. The additional
initial condition

 (1+ε)s²ℓ≤16v²(1-q_lin)/M                            (S12)

is omitted if M=0. It gives ||Obs(U_B_aR-U_D_n,h)||_X≤q_step e.
This is a finite outer decrease with its costs, not a full H theorem:
there is no proved same-class return, moving deep-source derivative
accuracy, migration from the frozen shallow state, invariant renewal,
or exact distinct equal-FF4 pair.

## Frozen-radius limitation

The positive result selects b, f, n and h jointly as NEW initial data.
It does not retroactively qualify an arbitrary radius of the R6 packet
or the frozen ac6 physical pair/amplitude. At a preselected radius b_old,
S2 is an exact sufficient test; if Φ(b_old)=0 this one test is
inconclusive, not a complete real-adjoint obstruction. The full remaining
test is whether a_L in (S6) vanishes identically. Neither its vanishing
nor a negative witness is asserted for an unspecified frozen member.

Accepted predecessors used at their stated scopes: b0d83d237e1e7fff,
ac6edaca56e3ddfa, 428d11a65fe08077, be009316fe50f7a8,
9c6765dbbdd8695f and edce6d1507222d53. All new arguments are internal
to P.md. No author packet is a mathematical predecessor.
