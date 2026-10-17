# R004 source-affine R1: independent frozen-manuscript audit

RUN_ID: `01a142a8-a0ec-7a13-bc4a-d08725f2f8cf`. Role: fresh NONAUTHOR R1, PDE/complex analysis/source convergence. RH_MODE: `RETHLAS_ONLY`. Requested model pair: `gpt-6-astra` / `ultra`; no child, fallback, model service, Horizon, formalization, Git, or whole-problem verifier was used. T0 and HARD_END remain `2026-10-16T23:24:12Z` and `2026-10-17T03:24:12Z`.

This is an independently reconstructed **model audit of two scoped exact claims**. It is not `RETHLAS_VERIFIED`, a formal proof certificate, canonical claim promotion, or verification of the original uniqueness target. No sibling review, parent discussion, author cross-check report, or historical acceptance label was consulted. This complete first report is to be hashed and frozen before its mathematical findings are sent to the parent.

## 1. Exact claims and disposition

For every original legal nonempty smooth Jordan material, original preselected real `k>0`, coefficient-one incident plane `p=exp(ik d.x)`, actual outgoing scattered field `s`, actual normal derivative `q`, and original complete complex far field `F`, I accept the following two conclusions within their stated scope.

**M001.** With the original fixed global coordinates, `F_m=(2pi)^(-1) integral F(t)e^(-imt)dt`, `lambda_t=(ik/2)e^(-it)`, `mu_t=(ik/2)e^(it)`, `eta=alpha(H,H#)`, and the actual source-action coefficient `K=T-A`,

```
T0(z,w) = (4pi^2)^(-1) integral integral F(t) conjugate(F(s))
          i cot((t-s)/2)
          (exp((lambda_t-lambda_s)z+(mu_t-mu_s)w)-1) dt ds,

K(z,w) = T0(z,w) - sum_(m!=0) sign(m)|F_m|^2.
```

Here the diagonal singularity is removable, `T0` is the entire primitive of `eta` with `T0(0,0)=0`, and the sum is absolutely convergent. The constant is signed. It is not a positive optical norm. Evaluation of the entire invariant at the origin does not evaluate the physical scattered field inside the material.

**M002.** With

```
H(z,w) = (2pi)^(-1) integral F(t)
         exp((ik/2)(e^(-it)z+e^(it)w))dt,
H#(z,w) = conjugate(H(conjugate(w),conjugate(z))),
```

there is no affine complex line in `C^2` contained in the simultaneous zero set of the original `H,H#`. This covers characteristic lines, nonunit complex slopes, unit slopes with nonphysical translation, and physical affine lines. It also excludes affine complex lines from `{H=H#=K=0}`. It does not classify or exclude curved common components.

I found **no unsupported implication within either of these two exact frozen proofs**. No repair is proposed or supplied. The calculations below independently reconstruct the arguments already present in the manuscripts and their bearing chain; they are not a new author theorem offered as its own independent verification.

## 2. Complete read boundary and byte integrity

Every file in the following table was read in full, including sections not ultimately used. Line ranges use PowerShell `Get-Content` line counting. All eight manifest entries matched both expected bytes and SHA256. `raw/manifest_check.json` contains the actual check output. `READ_LEDGER.jsonl` also records the ancillary manifest and instruction reads.

