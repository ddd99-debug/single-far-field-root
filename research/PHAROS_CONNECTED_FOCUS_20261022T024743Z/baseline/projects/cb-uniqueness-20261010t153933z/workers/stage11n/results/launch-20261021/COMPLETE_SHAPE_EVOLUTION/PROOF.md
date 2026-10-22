# Proof and consumer audit

AUTHOR DERIVATION — UNVERIFIED. All new calculations below form one
scoped author object with STATEMENT.md. There is no native acceptance
and no downstream fact may cite this document as verified truth.

## 1. Exact inputs and the exterior convention

The native fact ccec61f8b1a236b2 gives the actual fixed-plane shape
derivative with trace -hq, its complete outgoing interpretation and
the limitations of first-derivative matching. Its single-obstacle
clause needs connected exterior but not a connected material or wall.
We reuse that interface. Fact 9777c4cd61c4e2fd concerns an original
nested matching pair and complete analytic source/lifting conditions;
it neither contains nor is extended here into an equal-data path.
Fact bac853bef83a2581 is used only at its precise abstract scope.

The external reading is A. Kirsch, *The domain derivative and two
applications in inverse scattering theory*, Inverse Problems 9
(1993), 81–96, DOI 10.1088/0266-5611/9/1/005, §2, Theorem 2.1.
For fixed k and fixed plane, a C² boundary and real C² boundary vector
a, that theorem identifies the derivative of the full far field with
the outgoing solution of (Δ+k²)u'=0 whose boundary value is
-(a·ν)∂_ν U. Its proof uses a fixed outer spherical outgoing DtN and
a pulled-back variational inverse. It is not a theorem supplying all
incoming scattering columns, nor a high-order DtN derivative theorem.

We also read P. Escapil-Inchauspé and C. Jerez-Hanckes, *Shape
differentiability of Helmholtz scattering problems via explicit shape
calculus*, arXiv:2011.10344v1, Definitions 5–6, Problem 10,
Theorem 13 and the surrounding regularity/differentiability proofs.
Their scalar boundary shape formula, in smooth notation, is
(∂_ν U)'_Γ=∂_ν U'+h∂_νν U-∇_Γh·∇_ΓU, and material boundary
differentiation adds τ·∇_Γ(∂_νU).
We reconstruct the needed smooth identities directly below; we do not
use the printed material formula with the incomplete type “∇vᵀU” or
the claim \dotν=ν'=-∇h for arbitrary tangential velocity.

All exterior fields here solve the whole outgoing problem. They are
not shell Poisson solutions. If u=P f and v=P g, Green's second
identity on G∩B_R and the outgoing asymptotics give
\[
 \int_\Gamma f\Lambda g=\int_\Gamma g\Lambda f.              \tag{P1}
\]
This is complex BILINEAR symmetry. It is not Hermitian symmetry.
With FF4, taking the imaginary part of the Hermitian Green identity
and then R→∞ gives
\[
 \operatorname{Im}\int_\Gamma\bar f\Lambda f
   ={k\over16\pi^2}\|\mathcal C f\|_{L^2(S^2)}^2,\qquad
 \mathcal C f=F_{P f}.                                    \tag{P2}
\]
The inner normal of G∩B_R is -ν; that minus sign is the reason for
the positive sign in (P2). The outer asymptotic product is
ik|F|²/(16π²R²)+O(R^{-3}). These calculations also fix every
density sign below. No inner-shell eigenvalue is excluded.

## 2. Material normal and Neumann differentiation

Choose local surface coordinates y^a and write e_a=∂_aΦ.
Differentiate ν·e_a=0 and |ν|²=1. Since
∂_aV=(∂_ah)ν+h∂_aν+∂_aτ and
ν·∂_aτ=-τ·∂_aν, we get
\[
 \dot\nu\cdot e_a=-\partial_a h+\tau\cdot\partial_a\nu,\qquad
 \dot\nu=-\nabla_\Gamma h+(D_\Gamma\nu)\tau.                 \tag{P3}
\]
The determinant of the induced metric gives
\[
 \dot j/j=Hh+\operatorname{div}_\Gamma\tau.                 \tag{P4}
\]
These are material formulas. A pure reparametrization h=0 still has
\dotν=(D_Γν)τ, which explicitly resolves the preprint notation issue.

