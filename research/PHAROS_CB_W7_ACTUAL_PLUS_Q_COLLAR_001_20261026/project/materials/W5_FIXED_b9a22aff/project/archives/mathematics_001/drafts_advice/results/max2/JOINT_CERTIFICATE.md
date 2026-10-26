# Joint source-remainder certificate

Status: AUTHOR / NOT INDEPENDENTLY REVIEWED. This is the completed max2 probe, not a W5 fact or a physical obstruction. No verifier was called. The accepted external W4 fact is `bd62f7fad5a34b2f`, at the exact inherited scope and byte bindings in `READING_DEPENDENCIES.md`. W5's fact graph was empty on recall.

The useful conclusions are: an exact ball/cone test retaining the certified correlations; a conditional actual second-block construction when the **unchanged** frozen parameter satisfies `eta <= 1/2`; and explicit constant-error Hilbert families showing that neither the displayed W4 error bound nor the stronger simultaneously retained W1 bound alone implies a universal second half-block. The actual frozen eta has not been bounded above by 1/2 in this probe. The stronger bound was incorporated after main's shared scope update `d5680cc4353f2120`, by a new direct read of the bound W1 §3.

## 1. Actual normalization and the information retained

Work in the real Hilbert space underlying the unchanged physical observation space

\[
X=H^2(\{50/k<|x|<52/k\})\oplus H^2(S^2),
\]

with the original full FF4 and norm. Let the source parameter be `t`, put `c=1-t`, and let `c_*=2/5`, corresponding to the actual W5 input `D_in=D_src(3/5)`. Write

\[
r(c)=R(1-c)/S,
\quad e(c)=\varepsilon_{1-c}/S,
\quad e^{\rm init}=\varepsilon_0/S,
\quad h_0=H/S,
\quad \Delta=(V-V_0)/v_0.
\]

Here `S=s^2||L||_X`, `v_0=||V_0||_X`, `l=L/||L||_X`, `w=V_0/v_0`, `eta=(l,w)>0`, and `mu=eta/8` retain their frozen meanings. In particular the notation `e(c)` in this document denotes a normalized error vector, not a residual norm. Define `E_*=||r(c_*)||=e_in/S`.

The following is the correlated W4 certificate, rather than an independently chosen interval parameter:

\[
b={\eta+(e^{\rm init},w)\over4},\qquad
q=bw+h_0,\qquad
r(c)=cl-q+e(c),                                      \tag{1}
\]
\[
\|e^{\rm init}\|,\ \sup_c\|e(c)\|\le d_0:=\min\{\eta/16,1/32\},
\quad {15\eta\over64}\le b\le{17\eta\over64},
\]
\[
\|h_0\|\le b^2/15\le\eta^2/192,
\qquad \|\Delta\|\le b/15\le17\eta/960.             \tag{2}
\]

The displayed W4 bound was `eta/16`. The stronger `d_0` follows because W1 §3 simultaneously retained `C_R s<=ell eta/32`, `C_R s<=ell/64`, and `E_plus<=min(S eta/32,S/64,d_n/4)`; W4's accepted applicability binds those same uniform constants and the same compact box. Adding the two uniform error contributions gives the stated minimum. The coefficient also satisfies the sharper interval `[(eta-d_0)/4,(eta+d_0)/4]`. The coarse interval in (2) remains valid and is sufficient for the conditional regime below. This new combination is an author derivation to include in the whole review, not a newly registered fact.

The exact pre-conservative bounds also retain the initial norm: if `E_I=||l+e_init||`, then W4 (1.4) implies `||h_0||<b^2/(16E_I)` and `||Delta||<b/(16E_I)`. All subsequent sufficient estimates remain valid with those tighter bounds. The same `h_0` occurs at every parameter; `V/v_0=w+Delta` is also common. Every error is still measured at the physical scale `S`, not at `e_in`.

The exact anchored increment is

\[
d_c=r(c)-r(c_*)=(c-c_*)l+e(c)-e(c_*).                \tag{3}
\]

Thus the actual second-halving inequality is equivalent to

\[
2(r(c_*),d_c)+\|d_c\|^2\le-\tfrac34E_*^2.           \tag{4}
\]

The original-response condition is simultaneously

\[
(r(c_*)+d_c,\widehat v)>\mu\|r(c_*)+d_c\|,
\qquad \widehat v=V/\|V\|.                          \tag{5}
\]

These identities keep the common outer loading in the actual anchor even though it cancels from the increment. A small or zero error increment alone does not settle (4).

## 2. Exact joint endpoint test from the error ball