| File | Complete range | Bytes | SHA256 |
| --- | --- | ---: | --- |
| `results/cb2d/CB2D-R001-20261016/reviews/source_affine/frozen/M001_v2.md` | 1-126 | 12547 | `4bb70ee55deab79e8f23997a95b041a39539c7d79bc62f0c7ddb3987c0841d09` |
| `results/cb2d/CB2D-R001-20261016/reviews/source_affine/frozen/M002_v2.md` | 1-120 | 11965 | `19487082ce1f2364af64c017d9eb024483bade5b527fa5a9a8f15c5e8b465b27` |
| `data/cb2d/CB2D-R001-20261016.md` | 1-60 | 3827 | `6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876` |
| `data/cb2d/CB2D-R001-20261016.refs/R003/results/math/M_ACTION_DECK_COCYCLE_002.md` | 1-84 | 6457 | `15eb5b805c2e0255623e5649e854f35304ad32bb6d9db5158676f1e445f56d4a` |
| `data/cb2d/CB2D-R001-20261016.refs/R003/results/lanes/B/SOURCE_ACTION_002.md` | 1-256 | 12725 | `a9c60f0c8f7c7d9d3a813863bb95f4f1e91e0ccab8895d363b6054497bb8a525` |
| `data/cb2d/CB2D-R001-20261016.refs/R002/results/lanes/I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md` | 1-134 | 9018 | `e6f55def0a64e49d7b0180d9492a5f66aed21187eb769c8b5eb896824da801dc` |
| `data/cb2d/CB2D-R001-20261016.refs/R002/results/lanes/N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001.md` | 1-327 | 14771 | `f2f9683713a76ecf89fe7ea2d066152b1ed5b9d6e0161aa29a50f127988890e3` |
| `data/cb2d/CB2D-R001-20261016.refs/R002/results/math/M_GLOBAL_LOG_LIFT_004.md` | 1-143 | 11959 | `780edeb09f6c76a107cc8198fedcbe8857633cd24c04445bf3806caab5e0e1ea` |
| `data/cb2d/CB2D-R001-20261016.refs/R002/results/lanes/I/INTERFACE_CHECK.md` | 1-137 | 10601 | `82b26f58160a90051dbec1908afb752260b5b0a3645b7dd232d411afd61fdb72` |

The last file is an explicitly named dependency of the supplied source chain. Its smooth-boundary regularity mechanism and signed Bessel conventions were read directly. The action-on-`S`, normalization of analytic curves, mixed-corner trace regularity, and outer-wall analyticity conclusions are not hypotheses of the two single-source claims. Thus this audit does not use M008 or the C138/C139 curve constructions and does not certify them indirectly. The physical-line proof is fully reproduced in frozen M002; no separate A-lane acceptance is imported.

## 3. Original-source applicability and the physical period

The original problem fixes `q=partial_nu U` for this very material and plane, with `nu` pointing from material to fluid. It is not a freely selected density. Smooth-boundary local elliptic regularity for a given Helmholtz solution with smooth Dirichlet data gives smooth one-sided `U` and `q` on the compact wall; the difference-quotient and normal-derivative mechanism is supplied in `I/INTERFACE_CHECK.md`, lines 55-59. This regularity uses no inverse at a resonant eigenvalue. In particular `Q=integral_Gamma |q|ds` is finite.

The source sign can be checked directly. For the zero extension `W`, integration by parts in the exterior, whose boundary normal is `-nu`, gives `(Delta+k^2)W=q delta_Gamma`. Since `(Delta+k^2)Phi=-delta`, the field `W-p+Sq` solves homogeneous Helmholtz distributionally on the entire plane. It is smooth by local elliptic regularity and outgoing at infinity, where it equals `s+Sq`. The entire-outgoing uniqueness argument given below makes it zero. Consequently `W=p-Sq`, with exactly the original `p,q`. The leading asymptotic of `(i/4)H_0^(1)(k|x-a|)` has coefficient `e^(i pi/4)/sqrt(8pi kr)`, so

```
F(t) = -integral_Gamma exp(-ik theta_t.a)q(a)ds_a.
```

This sign and constant agree with the frozen problem. Compactness and smoothness justify every source/angular interchange used here. The `J0` angular identity yields the stated entire `H`. It also gives, on the physical slice,

```
integral_Gamma q H# ds
  = -(2pi)^(-1) integral |F(t)|^2dt
  = integral_Gamma conjugate(q) H ds.
```

This equality is the period input; its nonzero magnitude is not the action constant. If `F=0`, each outgoing exterior angular mode vanishes, hence `s=0` in the connected original exterior. The full wall trace would then require the nowhere-zero plane `p` to vanish. Thus the original `F` and `H` are nonzero.

The global complex source construction has an appropriate domain. For `G=C\cl(D)`, `G*` its conjugate, and `a0 in D`, the ratio `(z-a)/(z-a0)` has zero winding on every loop of `G`, for each `a in Gamma`. Its logarithm normalized to zero at infinity is single-valued. The companion logarithm in `w` has the analogous property. The exact Hankel expansion in the supplied I proof is

```
Phi(t) = E_k(t) - J0(k sqrt(t))log(t)/(4pi),
```

where both `E_k` and the power-series interpretation of `J0(k sqrt(t))` are entire in `t`. Substitution into the actual layer gives `U=V-H ell/(4pi)` on