For an Eulerian family u_t, differentiation of
ν_t(Φ_t)·∇u_t(Φ_t) gives
\[
 {d\over dt}(\partial_\nu u_t)\circ\Phi_t
 =\partial_\nu u'
   +h\partial_{\nu\nu}u-\nabla_\Gamma h\cdot\nabla_\Gamma f
   +T_\tau(\partial_\nu u),\quad f=u|_\Gamma.               \tag{P5}
\]
Indeed the two terms D²u(τ,ν) and ∇u·(D_Γν)τ combine to
T_τ(∂_νu). For a Helmholtz field, Fermi coordinates give
\[
 \partial_{\nu\nu}u=-H\partial_\nu u-\Delta_\Gamma f-k²f.    \tag{P6}
\]
This uses the Euclidean divergence formula at the boundary; ν is
extended by parallel normals for taking ∂_νν.

In material-gradient notation the type-correct formula is
\[
 \dot q_u=\partial_\nu\dot u-(DV\,\nu)\cdot\nabla u
       +[-\nabla_\Gamma h+(D_\Gamma\nu)\tau]\cdot\nabla_\Gamma f.
                                                               \tag{P5a}
\]
It follows from
\(\frac d{dt}(\nabla u_t\circ\Psi_t)=
\nabla\dot u-(DV)^T\nabla u\).
Thus the printed matrix term needs the gradient of the scalar
field, and general material motion also needs the tangential
normal-transport term. Substitution of
\(\dot u=u'+V\cdot\nabla u\) recovers (P5) independently of the
off-wall extension of V. No restriction such as ∂_νh=0 is hidden.

For the actual zero-trace U_t, ∇_ΓU=0 and f=0, and the fixed-p
Eulerian derivative is -P(hq). Substitute into (P5)–(P6):
\[
 \dot q=-\Lambda(hq)-Hhq+T_\tau q.                         \tag{P7}
\]
No division by q occurs. Its zero set is present in the equality.

For the pulled scalar DtN, hold the reference input f fixed.
The physical boundary input is f◦Φ_t^{-1}. Its material derivative
is zero, so the Eulerian derivative of u_t=P_t f_t has trace
\[
 u'|_\Gamma=-h\Lambda f-T_\tau f .
\]
It is outgoing, hence u'=P(-hΛf-T_τf). In (P5)–(P6), combine
-hΔ_Γf-∇_Γh·∇_Γf=-div_Γ(h∇_Γf), obtaining
\[
 \dot\Lambda f=-\Lambda(h\Lambda f)-\operatorname{div}_\Gamma
 (h\nabla_\Gamma f)-k²hf-Hh\Lambda f
                   +T_\tau\Lambda f-\Lambda T_\tau f.     \tag{P8}
\]
In particular h does not commute through Λ. Formula (P8) is first
proved for smooth input; the next section supplies its operator norm
meaning with two derivatives available on the input.

## 3. The stated Sobolev loss and the remainder

Here are the analytic details used for the upgrade, instead of
inferring all high-order estimates from Kirsch's far-field theorem.
All constants are local in one fixed smooth geometry neighborhood;
a compact smooth path can be covered by finitely many such
neighborhoods. This asserts no universal constant for all CB shapes.

Extend Φ_t to a diffeomorphism Ψ_t equal to the identity near and
outside a large sphere S_R. Put B_t=DΨ_t, J_t=det B_t and
A_t=J_t B_t^{-1}B_t^{-T}. The reference annular exterior is
O_R=B_R\closure(D_0). The pulled variational form is
\[
 a_t(u,v)=\int_{O_R}(A_t\nabla u\cdot\nabla\bar v
                         -k²J_tu\bar v)
                   -\int_{S_R}(T_Ru)\bar v,               \tag{P9}
\]
where T_R is the EXACT outgoing spherical DtN, held fixed.
Solve with prescribed inner trace and zero-inner-trace tests.

The inverse on H¹ is the one used in Kirsch §2: the comparison with
the positive Laplace form is Fredholm (the volume and outer DtN
differences are compact); its kernel vanishes by outgoing uniqueness.
The same argument works on a general smooth annular exterior.
The leading outer spherical eigenvalues are -(ell+1)/R and their
Helmholtz corrections are O((ell+1)^{-1}); this is precisely the
outer-boundary estimate in the read proof. For nearby Ψ_t the
coefficients change by a small operator H¹→(H¹)*, so the inverse
exists by the convergent resolvent series. This also handles
inhomogeneous sources compactly supported away from S_R.

We use the following local elliptic estimate, including its domain:
for m_0≥0 an integer, u with prescribed inner Dirichlet trace f,
equation div(A_t∇u)+k²J_tu=F, and the exact outgoing extension,
\[
 \|u\|_{H^{m_0+2}(O_{R_1})}
 \le C_{m_0}\{\|F\|_{H^{m_0}(O_R)}
       +\|f\|_{H^{m_0+3/2}(\Gamma_0)}
       +\|u\|_{H^1(O_R)}\},\quad R_1<R.                   \tag{P10}
\]
Only sources supported in a fixed smaller region are used here.
For completeness, the estimate is obtained by a finite boundary
flattening cover and a trace right inverse. After subtracting the
lift of f, tangential difference quotients preserve the zero trace.
Testing the differentiated divergence equation against the same
difference quotient with a cutoff bounds its first derivatives by
uniform ellipticity, F and lower derivatives. Commutators contain
derivatives of A_t and lower derivatives of u. Induction provides all
derivatives with at most one normal factor; solving the equation for
the second normal derivative, whose coefficient is bounded away
from zero, supplies the remaining derivatives at each induction
level. Interior cutoff estimates cover the rest of O_{R_1}.
There is no boundary loss at S_R: extend to the true outgoing
solution there and use an interior neighborhood. The trace lift
H^{m_0+3/2}→H^{m_0+2} in the flattened half-space is obtained by
Fourier extension with normal factor exp(-⟨ξ⟩x_n), followed by a
cutoff and partition of unity. Interpolation gives fractional
orders when used in the DtN mapping estimate. This describes the
same elliptic regularity mechanism as the cited paper's classic
shift proof; no finite-regularity endpoint claim from that paper
is needed.

Apply (P10) with m_0=s and f∈H^{s+2}, so in particular the required
H^{s+3/2} trace is controlled. The pulled solutions u_t are uniformly
bounded in H^{s+2}(O_{R_1}) by C||f||_{H^{s+2}}. Choose nested radii
so that the coefficient variations are supported in the smallest
one. Let
L_t=div(A_t∇)+k²J_t. On the fixed reference region,
\[
 L_0(u_t-u_0)=-(L_t-L_0)u_t,\quad
                    (u_t-u_0)|_{\Gamma_0}=0.             \tag{P11}
\]
The right side is O(|t|)||f||_{H^{s+2}} in H^s.
The H¹ inverse and (P10) therefore show the same O(|t|) bound in
H^{s+2} for u_t-u_0. If v solves
L_0v=-\dot L_0u_0 with zero inner trace and outgoing extension, then
\[
 L_0(u_t-u_0-tv)
 =-(L_t-L_0)(u_t-u_0)
       -(L_t-L_0-t\dot L_0)u_0.                           \tag{P12}
\]
For a C² parameter path the two terms are O(t²)||f||_{H^{s+2}}
in H^s. Another application of the same estimate gives the
H^{s+2} Taylor remainder O(t²)||f||_{H^{s+2}}.
This proof is uniform on the input unit ball, rather than
pointwise differentiation followed by an unjustified upgrade.

The pulled scalar normal trace is
\[
 \widetilde\Lambda_t f
  =(\nu_t\circ\Phi_t)\cdot B_t^{-T}\nabla u_t|_{\Gamma_0}.
\]
The coefficient is C² in t with the needed spatial derivatives.
The trace of ∇u_t∈H^{s+1} lies in H^{s+1/2}, hence in H^s.
Equation (P12) proves the claimed C¹ operator map
H^{s+2}→H^s and its local quadratic remainder. Continuity of the
derivative follows by applying the same inverse identity at nearby
base times. C^{s+4} control on Ψ_t with two time derivatives is
more than the coefficient/trace derivatives used here.

Finally the usual order-one DtN bound
Λ:H^{r+1}→H^r for r≥0 follows from the same boundary estimate and
trace, with interpolation between the half-integer input indices
(the base H^{1/2}→H^{-1/2} bound comes from (P9)).
Thus every separate term in (P8) is bounded H^{s+2}→H^s.
Smooth inputs are dense, so the smooth identity extends to that
operator space. We have not used the cancellation of principal
order-two symbols to claim an improved derivative loss.

For fixed smooth p the same inverse calculation gives smooth spatial
source data and the material derivative in each fixed H^s.
For a C² entire p_t, differentiated incident traces are ordinary
products in the same estimates. The Eulerian derivative is
U_t[\dot p_t]-P_t(hq_t); its scattered part relative to \dot p_t
is outgoing. Applying (P5) gives the extra q_t[\dot p_t].

## 4. Density Riccati system and the fixed-input cancellation

Multiply (P8) by j and add \dot j Λ. For τ=0 the HhΛ term
cancels; since Λ=j^{-1}\mathsf D and m=h/j,
\[
 \dot{\mathsf D}=-\mathsf D M_m\mathsf D+\mathcal L.
\]
Likewise (P7) and (P4) give \dot Q=-\mathsf D(mQ).
For τ≠0 the uncancelled density terms are exactly those in
STATEMENT (6), not T_τQ alone. This distinguishes physical scalar
DtN from R019's reference density j_X T_X.

There is a useful independent check on every sign. For any fixed
smooth Helmholtz field a defined across the moving wall, set
a_t=a|Γ_t and b_t=j∂_νa|Γ_t. Pure normal motion gives
\[
 \dot a_t=m b_t,\qquad \dot b_t=\mathcal L a_t.             \tag{P13}
\]
If a is the actual fixed incident p, then
Q=b_t-\mathsf D a_t. Differentiate:
\[
 \begin{split}
 \dot Q
 &=\mathcal L a_t
   -(-\mathsf Dm\mathsf D+\mathcal L)a_t
   -\mathsf Dm b_t\\
 &=-\mathsf Dm(b_t-\mathsf D a_t)=-\mathsf DmQ.             \tag{P14}
 \end{split}
\]
The LOCAL second-order and k² terms cancel against the moving
incident Cauchy data. This is the exact place where they fail to
supply a spare forcing row for the actual source.

Every other fixed entire incident field has (P13) too. A varying
incident field has inhomogeneous terms. Accordingly the homogeneous
q equation alone does not distinguish a pure plane from a fixed
plane-plus-smooth entire illumination; its initial actual q and
the entire geometric DtN family still matter.

Another check separates radiation from the local term. By (P1),
\mathsf D is symmetric for the complex bilinear pairing on dS_0.
Write \mathsf D=\mathsf A+i\mathsf B with real symmetric kernels
(or equivalently real and imaginary parts on smooth real inputs).
Then
\[
 \dot{\mathsf A}=-\mathsf A m\mathsf A+
                   \mathsf B m\mathsf B+\mathcal L,\qquad
 \dot{\mathsf B}=-\mathsf A m\mathsf B-\mathsf B m\mathsf A. \tag{P15}
\]
The Hermitian form of \mathsf B is nonnegative by (P2).
The local term appears in the REAL equation, not as an additional
positive summand of the radiation equation. No inverse of
\mathsf A, \mathsf B or \mathcal L is taken.

## 5. Finite outward path: the full initial-field consumer

Assume precisely the extra nested isotopy hypotheses in the
statement. Since every Γ_t lies outside D_0 or on its boundary,
the initial actual U^0 is defined and smooth at every point used.
On G_t the difference U^0-U_t is outgoing with boundary trace
f_t=U^0|Γ_t. Outgoing uniqueness therefore gives
\[
 U^0-U_t=P_t f_t,\quad
 n_t=\Lambda_t f_t+q_t,\quad b_t=\mathsf D_t f_t+Q_t.        \tag{P16}
\]
Apply (P13) to this fixed Helmholtz field. It gives (7).
This use of actual fields is essential: no well-posed Cauchy
evolution for arbitrary Sobolev initial b is being asserted.
Elliptic Cauchy propagation is not an arbitrary-data bounded ODE.

If the endpoint full far fields agree, Rellich and exterior
continuation give U^0=U_T on the whole connected G_T, so f_T=0.
Conversely f_T=0 makes U^0 the same outgoing fixed-p Dirichlet
scattering solution as U_T on G_T. Thus endpoint equality and
f_T=0 are equivalent here. At t=0 we have f_0=0 by definition.
Neither statement says f_t=0 at intermediate t.

Differentiate the real boundary pairing, using the fixed reference
measure:
\[
 {d\over dt}\operatorname{Re}\int\bar f b
 =\int m|b|²+\operatorname{Re}\int\bar f\mathcal L f .
\]
Surface integration by parts on the COMPLETE closed wall gives
\[
 \int\bar f\mathcal L f
  =\int_{\Gamma_t}h(|\nabla_\Gamma f|²-k²|f|²).
\]
This proves (8). Since U^0 is fixed in space, Reynolds' transport
formula gives
\[
 \int_0^T\int_{\Gamma_t}h\,a(x)\,dS_tdt
       =\int_{\Omega}a(x)\,dx,\qquad
 \Omega=D_T\setminus\overline D_0.                          \tag{P17}
\]
The identity holds also where h=0; no division by h or regular
foliation is required. The normal/tangential decomposition of
∇U^0 and f_0=f_T=0 now give (9).

This is exactly Green's identity for U^0∈H_0¹(Ω) with
(Δ+k²)U^0=0. It leaves the WHOLE complex eigenspace at k² in
place, including every multiplicity. Source matching is still
the exterior compatibility in (P16). A lower bound on the
Dirichlet Laplacian that contradicts k² would exclude that
particular shell, but no such bound follows for general CB.

For comparison, the imaginary part of the same pairing is
constant because m and \mathcal L are real and symmetric.
It is zero initially. Substituting (P16) and (P2) yields
\[
 \operatorname{Im}\int_{\Gamma_0}\bar f Q
     =-{k\over16\pi²}\|\mathcal C_t f\|².                  \tag{P18}
\]
Differentiating this produces the usual mixed radiation/optical
balance, not a new nonnegative term. This records the
Hermitian/conjugation terms that a positivity shortcut would omit.

The far-field derivative itself is
F'_t=-\mathcal C_t(hq_t). For a transported boundary test,
\dot{\mathcal C}=-\mathcal C M_hΛ in pure normal gauge.
Consequently, when time regularity allows,
\[
 F''_t=\mathcal C_t\{2hΛ_t(hq_t)+(Hh²-\dot h)q_t\}.         \tag{P19}
\]
It is a complex cross-source expression, with no sign. Repeated
differentiation does not turn endpoint equality into
F'_t=0. Instantaneous injectivity (from outgoing uniqueness and
the nonvanishing-on-open-patches consequence of ccec) therefore
does not exclude a finite return.

