# Local errors for the helical moments at one fixed mixed experiment

HM author companion to mirror-helix-local.md. We record how the negative powers in that calculation relate to a fixed **linearized** mixed problem. The estimates do not claim uniformity under arbitrary subsequent changes of apparatus. The separate nonlinear construction would have to provide the required uniform bounds.

Use the angular notation, profiles and row normalizations of mirror-helix-local.md. Let the mixed geometry be smooth with flat changes from the two prescribed model faces at the rim. Assume the energy solution and the local operator taking compact dual loads to energy solutions are bounded on a fixed rim neighborhood, as in mirror-tree-stability.md. Take a fixed finite number of rows $0\le i\le N$ and as many finite angular derivatives and zero jets as used below. Assume the free coefficients through index 9, with the full angular functions, are those of a helical local germ (HL1)–(HL2). Terms of order six may be adjusted within such a germ. In helix-start.md the seed actually agrees through a higher index. No restriction on the free coefficient at index 10 is needed here.

## 1. Exact tests and the energy errors

Use fixed compactly cut off singular models (HL3) in the common sector coordinates with leading coefficient one for the field. Include all terms through a fixed $L>\nu_N+2$ in the recurrence there, and prescribe zero subsequent free coefficients in the model. The residual off the edge in the volume equation is in $L^2$, with norm bounded by $C(1+|n|)^B$ for an exponent depending on $N,L$. Indeed the first omitted strip power is $L+1-\nu_i$ before the loss of two powers to volume units. The azimuthal derivatives in the equation cost only the polynomial degree of the model and two additional powers of $n$. Graph errors vanish to arbitrarily high order at the rim for fixed differentiations, and the cutoff errors are away from zero. The cutoff taken in conformal distance preserves the homogeneous face conditions. Correct the residual by the outgoing energy inverse for the true mixed experiment. This defines the singular solution without applying an energy form to its nonenergy model. Its flat pressure, including the signed character and divided by $c_i$, is
$$
           e^{-in\ell}\big(t^{-\nu_i-1}P_{i,n}(t)
                                         + Z_{i,n}^{\rm rem}(t,\ell)\big).
$$
For each fixed $d$ and small $s$ the correction satisfies
$$
  \|Z_{i,n}^{\rm rem}(su,\ell)\|_{H^d_\ell L^2(1<u<2)}
                         \le C_d s^{-1}(1+|n|)^B .               \tag{HT1}
$$
The exponent $B$ need not increase with $d$.

Here are details for this rough bound. Before removing the character the energy correction has local $H^1$ norm bounded by the residual norm. On $t\asymp s$ the graph trace of its first derivatives has $L^2(dt\,d\ell)$ norm at most $C s^{-1/2}$ times the sum of its local gradient norm, $s^{-1}$ times its volume norm in a slightly larger annulus and $s$ times its volume load norm. This follows by rescaling single-face balls of radius $c s$ to unit size, using the tangential difference quotient $H^2$ estimate, taking the gradient trace, and summing with bounded overlap. The volume term divided by $s$ is bounded by the local energy by the Dirichlet angular Poincaré inequality. Changing to $du$ costs a second $s^{-1/2}$.

For demodulated derivatives, use a real angular change $\ell\mapsto\ell+\gamma\chi_1(x,\varrho)$ equal to translation on the entire model cutoff and working annulus, compactly in the larger chart. Pull back the singular field and multiply by $e^{in\gamma}$. The model then has the unchanged character and coefficients. The residual differentiated in $\gamma$ through order $d$ has the same polynomial bound, since only the smooth operator coefficients are translated there. The derivatives of the energy correction have the same bound by the local inverse series (TS5). Apply the rescaled trace estimate to the differentiated pullback equations. In unit coordinates the commutator terms involve only bounded coefficient derivatives times derivatives through order two of previous corrections. Use successively smaller patches to obtain the same bound for each scaled $H^2$ norm, with the zero trace on the fixed graph. In the translation region the $\gamma$ derivatives are exactly the derivatives after removal of the character, times that unchanged character. This proves (HT1). This argument is also valid at an already complexified small chart by a second **real** change as in mirror-tree-angle.md §5.

The shape row paired with this test is a real triangular transformation of the free coefficient derivatives, times the normalizing constants. More explicitly the output normalized as in (HL4) is
$$
      G_{i,n}=\frac{2\nu_i}{c_1 c_i}
                      \sum_{j\le i} T_{ij}(n)\,\dot a_{j,n},
                 \qquad T_{ii}(n)=1 .                             \tag{HT2}
