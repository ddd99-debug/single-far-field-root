# N51 — carrying proof and the failed common certificate

AUTHOR_RESEARCH / UNVERIFIED. All new arguments below are internal to
this one object. R39, R22 and N50 are read as author manuscripts and
are not correctness premises. Accepted facts used at their native
scopes are be009316fe50f7a8, 0344a2af43a272ae,
edd0edcc980e8fcc, aa9b6ba2ea9d515f and 3079f11ab880c409.
The symbols, physical problem and observer are defined in S.md.
There is no claim that the unresolved inequalities below hold.

## 1. Exact restricted inverse and its actual receiver factors

Choose the full weak sphere at45/k. This is permitted by be009 P4,
which fixes an arbitrary enclosing sphere and uses its exact outgoing
DtN. Let W_h be the entire zero-cavity-moment subspace, Q_h its
complementary inverse, w_h the three moment-normalized lifts, and
Z_h their full symmetric Schur matrix. The accepted baseline gives

  ||Q_h||≤Q0, ||w_h||_H¹≤W0,
  Z_h=t_h² M_h, M_h=A_m-ik Ghat_h,
  Ghat_h≥g_m I/2, ||M_h^-1||≤2/(k g_m)=R0.             (1)

All spaces use ambient H¹ norms. The complete moment source of each
lift and the opposite source in the complementary field cancel in
the physical solution; be009 P5 is used with those sources intact.

For every fixed compact receiver set K outside C, and for a fixed
exposed zero-wall collar N separated from mouths, the accepted
complete aperture representation is

  w_h/t_h=P_C μ_h, sup_h ||μ_h||_TV<∞.                 (2)

Its source caps shrink to the fixed finite mouth list. The complete
housing Poisson kernel and its first receiver derivatives are bounded
on these separated products. Thus

  ||w_h||_H¹(N)≤L_N t_h,
  ||w_h||_H¹(K)+||γ45 w_h||_H^(1/2)≤L_K t_h.          (3)

This is exactly the localized factor mechanism in accepted R35 P1,
applied also to the fixed exterior receiver sets. It does not bound
w_h/t_h in the cavity. Conjugation gives the incoming version.

For a local functional F supported in N with
|F(z)|≤b||z||_H¹(N), the COMPLETE weak solution is

  R_h F=Q_h(F|W_h)+w_h Z_h^-1 F(w_h).                  (4)

Symmetry and the fixed moments prove the identity by testing against
the three lifts and against W_h. All three moment sources cancel;
there is no additional load or boundary. In (4),
|F(w_h)|≤L_N t_h b. Applying (3) at the output gives

  ||R_h F||_H¹(N)≤(Q0+L_N²R0)b,
  ||R_h F||_H¹(K)≤(Q0+L_K L_N R0)b.                  (5)

For a sphere load F_a(z)=<a,γ45z>, the same calculation replaces
L_N at the input by T0=sup||γ45w_h/t_h|| and b by ||a||. In
particular the actual coefficient-one plane has the fixed datum
a_p=∂r p-T45^+p, and has a uniform local and exterior bound.

The outgoing sphere map γ45u↦(u|A+,F_u) is bounded from H^(1/2)
into Y+. Its complete Green formula uses γ45u and T45^+γ45u.
Every receiver derivative through two has a positive1/k gap, and
every angular derivative through two of exp(-ikω·y) is bounded
on the full S². Integrating the squared estimates pays a constant
C45,+ depending only on k and the fixed radii. It removes no mode.
For total fields subtract the fixed plane before using this map.

These estimates are uniform in h at one finite design. They make
no assertion about an arbitrary forcing F: for a cavity moment
F=ell_j, F(w_h)=e_j rather than O(t_h). Its local/exterior resonant
term can be O(t_h^-1). The unrestricted inverse is still large.

For a supported local ambient displacement V, the exact form
difference satisfies

  |ΔB(u,v)|≤C_B||V||_C¹||u||_H¹(N)||v||_H¹(N).        (6)

Neumann inversion on W_h and the lift equation give
||w(V)-w(0)||_H¹≤Q C_B L_N t_h||V||_C¹. Symmetry gives the exact
two-sided identity
Z(V)-Z(0)=ΔB(w(V),w(0)). Hence
||M(V)-M(0)||≤C_B L_N L'_N||V||_C¹.
Taking a small complex C¹ ball, independently of h, keeps both
the whole complement and M invertible. Their analytic coefficient
maps and the fixed sphere observer give complete first, second and
third local shape bounds. All six original knobs stay fixed during
this local update. This repeats the needed fixed-knob argument;
it does not substitute R35's retuned derivative for this map.

## 2. The48/k adjoint without equating45/k and56/k inverse norms

Let O48 be the outgoing map from H^(1/2)(S48) to X, where radii
in subscripts are in units1/k. It is bounded by the complete
separated sphere Poisson and FF4 kernels. Every real λ in X* has
a complex ψ_λ in H^(-1/2)(S48) such that

  λ(O48 a)=Re<a,conj(ψ_λ)>, ||ψ_λ||≤C48||λ||.          (7)

Take the incoming free single layer

  p_λ(x)=∫_(S48) exp(-ik|x-y|)/(4π|x-y|) ψ_λ(y)dS_y.

It has source -ψ_λδ_S48, is incoming outside that sphere, and is
homogeneous on a neighborhood of the closed45/k ball. The three-unit
separation pays, in the specified Sobolev norms,

  ||p_λ||_H¹(Kext)+||p_λ|S45||_H^(1/2)
    +||∂r p_λ-T45^-p_λ||_H^(-1/2)≤C_tran||λ||.        (8)

Here Kext includes every receiver collar through47.2/k, below the
source sphere. The estimate follows by pairing ψ with the complete
smooth kernels and their required x derivatives. C_tran uses only
the fixed sphere norms, k and the positive separations.

Inside45/k solve the FULL incoming zero-wall problem with the sphere
datum a_λ=∂r p_λ-T45^-p_λ. Use the conjugate of (4), retaining
all three lifts, the whole complement and the conjugate Schur matrix.
Extend it outside45/k by

  v_λ=p_λ+E45^-[γ45v_λ-p_λ|S45].                      (9)

Value and derivative match at45/k by the actual weak boundary
condition. At48/k the derivative jump is -ψ_λ; the correction in
(9) has no jump there. The field is incoming at infinity and zero
on the complete physical wall. Incoming uniqueness identifies it
with N50's actual adjoint. Equations (3),(5),(8),(9) give

  ||v_λ||_H¹(N)+||v_λ||_H¹(Kext)≤C_adj(m)||λ||,        (10)