## 6. The attempt to use the precise fixed plane

Let c=d·ν and d_τ=d-cν. Since ∇p=ikdp,
\[
 \nabla_\Gamma p=ikp\,d_\tau,\quad
 \dot p=ikhcp,\quad
 \dot c=-d_\tau\cdot\nabla_\Gamma h,\quad
 \operatorname{div}_\Gamma d_\tau=-Hc.                    \tag{P20}
\]
The last two identities use (P3) with τ=0 and
Δ_Γ(d·x)=-H(d·ν).

For any smooth f, direct product differentiation gives
\[
 \begin{split}
 p^{-1}[-\operatorname{div}_\Gamma(h\nabla_\Gamma)-k²h](pf)
  ={}&-\operatorname{div}_\Gamma(h\nabla_\Gamma f)
       -2ikh\,d_\tau\cdot\nabla_\Gamma f\\
    &+\{-ik\nabla_\Gamma h\cdot d_\tau
                    +ikHhc-k²hc²\}f .                    \tag{P21}
 \end{split}
\]
Put \mathsf B_p=p^{-1}Λp and \mathscr A=\mathsf B_p-ikc.
Differentiating the conjugation adds
[\mathsf B_p,ikhc]. Substitute (P8) and (P21), then
\mathsf B_p=\mathscr A+ikc. The two opposite
\mathscr A h c terms cancel with the commutator, leaving
-2ikhc\mathscr A. The k²hc² and Hhc potentials cancel, and
the remaining -ik∇h·d_τ cancels with -ik\dot c.
The result is exactly (13). This calculation retains all
noncommuting factors.

