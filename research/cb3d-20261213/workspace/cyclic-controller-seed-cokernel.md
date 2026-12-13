# The corrected disconnected seed has three actual compatibility conditions per nonzero azimuthal sector

## Statement

Work at the exact mixed-incidence concentric two-sphere \(\ell=0,3\) seed used in the historical disconnected pure-plane construction C093–C095, normalized to \(k=1\). Keep precisely its real deformation variables on both walls, but permit arbitrary three-dimensional, real, smooth angular normal displacements. In the fixed azimuthal mode \(m\ge1\), separately for real cosine and sine spherical harmonics, elimination of the outer real displacement yields a real Fredholm operator of index \(-3\) between the exponential spherical-harmonic scales at the natural outgoing transfer width. This holds for every fixed \(m\) and every fixed nonnegative source width \(\tau\) and fixed Sobolev exponent \(s\). In every sufficiently large \(m\) all its independent compatibility conditions can actually be excited by finite sums of entire regular solid Helmholtz modes. In particular at least three independent obstructions occur in each sine and each cosine sector, even when only modes invariant under a fixed finite cyclic rotation group are allowed. No finite family of fixed extra controls supplies a right inverse for arbitrary such entire-input forcings.

This is a linear obstruction at the stated seed. It tests a proposed use of the axisymmetric nonlinear section after attaching thin nonsymmetric material connectors. It neither identifies the forcing of any particular connector nor rules out a new nonlinear construction with function-valued controls.

## Proof

**Actual spherical transfer.** For clarity the complete constants and background are those in C095 original source 4378530e01 (appendix on the infinite inverse), with the fixed central statement e06af665f5. Set
\[
 T=(-15+\sqrt{160\pi^2-375})/4,\quad a=-\pi+\sqrt{\pi^2+T},
 \quad b=a+2\pi,\quad q=a/b,\quad H_l=j_l+i y_l,\quad E_l=H_l(b)/H_l(a).
\]
The two-shell eigenfield is \(e^{i\chi}(\phi_0+(u+iv)\phi_3P_3)\) where \(\phi_l(r)=j_l(r)y_l(a)-y_l(r)j_l(a)\), \(v=1/10,\ 2/25\le u\le9/100\). The radial recurrence gives \(\phi_0(b)=\phi_3(b)=0\) (for degree three use \(2T^2+15T+75-20\pi^2=0\)). With the phase removed its normal factors at the two spheres are \(\gamma(1+(u+iv)P_3)\) and \(B=\alpha+\beta(u+iv)P_3\), where
\[
 \gamma=-a^{-2},\quad \alpha=-(ab)^{-1},\quad \beta=-(b^2E_3)^{-1}.
\]
The Wronskian of \(j_l,y_l\) gives the two traces; \(E_3=q^4(15-6b^2)/(15-6a^2)\) is real negative. Direct substitution gives \(0.100<q<0.101,\ 0.20<|\alpha|<0.21,\ 8<\beta<9\). In particular \(B\ne0\) on the real sphere.

In any real sine/cosine sector of absolute azimuth \(m\), the normalized \(Y_{lm}\), \(l\ge m\), are an orthonormal basis for its real amplitudes. Write \(M\) for multiplication by \(P_3(\cos\theta)\), and \(e_r,e_i\) for the real and imaginary parts of the outgoing radial multiplier \(E\), the unique exterior Dirichlet solution's transfer from \(a\) to \(b\). For incident mismatch \(g\) (regular outer trace minus \(E\) times regular inner trace, with constant phase removed), the outer displacement exists and is real exactly when \(\Im(\bar B[g-\gamma E((1+(u+iv)M)h)])=0\), where \(h\) is the real inner displacement. The equation for \(h\) is \(Ah=r(g)\), with
\[
 A=\alpha e_i+v(\alpha e_rM-\beta Me_r)
        +u(\alpha e_iM+\beta Me_i)+(u^2+v^2)\beta Me_iM ,
 \qquad
 r(g)=\gamma^{-1}[(\alpha+u\beta M)\Im g-v\beta M\Re g].
\]
These calculations differentiate both actual Dirichlet conditions at the exact seed. Axisymmetry of its background coefficients preserves each \(m\), including real sine/cosine separately, without requiring axial symmetry of the perturbation.