uniformly in small h. The corresponding original U_D bound holds
on the same sets. No global56/k H¹ estimate was used. K45 and K56
have not been identified, compared in operator norm, or discarded
from a claim about unrestricted data. We have paid a smaller map
whose sources are precisely those needed by every functional in X*.

Green's identity with the outgoing Dirichlet field gives

  λ(Obs E_D b)=Re∫_(Γ_D)b conj(a_λ)dS,
  a_λ=∂νv_λ.                                         (11)

The conjugate of v_λ is outgoing; the bilinear outer Wronskian is
zero. Approximation of ψ in H^(-1/2) justifies (11) without a
pointwise density. The actual complete outer control has the analogous
term -Re(q_B conj(a_B)); it is not replaced by the observation q_D.

## 3. Source widths, local DtN and the rest of the h ledger

On the fixed analytic housing collar, both U_D and v_λ have zero
Dirichlet trace and homogeneous Helmholtz equation. Apply the LOCAL
recurrence proved inside accepted R18 P2–P3. Its finite starting
norm is the local H² norm paid from (10) by the fixed local H²
estimate. Its forcing is zero. Its coefficient, ellipticity and
collar margins are fixed before h. The recurrence gives

  ||D^j q_D||≤A_q B_q^j(j!)^σ,
  ||D^j a_λ||≤A_a B_a^j(j!)^σ||λ||.                    (12)

The growth constants are independent of the solution amplitude;
the full starting amplitude has been replaced by (10) ONLY after
proving (10). No distant wall is asserted Gevrey. For a small local
Gevrey graph the same recurrence uses its actual pulled coefficients.

The accepted exposed source-zero convergence in0344 gives a fixed
limiting invertible real Jacobian. Reduce a real disk and then choose
h small so that its derivative differs from the limiting center
matrix by inverse-weighted norm≤1/4. The contraction
z↦z+L_*^-1(w-Q_h(z)) gives a common q image and actual inverse.
Higher derivatives are paid by the real majorant from R18 P7:

  g=L_inv t+L_inv A_Q(B_Qg)²/(1-B_Qg),
  a_inv=min(1/4,[16(1+L_inv A_QB_Q)]^-1),
  r_inv=a_inv/(2B_Q L_inv).                            (13)

Its contraction and coefficient bounds control every inverse jet.
Products, determinant, positive square root, constant sign of the
Jacobian determinant, and the positive area lower bound give common
μ_h and μ_h^-1 bounds. In the protected annulus, 1/(w1±iw2)
has pair (2/a0,8/a0). Widths are the minimum of these resulting
positive widths and the actual image/support margins. In particular
there is a kernel/testing width τ_K(m)>0 independent of h.

For (11) this already supplies the two real adjoint densities

  A_λ=Re(q_D conj(a_λ)), b_λ=(1/4)Im(a_λ/q_D),
  |A_λ|_(σ,τ_K)+|b_λ|_(σ,τ_K)
    +|μ_hA_λ|_(σ,τ_K)+|μ_hb_λ|_(σ,τ_K)≤C_G(m)||λ||.  (14)

The same restricted inverse also pays the physical response constants
which R18 needs. Here is the full source argument, to avoid treating
R39 as an accepted intermediate theorem. Let C_f be the complete
housing with the same exposed local graph. Choose a fixed collar
cutoff χ=1 on a neighborhood of the phase support, with transition
T separated from that support. D_(h,f) and C_f agree there. For
supported trace b, set u_C=E_Cf b and

  F_b(z)=∫_T A_f[z ∇u_C·∇χ-u_C∇χ·∇z].                (15)

The mass terms cancel, and integration by parts gives the EXACT
identity E_D b=χu_C+R_h F_b. There is no source near the cavity in
F_b, while the COMPLETE R_h in (4) remains in this formula.

The full housing inverse is bounded on the small local graph ball.
For a functional on H¹(T), its housing adjoint is zero-wall and
homogeneous near the phase support. Applying the local recurrence
to that adjoint and using reciprocity bounds every source derivative
of the housing kernel into H¹(T) by A B^j(j!)^σ. Thus every source
derivative of F_y in (15) has that same bound in the local H¹ dual.
Equations (5) and the fixed exterior observer pay its full-D solution
in local H¹ and Y+. Applying the local recurrence once more at the
output gives a smooth correction kernel S_h with

  Λ_D,localized=Λ_Cf,localized+S_h,
  |∂x^α∂y^β S_h|≤A_S B_x^|α| B_y^|β|
                                  (|α|!)^σ(|β|!)^σ.   (16)

All constants are h independent at fixed m. Both commutator terms,
physical dS and incoming conjugates are retained. This also proves
the full-Y+ source-kernel bounds, since χu_C vanishes on the observer.

The finite symbol construction of accepted R18 P8 may now be applied
to the complete housing, with its finite jets and its full inverse.
It retains the exact R^40Λ_Cf remainder. Add the complete smoothing
kernel (16) and its finite derivatives, including the radiative part.
This pays the local finite symbol and C12 kernel constants consumed
by R18 P9. It is not an estimate for arbitrary remote traces.

The analytic local form ball of (6), the complete fixed observer,
and the unchanged original plane give h-uniform local C¹-to-C³
Taylor bounds, with all load, receiver, complement and Schur terms.
R18's carrier/compensator algebra is consequently valid in the
master X with h-independent C_1,C_2,C_3,c,λ,c_T and finite C_j at
this fixed design. Its exact three errors are copied in §7, not
replaced by a single error tolerance. This pays only local exposed
inputs. Complete remote motion retains its own full costs.

## 4. The original-target price, rebuilt on the smaller propagation domain