For the actual source,
q/p=ikc-p^{-1}Λp=-\mathscr A1. In (13) the local differential
part kills 1. This algebra explains why the attempted special
source equation is still homogeneous and why the purely
geometric k² potential cannot be counted a second time.

Now W=U^0/p solves the exact drift equation
\[
 \Delta W+2ik\,d\cdot\nabla W=0 .
\]
Applying (P5) to this fixed function, with that PDE replacing
(P6), gives (10). Differentiate
Re∫_{Γ_t}\bar w z dS_t. The H term cancels the area derivative;
surface integration by parts yields the positive tangential
energy, and the drift gives
\[
 {d\over dt}\operatorname{Re}\int_{\Gamma_t}\bar w z
 =\int_{\Gamma_t}h\{ |z|²+|\nabla_\Gamma w|²
              +2k\,\operatorname{Im}[\bar w(cz+
                            d_\tau\cdot\nabla_\Gamma w)]\}. \tag{P22}
\]
Because w_0=w_T=0, integration gives (11).
The pointwise identity c²+|d_τ|²=1 implies
|cz+d_τ·∇_Γw|²≤|z|²+|∇_Γw|². Thus the explicitly
geometry-compatible bound is
|R|≤2k M^{1/2}E^{1/2}, whence E≤4k²M if E>0.
Here E>0 for the actual nonzero zero-boundary shell field;
E=0 would make W constant, hence zero, contradicting U^0.