Fix the actual correlated `b`, common `h_0`, actual direction `vhat`, and actual `E_*`. For a candidate `c` set

\[
x_c=cl-bw-h_0,
\quad \alpha_c=(x_c,\widehat v),
\quad \beta_c=\|x_c-\alpha_c\widehat v\|.
\]

Every residual in the certified ball `x_c+B(0,d_0)` has positive norm, norm at most `E_*/2`, and angle cosine at least `mu` with the original physical `V` if and only if

\[
\|x_c\|+d_0\le E_*/2,
\qquad
\sqrt{1-\mu^2}\,\alpha_c-\mu\beta_c\ge d_0.         \tag{6}
\]

For the strictly acute eligibility inequality use `>` in the second row. This is an exact statement about the stated error ball; it is not a necessary condition on the one actual physical error.

To prove it, the maximal norm over a ball is its center norm plus its radius. The cone `{z:(z,vhat)>=mu||z||}` is the intersection, over unit vectors `u` perpendicular to `vhat`, of the halfspaces

\[
(\sqrt{1-\mu^2}\widehat v-\mu u,z)\ge0.
\]

Each displayed normal is unit. A radius-`d_0` ball lies in every halfspace precisely when the smallest center pairing is at least `d_0`; this smallest pairing is the second left side of (6). Since `mu>0`, that quantity is strictly less than `||x_c||` for nonzero `x_c`. Its lower bound by `d_0>0` therefore also excludes zero from the ball. This proves every assertion in (6).

There is a useful fully scalar sufficient version. Choose bounds `zeta>=||h_0||` and `d>=||Delta||`, with `d<1`, and put

\[
D=d_0+\zeta,
\quad m=\mu\sqrt{1-d^2}+d\sqrt{1-\mu^2},
\quad n=\sqrt{1-m^2}.
\]

The possible directions of `w+Delta` form a cap of angular radius `arcsin(d)` around `w`. This follows from the tangent from the origin to the radius-`d` ball centered at unit `w`; conversely every direction in that cap meets the ball. Requiring the angle to every such direction to be at most `arccos(mu)` gives a cone about `w` of cosine `m`. Here `arcsin(d)<arccos(mu)` for the bounds in (2).

It is consequently sufficient that

\[
\sqrt{c^2+b^2-2cb\eta}+D\le E_*/2,
\qquad
n(c\eta-b)-mc\sqrt{1-\eta^2}>D.                    \tag{7}
\]

This version relaxes the common outer remainder into a ball only after keeping the actual entry `E_*` and actual correlated `b`. It must not be represented as an exact test on the physical family or as allowing `b` to be reselected.

For an explicit interval test, set `U=E_*/2-D` and `A=n eta-m sqrt(1-eta^2)`. If `U>=0`, `U^2>=b^2(1-eta^2)`, and `A>0`, then (7) holds precisely for the intersection of

\[
\left[b\eta-\sqrt{U^2-b^2(1-\eta^2)},\
      b\eta+\sqrt{U^2-b^2(1-\eta^2)}\right]
\]

with `((nb+D)/A,2/5]` and `[0,2/5]`. Empty intersection only defeats this sufficient certificate. The sharper test (6) uses the actual common remainder and response.

## 3. A conditional actual half-block for eta <= 1/2

Suppose, as an additional checked condition on the frozen instance, `0<eta<=1/2`. Choose

\[
c_{\rm out}=b\eta,
\qquad t_{\rm out}=1-b\eta.                         \tag{8}
\]

This is a finite parameter from the already executed outer step, not a new source or root selection. Since `b eta<=17/256<2/5`, it is on the remaining source interval.

Let `D_eta=eta/16+eta^2/192`. At the entry the squared leading norm is decreasing in `b` throughout (2), because its derivative is `2b-4eta/5<0`. Hence

\[
{e_{\rm in}\over S}\ge
B_\eta:=\sqrt{4/25-2907\eta^2/20480}-D_\eta.         \tag{9}
\]

At (8), the leading vector is `-b(w-eta l)` and has norm `b sqrt(1-eta^2)`. Thus

\[
{e_{\rm out}\over S}\le
U_\eta:={17\eta\over64}\sqrt{1-\eta^2}+D_\eta.       \tag{10}
\]

These bounds include the original `S`-scale errors and common `H`; neither error is restarted at the new residual scale. For `0<eta<=1/2`, both `eta sqrt(1-eta^2)` and `D_eta` are increasing. Therefore

\[
2U_\eta+D_\eta
\le {34\sqrt3+25\over256}
< {169\over512}<\tfrac13,
\]