```
X = {(z,w,ell): (z,w) in G x G*,
                 exp ell=(z-a0)(w-conjugate(a0))}.
```

The conjugated kernel uses `E_k^c`, the same logarithm, and `conjugate(q)`. It gives `U#=V#-H# ell/(4pi)`, without calling `U#` outgoing. A positive `z` deck therefore changes **both** actual fields by `-iH/2,-iH#/2`. It is essential to conjugate the physical field, not to introduce a second outgoing problem.

For a Jordan material, the planar exterior has fundamental group `Z`, measured by winding around any interior point. The product has group `Z^2`, and the logarithm cover selects the kernel of `(m,n)->m+n`. This kernel is generated by the physical loop `(1,-1)`. This is ordinary Jordan-exterior topology, not the incorrect assertion that the planar exterior itself is simply connected.

For Helmholtz solutions, direct differentiation gives

```
d alpha(f,g) = -2(g f_zw-f g_zw) dz wedge dw = 0.
```

On a counterclockwise physical wall, `d_minus U=i q ds` and `U=U#=0`. Hence the tangential trace of `gamma` is `i(H#q-H conjugate(q))ds`. Its integral is zero by the source pairing above. Parallel physical exterior loops converge to this trace using only ordinary one-sided physical regularity. Therefore every `X`-period of `gamma` vanishes. Full mixed-corner C1 estimates are not needed for this step. A primitive `Sigma` exists, and for any lift `Q` the actual deck integral

```
b(Q) = Sigma(T_1 Q)-Sigma(Q)
```

is independent of the connecting path. Bilinearity gives `T_1^*gamma=gamma-i eta`, so `db=-i eta`. If `dT=eta`, then `b=-iT+iA=-i(T-A)=-iK`. This checks the **actual** coefficient identification. Shifting the primitive normalizations changes the auxiliary constants compatibly and does not change `b` or `K`.

## 4. Independent reconstruction of M001

### 4.1 Entire primitive and all signed modes

The two algebraic identities

```
i cot((t-s)/2)(lambda_t-lambda_s) = lambda_t+lambda_s,
i cot((t-s)/2)(mu_t-mu_s) = -(mu_t+mu_s)
```

give `dT0=eta`. At the periodic diagonal, the exponent difference is `O(t-s)` uniformly with all field derivatives on compact subsets of `C^2`. Multiplication by the cotangent is therefore removable. The compact double integral defines an entire function and has zero value at the origin. No principal-value convention or missing diagonal constant is needed.

Set `h_m=i^m F_m`. On a real exterior circle the angular representation and the outgoing radial ODE give

```
H  = sum h_m J_m(kr)e^(im theta),
s  = (i/4)sum h_m H_m^(1)(kr)e^(im theta),
H# = sum conjugate(h_m)J_m(kr)e^(-im theta),
s# = (-i/4)sum conjugate(h_m)H_m^(2)(kr)e^(-im theta).
```

The coefficient is fixed mode by mode: multiplying the fixed-order outgoing asymptotic `sqrt(2/(pi kr)) exp(i(kr-m pi/2-pi/4))` by `(i/4)i^m` produces the original far-field constant exactly. No infinite-mode asymptotic interchange is used. For every nonnegative integer `j`, `J_-j=(-1)^jJ_j`, `Y_-j=(-1)^jY_j`, and the corresponding Hankel identities preserve the signed formulas. The zero mode remains present.

### 4.2 Convergence on the allowed exterior loop

Choose `a>0` enclosing the entire compact source. Fourier expansion of its incident kernel gives

```
F_m = -(-i)^m integral J_m(k|a_source|)
                     e^(-im arg a_source)q(a_source)ds,
|F_m| <= Q exp((ka)^2/4)(ka/2)^j/j!,  j=|m|.
```

The value at a source point equal to the origin is understood through the regular polynomial series. This is a factorial bound for the **original** infinite data.

The displayed integer `Y_j` series in M001 consists of a finite singular polynomial, a logarithmic multiple of `J_j`, and an entire factorial series involving `psi(l+1)+psi(j+l+1)`. On a compact lifted annulus `0<c<=|t|<=C` with bounded `log t`, its finite part is bounded by `C'(j-1)!(2/|t|)^j`. Its other terms are bounded by `C''(j+1)(C/2)^j/j!`; their ratio to the singular bound has a factorial-squared denominator and is uniformly bounded. Thus for `j>=1`,