The SAME remainder can also be identified without moving
coordinates:
\[
 |\nabla(pW)|²-k²|pW|²
       =|\nabla W|²+2k\,\operatorname{Im}(\bar W\,d\cdot\nabla W).
                                                                    \tag{P23}
\]
Thus the plane normalization has rewritten the old full Green
row exactly. The current R has not been estimated independently.
This matches the fixed-plane limitation already visible in fact
a47c11bc04d476f2; no theorem from that fact is needed to establish
(P23), and we claim no novelty for the resulting weak bound.

## 7. Noncommuting real multiplication: the full retained remainder

Work in pure normal gauge and choose material-constant real
smooth a,b. Since multiplication by m commutes with a and b,
Leibniz expansion gives
\[
 [[\mathsf Dm\mathsf D,a],b]
   =\mathsf DmK_{ab}+K_{ab}m\mathsf D+
                  C_amC_b+C_bmC_a.                      \tag{P24}
\]
For the local term,
\[
 [\mathcal L,a]f
   =-j\operatorname{div}_\Gamma(h\nabla_\Gamma a)f
                         -2jh\nabla_\Gamma a\cdot\nabla_\Gamma f,
\]
and therefore
\[
 [[\mathcal L,a],b]=-2jhM_{\nabla_\Gamma a\cdot\nabla_\Gamma b}.
                                                                    \tag{P25}
\]
Together these give (12) with its nonlocal product intact.

