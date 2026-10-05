# R1 independent first report — C114 / T019 / review_packet001

Terminal verdict: **AUDIT_FAILED**

This is an audit of the exact bytes bound in BINDING.json, not of an intended repair. I read all bytes of STATEMENT.md, PROOF.md, DEPENDENCIES.md and CHECKSUMS.sha256. All three mathematical-file hashes agree with the supplied checksum manifest. No other mathematical source, author result, peer review, historical acceptance, runtime transcript or service result was read. Source-label exposure inside the packet is disclosed in READ_SCOPE.md.

## 1. Separate answers

1. **Claim I is not correct under the literal written hypotheses.** The identification of the displayed meridian normal with the material-outward normal needs an orientation assumption that is not stated. In particular, the statement never requires `0<Q<1`. The exact inverted spherical parametrization below satisfies the written geometric and analytic conditions but reverses the displayed normal. It falsifies (I2). The first unsupported implication is PROOF.md:18, with its purported justification at line 23: a choice of orthogonal direction is asserted to be material-outward, and a “stated outward regular foliation” is invoked although STATEMENT.md does not state one. The same-plane product expansion itself is correct using the actual normal component. The pole regularity and the all-mode upper estimate are sound conditional calculations; the norm estimate does not depend on this orientation sign. Those facts do not make the literal conjunction (I1)–(I3) correct.
2. **Claim II's composed operator estimate is correct in the specified product Hilbert norm.** It assumes the bounded actual center functional, the given identification of physical inputs, and the actual phase column. It gives a bound on `D_t^-1 S_ell` and `D_t^-1 S_ell^-1`, not a bound for a new physical inverse or for the inverse of their composition in the opposite order. The stated off-zero phase term follows for the stated translated-and-rephased field operation.
3. **Neither claim establishes any new real correction or state.** Even if the orientation defect were resolved in a newly frozen object, an upper bound on one coefficient and a coordinate shear would not supply the full real range, finite compatibility, physical flux reserve, or nonlinear step. No favorable actual coefficient or protected state advance is proved here. This is not a conclusion of nonexistence or unreachability.
4. **One Part III identity is additionally under-specified.** The exact old-inverse formula at PROOF.md:110 cannot be reconstructed from this packet because `lambda`, the map `d`, `D_lambda d`, `Kcompat`, and the defining old augmented inverse relation are not supplied. Labelling the formula conditional correctly limits its use, but does not establish its normalization, sign or factor `1/t0`. This defect is separate from the proofs of the two displayed norm estimates.

No service acceptance, final nonauthor acceptance, global novelty, or global CB/SC conclusion is asserted.

## 2. Exact scope and hypotheses reconstructed

The normalized incident field is the coefficient-one plane `p(x)=exp(i x3)`, with `k=1,d=e3`. The intended physical restoration is `x=Oy/k`, `Oe3=d`; amplitude remains one. The calculations below use the normalized variables and exactly the product norm specified in Claim II. An additional change of units or norm is not silently norm-preserving.

`A` is a smooth bounded axial material with connected whole exterior. `B` is a smooth enclosing material, and its whole boundary is at positive separation in A's fluid. With real conjugation-symmetric holomorphic `Phi`, the surfaces are

```
M_r = [Phi(r exp(i theta))-Phi(r exp(-i theta))]/(2 i r sin theta),
J_r = Phi'(r exp(i theta)) Phi'(r exp(-i theta)),
Z_r = [Phi(r exp(i theta))+Phi(r exp(-i theta))]/2,
X_r = (r M_r sin theta cos phi, r M_r sin theta sin phi, Z_r),
boundary A = X_Q,   boundary B = X_1.
```

The statement assumes embedded regular full surfaces, positive real-angle `M,J`, nonzero analytic branches on the required ellipses, regular polar continuations, and analytic continuations of the actual axisymmetric field and traces. It does **not** explicitly specify `Q<1`, an outward conformal orientation, or an outward regular foliation connecting the two levels. The range condition it does give is `H>0, epsilon>0, sigma=H-log(1/Q)>0`.

The actual outgoing scattered field is `s=P_A[-p|A]`; `P=c(p+s)`, with `c=exp(-i chi*)/zeta*`, `zeta*=u*+i/10`. The source coordinates are real, so `c` is a nonzero constant and coefficient reflection sends it to its complex conjugate. The actual traces are `fP=P|B`, `bP=partial_nuB P`, with material-outward normals.