```
|H_j^(1)(t)|+|H_j^(2)(t)| <= C_1 (j-1)!(2/|t|)^j.
```

First derivatives have the same estimate with a fixed polynomial factor in `j`; the single `m=0` term is bounded separately. This derives the needed large-order bound on the actual lifted compact set, not merely on positive real arguments.

Take the fixed loop `z=R exp(i phi), w=R`, `0<=phi<=2pi`, `R>a`. Along its lift, `r=sqrt(zw)` executes a **half radial turn**, and `theta=(log z-log w)/(2i)` increases by `pi`. For a positive angular order, `|r|^(-j)|e^(ij theta)|=|w|^(-j)`; for a negative order it is `|z|^(-j)`. The reflected series interchanges these two denominators. On a small compact neighborhood with `rho=min(|z|,|w|)>a`, all original and reflected terms and first field derivatives are bounded by

```
C(j+1)^N(a/rho)^j.
```

Therefore the series converge normally with their first derivatives on this fixed loop and its neighborhood. The modal representation agrees with the actual physical `s` by its angular Fourier coefficients, and holomorphic uniqueness on an open totally real physical slice identifies its continuation on the connected cover of the **far exterior product**. It is not asserted to converge throughout `G x G*` or through the source.

The incident contribution `alpha(p,H#)-alpha(p#,H)` is closed and entire on `C^2`, so its projected closed-loop period is zero. Hence the actual `b` is obtained by integrating `gamma_s=alpha(s,H#)-alpha(s#,H)` on that fixed allowed loop. This removes an entire period only; it does not delete a regular source remainder or any original boundary condition.

### 4.3 Diagonal, off-diagonal, and limiting constants

For radial factors with opposite signed orders,

```
alpha(f(r)e^(im theta),g(r)e^(-im theta))
  = (2m/r)fg dr + i r(g f'-f g')dtheta.
```

Substitution gives exactly

```
gamma_s,mm = -m|h_m|^2 J_m(kr)Y_m(kr)dr/r,
eta_mm     =  2m|h_m|^2 J_m(kr)^2dr/r.
```

The two angular terms cancel since `H1+H2=2J`; this cancellation is also consistent with the Bessel Wronskian. For `j=|m|>=1`, the signed-order parity and the displayed series give `J_m(t)Y_m(t)=-1/(pi j)+o(1)`. Integrating a shrinking lifted **half** circle has `integral dr/r=i pi`. Consequently the entire extension of the modal deck integral has `b_mm(0,0)=i sign(m)|h_m|^2`, and `K_mm(0,0)=i b_mm(0,0)=-sign(m)|F_m|^2`. The zero mode contributes zero. This small-radius computation concerns one explicit modal expression; no physical infinite series is evaluated inside the material.

For an ordered pair `(m,n)`, use the polarized combination `alpha(s_m,H#_n)-alpha(s#_n,H_m)`. It is closed, and its deck shift is `-i eta_mn`. Its physical-loop period vanishes: if `m!=n`, the angular factor is `e^(i(m-n)theta)`; if `m=n`, the preceding formula has no angular component. Thus its deck integral `b_mn` is well-defined. Changing the input sheet adds an integral of the entire exact form `eta_mn` on a projected closed loop, hence changes nothing. It follows that `b_mn` is single-valued on `C* x C*` and `db_mn=-i eta_mn`.

Let `T0_mn` be the entire primitive of `eta_mn` normalized at zero. Then `b_mn+iT0_mn` is constant, proving entire extension of `b_mn`. Real rotations of `(z,w)` multiply that ordered pair and its deck integral by `e^(i(m-n)beta)`. Evaluating the extended function at the fixed origin forces `b_mn(0,0)=0` for `m!=n`. This is algebraic covariance of modes, not variation of the prescribed physical illumination.

For finite symmetric truncations, summing these results yields the stated formula. For the infinite original field, normal C1 convergence gives convergence of `b_M` on the **one fixed exterior loop**; normal entire convergence of `H_M` gives convergence of `T0_M` by integration along a finite segment. Evaluate `K_M-T0_M` at the exterior basepoint and take the limit there. The factorial coefficient bound makes `sum |F_m|^2` finite. Only afterward evaluate the resulting entire identity at the origin. This closes the passage from finite calculations to the actual invariant without a hidden interior expansion.