For a=b, the local term is negative multiplication, but the other
product is -2C_amC_a, NOT -2C_a^*mC_a. Complex bilinear symmetry of
\mathsf D gives C_a^top=-C_a; it supplies no conversion of the
full product to a radiation norm with the desired sign.
Even for a real self-adjoint \mathsf D, this term becomes
+2C_a^*mC_a and opposes the local negative term. Hence discarding
the product is not licensed by positivity.

There is a separate exact logical countertest on the SAME wall:
if h≥0 and not identically zero,
\[
 \int_{\Gamma_0}1\mathcal L1=-k²\int_{\Gamma_t}h<0 .
\]
Choose a real cutoff χ supported in a chart where h>0 and
|∇_Γ y^1|>0, and f_N=χ exp(iNy^1).
Then
\[
 \int\bar f_N\mathcal L f_N
   =N²\int hχ²|\nabla_\Gamma y^1|²
                       +\int h|\nabla_\Gammaχ|²-k²\int hχ²>0
\]
for sufficiently large integer N. Equivalently the sine and
cosine tests have quadratic forms summing to this number, so
a positive REAL test exists too. These are tests of an operator
sign claim on the actual wall, not realizable changes of incidence,
not new geometries and not physical counterexamples.

The local form is therefore indefinite. Its zero modes cannot
be deleted; none of (P24)–(P25) divides by a spectral value.
The geometry controls norms such as
||div_Γ(h∇_Γ)||_{H^{s+2}→H^s}, and the DtN bounds control the
full commutator expression, but these upper bounds do not give
a one-sided bound on the correlated actual source. If a or b
is chosen as the spatial function d·x along the path rather
than transported, its material derivative h(d·ν) must also be
retained in \dot K. Section 6 did retain exactly those terms.