For normalized zonal harmonics, the squared Hilbert norm is

```
||f||_(A_tau^r)^2 = sum_(l>=0) exp(2 tau l)(l+1)^(2r)|f_l|^2.
```

Reflection is coefficient reflection `#`, so `Re_a f=(f+f#)/2`, `Im_a f=(f-f#)/(2i)`. These are analytic extensions of real and imaginary parts on the real interval, not pointwise conjugation at complex arguments.

The supplied, unproved-for-this-geometry operator hypotheses are exactly

```
E=Tr_B P_A : A_(sigma+3epsilon)^(17/4) -> A_(H+3epsilon)^(17/4),
||E|| <= K_E,
T_B : A_(H+2epsilon)^(17/4) -> A_(H+2epsilon)^(13/4),
||T_B|| <= L_B.
```

`T_B` is B's own outgoing physical material-normal map. Its actual area conversion is included in `L_B`. Neither bound is a consequence of forward uniqueness alone. The input norm is `Gp=||p|A||_(A_(sigma+3epsilon)^(17/4))`. No smallness, uniformity over geometries, reciprocal bound, lower singular-value margin, or numerical value of these supplied constants is assumed or proved.

Claim II additionally assumes `0<t0<1`, `t0/2<=t<=(1+t0)/2`, `beta=(1-t)/(1-t0)`, `ell=(t-t0)/(1-t)`, an attained background with the actual column `C_chi=-i t0 fP`, and the bounded real functional

```
ell_c(h_A)=Vol(A)^-1 integral_boundaryA x3 h_A dS
```

at a centered A. There are two real normal input spaces and four real source coordinates. `S_ell` adds `(ell/t0)ell_c(h_A)` to phase only; `D_t^-1` divides both wall inputs and u by beta, multiplies phase by `t0/t`, and leaves `dc` fixed. These are explicit conditional coordinate operations.

## 3. Reflected-product reconstruction and the orientation defect

Write `mu=cos theta`, `rho=M sqrt(1-mu^2)` on B, and let `nu_d^act` denote the actual normal's axial component. Since the geometry is reflection-real,

```
p_n=i nu_d^act p_B,       (p_B)_mu=i Z_mu p_B,
bP=c(i nu_d^act p_B+s_n), fP_mu=c(i Z_mu p_B+s_mu).
```

Thus

```
Im_a(bP# fP_mu)
 = |c|^2 [Z_mu Re_a(s_n# p_B)
          -nu_d^act Re_a(p_B# s_mu)+Im_a(s_n# s_mu)].
```

Both cross signs are correct: `Im_a(i a)=Re_a a`, `Im_a(-i a)=-Re_a a`. The direct term is `nu_d^act Z_mu p_B# p_B=nu_d^act Z_mu`, because `p_B#=exp(-iZ)` and `p_B# p_B=1`. It is reflection-real. This cancellation uses the same coefficient-one incident plane in both factors. It neither suppresses the outgoing response nor permits choosing it freely.

Conformality gives the unsigned metric identity

```
L^2=rho_mu^2+Z_mu^2=J/(1-mu^2),   L=sqrt(J)/sqrt(1-mu^2)>0
```

on the real open meridian. It determines a unit normal only up to a constant sign on a connected regular surface. Introduce the diagnostic sign `epsilon_o` by

```
nu^act=epsilon_o (Z_mu e_rho-rho_mu e_z)/L,
epsilon_o in {+1,-1}.
```

This is an audit of which direction was selected, not a modification of the frozen statement. Solving the actual derivative equations gives

```
s_n=epsilon_o (Z_mu s_rho-rho_mu s_z)/L,
s_mu=rho_mu s_rho+Z_mu s_z,
nu_d^act=-epsilon_o rho_mu/L,
Z_mu s_n-nu_d^act s_mu=epsilon_o L s_rho,
Im_a(s_n# s_mu)=epsilon_o L Im_a(s_rho# s_z).
```

Consequently the transverse reflected-product identity has the factor `epsilon_o M sqrt(J)`. The actual inversion is

