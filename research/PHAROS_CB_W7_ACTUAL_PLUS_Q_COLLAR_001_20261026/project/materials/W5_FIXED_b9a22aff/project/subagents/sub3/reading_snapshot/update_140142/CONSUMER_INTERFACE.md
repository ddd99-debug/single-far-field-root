# Current physical response and endpoint consumer

Status: AUTHOR / NOT INDEPENDENTLY REVIEWED. This document proves the sign-sensitive interface changes within the same historical complete-solver/control scope as accepted external W4 fact `bd62f7fad5a34b2f`. It is not a new fact, a new certification of the initial source, or membership in the old ac6 reference class. Source bindings and actual reading ranges are in `READING_DEPENDENCIES.md`.

The original response's positive angle is required by the literal ac6 outer rule and by W3's preservation of that particular cone. It is not required for W3's optical completion or for one sufficiently small, strictly decreasing inner step. Moreover, at the fixed current B there is an explicit real physical profile producing `-V`; no arbitrary observation vector is introduced.

## 1. The response of -f at the current B

Let `B=B_a` be the already executed outer body, `q_B=partial_nu U_B` its actual conormal for the unchanged coefficient-one plane, and `Psi_(af)` the original complete-wall graph map. The physical scalar normal profile is

\[
f_a(\Psi_{af}y)=f(y)\nu_0(y)\cdot\nu_a(\Psi_{af}y).
\]

It is real and smooth. Transport is linear in the reference profile, so replacing `f` by `-f` at this same body gives exactly `-f_a`. With the complete outgoing Dirichlet solver at the current body,

\[
V=\operatorname{Obs}E_B^+(q_Bf_a),
\quad V^-:=\operatorname{Obs}E_B^+(q_B(-f_a))=-V.       \tag{1}
\]

All physical q, normals, areas, the solver and the incident field in this equation are the current ones. This is a real physical linear response, not a phase change of the illumination. In particular `V^-` is nonzero and has the same X, Y and Y2 norms as V. The profile's derivatives and its absence of an open zero patch are unchanged in absolute value.

AC6 (5.7) gives the derivative of the outgoing outer observation in direction `f` as `-V`. The derivative in the real direction `-f` is consequently `+V=-V^-`. Its two-sided complete graph neighborhood already exists: the current height `af` is strictly inside the original bound, and the signed segment `af-sf` stays there for sufficiently small `|s|`. AC6 (5.9) was proved for signed increments on admissible segments, so its absolute remainder and response-Lipschitz constants apply unchanged. Every complete outer inverse, collar and physical-area conversion remains that of the current B. No such outer motion is executed in the W5 path below; (1) supplies the response used by an inner controller.

## 2. Which requirements depend on orientation

For a current inner material E write `R=Obs(U_B-U_E)`, `e=||R||_X>0`, `v=||V||_X`, `gamma=k/(16pi^2)`,

\[
W=\operatorname{Obs}E_B^+(iq_B),\quad
m_B=\int_{\partial B}|q_B|^2dS>0,\quad C_W\ge\|W\|_Y.
\]

For an outgoing observation Z with full FF4 `F_Z`, define the real optical functional

\[
\ell_E(Z)=\operatorname{Im}F_Z(d)
            -2\gamma\Re\int_{S^2}F_Z\overline{F_E},
\]

where `F_E` is the scattered full FF4 of the unchanged original plane at E; define `ell_B` identically with B. The complete Green/FF4 identity and optical law, explicitly restated in the newly read W1 §0 and consumed by W3 §2, give the exact identities

\[
\ell_E(R)=\gamma\|F_R\|_{L^2(S^2)}^2,
\quad (\ell_E-\ell_B)(Z)=2\gamma\Re\int_{S^2}F_Z\overline{F_R},
\]
\[
\ell_B(W)=m_B,
\qquad \ell_B(V)=0.                                 \tag{2}
\]

The last identity is optical tangency of a real physical shape response. By real linearity, `ell_B(-V)=0` as well. Thus all signs in the following calculation are justified for either real current profile, not postulated for a selected vector.

Fix `sigma in {+1,-1}`, put `U=sigma V`, and select