## 5. Independent reconstruction of M002

### 5.1 Characteristic lines

If both fields vanish on `w=b`, reflection forces `H` also to vanish on `z=conjugate(b)`. In a bidisk about their intersection, write `H=sum c_jl Z^j W^l`. Both coordinate traces vanish. The Helmholtz equation gives

```
(j+1)(l+1)c_(j+1,l+1)=-(k^2/4)c_jl.
```

Every coefficient reduces to one on a vanishing coordinate axis, so the whole germ is zero. Entire continuation and angular injectivity imply `F=0`, impossible. The vertical characteristic case is symmetric.

### 5.2 Noncharacteristic reflection and nonunit slopes

For `L={w=a z+b}`, `a!=0`, define `sigma(z,w)=((w-b)/a,a z+b)`. In coordinates `u=w-a z-b`, `v=w+a z`, the map fixes `v` and sends `u` to `-u`, while `partial_z partial_w=a(partial_v^2-partial_u^2)`. If an entire Helmholtz solution `f` vanishes on `L`, the even combination `f+f composed with sigma` has zero value and zero `u` derivative at `u=0`. Its power-series PDE recurrence forces every coefficient to vanish. Thus `f composed with sigma=-f`.

Apply this to both fields and conjugate the second identity. Then `H` is odd under both `sigma` and

```
sigma#(z,w)=(conjugate(a)w+conjugate(b),
             (z-conjugate(b))/conjugate(a)),
```

so it is invariant under

```
rho=sigma# composed with sigma
   =(|a|^2z+conjugate(a)b+conjugate(b),
      |a|^(-2)w-(b+a conjugate(b))/|a|^2).
```

If `lambda=|a|^2!=1`, `rho` has a unique fixed point `c`, which is fixed by `sigma` because `sigma rho sigma=rho^(-1)`. In centered coordinates its action is `(Z,W)->(lambda Z,lambda^(-1)W)`. Since `lambda` is positive real and differs from one, invariance forces all entire Taylor coefficients with unequal exponents to vanish. Thus `H` depends only on `ZW`. The centered `sigma` preserves `ZW`, contradicting oddness unless `H=0`. No source-domain continuation is involved in this entire-function argument.

### 5.3 Unit slopes and imaginary translations

If `|a|=1`, put `A=conjugate(a)b+conjugate(b)`. Then `rho(z,w)=(z+A,w-conjugate(A))`, which is translation of complexified physical coordinates by `iv`, where `v=(Im A,-Re A)` is real. If `A!=0`, invariance and the original angular representation give an identically zero Herglotz wave with density

```
(exp(-k theta_t.v)-1)F(t).
```

Herglotz injectivity here is elementary: pure `z` and pure `w` Taylor coefficients recover every nonnegative and nonpositive Fourier coefficient of the continuous density. The real exponential multiplier vanishes in only two directions. A continuous function supported on those two points is zero, contradicting `F!=0`. If `A=0`, the condition `b+a conjugate(b)=0` together with `|a|=1` is exactly that `L` complexifies a real affine line.

### 5.4 Physical lines and reflected-source domains

Let `sigma_real(x)=Rx+t` reflect in that physical line, with `R t=-t`. Oddness of the original `H` and angular injectivity give

```
F(theta)+exp(-ik theta.t)F(R theta)=0.
```

The composition of the **same original field** `s(Rx+t)` is defined in the exterior of the reflected original material. Its far field is `exp(-ik theta.t)F(R theta)`: the radial distance is `r+(R theta).t+O(1/r)=r-theta.t+O(1/r)`. This retains the translation phase and the original two-dimensional normalization. Therefore `s+s composed with sigma_real` has zero far field and vanishes near infinity.

In particular `s=0` on the two distant rays of the reflection line. If the compact original material closure meets the line, take its last point in one oriented direction. Every later point on that line lies in the original exterior. Real analyticity of the restricted exterior solution propagates zero back along the entire open ray. Its boundary limit is zero at that last point, contradicting `s=-p` and `|p|=1` on the complete original wall. This also handles a tangential contact or an infinite set of line intersections; no transversality is assumed.