```
s_rho/rho
 = epsilon_o Z_mu/(M sqrt(J)) s_n
   +[(1-mu^2)M_mu/M-mu]/J s_mu,
s_z
 = epsilon_o [mu M-(1-mu^2)M_mu]/sqrt(J) s_n
   +(1-mu^2)Z_mu/J s_mu.
```

The frozen (I1)–(I2) select `epsilon_o=+1`. PROOF.md:23 does not establish that selection from the stated assumptions. A positively oriented round example fixes the sign for that example only. Extending it to a family requires the claimed outward orientation/family to be an actual hypothesis or a proved consequence with the necessary parameter ordering.

### Exact counterexample to the literal normal formula

Take `Q=2` and `Phi(w)=-1/w`, holomorphic on every finite annulus that avoids zero. Direct substitution gives, for every positive r,

```
M_r=r^-2,    J_r=r^-4,    Z_r=-mu/r,
X_r=r^-1 (sqrt(1-mu^2) cos phi,
          sqrt(1-mu^2) sin phi, -mu).
```

Thus A is the radius-`1/2` ball, B is the radius-1 ball, and B encloses A with positive separation. Both surfaces and poles are regular, the displayed `M,J` are positive and nonzero, and the meridian coefficients are entire in mu. For every `H>0`, `sigma=H+log 2>0`. The actual material-outward normal on B is

```
nu^act=sqrt(1-mu^2)e_rho-mu e_z.
```

The packet's formula instead gives `nu_d=mu`; its asserted vector normal is the inward one. The actual inversion on this sphere is

```
s_rho/rho=s_n-mu s_mu,
s_z=-mu s_n-(1-mu^2)s_mu,
```

whereas frozen (I2) gives `-s_n-mu s_mu` and `+mu s_n-(1-mu^2)s_mu`.

This discrepancy is not eliminated by the actual outgoing solution. Put `a=1/2`. The spherical mean of the incident trace on radius a is `sin(a)/a`. Averaging the Helmholtz equation and using the outgoing radial solution shows that the spherical mean of s for `r>a` is

```
s_bar(r)=-sin(a) exp(i(r-a))/r.
```

Therefore `s_bar'(1)=-sin(a) exp(i(1-a))(i-1) != 0`. The actual `s_n` on B is not identically zero, so the two formulas for `s_rho/rho` cannot coincide. This is an exact analytic sign counterexample, not a numerical scattering experiment or a proposed double-zero state.

The conditional analytic-operator hypotheses do not exclude these spheres. To check this without a numerical value, use the outgoing radial functions

```
h_l(r)=(-i)^(l+1) exp(ir)/r
       sum_(m=0)^l [(l+m)!/(m!(l-m)!)] [i/(2r)]^m.
```

They give the diagonal transfer `h_l(1)/h_l(a)` and normal eigenvalue `h_l'(1)/h_l(1)`. The finite-polynomial identity

```
|h_l(r)|^2=r^-2 sum_(m=0)^l c_(l,m) r^(-2m),
c_(l,m)=[(l+m)!/(l-m)!] binom(2m,m)/2^(2m)>0
```

shows the transfer ratios are bounded for `a=1/2`. The extra input weight contributes `exp((H-sigma)l)=2^-l`. Also `c_(l-1,m)<=c_(l,m)` and

```
h_l'(1)=h_(l-1)(1)-(l+1)h_l(1)   (l>=1)
```

give `|h_l'(1)/h_l(1)|<=l+2`; the `l=0` value is `i-1`. Hence a finite `K_E` and a finite order-one `L_B` exist at all the displayed widths. The incident spherical coefficients decay factorially, so its norm and the required trace continuations have arbitrary finite analytic width. No finite-mode truncation or favorable numerical estimate is used in this consistency check.

If the author intended the conventional additional condition `0<Q<1` together with an outward conformal parametrization, this example would be excluded. That is a qualification about a different, explicitly specified object, not acceptance of the bytes audited here. I have not edited the packet or approved a carrying repair.

## 4. Poles, widths, orders, and multiplier normalization

The polar issue is distinct from the orientation issue. After including the actual constant normal sign, the derivative inversion contains no division by `1-mu^2`. The factors `1/M`, `1/J`, `1/sqrt(J)` are legitimate on the stipulated nonzero analytic branches with the spare domain margin. The costs of these reciprocals are explicitly retained in `C1,C2,C3,Cnu`; none is claimed uniformly small.