For completeness the required quantitative testing argument follows.
Choose a real nonnegative cutoff χ supported inside K, one on a
smaller rectangle Q0. A cutoff of order σ0 in (1,σ), constructed
from exp(-t^-p), 1+1/p<σ, has norm finite at every prescribed
radius: CΣ_n(n+1)(C'ρ)^n/(n!)^(σ-σ0). Retain this number.
Let I=∫μ_hχ>0 and c_λ=I^-1∫μ_hχ b_λ. All mean conditions use
this actual density. Put t_λ=||K_h*λ||_(V_h*), Λ=||λ||.

If ρ≤τ_K, the two admissible real tests χA_λ and χ(b_λ-c_λ)
have total norm≤C_testΛ, the latter with exactly zero μ_h mean.
Testing the two slots separately gives
∫μ_hχ A_λ²+∫μ_hχ(b_λ-c_λ)²≤2C_testΛt_λ.
Since a_λ/q=A_λ/|q|²+4ib_λ on the nonzero annulus,

  d_λ:=||a_λ-4ic_λq||_L²(x_h(Q0))
       ≤D_loc Λ^(1/2)t_λ^(1/2).                       (17)

For an arbitrary larger prescribedρ, take Q=(-πR_w,πR_w)²
containing the support and e_n=exp(-in·w/R_w). The real and
imaginary tests χe_n and χ(e_n-I^-1∫μ_hχe_n) cost at most
C exp(a0|n|^(1/σ)), a0=σ(2ρ/R_w)^(1/σ). Integration by parts
using (14) gives the Fourier tail exp(-b|n|^(1/σ)), with
b=(log2)/2(τ_K/(2sqrt(2)R_w))^(1/σ). Parseval at cutoff N gives

  ||μ_hχ A_λ||_2+||μ_hχ(b_λ-c_λ)||_2
   ≤C[t_λ(N+1)exp(a0N^(1/σ))+Λexp(-(b/2)N^(1/σ))].

Absorb N+1 by exp(N^(1/σ)) and balance the two exponentials.
This proves (17) with exponents 1-ϑ,ϑ, where
ϑ=(b/2)/(a0+1+b/2). Zero t_λ is handled by vanishing of all
Fourier coefficients. All cutoff and area costs remain in D_loc.

Let y=v_λ-4ic_λ U_D. On an exposed wall cap it has zero trace and
conormal mismatch (17). Extend it by zero through that cap into
material. Its distributional Helmholtz source is precisely that
conormal times the cap delta. On a small ball of radius R_b with
kR_b<1/4, solve away this source by a zero-Dirichlet auxiliary
coercive solve. The H^(-1) source norm is bounded by the cap L²
mismatch and its actual trace constant. The corrected field is
homogeneous on the full ball and small on a material-side subball.
This imposes no nonresonance on a physical shell or cavity.

Now choose every subsequent ball in G_C, starting at the fluid
side of that cap and ending in the46.8–47.2/k collar. This is
possible because the complete exterior of the fixed torus is
connected. Keep positive clearance from its boundary and from all
mouth caps; the start cap is already separated. Equations (3),(10)
and the plane bound give ||y||≤A_prop(m)Λ on all these balls.
This replaces N50's unneeded global cavity norm.

For a homogeneous Helmholtz field u, exp(kt)u(x) is harmonic in
four real dimensions. Its orthogonal homogeneous expansion gives
||H||_(B_2r)≤||H||_(B_r)^(1/2)||H||_(B_4r)^(1/2).
Physical dimension comparisons cost fixed powers of r and exp(kr).
Repeatedly enlarge and move by≤r. Include the initial wall crossing
and final finite cover in J. The recursive constants are the actual
trace/source bounds and D_(j+1)=C_j(A_jD_j)^(1/2). Therefore

  ||y||_H¹(46.9/k<|x|<47.1/k)
     ≤C_prop A_prop^(1-2^-J) D_loc^(2^-J)
                          Λ^(1-β)t_λ^β, β=ϑ2^-J.      (18)

The small auxiliary solution is added back with its paid bound.
All geometry, coverings and norms are chosen beforeλ and the target.

Green pairing at47/k, below the48/k source, gives for a target Z
homogeneous outside46/k

  λ(Z)=Re∫_(S47)(Z∂n conj(y)-∂nZ conj(y))+4c_λ ell_D(Z).

When ell_D(Z)=0, trace from H²(A+) and (18) yield

  |λ(Z)|≤C_D||Z||_Y+ Λ^(1-β)t_λ^β.                    (19)

C_D=C_trace C_prop A_prop^(1-2^-J)D_loc^(2^-J), enlarged to
include the auxiliary solve and finite cover. It is an explicit
finite recipe; its dependence on the design is retained.

For M=||Z||_Y+, E=||Z||_X>0 and δ=ηE/2, put
B=(C_D M)^(1/β)δ^(-(1/β-1)). Splitting x=t_λ/Λ at
(δ/(C_D M))^(1/β) proves |λ(Z)|≤δ||λ||+B||K_h*λ||.
The image of the fixed-radius V_h ball is compact in X: a diagonal
C∞ subsequence preserves support, exact mean and each partial sum
of the Gevrey norm, and the separated forward map is continuous.
Real separation from that compact convex image plus the closed
δ ball supplies one actual pair of norm≤B. This proves the price
with C_*=2^ν C_D^(1/β), ν=1/β-1. No rough minimizer is later
declared Gevrey.

The scalar projection is also retained. Put γ=k/(16π²),
T=U_D|Γ_B, Q=∂N U_D, and J_B=(Λ_B^+-Λ_B^-)/(2i).
Accepted A36's complete radiation identities give
J_B=γF_B*F_B, Q=q_B+Λ_B^+T, F_BT=-F_R, and
λ_D=i(Q-Λ_B^-T)=iq_B-2J_BT. With χ_B=iq_B,
m_B=||q_B||²_2>0 and d_D=Re∫χ_B conj(λ_D),

  |d_D-m_B|≤2γ||F_Bχ_B||_2 e.

For e≤m_B/(4γ||F_Bχ_B||), d_D≥m_B/2. The same full flux
identity gives ell_D(R)=γ||F_R||²_2, so
α=γ||F_R||²_2/d_D, Z=-R+αE_Bχ_B has ell_D(Z)=0 and
||Z+R||_X≤C_Xe², ||Z+R||_Y+≤C_+e², where
C_X=2γ||E_Bχ_B||_X/m_B and C_+=2γ||E_Bχ_B||_Y+/m_B.
All are fixed B constants; q_B is the actual outer conormal.
Taking e_bar=min(1,m_B/(4γ||F_Bχ_B||),1/(8C_X)) proves S2.
At η=1/8, (19) gives precisely S3 and its17/64 error.
If e=0 use zero controls and no divided expression.

For the ONE selected ordinary control, finite chain rules give
C_j^ord=Σ_(l≤j)C_(j,l)(l!)^σρ^-l. In a physical reference chart
Q_ref has derivative pair (H_Q,C_Q); composition gives
D_comp=2C_Q(1+2H_Q/ρ), r_ord≤(2D_comp)^-1 and
|f composed X_ref|_(σ,r_ord)≤8|χ_ref|_(σ,r_ord)B_f.
These constants are h-uniform here because (12),(13) are. They
are not uniform in the grid spacing.

For a fixed finite design the limiting residual R_*=Pg-Hc is
nonzero: equality with the finite sum of point Poisson columns
would force g=0 on every source-free housing patch, contrary to
the actual nonzero analytic g. The exact full-field concentration
therefore gives e_h≥||R_*||_X/2 for sufficiently small h, and
L_R bounded by its actual fixed-design Y+/X ratio. In particular
this h-uniform price cannot be paid by driving e_h to zero after
the finite source list has been frozen.
## 5. The signed source, its relative norm, and justified derivatives

Here is the source construction needed for the comparison, rebuilt
from the accepted housing kernels. Set R0=32/k, a_B=8/k and let B
be the solid torus of major radius R0 and minor radius a_B. Let
C have minor radius b=a_B-δ, where δ is within the accepted inward
continuation width. With e3=d, write

  Y(θ,φ)=((R0+b cosθ)cosφ,(R0+b cosθ)sinφ,b sinθ),
  J(θ)=b(R0+b cosθ), W=continued U_B, V=U_C,
  g=W|Γ_C, f=(Re g,Im g,cosφ), H0=P_C f,
  c0=(1,i,0)^T, H0c0=P_Cg.

Accepted be009 P1–P2 gives the actual analytic axisymmetric g,
real independence of its first two components, and positive full
ordinary-far-field Gram G0. It also gives
Im(c0*b0)+k||F0c0||²=0, b0=4πF0(-d).

Choose θ_* with Im(conj(g)g')(θ_*)≠0 and g(θ_*+π)≠0.
The first set is a nonempty open set by real independence and
analyticity; the second excludes only an isolated analytic zero
set. For even n, s=2π/n, use shifted nodes
θ_i=θ_*+(i+1/2)s, φ_j=(j+1/2)s, with i,j=-n/2,...,n/2-1,
and rows s²J(θ_i)f(θ_i,φ_j). Put g_*=g(θ_*) and J_*=J(θ_*).
A total O(s⁸) real perturbation makes all directions distinct and
first and third entries nonzero: each row can be perturbed along
a(t,t²,t³), and finitely many polynomial exclusions have at most
three roots each. Choose a≤s⁸/(sqrt(3)n²).

The full Y+-valued integrands J f_j P_Y have four bounded periodic
derivatives, including the full FF4 H² term. This follows directly
from the complete kernel formula
P_y(x)=∂ν_y Φ_k(x-y)-Λ_C[Φ_k(x-·)|Γ_C](y),
its full FF4 formula, the fixed housing inverse and the positive
source-observer gap. Applying (1-∂θ²-∂φ²)² bounds the Fourier
coefficients by C(1+|l|²)^-2. The shifted trapezoidal rule keeps
only frequencies nZ², so its full-column error is O_Y+(s⁴).

Delete the far row p0=(n/2-1,n/2-1), whose endpoint tends to
y_bar=Y(θ_*+π,π), and place the fixed horizontal feedback row
(Reζ,Imζ,0) at y_*=Y(θ_*,0). Let e_src=s³/k.
For a column map H define
ρ(H)=-Im(c0*b(H))/(k||F(H)c0||²), b(H)=4πF(H)(-d).
In a fixed neighborhood of H0, ρ is real smooth with every fixed
derivative bounded, 3/4<ρ<5/4 and G≥G0/2.

The exact feedback is
ζ=-2πe_src³[q_C(y_*)/ρ(H^-+P_y_*(Reζ,Imζ,0))+S^-(y_*)],
Here K_y(x)=∂ν_C,x P_y(x) for distinct housing points x,y, and
S^-(x)=Σ_(p≠p0)(r_p1+i r_p2)K_yp(x) is the complete conormal
sum of all remaining rows.
The accepted off-diagonal kernel has real leading part1/(2πr³)
and smooth imaginary part, with all differentiated remainder orders.
Here are the sums needed for the phase margin. Put A_*=R0+b cosθ_*,
R(u)=(b²u1²+A_*²u2²)^(1/2) and Λ=(Z+1/2)². The positive convergent
sums are a_lat=J_*/(2π)Σ_(l in Λ)R(l)^-3 and
b_lat=3J_*b²/(2π)Σ_(l in Λ)l1²R(l)^-5; put χ_lat=b_lat/a_lat>0.
For a fixed even local cutoff, the shell r≤|u|<2r has at most
C(r/s)² nodes. Therefore s²Σ|u|^-p is bounded by C, Clog(2/s),
or Cs^(2-p) according as p<2, p=2, or p>2.
The real kernel is (2πR(u)³)^-1+O(|u|^-2); its θ observer
derivative is3b²u1/(2πR(u)^5)+O(|u|^-3), and the φ derivative
uses3A_*²u2 instead. In S^-=g_*A_s+E_s take A_s to be the REAL
kernel sum. Oddness cancels the degree-minus-four constant-g
derivative and the linear-g value term. The only surviving leading
phase derivative is the θ term with g'u1²R(u)^-5. Thus
A_s=a_lat/s+O(log(2/s)), dA_s=O(s^-1), E_s=O(1),
∂θE_s=b_lat g'(θ_*)/s+O(log(2/s)), ∂φE_s=O(log(2/s)).
All errors sum by the displayed shell bound; the smooth imaginary
kernel is bounded. The deleted far row costs O(s²), and the total
s⁸ row perturbation at distance≥cs costs O(s^(5-j)) in derivative
order j≤3. It follows that |S^-|≈s^-1, and for
β^-=q_C+ρ(H^-)S^- the phase ratio is
Im(dβ^-/β^-)=χ_lat Im(g'/g)(θ_*)dθ+O(slog(2/s)).
The same shell estimates give ||β^-||_Cj≤C_j s^(-1-j), j≤3,
on the small cell disk. The near balancing changes below preserve
these estimates: their Cj contribution is O(s²)s^(-1-j), and
their derivative phase contribution after division by |β^-| is O(s).
The feedback map has Lipschitz constant≤C e_src³ and maps a
disk of radius C e_src³/s to itself. Thus its unique ζ has size
comparable to s⁸. It is chosen once and is never changed below.

Let w=(n/2-2,n/2-1) be the surviving far neighbor, and let
p+=(0,0), p-=(-1,0). Multiply their WHOLE real three-entry rows by
1+τ, 1+x_+(τ), 1+x_-(τ), respectively. Write their column maps
W_s,V_+,V_-; all have Y+ norm O(s²). The real matrix

  B_s(x)=x_+ α_+K_y+(y_*)+x_- α_-K_y-(y_*),
  α_p=r_p1+i r_p2,

has inverse norm bounded independently of s. Indeed after division
by g_*, its real columns are c/s+O(1), while its imaginary entries
are ±c Im(g'/g)(θ_*)/2+O(s). Its determinant is
-c² Im(g'/g)/s+O(1) and its norm O(s^-1). The O(r^-2) kernel
remainder is real, so it does not spoil the opposite imaginary
leading entries. This uses the complete kernel, not a flat substitute.

With H(τ,x)=H_initial+τW_s+x_+V_++x_-V_-, solve

  x=-B_s^-1{τ α_wK_yw(y_*)
             +q_C(y_*)[ρ(H(τ,x))^-1-ρ(H_initial)^-1]}. (20)

The far forcing is O(s²); the x derivative of the remaining term
is O(s²). For |τ|≤17/16 this contracts a ball |x|≤C s² with
constant≤1/4. It gives positive strengths, |x'|≤Cs².
Differentiating (20) a second time is legitimate for this explicit
finite smooth map. H'=W_s+V_+x_+'+V_-x_-'=O(s²), and
H''=V_+x_+''+V_-x_-''. Move the term linear in x'' to the left;
the inverse has norm≤4/3. The remaining second derivative of
ρ^-1 is O(||H'||²)=O(s⁴). Therefore

  |x''|≤C s⁴, ||H''||_Y+≤C s⁶.                        (21)

The same observation bounds include the full far field at -d,
since H²(S²) embeds continuously in C0 on the fixed sphere.
The complete passive rescaling is c_τ=ρ_τ c0. The real symmetric
matrix solving (A_τ-ikG_τ)c_τ=b_τ is given explicitly by
X=[Re c_τ,Im c_τ], Y=[Re b_τ-kG_τ Im c_τ,
Im b_τ+kG_τ Re c_τ], Q=X(X^TX)^-1/2, T=Y(X^TX)^-1/2,
A=TQ^T+QT^T-Q(Q^TT)Q^T. The optical identity makes Q^TT
symmetric. Thus all three complex equations hold and all six
real entries are paid; this is the accepted be009 interpolation.

Let D=J(θ_*+π)P_ybar f(θ_*+π,π)^T. Smooth separated kernels give
W_s=s²D+O_Y+(s³). Quadrature, deletion, feedback and (20) give

  H_τ=H0-(1-τ)s²D+O_Y+(s³),
  H_τ'=s²D+O_Y+(s³), H_τ''=O_Y+(s⁶).                 (22)

These derivative estimates came from (20),(21), not from
differentiating the first estimate in (22).
Let E0=||F0c0||² and
r_D=[-Im(c0*b_D)-2k Re<F0c0,F_Dc0>]/(kE0),
where b_D=4πD^∞(-d), F_D=D^∞. It is the exact derivative Dρ(H0)[D].
The quotient rule and (21),(22) yield

  ρ_τ=1-(1-τ)s²r_D+O(s³),
  ρ_τ'=s²r_D+O(s³), ρ_τ''=O(s⁴).

Consequently R_src=P_Cg-ρ_τH_τc0 satisfies S4 with
L=Dc0+r_D P_Cg. Its first term has nonzero point-source coefficient
J(θ_*+π)g(θ_*+π). If L vanished on the observer, continuation in
G_C and the trace on source-free parts of Γ_C would force r_D=0;
the nonzero point kernel would then vanish, contradicting its
r^-3 conormal singularity. Hence L_X=||L||_X>0. Put L_+=||L||_Y+.
All constants in the source error and derivative bounds above depend
only on the fixed housing/source functions and θ_*, not n or h.

For physical transfer, freeze this finite row list, directions,
routes and the compact strength interval containing (20). The
actual radii are ell_p h[1+hβ_p(τ)]/k with
β_p(τ)=β_p(0)+μ^-1logσ_p(τ), using the same smoothed-min rounding
at h²/100. Accepted be009 P4 and P7 give the full complement/root
and aperture convergence uniformly on compact β boxes. To also
allow bounded A_τ, its real root contraction has the same uniform
inverse and bounded second u derivative: it gives u_h=O(h³)
uniformly. The ch² holomorphic u estimate transfers the aperture
law to this SAME actual root with error O(h). Thus

  Hhat_h=w_h^phys/t_h → H_τ in Y+,
  bhat_h=4πFhat_h(-d), Ghat_h=Fhat_h*Fhat_h,
  c_h=(A_τ-ikGhat_h)^-1 bhat_h →ρ_τc0,
  U_D=v_h^phys+Hhat_h c_h,
  ||v_h^phys-V||_Y+≤C_bg h³.                            (23)

The Y+ convergence follows by integrating the complete source
kernel and its source derivative against all aperture measures:
e_H≤sqrt(3)(K_0^+e_mass+K_1^+d_ap M_TV). The coefficient error is
e_c≤2(Δ_b+kΔ_G sup|c|)/(k g_min). Therefore a full error is

  E_+(h)=C_bg h³+e_H sup|c|+(sup||H||+e_H)e_c→0.       (24)

Every cap, all three columns, third physical coefficient, full Gram,
original load and background occur in this expression. The compact
uniformity of the accepted aperture limit is a C0 statement; no
τ derivative of (23) or (24) has been inferred.

Choose h once, after n, so that (24)≤s³, its actual C1 exposed
conormal error preserves the source chart margins, and the accepted
positive-channel/root inequalities hold. These are eventual C0
requirements at this finite design. For a=1-τ≥1/16 and
D_res=C_res+1, take s≤L_X/(32D_res). Then

  a s²L_X-D_res s³≤e_h≤a s²L_X+D_res s³,
  ||R_h||_Y+≤a s²L_++D_res s³.

This proves S5 and e_h≈a s². The scalar eligibility e_h≤e_bar
is arranged by the finite n selection. The same positive h meets
all three selected τ states; it is not reduced after an update.

## 6. Finite-design scales in the actual price coefficient

The source zero scale must be included in (19). The exact feedback
keeps β_τ(y_*)=-ρ_τζ/(2πe_src³), of magnitude≈s^-1, while its
nonzero phase gradient is bounded above and below. In a physical
exponential chart scaled by e_src=s³/k, the two real components
of q/β_τ, with the imaginary component divided by e_src, are
C1-close, with error O(s), to (1-|z|^-3,a_τz1).
The real part uses the complete r^-3 kernel; its curvature error
is real. The imaginary Taylor error is bounded by
e_src||β_τ||_C²/|β_τ(y_*)|≤Cs. Smooth radiation costs O(e_src²).
Thus the two model transverse zeros persist with uniform normalized
Jacobian margins. In unscaled q coordinates the z-Jacobian has
singular values≈s² and≈s^-1, and its second z derivative is O(s^-1).

At one zero multiply the input by λ_s L_s^-1, λ_s=σ_min(L_s)≈s².
This matrix has singular values≈s³ and1. On |z|≤κs³ the new
q derivative differs from λ_s I by≤λ_s/32. The physical chart
therefore has singular values≈s⁶/k and≈s³/k. Its q image contains
a disk of radius c s⁵; its physical support has diameter O(s⁶/k)
and contains a disk of radius c s⁹/k. The C0 physical transfer in
§5 is chosen small enough in C1 on these fixed exposed disks to
preserve these bounds. This reproduces the carrying R22 chart
calculation without an additional geometric premise.

Choose the protected q annuli as fixed fractions of this s⁵ disk.
Their positive q minimum and margins are comparable to s⁵. The
physical q-map derivative has norm comparable to s^-4 and its
least singular value to s^-1; thus the actual area in q coordinates
is comparable to s⁵/k². These statements follow by dividing the
q derivative λ_s I by the two physical chart singular values.
They do not compare coordinate area with physical area by fiat.

The protected division width in R18 is≤a0/32=O(s⁵), and the
transport width also takes the minimum with the q-image edge
margin. The resulting τ_K may be smaller. The most favorable
allowed N50 choice is to fix ρ≤τ_K before the target, giving
ϑ=1/2. A larger previously prescribedρ pays the Fourier exponent
in §4, which is no better. For a unit q-profile the finite C1
embedding bound contains ||Dq||/ρ; even the favorable ρ≈s⁵
gives a certificate of order s^-9. These are prices of the declared
norms, not lower bounds on a specially selected height.

For the specific N50 common-radius construction choose its starting
cap ball radius R_b=c_b s⁹/k and its common chain radius
r=c_r s⁹/k, with fixed small positive c_b,c_r. The housing is fixed,
and from that cap there are exterior paths of uniformly bounded
length to the47/k collar. All but the start segment can have fixed
positive clearance. Subdivide into jumps≤r, and cover the final
collar at scale r, attaching paths of the same bounded length.
The maximum number of enlargements satisfies
c0s^-9≤J≤C0s^-9+C1. The lower bound uses the positive distance
from Γ_C⊂{|x|≤40/k} to the47/k collar, and the common jump limit.
The number of covering balls also contributes to C_prop; it does
not improve J or the exponent.

Take certificate bounds C_D≥1; this is a specified majorant choice,
not an assertion about its least admissible value. Since L_R≥1,
S3 gives S6. In particular log(K_cert)≥c 2^(c0s^-9).
The actual e_h has size s² at all three selected states. Hence
e_h K_cert→∞ as s→0 along this INITIAL design selection. The
same conclusion holds atτ=3/4 and15/16: their fixed factors1/4
and1/16 do not offset that growth. The bounded L_R in S5 does not
remove its exponent1/β.

A second direct attempt improves the chains instead of stopping at
this particularly poor common-radius bound. Start with the same
radius r=c_rs⁹/k. In the fixed smooth housing collar move the fluid
ball a bounded number of jumps at its current radius until its
center is at depth ten times that radius. One further three-ball
step doubles the small radius. All required four-balls stay in
fluid. Repeat until a fixed radius r_* is reached, then use a
fixed finite exterior cover and paths to the47/k collar. Curvature
and injectivity margins of the fixed housing permit one r_*>0
independent of s. The initial zero-extension step is unchanged.
Each doubling costs at most q0 enlargements for one fixed integer
q0, and at least one. Thus this explicit variable-radius certificate
has

  log2(r_*/r)≤J_var≤q0 log2(r_*/r)+C,
  1/β_var≥c r_*/r≥c' s^-9,
  log(K_cert,var)≥c'' s^-9.                            (24a)

The dimensional comparisons and local trace constants remain in
its C_D, again majorized by at least one. This removes the double
exponential artifact of the common-radius construction, but its
computed envelope still has e_h K_cert,var→∞. This is a second
specific certificate failure, not a bound for every possible
quantitative continuation method. It also does not say the true
price grows exponentially.

This identifies a failure of the explicit certificate, including
its actual constants and choice order. It is not a lower bound on
the optimal price. It is also not proof that no moderately sized
finite design could work. Nor does it exclude an improved quantitative
continuation estimate or full-wall controls. Merely replacing the
old K_D by an h-independent symbol C(m) misses the factor just
computed. Using source correlation is a different test, below.

## 7. All physical error, width, normalization and geometry tests

Let B_f,B_r be the selected norms, not assumed equal to their upper
envelope. At the current state's actual reference density, r/B_r
is in R18's UNIT profile ball when B_r>0. Its carrier normalization
is λ=1+2C_basis C_L/γ_basis, where C_L bounds the exact solution
of div(L_rJ)=r and γ_basis is the lower positive tensor-basis
coefficient. All depend on the actual metric, q annulus and area.
They are h-independent by §§1–3, but their design dependence has
not been removed. If a common reference density μ_ref is imposed,
first put r_ref=(μ_h/μ_ref)r. Then B_r in the formulas below must
be replaced by its ACTUAL norm B_r,ref≤T_μ B_r, with
T_μ the paid multiplication norm at the requested width. No norm
conversion or physical-area transport is free. At a reference
equal to the current actual base T_μ=1.

For θ in (0,1] set ε=θB_r and use the sign which gives the plus
effective phase response in R. R18's complete absolute error is

  E1=C_1 sqrt(λε) N^(1/2)exp(-cN^(1/σ)),
  E2=C_2 λε/N,
  E3=C_3 λ^(3/2)ε^(3/2)N^(13/2).                      (25)

Its prescribed frequency is N=ceil((A_car log(1/ε))^σ),
A_car=max(1,2/c), ε≤exp(-1), together with the stated N0 and
all epsilon thresholds. The complete Taylor condition is
sqrt(λε)N^(7/2)≤c_T. For θ=1, allocate e/48 to EACH term in
(25). Then the whole phase error is≤e/16. With K_r=B_r/e,
the general allocation ηθe implies

  N≥C_2 λK_r/η,
  θe C_3²λ³K_r³N^13≤η²,
  θe C_3²C_2^13 λ^16K_r^16≤η^15.                     (26)

The last line is S7. The Taylor test independently gives the
combined condition θe C_2^7 λ^8K_r^8≤c_T²η^7.
The first error is retained as
C_1 sqrt(λK_r/(θe)) N^(1/2)exp(-cN^(1/σ))≤η.
These tests are all imposed at the SAME N; the logarithmic choice
also requires C_2λK_r/η≤ceil((A_car log(1/(θeK_r)))^σ).
Taking θ arbitrarily small would not certify a fixed net fraction.

For the actual height and its full DtN compensator, every fixed j
has the sufficient bound

  P_j=C_j[sqrt(λε)N^(j+1/2)+λεN^(j+4)].                (27)

The ordinary height has A_j≤θC_j^ord B_f and local norm
A_G≤θC_ord B_f at the paid r_ord. On the local shape ball the
complete mixed Taylor integral is bounded by
C_mix(A_1²+A_1P_1), retaining the ordinary square and mixed terms.
For a full update choose θ=1, require this≤e/8, and charge any
remaining exact coordinate/transport/tuning residual≤3e/64.
Then17e/64+e/16+e/8+3e/64=e/2. If a different exact parameterization
makes a term zero, that follows from that map, not from this budget.
For generalθ the residual coefficient is |1-θ| plus the allocated
θ-errors. No formula replaces |1-θ| by1-θ outside0<θ≤1.

Same-order output requires a paid width reduction. Before ε choose
a carrier measuring width r_H below its amplitude/source margins.
Let κ=max_j||κ_j||_1 and b=σ(r_Hκ)^(1/σ). The summed exponential
series gives ||H_N||_(σ,r_H)≤C sqrtλ exp(bN^(1/σ)). Compose
through the ACTUAL q map, apply the full supported DtN of §3,
then multiply by the actual reciprocal and curvature. At a resulting
positive width r_ph,

  ||G_N||_(σ,r_ph)≤Cλexp(2bN^(1/σ)),
  ||u||_(σ,r_ph)≤Cλ ε^(1/2)N exp(2bN^(1/σ))            (28)

when λεN≤1, which is included in the Taylor allowance. Fix
0<α<1/2 and Δ=1/2-α. Choose r_H BEFORE ε so that
2b 2^(1/σ) A_car≤Δ/2. Then for L=log(1/ε) and
L≥max(1,(2σ/Δ)²), (28) is at most C'λ ε^α.
This is the same-order absorption calculation; it does not set
s_+=s in R18's order-gap threshold. It shrinks the actual measuring
width and retains all composition/DtN constants. They can grow as
the grid chart shrinks. A profile radius or base radius already
fixed by a reentry class cannot be replaced by r_ph without a
separate reference regraph/width allowance.

For that allowance the exact tubular-coordinate map is
π(X_f+uν_f)-z=u∫_0^1Dπ(X_f+t uν_f)ν_fdt.
Its real inverse is obtained by the same inverse majorant as (13).
The new reference height increment is
[h_C(X_f+uν_f)-f] composed T+f composed T-f,
where T is that inverse. The second term is the integral of Df
along the segment from z to T(z). This retains the missing Df
composition term and gives positive r_ref and a bound C_ref(A_G+P_G).
Required tests are total C^J headroom, local norm headroom,
the exact support margin, the complete C1 isotopy margin, positive
gap/channel bounds, and the actual q-image perturbation margin.

In this exposed witness the channels are untouched and a local
collar may be used; imposing the global h² reach as a necessary
local radius would be wrong. A safe declared cap/extension reserve
uses c s⁹/k and its finite derivative costs, together with the
q-image reserve of order s⁵ after actual C6-to-C1 conversion.
Complete ordinary motion elsewhere has its own full atlas/inverse
and finite regraph costs, and is still permitted. Nothing in (28)
proves those costs small or that the next target is eligible.

Thus all of these tests are real obligations. The sum-only N50
envelope fails already at the amplitude stage for fine grids if
it is used to certify the phase slot; it also supplies no small
ordinary envelope. It cannot be rescued by omitting E2 or E3,
declaring the phase amplitude equal to e, or deleting reference
density transport. A smaller ACTUAL split could still succeed.

## 8. An actual-source secant test with full physical curvature

Fix n and h>0. The literal rounded surfaces depend smoothly onτ:
their defining smoothed minimum has nonzero wall gradient. Its
wall velocity can be chosen as -∂τF ∇F/|∇F|², with compact
cutoffs; at the inner mouths choose the equivalent velocity tangent
to the cavity sphere, using the dual vectors of its two active
defining functions. Both velocities satisfy the exact wall equation.
Patching their overlap preserves that equation. The six real root
is smooth by its uniformly invertible finite derivative. Compose
the radius flow and its actual root map. This gives a smooth full
ambient family Φ_τ, equal to identity outside44/k.

For each fixed spatial j the radius velocity is bounded by
C_j h^(2-2j)|β'(τ)|, with the fixed k conversion. Its flow jets
are bounded by differentiating the flow equation and summing all
partitions; its inverse uses reversed time. Root parameter
derivatives follow by differentiating the entire complementary
weak form and its three pulled moment constraints, then the exact
six root equations. These are finite constants at this h; no
normalized transmission derivative has been assumed. This is the
literal complete-mouth geometry underlying the source test.

On a fixed reference zero-wall space let B(τ) be the FULL pulled
weak operator at45/k. Let K=sup||B(τ)^-1||,
D_j=sup||B^(j)(τ)|| for j=1,2, and L_p=||ell_p||.
The coefficients det DΦ, det DΦ DΦ^-1DΦ^-T and their τ derivatives
compute D_j by finite products of those actual path jets.
The sphere operator and plane load do not change. The full weak
solution satisfies

  B U=ell_p,
  U'=-B^-1 B'U,
  U''=2B^-1B'B^-1B'U-B^-1B''U.                         (29)

The observer is fixed where Φ is identity. Applying its bounded
trace/Green map proves S10. This is a derivative of the exact
physical problem, justified by the inverse identity and ordinary
operator differentiation. It is not a derivative of (24).
Compactness of the parameter interval and the actual full inverse
make the constants finite. The accepted three-block decomposition
gives the usable bound K≤C_m(1+t_h^-2), with the finite pullback
equivalences included. Formula (29) then contains t_h^-6D_1² and
t_h^-4D_2. Local exposed factors do not automatically apply to
these tube, mouth and cavity tuning derivatives.

Let E=E_+(h), and let M_s=C_slope s⁴ bound the source second
derivative from (21),(22). For 0<δ within the actual parameter
interval, the fundamental theorem of calculus applied to the exact
smooth physical and source curves gives

  ||R_h'(τ)-R_src'(τ)||_X
   ≤2E/δ+(K_2(h)+M_s)δ/2.                              (30)

The first term is the difference of the two endpoint errors divided
byδ; each Taylor slope error is at most its curvature timesδ/2.
This is a Banach-valued integral inequality and uses no mean-value
point assertion. Combine it with
||R_src+(1-τ)R_src'||≤C_def s³, proved by (22), to obtain S8.
For M_2=K_2+M_s>0 and E>0 the minimum of its bracket on the
unrestricted positive line occurs atδ=2sqrt(E/M_2) and equals
2sqrt(EM_2). If thatδ exceeds the interval margin, use the margin
and the unoptimized S8. If E=0 the curves agree and their derivative
error is zero; if M_2=0 use the affine-curve case directly.

The exact normal velocity v_τ·ν_D gives
R_h'(τ)=Obs E_D(q_D(v_τ·ν_D)), by differentiating the original
Dirichlet condition. Hence S8 tests a SPECIFIED ordinary control
on the SAME current state, with the path's C^j costs. It is zero
on the exposed housing patch, so it imposes no nonzero local
ordinary Gevrey height there. It can be expensive on the moving
mouths/tuning supports. The small-error inequality tests alignment,
not those remote costs or finite nonlinear execution.

A data-only counterexample marks the missing inference. Choose a
unit outgoing observation z and E_j↓0. The smooth curves
R_j(τ)=R_src(τ)+E_j sin((τ-τ0)/E_j²)z satisfy uniform C0 error
≤E_j, but atτ0 their derivative error is E_j^-1 z and their
curvature norm is E_j^-3. Thus E_j K_2 does not tend to zero.
They are not claimed to be CB scattering curves. They refute only
the attempt to infer derivative convergence from the supplied C0
information. For the actual curves, two direct routes were tried:
the generic full derivative estimate (29) leaves E_+t_h^-6;
the exact normalized source derivative below leaves a specific
unproved aperture-derivative convergence. Neither is a no-go theorem.

## 9. The exact target-specific derivative which could cancel that loss

The following is an implementable test on the actual three columns,
not a demand for an arbitrary-forcing inverse. For the SAME retuned
radius path, define Hhat_h=w_h^phys/t_h on the full observer,
Fhat_h its ordinary far-field columns, b_h=4πFhat_h(-d),
G_h=Fhat_h*Fhat_h and M_h=A_τ-ikG_h. The normalized actual
coefficient is c_h=M_h^-1b_h, and t_h is constant withτ. At this
fixed positive h all derivatives exist by §8. Exactly,

  c_h'=M_h^-1[b_h'-A_τ'c_h+ikG_h'c_h],
  b_h'=4πFhat_h'(-d),
  G_h'=(Fhat_h')*Fhat_h+Fhat_h*Fhat_h',
  R_h'=-(v_h^phys)'-Hhat_h'c_h-Hhat_h c_h'.             (31)

No cross term, third coefficient or derivative of the linked load
is absent. All six real root changes occur through A_τ' and the
actual columns/background. Using A_τ'=0 would be the wrong map.

Let δ0=||Hhat_h-H_τ||_Y+, δ1=||Hhat_h'-H_τ'||_Y+,
and b1=||(v_h^phys)'||_Y+. Point evaluation at-d is bounded by the
full far-field H² norm. Assume only δ0≤1 and that the actual Gram
has its already paid positive lower bound. Since
||H_τ'||+||A_τ'||+|c_τ'|≤C s² by (20)–(22), subtraction of the
two exact matrix equations and (31) gives

  |c_h-c_τ|≤Cδ0,
  |c_h'-c_τ'|≤C(δ1+s²δ0),
  ||R_h'-R_src'||_Y+≤b1+C(δ1+s²δ0).                   (32)

For the second line, subtract the G derivatives explicitly:
||G_h'-G_τ'||≤C(δ1+s²δ0), with the δ0δ1 term absorbed whenδ0≤1.
The inverse difference multiplies the source derivative c_τ'=O(s²).
The remaining load and A' differences have exactly the same orders.
This proves (32), rather than assigning a new name to a target price.
The constants use the fixed source-neighborhood Gram/load bounds,
which are uniform for the grid construction before h is chosen.

The aperture representation makes δ1 a concrete object to test:

  Hhat_h'=P_C(∂τ μ_h),
  ∂τ μ_h includes the density derivative AND the moving-cap
  transport against every smooth housing Poisson test.

The desired comparison is with ∑_p σ_p'(τ)r_p δ_(y_p).
The endpoints and row directions are fixed; the aperture domains
move. One must prove this differentiated concentration in the
source-test norm induced by the full Y+ kernel, including the
transport term, and separately pay the actual background derivative.
Total-variation convergence to point masses is neither needed nor
claimed. C0 concentration (24) gives none of these derivative bounds.

If the concrete tests b1+C(δ1+s²δ0)≤c s²L_X and the already
paid C0 error/source remainder are small at one h, then (32)
proves the ordinary alignment in S9 without the t_h^-6 penalty.
No phase profile is needed at that linear error tolerance. The
six-root/radius finite macro-step and independently specified
reentry geometry must still be charged. This is the new route
suggested by source correlation, and the first missing derivative
estimate is precisely stated. It has not been proved in this round.

## 10. Decision

The local h cancellation DOES cover the adjoint quantities N50
actually uses after its propagation domain and sphere transfer are
reconstructed. The unrestricted inverse remains large. The actual
signed source also pays the larger-domain ratio at the original and
two updated states. Nevertheless the explicit generic price has a
severe design cost, quantified in §6, and supplies no feasible common
N50/R18/R21 instance. Its coarse upper bound is not an optimal-price
lower bound and excludes no physical CB endpoint.

The source-aligned test is worth continuing: it has an explicit
ordinary direction, a proved source derivative, a full physical
curvature formula, and a precise normalized-derivative alternative.
The unpaid products are E_+K_2 in the secant certificate or the
specific derivative errors in (32). Neither can be replaced by
E_+→0 or by a fixed-design constant declared finite.

All conclusions in this packet remain AUTHOR. There is no H,
accepted new fact, full reusable first reentry or exact equal-FF4 pair.