\[
T={eU\over2v},\quad Z=R-T,
\quad \lambda={\ell_E(Z)\over\ell_E(W)},\quad Z_c=Z-\lambda W.
\]

Assume the already used optical reserve

\[
eC_W/m_B\le1/(512\gamma).                            \tag{3}
\]

Since the FF4 L2 norm is bounded by the prescribed observation norm, (2) gives

\[
\ell_E(W)\ge m_B-2\gamma eC_W\ge(255/256)m_B>m_B/2,
\]
\[
|\ell_E(T)|\le2\gamma(e/2)e=\gamma e^2,
\quad |\ell_E(Z)|\le2\gamma e^2,
\quad |\lambda|\le4\gamma e^2/m_B.
\]

Consequently

\[
\ell_E(Z_c)=0,
\qquad \|Z-Z_c\|_Y\le e/128,
\qquad {\|Z_c\|_Y\over e}
 \le{\|R\|_Y\over e}+{\|V\|_Y\over2v}+1/128.         \tag{4}
\]

No pairing `(R,V)` was used. The optical denominator has a positive lower bound for both signs. The initial positive angle in the W4 endpoint statement is therefore a sufficient inherited package, not a necessary optical premise of this calculation.

For the stronger target construction in W3 §10 let `C_W2>=||W||_Y2` and `C_V2>=||V||_Y2`. Then

\[
{\|Z_c\|_{Y_2}\over e}
\le L_2+{C_{V2}\over2v}+{4\gamma eC_{W2}\over m_B},
\qquad L_2={\|R\|_{Y_2}\over e}.                     \tag{5}
\]

No smallness of `e C_W2/m_B` follows from (3); it is a finite separate price.

The literal ac6 rule is different. It sets `a_next=(1/4)(R,V)/v^2>0` and physically moves B. Its signed analogue with `V^-` requires `(R,-V)>mu e v` and also physically moves B. It cannot be executed as a fixed-B W5 successor. Nor do the source endpoints automatically meet its old pulled inner inverse bound `2K_D*` and its old reference-chart position tests. The consumer constructed here is a newly based W3 **inner** step. It retains B and rebuilds its own endpoint data.

## 3. Complete data at an actual source endpoint

Let `E=D_src(t_*)`, where `t_* in [3/5,1]` is an actual finite parameter and `e>0` satisfies (3). The uniform geometry and complete source-family assertions used here are part of the bound W4 result, over the whole retained interval. The following is their new endpoint instantiation; old numerical prices at `D_in` are not copied.

1. The body E is the actual same-root material with the frozen n,h, channel design and illumination. Its channel, reach and current-B gap bounds are positive. The full conormal has actual transverse zero charts and nonzero support annuli. Define its new physical density, reciprocal density, reciprocal q on these annuli, and every fixed derivative price from its actual smooth charts. The uniformly positive margins are the ones in the accepted source-family certificate.

2. At radius45 retain the complete outgoing inverse, complement, all three resonant blocks and all spherical modes. With actual coordinate conversions its bound is of the W4 form `C_design(1+2/(k g_K t_h^2))`. Here `t_h=h^3 exp(-mu_ch/h)` is the original small channel scale, not a W5 time.

3. Independently construct the incoming radius56 inverse on the complete truncated fluid of E. Its weak form is the full gradient-minus-mass form with the exact incoming sphere DtN. Relative to the coercive real gradient/positive trace form, the mass and the sphere multiplier difference are compact; the multipliers differ from `-(j+1)/(56/k)` by `O((j+1)^(-1))`. The imaginary part has one strict sign on every sphere mode. The imaginary energy identity of a kernel element forces all sphere trace coefficients to vanish. Complete sphere extension followed by unique continuation in the entire connected fluid forces the kernel element to vanish. Index zero then gives the inverse. Denote its actual forward norm by `M56(E)`. It is not inferred from the outgoing radius45 inverse.

4. For an ambient displacement supported inside the current B and radius44, pulling back the full weak forms gives `j F^(-1)F^(-T)` and `j`, with `F=I+Db`. The coefficient difference is bounded by its finite C1 price times `||b||_C1`. Choose a positive neighborhood so `M45 c45 ||b||_C1` and `M56 c56 ||b||_C1` are at most 1/4. Shrink its C6 radius by the actual gap, complete reach, q-chart derivative/value margins, nonzero annuli and channel clearances. Complete collar estimates then preserve q in C1; the zero-chart inverse function argument and physical density follow exactly as in W3 §1. Every high order required below is finite and separately priced, rather than asserted uniform from a C6 bound.