An analytic rotationally invariant field near the physical axis has the local form `S(rho^2,z)`. Therefore `s_rho/rho=2 partial_1 S` has a regular limit. The displayed nonsingular formulas give its continuation at both poles and throughout the common analytic domain. There is no extra polar tail or loss hidden here.

I independently obtain the following width accounting, with `q=17/4` and `p0=1/4`:

| Quantity | Input / operation | Resulting domain or order |
| --- | --- | --- |
| `s_B` | `-E(p_A)` | norm at `H+3epsilon`, order `17/4`, bounded by `K_E Gp` |
| scalar `s_B` bound | weighted harmonic embedding, width epsilon | supremum on `E_(H+2epsilon)` bounded by `Ms` |
| `s_mu` | Chebyshev differentiation, another width epsilon | supremum on `E_(H+epsilon)` bounded by `Ts` |
| `s_n` | restrict to width `H+2epsilon`, apply `T_B` | norm at `H+2epsilon`, order `13/4`, bounded by `L_B K_E Gp` |
| scalar `s_n` bound | weighted harmonic embedding, width epsilon | supremum on `E_(H+epsilon)` bounded by `Ns` |
| coefficient multiplier | Legendre coefficients from width `H+epsilon` | bounded on `A_H^(1/4)`, with the full epsilon-weighted tail |

Here is the full scalar and multiplier reconstruction. With `Y_l0=sqrt((2l+1)/(4pi)) P_l`, the integral polynomial identity for `P_l` has integrand

```
mu+sqrt(mu^2-1)cos v
 = [(1+cos v)/2]w+[(1-cos v)/2]w^-1,
mu=(w+w^-1)/2, |w|=exp(tau).
```

Its modulus is at most `exp(tau)`, hence `|P_l|<=exp(tau l)` on the ellipse and its interior. Weighted Cauchy–Schwarz yields exactly

```
sup_Etau |f| <= Cemb(epsilon,r)||f||_(A_(tau+epsilon)^r),
Cemb(epsilon,r)^2
 = sum_(l>=0) (2l+1)/(4pi) (l+1)^(-2r) exp(-2epsilon l).
```

Thus `Ms=Cemb(epsilon,q)K_E Gp`. For the Chebyshev coefficients of `s_B`, Laurent Cauchy gives `|a_j|<=2 Ms exp(-(H+2epsilon)j)` for `j>=1`. Since `T_j'=j U_(j-1)` and `U_(j-1)` is a sum of j Laurent monomials, on `E_alpha`

```
|T_j'|<=j^2 exp((j-1)alpha).
```

Putting `alpha=H+epsilon`, `z=exp(-epsilon)`, and summing all j yields

```
sup|s_mu| <= 2 Ms exp(-H-epsilon) sum_(j>=1) j^2 z^j
           =2 Ms exp(-H-epsilon) z(1+z)/(1-z)^3 = Ts.
```

The constant mode differentiates to zero, as it should; no other modes are removed. The outgoing restriction of `s` to B's whole exterior is a solution of B's own exterior problem with trace `s_B`. Its normal is therefore `T_B s_B`. This uses only fields where they exist physically. It never continues B's own field into its solid, and never evaluates the A-field inside A. Applying the stated normal bound and then the embedding gives

```
Ns=Cemb(epsilon,q-1)L_B K_E Gp.
```

The order is `q-1=13/4`, with the full physical normal conversion already charged in `L_B`. There is no inference from a weak norm or from uniqueness to this analytic estimate.

Regardless of the constant orientation sign, taking absolute values in the actual derivative inversion gives

```
|A_perp|<=C1 Ns+C2 Ts=Amax,
|s_z|<=Cnu Ns+C3 Ts=Zmax.
```

Reflection is an isometry of the supremum on a conjugation-symmetric ellipse. It follows that the supremum of the actual coefficient is bounded by

```
B2=|c|^2 G Amax(P0+Zmax)
```

on `E_(H+epsilon)`. The sign mistake in the equality is not a new multiplier cost and disappears in this absolute estimate.