Thus the connected material closure is a positive distance from the line and lies wholly on one side. Its reflected closure is disjoint. The overlap of the two exteriors is connected: take two disjoint slightly enlarged smooth Jordan collars avoiding the chosen endpoints; modify an arbitrary connecting polygonal path between its first and last contacts with each collar by an outer boundary arc. Each replacement avoids the corresponding original closed material, and disjoint collars prevent the second replacement from undoing the first. Compactness supplies the first and last contacts even for infinitely many intersections.

Unique continuation from infinity now identifies `s` and `-s composed with sigma_real` throughout that overlap. Their open domains cover the entire plane because the material closures are disjoint. The fields therefore glue to a smooth entire-plane Helmholtz solution equal to the original outgoing `s` near infinity.

For clarity, the radiation uniqueness used in both parts of the audit is precisely the finite-order modal argument in frozen M002, lines 93-112. A smooth outgoing Helmholtz field outside a circle has each radial angular coefficient proportional to `H_m^(1)`; the far field fixes that coefficient. Zero far field implies every coefficient vanishes, so Fourier completeness gives the zero exterior field. An entire-plane Helmholtz field has radial coefficients regular at the origin, hence proportional to `J_m`. Since `J_m=(H_m^(1)+H_m^(2))/2` and the fixed-order incoming/outgoing asymptotics are independent, an entire field that is outgoing must have every coefficient zero. Applying this to the glued field contradicts the original nonzero plane boundary trace.

The proof composes one original solution with a Euclidean reflection. It does not solve a new illumination problem, assume equality on a hidden fluid cell, or continue a physical field through its original material without the established open-domain gluing.

## 6. Dependencies, scope limitations, and first unsupported extrapolation

The used chain is: original smooth source and complete boundary conditions; exact source/Herglotz representation and log deck on `G x G*`; original physical pairing; exactness and the identification `b=-iK`; signed Bessel series and fixed-exterior-loop convergence for M001. M002 additionally uses the original `F!=0`, elementary entire Helmholtz reflection, angular injectivity, and the explicitly reconstructed radiation/connected-domain argument. The original resonant kernels are untouched.

The imported special-function interfaces are explicitly stated in the frozen manuscripts: integer series and parity (DLMF 10.2.2, 10.8.1, 10.4.1-3), `H1=J+iY`, `H2=J-iY`, and fixed-order positive-real outgoing/incoming asymptotics (DLMF 10.2.5 and its conjugate). The convergence and continuation consequences needed here were derived from the displayed series. No external search theorem, numerical approximation, or unrecorded source was used. There was no unresolved literature question requiring a new native query.

There is no first unsupported line in either **scoped** theorem. The first unsupported extrapolation toward the proposed corner-tail route is:

> The same actual lifted component cannot have its corner-tail limit supported on a curved common component of `H=H#=K=0`.

Neither a signed computable value of `K` nor the absence of affine common lines establishes this assertion. The report also supplies no mixed-arrival exclusion and no general N2, X2, or original CB2D uniqueness theorem. The construction and access properties of the actual `S` were context, not an extra assumption inserted into either scoped theorem.

## 7. Reproducibility and audit classification

1. Recompute manifest byte lengths and SHA256 for all eight entries; compare `raw/manifest_check.json` and the read ledger.
2. Reconstruct `W=p-Sq`, the angular source pairing, the positive-deck changes of both phases, and the zero physical period. Deduce `b=-iK`.
3. Differentiate the removable-diagonal integral, retain all signed Bessel modes, establish normal C1 convergence on the single exterior deck loop, and compute diagonal half-turn constants and off-diagonal weights before taking the infinite limit at an exterior basepoint.
4. Reproduce the characteristic recurrence, the two affine involutions and their composition, the nonunit-scaling and imaginary-translation arguments, then check the physical last-intersection contradiction and open-domain reflected gluing.

All artifacts are confined to the assigned R1 directory, except the required append-only native memory records. No canonical state file or frozen manuscript was edited. `STATE_DELTA.json` is an audit proposal, not a state promotion. This report is the first independent finding and will remain unchanged after its hash is frozen; any later revision must be a separate report.

Terminal verdict: **PROVED** — solely the two exact scoped claims identified in section 1, at independent model-audit level. Original-target verification remains outside this verdict.