where `sqrt(3)<7/4`. On the other hand,

\[
\sqrt{4/25-2907\eta^2/20480}>\tfrac13,
\]

because at `eta=1/2` this is the integer inequality `2907*225 < 11*81920`. It follows that `2U_eta<B_eta`, and consequently

\[
e_{\rm out}<e_{\rm in}/2.                           \tag{11}
\]

The sign is unfavorable to the original `V`, but favorable to a real physical response already available at the same outer body. In fact `||r(c_out)||<=eta/3`, and

\[
\begin{aligned}
{(R_{\rm out},-V)\over Sv_0}
&\ge b(1-\eta^2)-\eta/16-\eta^2/192
       -(\eta/3)(17\eta/960)\\
&\ge (29/256)\eta-\eta^2/90
 \ge {1241\over11520}\eta.
\end{aligned}                                      \tag{12}
\]

Here `b(1-eta^2)>=45eta/256` used the actual lower bound on the correlated `b`. Since `||V||/v_0<=977/960`, (12) gives

\[
e_{\rm out}\ge {1241\over11724}\eta S>0,
\qquad
{(R_{\rm out},-V)\over e_{\rm out}\|V\|}
\ge {1241\over3908}>\mu.                            \tag{13}
\]

`CONSUMER_INTERFACE.md` proves that `-V` is the response of the real current physical profile `-f_a`, with unchanged illumination and fixed `B`, and gives its full local W3 requalification. It does not import the old ac6 reference-chart predicates onto this source member.

The actual cumulative map and new debit are

\[
\Theta_t=\Phi^{\rm src}_t(\Phi^{\rm src}_{3/5})^{-1},
\quad {3\over5}\le t\le t_{\rm out},
\qquad
c_m^{(5)}\le(2/5-b\eta)C_{{\rm src},m}.             \tag{14}
\]

The Eulerian velocity is unchanged by the fixed right composition. Independent whole-interval source safety, full geometry, complete inverse bounds and positive q-chart margins are supplied by the bound W4 result, not inferred from (11). The W4 reach/velocity subdivision rule can be used unchanged on this shorter interval; thus the number of pieces is finite before execution. All cumulative maps, area factors and inverse conversions start from `D_in`. There is no reversal, replay of W4, or erased prior debit.

This is a **conditional author proposition**, not W5 success: the additional frozen-instance test `eta<=1/2` is presently unpaid, and all newly stated conclusions await the reserved whole-candidate review.

## 4. Far-endpoint orientation and a second sufficient test

At `t=1` put `R_end=R(1)`. For every `0<eta<=1`, not only the preceding regime,

\[
\|R_{\rm end}\|/S\le\eta/3,
\]
\[
{(R_{\rm end},-V)\over Sv_0}
\ge {15\eta\over64}-{\eta\over16}-{\eta^2\over192}
     -{\eta\over3}{17\eta\over960}
= {11\eta\over64}-{\eta^2\over90}
\ge {463\eta\over2880}.
\]

Consequently

\[
\|R_{\rm end}\|\ge{463\eta S\over2931}>0,
\qquad \cos(R_{\rm end},-V)\ge{463\over977}>\mu.      \tag{15}
\]

Thus the original-V angle fails at this endpoint for a quantified reason, while the actual `-f_a` response has a large positive margin.

A sufficient scalar test for its second halving is

\[
\left({35\eta\over48}+{\eta^2\over192}\right)^2
 +{2907\eta^2\over20480}<4/25.                       \tag{16}
\]

It follows from (9) and `2||R_end||/S<=2eta/3`. It holds in particular for `eta<=12/25`: its left side is at most `eta^2[(47/64)^2+1/7]`, and at `eta=12/25` the required integer comparison is `2816496<2867200`. This simpler endpoint costs at most `(2/5)C_src,m`. The regime (8) is stronger, but (15) holds even when neither halving test has been paid.

## 5. Constant-error diagnostics: distinguish the two certificates

### 5.1 The displayed eta/16 certificate only

The following first model satisfies the displayed W4 `eta/16` Hilbert residual/error/outer-response certificate, including its exact initial coefficient correlation. At the parameter used below it does **not** satisfy the sharper `1/32` cap, and must not be cited against that cap. It is not claimed to be the frozen scattering instance or a realization by a physical body.

Let `X=Y=R^2`, let `w,u` be orthonormal, choose `0<eta<=1`, put `l=eta w+sqrt(1-eta^2)u`, and take `S=1/64`, `v_0=1`. For every original source parameter `t in [0,1]` set