For an analytic multiplier `f=sum_j f_j P_j` with supremum `B2` on `E_beta`, `beta=H+epsilon`, a degree-`j-1` Chebyshev partial sum has real-interval error at most `2B2 exp(-beta j)/(1-exp(-beta))`. Legendre orthogonality therefore gives

```
|f_j| <= [2B2/(1-exp(-beta))](2j+1)exp(-beta j).
```

For `j=0`, the bound follows directly from the mean and is only enlarged. The normalization here is ordinary `P_j` for the multiplier, while input and output coefficients use orthonormal `Y_l0`. In that orthonormal basis, the multiplication matrix of `P_j` has entries of modulus at most one, because `|P_j|<=1` on the sphere. Product orthogonality gives `|l-n|<=j`; every row and column has at most `2j+1` possible entries. The ratio of norm weights is bounded by

```
exp(Hj)(j+1)^p0,
```

using `p0>=0`. Schur's estimate hence yields

```
||M_Pj|| <= (2j+1)exp(Hj)(j+1)^p0.
```

Summing the product of these two estimates gives precisely

```
||M_T2|| <= |c|^2 [2/(1-exp(-(H+epsilon)))]
            [sum_(j>=0)(2j+1)^2(j+1)^p0 exp(-epsilon j)]
            G Amax(P0+Zmax).
```

Both factors `2j+1`, the single exponent `p0`, and every displayed width are accounted for. The exponential epsilon makes the full series converge. There is no unproved reciprocal, finite-mode substitution, or omitted tail in this upper-bound calculation. It has no direct plane-squared term, but `P0`, `K_E`, `L_B`, the geometric reciprocals and the response itself may all be costly. In particular `s=P_A[-p_A]` carries no extra factor `t0`.

## 5. Claim II reconstructed in the original specified input norm

For a centered material,

```
z(A)=Vol(A)^-1 integral_A x3 dx,
Dz(A)[H_A]=Vol(A)^-1 integral_boundaryA x3 H_A dS.
```

The derivative of `Vol(A)^-1` is multiplied by the zero first moment, so there is no missing volume term. The actual pulled area factor is

```
j_A=Q^2 M_Q sqrt(J_Q),   dS=j_A dOmega.
```

This is unsigned area and is unaffected by the normal-parametrization defect above. For the indicated normal norm, which dominates `L2(dOmega)`, the sufficient bound

```
||ell_c|| <= Vol(A)^-1 ||x3 j_A||_L2(dOmega)
```

follows by Cauchy–Schwarz. Boundedness is also an explicit premise of Claim II. Identifying `h_A=beta H_A` gives the physical center speed `ell_c(h_A)/beta`.

For the centering operation stated in the proof, corresponding translated boundary points cancel the coordinate translation when the trace is pulled back; the field is also multiplied by `exp(-iz)` to keep the original plane. The resulting phase derivative on the assumed fixed-slice residual `beta ell fP` is

```
-i [ell_c(h_A)/beta] beta ell fP
 =-i ell fP ell_c(h_A).
```

Using the *assumed actual* phase column `C_chi=-i t0 fP`, this is exactly the shear addition `(ell/t0)ell_c(h_A)`. This verifies that coordinate statement. It does not derive the old attained state, assert that arbitrary source templates are translation-invariant, or construct a new independent center control.

`S_ell=I+N`, where N maps only the inner normal to the phase coordinate and `N^2=0`. Thus `S_ell^-1=I-N`. On the specified t interval,

```
beta>=1/2,  t0/t<=2,
||D_t^-1||=max(beta^-1,t0/t,1)<=2.
```

The additional phase component after applying `D_t^-1` is

```
+/- (ell/t)ell_c(h_A),
```

so its operator norm is `|ell| ||ell_c||/t`, not `|ell| ||ell_c||/t0`. For `g(t)=(t0-t)/(t(1-t))` below t0,

```
g'(t)=-[(t-t0)^2+t0(1-t0)]/[t^2(1-t)^2]<0.
```

Above t0 the corresponding positive expression is increasing. The endpoint values are `2/(2-t0)` and `2/(1+t0)`, both below two. Therefore

```
||D_t^-1 S_ell^(+/-1)||
 <=2+(|ell|/t)||ell_c|| <=2+2||ell_c||.
```