5. Choose finite actual-fluid corridors from the new wall cap to the W3 pairing collar. Connectedness supplies paths; a compact path inside the open fluid has positive clearance, and a finite ball cover supplies a finite propagation length. For X accuracy use the sphere47 pairing collar and sphere48 source. For Y accuracy use the source at 45.75/k and the pairing collar around 45.625/k, with the stated W3 positive separations. Each choice uses the separately constructed incoming56 inverse and a finite number of wall/collar/kernel/trace bounds. Shrink the local neighborhood to preserve these corridors.

6. Let `C_B,45` bound the fixed outer total field in the needed radius45 collar, `P45` be the original-plane weak load norm, and `C_obs,2` the complete radius45-to-Y2 observation constant with its positive 0.5/k gap. The difference of total fields is outgoing, so

\[
L_2\le {C_{\rm obs,2}(C_{B,45}+M45(E)P45)\over e}.    \tag{6}
\]

For the endpoint `t_*=1-b eta` with `eta<=1/2`, the denominator is at least `(1241/11724)eta S` by the companion proof. For `t_*=1`, it is at least `(463/2931)eta S`. Neither construction continues an individual total field as an outgoing field or moves the observation norm inward for free.

These constructions yield new finite endpoint constants `C_Q,beta,C_sm,C_mol,j,F4`, or their Y/Y2 versions, before the control and realization frequency are selected. Their potentially large values are recorded; a finite positive-step qualification does not require a favorable comparison of them with a fixed halving advance.

## 4. New real controls with the sign-independent prices

On the endpoint's actual nonzero q annulus, use the real pair `(phi,r)` with physical zero mean `integral r dS=0` and the complete effective response

\[
K_E(\phi,r)=\operatorname{Obs}\left[E_E^+(q\phi)
                  +{i\over4}E_E^+(r/\overline q)\right].
\]

The W3 §3 full incoming dual construction uses the actual incoming56 inverse, actual q and density, and the finite corridors just chosen. Its real physical tests yield, for the optically compatible target `Z_c`,

\[
|\xi Z_c|\le C_Q\|Z_c\|_Y\|\xi\|^{1-\beta}
                                      \|K_E^*\xi\|^\beta. \tag{7}
\]

The optical term vanishes by (4). None of the incoming solve, physical mean-zero test, propagation, real separation, or mollification uses the sign of U. Only the upper bound for the target norm enters, and it is unchanged under `sigma`.

Specifically, the separation/smoothing construction at E gives a new real smooth pair with

\[
\widehat B=(C_Q\|Z_c\|_Y/e)^{1/\beta}128^{1/\beta-1},
\quad s_{\rm sm}=\min\{s_0,(128 C_{\rm sm}\widehat B)^{-1}\},
\]
\[
P_j={\|\phi\|_{C^j}+\|r\|_{C^j}\over e}
\le C_{{\rm mol},j}\widehat B\,s_{\rm sm}^{-j-1},
\qquad \|R+K_E(\phi,r)-T\|_X\le3e/128.              \tag{8}
\]

Physical-density smoothing is `r_s=m^(-1)[rho_s*(m r)]`, so the mean is exactly zero; it is not scalar transport. The scalar ordinary component is smoothed by convolution. Supports stay in the actual annulus by the fixed radius `s_0`. At a zero target/zero price the zero pair can be used, or a harmless positive overbound avoids a reciprocal of zero. If the stronger consumer is chosen, replace the target price by (5), use `C_Q2,beta2`, and the same construction makes (8) an error estimate in Y. Its upstream costs remain explicit.

Equation (7) and the complete finite realization in the next section are the scoped W3 control interface inherited through W4, with their actual hypotheses instantiated here. This document does not newly certify the historical N37 calculus or the original six-root source. No published theorem is added.

## 5. An explicit finite positive inner successor