$$
This is the Green identity of focus-jets.md §3. The height here is supported off the rim. For clarity, the edge flux of a free branch starts at power $\nu_j-\nu_i$ when paired with the signed test. A constant term is possible only for $j\le i$ and for $\nu_i-\nu_j$ an integer. Its factors are the signed and positive formal polynomials, their strip derivatives and the leading angular modes. Divide by the equal-index flux $2\nu_i$. The energy part of a reciprocal test contributes no constant because all ordinary solution powers are positive. Equivalently integrate the bilinear identity on a cut tube, expand past the last needed power and take the limit as in (F31), with the homogeneous outgoing flux at infinity canceling. The logarithms in that constant-power expression must cancel except for the finite part because the full flux has a limit. All entries are real and even in $n$ and polynomially bounded by the finite recursion. The same holds for the inverse by triangular elimination. This uses the unscaled negative-power convention of (HL3). The factor $2\nu_i/(c_1c_i)$ in (HT2) removes the $1/(2\nu_i)$ in the shape formula, along with both pressure constants.


## 2. All low outputs

Let $G^{<}_{i,n}$ denote the negative moment from (HL4) on (HL7), extended by zero when $|n-1|>M$. Set $M\le(1+|\log s|)^A$. The primal pressure, after dividing by $c_1 e^{i\ell} t$, has the form
$$
 R(t)+i b t^4 I(t) + t^{12}D(\ell)+r(t,\ell),\qquad
 \|r(su,\ell)\|_{H^d_\ell L^2(1<u<2)}
                            \le C_d s^{\beta-2} ,                \tag{HT3}
$$
where $\beta=89/6$, for example. Indeed $\nu_9=38/3$ and $\nu_{10}=14$, and the first possible discrepancy from the analytic local germ is the free term at $14$. The choice $14<\beta<\nu_{11}$, $\beta>2+\nu_9$ avoids all the strip powers at that weight. Apply the recursion of focus-jets.md §3 to the difference from the germ. There is no logarithm multiplying the first discrepancy. The pressure is the first strip trace divided by $t$, followed by the further division by $t$ in (HT3). In these estimates use sufficiently many initial angular derivatives for every fixed $d$. The extra flat change of the actual pressure and area factors can be absorbed into $r$ by taking enough jets. If agreement includes index 10 then $D=0$.

For every $i<10$ with $G^<_{i,n}=0$ at all $n$, the conclusion below uses also (HL11), which follows from the vanishing of the first negative strong row at all frequencies. Under these two conditions, for all fixed $q\ge0$,
$$
       \left(\sum_n(1+|n|)^{2q}|G_{i,n}|^2\right)^{1/2}
                    \le C_{q,N} s^2(1+M+|\log s|)^{B_q}
                                                \|H\|_{\rm prof}. \tag{HT4}
$$
In particular the right side is $O_\epsilon(s^{2-\epsilon})\|H\|_{\rm prof}$ at the allowed band sizes. This bounds the low physical linearized rows by (HT2) as well if all the low negative moments vanish.

To prove this, retain the full signed series in the model pressure rather than discarding its nonnegative powers. Against the helical part of (HT3) all its terms outside $G^<$ have powers $\ge0$, with at most fixed logarithms and polynomial frequency factors. Their integrals have the factor $s^2$ from (HL7), and occur only at $|n-1|\le M$.

For $t^{12}D$ paired with the signed series the only potentially negative exponent for $i<10$ is $12-\nu_9=-2/3$. Its integral is zero by (HL11) for every input character, regardless of the angular Fourier coefficients of $D$. All further terms have nonnegative powers. The last error in (HT3) costs a relative $s^{\beta-2}$, which dominates $s^{-\nu_i}$ in the product for $i<10$. Finally (HT1) against the whole primal pressure costs at most a polynomial in $n$ after the factor $s^2$, since the undivided primal pressure has scale $O(s)$ in the rescaled $L^2$ norm. These product bounds use Cauchy–Schwarz on the fixed annulus and the uniform $C^0$ bounds of its finitely many radial profiles.

For the possibly nonradial terms, remove the known two carriers and integrate by parts $d$ times in $\ell$. The estimates just given on the nonnegative contributions then bound the output at $n$ by
$$
 C_d s^2 (1+|\log s|)^B(1+|n|)^B
       \sum_{|m|\le M}(1+|n-1-m|)^{-d}\|H_m\|_{\rm prof} .
$$
For folded-in terms of compact support in frequency this bound also holds by direct orthogonality. The exponent $B$ is independent of $d$ by (HT1) and the fixed polynomial model. Taking $d>B+q+2$, distributing the frequency weight over the two convolution factors and using the $\ell^1$ kernel bound proves (HT4) with the stated logarithmic convention. Mere pointwise control at finitely many output orders would not justify this estimate.

## 3. Perturbing the high rows

For the high indices $10\le i\le N$ and $|n-1|\le M$ the same proof, without assuming any moment zeros, gives the rough individual estimate
$$
   |G_{i,n}-G^<_{i,n}|
       \le C_N s^2 (1+s^{12-\nu_i})
               (1+M+|\log s|)^B\,\|H\|_{\rm prof}.               \tag{HT5}