This estimate uses the original specified product norm, including the phase restoration, and is uniform over the displayed t interval. It does not claim uniformity of `ell_c` over changing geometries or of any physical shape inverse. It also does not bound `S_ell^-1 D_t`, which is a different ordered composition.

The output scaling `R_t=diag(I,t/t0)` is the identity on a vector `(r,0)`. The restriction matters: it is not the identity on a general residual. At fixed nonzero t the physical lower equation `dc/t=0` enforces `dc=0`. No quotient change, flux recovery, finite-parameter clearance, analytic derivative loss or nonlinear reconstruction is paid by this estimate.

## 6. Complete real row and transported omitted line

The following checks are algebraic consequences of the *declared* full pencil and source identities; they are not an independent derivation of the old shape inverse. The packet retains the Fourier multipliers `C_D(n),S_D(n)` for every `n>=1`, with their zero means, and real actual transport `w=D_B h_B-D_A h_A`. They make w reflection-real for real inputs. No finite angular cutoff is needed.

Set `gamma=(c p_B)^-1` and `r=s_B/p_B`. With the actual axial normal component,

```
gamma(bP h_B-fP_mu w)
 =i(nu_d^act h_B-Z_mu w)+p_B^-1(s_n h_B-s_mu w),
gamma fP=1+r.
```

Thus the direct incident outer/transport piece is purely imaginary on real inputs. After `dc=0`, the actual real row of the declared pencil is

```
Re_a{gamma[-E(a0 h_A)+b0 h_B+C_u eta_u]}
 +t0 Im_a(r) eta_chi
 +ell[-Re_a{gamma E(aP h_A)}
       +Re_a{p_B^-1(s_n h_B-s_mu w)}].
```

The plus sign in the phase term follows from `Re_a[-i t0(1+r)]=t0 Im_a r`. The source `-beta ell fP` has transformed real part `-beta ell[1+Re_a r]`. The center term has transformed real part `ell Im_a(r)ell_c(h_A)`. These signs are correct. The incident part alone cannot decide the real range because inner transfer, scattered response, background and actual source columns remain.

The formula for the source column `C_u=(1-t0)Msrc h/zeta*` is consistent with differentiating the stated incident source with respect to real u. The phase column is consistent with the given normalized plane contribution at the attained anchor. The field named h in that incident source is not either normal speed. The exact source values are immaterial to these algebraic checks; their compatibility and invertibility properties are not thereby supplied.

Since `p_B=exp(iZ)` has no zeros, the frame multiplier is well-defined:

```
gamma=zeta* exp(i chi*)exp(-iZ),
sup|gamma|<=|zeta*|exp(sup|Im Z|),
sup|gamma^-1|<=|zeta*|^-1 exp(sup|Im Z|).
```

These are finite supplied-domain bounds, not isometries. The previous complete multiplier argument applies to both. There is no inversion of the unknown total trace `fP` here, and no assumption that `1+r` is nonzero.

For the real-linear projection `Pi f=f-mean(Re f)`, conjugation of the actual equation gives

```
Pi_gamma=M_gamma Pi M_gamma^-1,
ker(Pi_gamma)=span_R{gamma},
range(Pi_gamma)={g: mean(Re(gamma^-1 g))=0}.
```

Deleting ordinary real constants after this transformation would change the omitted equation. Differentiating a varying gamma also contributes `(Dgamma)R` at a nonzero residual. These statements are correct. A claim that the omitted physical constant is recovered would additionally require the actual nonzero flux coefficient and a usable bound; neither is supplied as a new result. Real compatibility maps cannot in general commute with multiplication by gamma or by i.

## 7. Old-anchor forcing, missing inverse definition, and nonlinear remainder

Interpreting `J_P` as the ell coefficient of the declared pencil, it acts on shape inputs by

```
J_P x=-E(aP x_A)+bP x_B-fP_mu(D_B x_B-D_A x_A).
```

There is no source-column contribution in this ell coefficient. If the assumed old tangent satisfies `J0 x0=-fP`, then `K0=J_P x0` has transformed real part exactly

```
-Re_a{gamma E(aP x_A)}
 +Re_a{p_B^-1[s_n x_B-s_mu(D_B x_B-D_A x_A)]}.
```