For clarity the full finite error retained from the W3 realization is displayed. All constants below are rebuilt at E from the pair in (8), the complete outgoing DtN, the actual q/density and finite kernel/atlas derivatives. Let `M2,M3` be the whole graph-ball second/third response derivative bounds. Let `A_h,j,A_g,j` be the normalized carrier/compensator Cj bounds, `a_h=A_h,1`, `a_g=A_g,1`; `C_leak,L` is the full observation leakage constant after L integrations by parts; `C_osc` is the complete outgoing commutator constant, including every cross carrier. Put

\[
C_{\rm nl}=M2(a_ha_g/2+a_g^2/8)
                  +(M3/6)(a_h+a_g/2)^3.
\]

For integer N and positive amplitude delta, set `tau=delta^2/(eN)`. The graph path is

\[
\rho(u)=u\delta\bar h_N
       +\tfrac12u^2\delta^2\bar g_N
       +u^2\tau e\bar\phi,\qquad0\le u\le1,
\]

where `bar phi=phi/e` and the normalized carriers are constructed from `r/e` with their fixed positive cone margin. The real pair, physical zero mean and complete q chart are exactly those required by that construction. The entire path and every auxiliary straight/mixed segment are required to stay in the chosen analytic graph ball. The graph bounds are

\[
G_j=A_{h,j}\delta N^j+(A_{g,j}/2)\delta^2N^{j+3}
                              +\delta^2P_j/N.
\]

The realized endpoint is `R_new=R+tau K_E(phi,r)+E_real`, and

\[
{\|E_{\rm real}\|_Y\over\tau e}
\le C_{{\rm leak},L}N^{1-L}/\delta
 +C_{\rm osc}/(2N)+C_{\rm nl}\delta N^6
 +M2P_1[a_h\delta N+(a_g/2)\delta^2N^4
                                  +\delta^2P_1/(2N)]. \tag{9}
\]

This keeps linear leakage, the full outgoing second order, ordinary square, mixed terms, every cross carrier and the entire graph-ball remainder. The bound along the path is absolute, not divided by `u^2`. The actual graph derivative has integral at most `2G_j`; extension and inverse-composition recursions turn this into actual Eulerian debits. `delta N^3<=1` is retained.

To select one finite step, fix a finite order `s>=6`, positive graph/debit thresholds `zeta_j` through order s, and a positive `tau_cap<=1/4` paying the actual residual/path reserve. Put

\[
p=s+1,\quad L=p+2,\quad a_0=1/2,
\quad\delta=a_0N^{-p},\quad\tau={a_0^2\over eN^{2p+1}}.
\]

Define

\[
C_{\rm err}=C_{{\rm leak},L}/a_0+C_{\rm osc}/2+C_{\rm nl}a_0
 +M2P_1(a_ha_0+a_ga_0^2/2+a_0^2P_1/2),
\]
\[
C_{{\rm geo},j}=A_{h,j}a_0+(A_{g,j}/2)a_0^2+a_0^2P_j.
\]

The explicit finite selector is

\[
N=1+\left\lceil\max\{N_0,1,128C_{\rm err},
 \max_{j\le s}C_{{\rm geo},j}/\zeta_j,
 (a_0^2/(e\tau_{\rm cap}))^{1/(2p+1)}\}\right\rceil.  \tag{10}
\]

Indeed each term in (9) is bounded by its corresponding constant divided by N, each `G_j<=C_geo,j/N`, and `delta N^3<=1`. The positive graph thresholds are chosen small enough to contain all auxiliary segments, preserve the new endpoint margins, and pay the desired Eulerian costs through the finite extension/inverse recursions. This proves a nonempty finite window, with every high-order leakage, DtN, chart and kernel input recorded through the finite chosen L and s. It makes no assertion that `tau` is a fixed macroscopic fraction.

If `r=0`, omit all carriers, N and delta. Set `rho(u)=u tau phi`; choose a positive finite minimum enforcing `tau<=tau_cap`, the finite graph/debit inequalities, and `(M2/2)tau e P_1^2<=1/128`. A zero coefficient imposes no restriction; denominators may be bounded below by one to give a more conservative positive selector. This is the separate ordinary branch.

Combining (8) and (9) in either branch gives