**Fixed-sector essential operator.** The input norm is the \(\ell^2\) coefficient norm weighted by \(e^{\tau l}(l+1)^s\); the output uses \(\tau+\log(1/q)\) with the same \(s\). Conjugate both to unweighted real \(\ell^2(\{m,m+1,\ldots\})\). For every fixed \(m\), multiplication by \(\cos\theta\) has upper coefficient \(\sqrt{((l+1)^2-m^2)/((2l+1)(2l+3))}\to1/2\) and lower coefficient the same with \(l\) replaced by \(l-1\). Hence \(M\) has only offsets \(p=\pm1,\pm3\). On row \(l+p\), column \(l\), its coefficients tend to \(c_{3}=c_{-3}=5/16,\ c_{1}=c_{-1}=3/16\), by \(P_3(x)=(5x^3-3x)/2\). The fixed-argument Bessel expansions \(j_l(x)\sim x^l/(2l+1)!!,\ y_l(x)\sim-(2l-1)!!/x^{l+1}\) for positive fixed \(x=a,b\) give \((e_r)_l/q^{l+1}\to1,\ (e_i)_l/q^{l+1}\to0\).

Thus, modulo compact operators, the conjugated \(A\) equals
\[
     \sum_{p=\pm1,\pm3} b_p S_p,\qquad
     b_p=v q c_p e^{\tau p}(\alpha-\beta q^{-p}),
\]
with \(S_p\) the \(p\)-step unilateral shift for \(p>0\), the corresponding backward shift for \(p<0\). Indeed the target/source ratio at offset \(p\) is \(e^{\tau p}q^{-(l+p)}((l+p+1)/(l+1))^s\). The \(e_i\) terms have finite bandwidth with diagonal entries tending to zero after conjugation. Finite band matrices with all diagonals tending to zero are compact by truncation. In particular no estimate uniform in the onset index for large \(m\) is needed.

Here \(\alpha<0,\beta>0\). For \(\tau\ge0\) the nonleading terms relative to \(|b_3|\) are largest at \(\tau=0\). After division by \(v q\beta\) they sum at most
\[
 (3/16)(0.027+10)+(3/16)(0.027+0.101)+(5/16)(0.027+0.101^3)<2 ,
\]
while the leading term exceeds \((5/16)(0.101)^{-3}>300\). In the complex Calkin algebra the image of the unilateral shift is unitary, hence a norm-small perturbation of \(b_3 S_3\) is invertible there throughout the straight homotopy that restores the three smaller terms. The bounded operator is Fredholm with index equal to the index \(-3\) of \(S_3\). The conjugated operator has real coefficients, so the real index is the same by complexification. Its cokernel dimension is at least three for each block.

**Range of genuine inputs.** The finite regular incident mode \(j_l(r)Y_{lm}\) produces mismatch multiplier \(J_l=j_l(b)-E_lj_l(a)\), up to an irrelevant unit constant phase. This multiplier is nonzero for all sufficiently large \(l\) since \(j_l(a)/j_l(b)\sim q^l\) and \(|E_l|\sim q^{l+1}\). For \(m\) past this fixed threshold all finite complex coefficient lists \(g\) in that sector are therefore actual finite regular incident mismatches (rescale individual \(J_l\)). Given any finite real output list \(f\) in the sector choose \(\Im g=(\gamma/\alpha)f,\ \Re g=(u/v)\Im g\). The \(M\) terms cancel exactly and \(r(g)=f\). Finite lists are dense in the target Hilbert space. Their images in the finite-dimensional cokernel span that cokernel, which proves the incidence assertion.

For a rotation of order \(N\), both real modes of each positive \(m\) divisible by \(N\) are invariant. The infinitely many genuine compatibility projections in distinct such sectors are algebraically independent as linear constraints: any finite chosen list of sectors can be prescribed independently by sums of the preceding finite entire illuminations. The projections of any fixed finite-dimensional control family have dimension at most that of the family in their direct sum. Taking sufficiently many sectors proves failure of an arbitrary-input right inverse. This statement does not require summability of a proposed global inverse or the existence of a nonlinear section.