The direct plane piece drops from this real row, but these actual terms do not. With the assumed background residual `beta ell fP`, the trial `beta ell x0` leaves the linearized residual `beta ell^2 K0`. This follows by expanding `J_ell=J0+ell J_P`; it is an identity conditional on the old tangent and derivative identification. It is not a proof that K0 vanishes, belongs to the full new range, or has an affordable correcting source.

The additional formula

```
eta_lambda,1=(D_lambda d)^-1 Kcompat(K0)/t0
```

is not a reconstructible consequence of what the packet defines. It does not define the variable lambda, the function d, the domain/codomain or normalization of `Kcompat`, or the equation that relates these to the old augmented inverse. Invertibility and its actual domain are not stated in a checkable signature. In particular, neither the sign nor the factor `1/t0` follows just from saying “old augmented inverse domain.” The old-source labels in DEPENDENCIES.md are not substitutes for these definitions. I have not looked them up. The physical u formula with `e_u^T(D_lambda d)^-1` inherits this same conditional-definition gap.

This missing identity is not needed to recognize that a full physical correction has not been proved. Conversely, its missing proof is not evidence that an old inverse, or a correction, is false. If the identity were stipulated as an additional explicitly defined dependency, no favorable bound for it is supplied here anyway.

The last Taylor formula is correct under its stated conditional interpretation. For a twice differentiable residual along the segment, with `R_x` evaluated at the base point `(x*,t)`, set `Delta=Delta_lin+r_chart`. If the exact derivative identification gives

```
R(x*,t)+R_x(x*,t)Delta_lin=beta ell^2 K0,
```

then the full Taylor formula is

```
R(x*+Delta,t)
 =beta ell^2 K0+R_x(x*,t)r_chart
  +integral_0^1 (1-s)
     R_xx(x*+s Delta,t)[Delta,Delta] ds.
```

Replacing `Delta_lin` by Delta only inside the Hessian would miss the linear chart term. Validity requires an admissible segment in the differentiability domain; the packet gives no new geometry/source clearance, Hessian bound, chart remainder estimate or cumulative width estimate for an actual continuation. As written, it asserts an identity, not those bounds. A condition on `||ell K0||` is not a nonlinear impossibility criterion. At `ell=1`, the exact parameter is `t=(1+t0)/2<1`, so this is not the original-plane endpoint.

## 8. Classification and disposition

The reflected-product expansion, unsigned meridian inversion, polar regularity, scalar embeddings, Chebyshev/Legendre/Schur estimates, real-frame projection algebra, and center derivative are ordinary exact local identities or estimates. Their use with the stipulated actual `E,T_B` is a limited actual-coefficient upper bound, not a new forward or inverse theorem. Claim II is a useful conditional coordinate-cost calculation; it removes a spurious `1/t0` from that specific composed phase shear, not from all actual source costs.

The packet itself exposes historical scope labels, but I cannot independently classify novelty relative to those works without reading them, and I have not done so. Nothing here proves a new real correction, an enlarged state range, a protected tube, a new fixed-plane pair, or either global target. Nothing here rules those out.

**First open arrow for this frozen object:** the stated geometric hypotheses do not establish that `(Z_mu e_rho-rho_mu e_z)/L` is the material-outward normal. This is the earliest obstruction to accepting Claim I literally. A subsequent, independent application-boundary gap is the undefined old compatibility identity. No source files were changed and no author repair was adopted or certified in this review.

## 9. Reproduction and runtime status

Recompute raw-byte SHA256 for the four source files and compare against BINDING.json and the three entries in the packet checksum manifest. Reconstruct the reflected product with the actual normal, insert the explicit `Q=2, Phi=-1/w` meridian, and check the actual outward normal of the resulting nested balls. Then follow the full scalar width table, coefficient normalizations, Schur sum, shear endpoint calculation, real-frame row, projection conjugation, old-tangent expansion and exact Taylor formula above. All these checks are analytic; no numerical field, scan, model test, public search, external paper, verifier, formal proof or historical verdict was used.

Requested model: `gpt-6-astra`; requested reasoning: `ultra`; requested `fork_context=false`; backend: `UNKNOWN`. Actual model configuration was not queried or tested. No descendant or peer/author message was created. No previously refused operation was retried or bypassed. All writes are confined to this new R1 directory. No tool or helper request is pending at report freeze; review completion is returned to the lead for context closure. No FINAL_READY file is written.