\[
R_{\rm new}=(1-\tau)R+\tau eU/(2v)+\epsilon,
\qquad \|\epsilon\|_X\le\tau e/32.                 \tag{11}
\]

The triangle and reverse triangle inequalities, without any initial angle assumption, give

\[
(1-49\tau/32)e\le e_{\rm new}
                       \le(1-15\tau/32)e,
\qquad0<\tau\le1/4.                                \tag{12}
\]

The new residual is strictly positive and strictly smaller. B, k, d and the plane are fixed because the real ambient path is supported inside B and acts only on E.

If the current angle `theta=(R,U)/(ev)>mu` is also required, (11) yields

\[
\cos(R_{\rm new},U)\ge
{(1-\tau)\theta+15\tau/32\over1-15\tau/32}>\mu.
\]

For the last strict inequality subtract `mu` times the denominator: the numerator becomes

\[
(1-\tau)(\theta-\mu)+\tau(15-17\mu)/32>0,
\]

since `mu<=1/8`. Any desired full-path angle/positivity requirement is paid by shrinking the graph thresholds using the actual strict entry margin and the forward response variation bound; it does not follow just from the endpoint estimate. At the source endpoints certified in the companion document, the sign `sigma=-1` already has an explicit strict margin. An orientation-free consumer may instead keep `sigma=+1`; (12) remains valid even when the original-V angle is negative. That option does not claim a later return to the old ac6 cone.

## 6. Coordinates, prices and the first missing line

The source-block map is always `Theta_t=Phi_src(t)Phi_src(3/5)^(-1)`, with its physical area factor `J_t`. If the new inner control is built at `E=D_src(t_*)`, its subsequent local map `Psi_(u|*)` produces the global cumulative map `Psi_(u|*) Theta_(t_*)`. The physical area factor is `(J_(u|*) composed Theta_(t_*)) J_(t_*)`. This change of local reference does not reset the actual prefix or new costs. A transported phase density would use the reciprocal local area factor; the controls above are freshly built at E.

For the conditional endpoint `t_*=1-b eta`, `eta<=1/2`, (11) of the companion proof preserves (3) because `e_out<e_in/2`. Its positive lower bound pays (6), and (13) pays the angle to the physical `-f_a` response. Every complete geometric, optical, control, smoothing, kernel and finite-realization ingredient of one next step has now been specified. The new normalized strong and control prices may worsen; their finiteness is sufficient for (10), not for a third half-block.

For the unconditional far endpoint `t_*=1`, (15) of the companion proof pays positivity and the `-V` angle. Its optical reserve is also paid directly, without assuming second halving. Let `e_-=||Obs(U_B-U_D*)||` and let `e_W2` be the old actual W2 residual. Equations (1)–(2) of the companion proof give

\[
e_-/S\ge1-b-\eta/16-\eta^2/192\ge1-\eta/3\ge2/3.
\]

The already executed W2 lower comparison, consumed and accepted in W4, is `e_W2>=463 e_-/512`. Therefore

\[
e_{\rm W2}\ge463S/768,
\qquad e_{\rm end}\le S/3\le(256/463)e_{\rm W2}<e_{\rm W2}.
\]

The fixed-B reserve was paid at `e_W2`, so it holds at this far endpoint. The other outer reserves that only become weaker with e also remain paid. Thus this endpoint has a newly requalified finite positive inner successor for every eta in `(0,1]`, within the inherited scope, even though its second-halving comparison with the **different** actual `e_in` remains unproved outside the stated sufficient regime. The old-residual comparison here is used only for endpoint qualification, never as the W5 halving target.

The first missing actual line for the conditional complete source block is a bound `eta<=1/2` for the unchanged frozen instance, or an actual replacement of its norm comparison by the signed inequality (4) in `JOINT_CERTIFICATE.md`. There is no missing sign/optical-tangency line for `-f_a`. Literal old-ac6 membership would additionally require its original inner-reference tests and would not authorize its B-moving rule in W5; it is not the selected consumer here.

No new actual derivative of the source/root transfer is claimed. No external review or fact submission was initiated. Main must include any consumed proposition and its re-instantiated endpoint interface in the one frozen whole-candidate review.