\[
\varepsilon_t=-{\eta S\over16}w,
\quad V_u=w\ \hbox{on the outer-step interval},
\quad H=0,
\quad b={15\eta\over64},\quad a=bS.
\]

Then `I=S(l-eta w/16)`, `a=(I,V_0)/4`, and `Q=integral_0^a V_u du=a w`. With `M_out=L_resp=1`, `e_I<=S=1/64` pays both strict reserves `<1/16`. All error and response inequalities hold. In particular this example does not require inherited price constants less than one. There is one common `H` and **zero source-error increment** at every pair of parameters.

For `c=1-t`, the actual vector in this model is

\[
R(c)/S=cl-{19\eta\over64}w.                          \tag{17}
\]

Its minimum norm over `0<=c<=2/5` occurs at `c=19eta^2/64`, which always lies in that interval. For `eta^2=3/4` the minimizer is `57/256`, and

\[
\min_c\|R(c)/S\|^2={1083\over65536},
\qquad E_*^2={4\over25}-{9177\over81920}.
\]

Direct rational subtraction gives

\[
4\min_c\|R(c)/S\|^2-E_*^2={29\over1600}>0.          \tag{18}
\]

Thus **no parameter on the entire remaining source interval halves the actual entry**, regardless of which successor orientation is chosen. The entry pairing with the original `V` is `33eta/320>0`. For example `E_*^2<1/16`, so its entry angle is greater than `33eta/80`, which also exceeds W4's declared `1827eta/12701` lower angle; its residual lower and upper W4 bounds are consistent. More generally the same construction prevents halving whenever

\[
-36100\eta^4+51395\eta^2-16384>0.                    \tag{19}
\]

This open parameter regime contains `eta^2=3/4`. A family of exact constant errors is being used, not a numerical sample table or the zero-error leading model. The initial error changes the executed `b`, and ignoring that change would replace (17) by a different family.

### 5.2 A revised example satisfying min(eta/16,1/32)

Now take `eta=sqrt(3)/2`, `l=eta w+(1/2)u`, with `w,u` orthonormal, and retain `S=1/64`, `v_0=1`, the constant outer response `V_u=w`, and `H=0`. Replace the error by

\[
\varepsilon_t=-S w/32\quad\hbox{for every }t\in[0,1].
\]

Since `eta>1/2`, this exactly obeys the sharper cap `d_0=1/32`. If the two separately retained source and physical error caps are tracked, assign each contribution `-S w/64`; both satisfy `min(S eta/32,S/64)`. As before, `e_I<=S` and price constants `M_out=L_resp=1` pay the displayed unnormalized outer reserves. The abstract scale can be decreased further if additional absolute-size reserves are included; no actual frozen instance is rescaled.

The exact initial correlation now gives

\[
b={\eta-1/32\over4}={16\sqrt3-1\over128},
\qquad A=b+1/32={16\sqrt3+3\over128},
\qquad r(c)=cl-Aw.                                  \tag{20}
\]

The minimizer `c=A eta=(48+3sqrt(3))/256` belongs to `[0,2/5]`, and the squared minimum is `A^2(1-eta^2)=A^2/4`. Meanwhile

\[
E_*^2=4/25+A^2-(4/5)A\eta.
\]

Subtracting gives the strict gap

\[
4\min_c\|r(c)\|^2-E_*^2
={15\sqrt3-16\over1600}>0,                          \tag{21}
\]

because `15sqrt(3)>16`. Therefore no remaining source parameter halves the entry even with the sharper retained error bound, the exact correlated coefficient, common H and identically zero error increment. The entry original-V pairing is `(2/5)eta-A=(48sqrt(3)-15)/640>0`; this diagnostic does not arise from starting in the wrong orientation.

Both examples refute only a universal implication from their explicitly identified residual certificates. They supply no physical obstacle, no lower bound for the frozen instance, and no conclusion about other real controls. The revised example shows that improving only a norm bound on `epsilon_t-epsilon_(3/5)` to zero remains insufficient even after retaining the stronger `1/32` cap: the signed anchor geometry in (4), or other actual physical information, must also be controlled.

## 6. What remains to be paid

The source route would close in the regime (8) after establishing the frozen `eta<=1/2` and incorporating the endpoint construction into the reserved full review. Outside that checked regime, (4) is the precise missing actual norm comparison. The original-V cone is an additional requirement only for a consumer that actually uses it. The independently requalified W3 finite positive-step consumer in the companion document does not require an initial original-V angle.

No statement here differentiates a C0 transfer estimate, selects new n/h, changes B or illumination, or replaces a physical response by an arbitrary observation vector. New source/root loading estimates are left to the carrying author.