## 8. History countercheck, abstract model, and unresolved arrow

R019 N§2 uses the reference density Λ_X=j_XT_X, constructed by
a genuine variational outgoing inverse. R§4 derives actual
normal-graph response with the separate entire-incidence variation;
J§1–3 supplies the corrected regularity, full tangential transport
and real modulus update in its own near-spherical analytic domain.
Those positive mechanisms were read and reused for object/sign
discipline. They are not replaced by an arbitrary boundary operator.
R020's input-derivative correction is respected: no differentiated
product is bounded on an undifferentiated input domain here.

The earlier exact auxiliary entire double-wall family is a
countercheck against any source-insensitive assertion forbidding
all delta-plus-smooth returns. This round has not redone that
construction or the r2b C135 gate. Varying the historical incident
family contributes q[\dot p] exactly as in §3; freezing an
auxiliary incident field keeps a different initial q from the
coefficient-one pure plane. Neither maneuver removes the smooth
part on the same geometry.

The accepted abstract model bac853bef83a2581 has a periodic
strictly positive smoothing generator, uniformly comparable to
a fixed positive smoothing operator, and an exact nonsmooth
delta return with no L² return kernel. It has no specified
wall metric, velocity, actual q or outgoing DtN realizing its
angular path. Thus it is not a counterexample to the complete
physical system derived here. Conversely the present calculation
has not proved that no such realization exists, nor isolated a
violated identity of that exact model. Calling the system
“physical” supplies neither implication. The old A03 endpoint
identity audit remains a separate author-level logical test;
no endpoint reciprocity or optical identity is offered here as
a new premise that bypasses it.

The unpaid arrow is now explicit: control the correlated
phase-current term (P22), or the retained nonlocal commutator
products (P24), for the SAME actual pure-p solution using
geometric information beyond the full shell Green row and
radiation positivity. The available norm estimates give no
such sign. We do not claim this arrow is impossible, only that
the two complete consumers tested in this bounded probe do
not pay it. The original fixed-plane CB uniqueness theorem
remains open in this work.