$$
Here increase $B$ to absorb the finite number of summed inputs. In the matrix of mirror-helix-local.md impose the **exact** negative low equations, but replace the high equations by the actual $G$ rows. When forming (HL6) subtract the corresponding high actual real row or the low negative real row according to its index. The normalization $s^{\rho-2}$ of (HL8) turns every entry of the change into $O(s^6(1+M+|\log s|)^{B'})$ or smaller: the weakest power is $\rho=\nu_i-6$, $\nu_i\ge14$. Subtracted lower rows satisfy a stronger bound. The same estimate with another fixed polynomial factor holds in matrix norm over the reals, since there are $O_N(1+M)$ rows and columns. In particular the matrix remains invertible with bounded normalized inverse for small $s$. This argument needs no frequency decoupling of the exact outgoing correction. A high target array supported at indices $i\ge J\ge10$ and zero low negative equations has again the bound (HL10), with an enlarged constant. Its actual low leakage satisfies (HT4).

One can prescribe the **free coefficient derivatives** rather than the $G$ rows on the high block. Write (HT2) there as $G_H=T_{HH}'\dot a_H+T_{HL}'\dot a_L$ with the scalar row factors included. First apply the preceding right inverse with high target $T_{HH}' y$, keeping the low negative rows zero. The output $\dot a_H$ then differs from $y$ by $-(T_{HH}')^{-1}T_{HL}'\dot a_L$. Its norm is at most
$$
                  C_N s^2 (1+M+|\log s|)^B\,\|H\|_{\rm prof}
$$
by (HT4) and finite polynomial bounds. The first right inverse from arbitrary high data has norm at most $C_N s^{\nu_{10}-8}(1+M)^B$ into the profile space. Thus the high error operator has norm $o(1)$. Summing the inverse series, with the same low negative zeros at each term, realizes $\dot a_H=y$ exactly on the retained band. For targets vanishing below $J$ the original triangular high multiplication preserves that condition. The first profile then has norm $O(s^{\nu_J-8}(1+M)^B)\|y\|$. The subsequent profiles have summable norms bounded by a small constant times that first norm, by the preceding error bound. This proves the same gain up to the finite polynomial factors for these output coordinates.

If the problem is in the uniform analytic angular chart of mirror-tree-angle.md, the argument also works on the smaller allowed shift strip with the two real components at relative frequency. For a real rotation $\gamma$ rephase the shifted primal total by $e^{-i\gamma}$ and the conjugate companion by $e^{i\gamma}$ as in helix-start.md. This keeps (HL1) unchanged on the inner collar. The actual demodulated output then transforms by translation, and the height by the same translation. For signed tests restore their prescribed character by the opposite scalar factor. The coefficient and matrix equalities continue entry by entry to complex angular shifts, using the two holomorphic real component maps. Estimates (HT1)–(HT5) hold with uniform constants when the underlying local inverse, primal bounds and necessary derivatives at those shifts are uniform. The matrix inverse bound in shifted norms follows by conjugacy at each shift, without a factor exponential in $M$. The angular integrations by parts for (HT4) use ordinary smooth derivatives of the shifted equations. This statement requires those chart bounds, not a holomorphic continuation of the remote geometry.

None of the preceding estimates supplies a choice of shrinking annuli and analytic widths in an infinite nonlinear construction. In particular constants in this file may depend on the finite prescribed negative list, the fixed graph and local inverse, and the fixed number of derivatives. The proof makes no assertion of vanishing on another wall.

## 4. A tolerance version for the same calculation

For clarity, if the lower jets differ slightly from the prescribed ones, the assertion in §2 about zero **model** moments can still be used provided one pays for the discrepancy in the actual map. Suppose the error of the first ten free functions from the model is $\epsilon_0$ in a sufficiently high fixed angular norm. In addition to (HT3) the strip recursion gives an extra term of size at most
$$
             C_d\epsilon_0 s^{-4/3}
                           \quad\hbox{in }H^d_\ell L^2(1<u<2)
$$
in the divided pressure there. This follows by summing the finitely many corrections from the first ten functions through the weight $\beta$. The lowest free exponent $2/3$ contributes $s^{2/3-2}$, all corrections with logarithms have **strictly** higher exponent and can be bounded by the same loss. Reserve the extra angular derivatives in this estimate for the finite recursion. The unconstrained coefficient $D$ at order 14 and the higher remainder retain their separate bounds. These assertions concern an already bounded coefficient chart, with constants allowed to depend on its bounds.

Consequently the extra error at a row $i$, in addition to the preceding estimates, is at most
$$
        C s^2\epsilon_0 s^{-\nu_i-4/3}
                      (1+M+|\log s|)^B\|H\|_{\rm prof}
$$
on the considered finite band, or with the fixed angular Sobolev order in (HT4) by the same character removal argument. Thus the low estimate (HT4) incurs the additional factor $1+\epsilon_0 s^{-14}$ because $\nu_9+4/3=14$. The normalized high matrix error acquires at most $C\epsilon_0 s^{-22/3}$ times a fixed polynomial, since the largest row loss in (HL9) is six. In particular $\epsilon_0\le s^{14}$ suffices for the same conclusions, at fixed comparison constants. This last inequality is an optional sufficient hypothesis for this estimate, not a claim that an iteration produces it.
