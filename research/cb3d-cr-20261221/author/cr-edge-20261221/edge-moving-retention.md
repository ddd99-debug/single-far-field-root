# Simultaneous exact retention of the earlier pressure tests

## HY1. A graded angular cutoff

In HX one can retain exactly, including in the nonlinear corrections, almost the whole earlier projected list. The only discarded frequencies are at the low end of the **radial** grades and high end of the angular indices.

**Theorem HY.** Fix $0<\tau<1/16$. For $\sigma$ sufficiently close to one, depending on $\tau$ and the member, the conclusions of HX hold with the following additional condition at every completed step. Put
$$
             B=M^{\sigma-\tau},\qquad
             K_n=\min(K,\lfloor B\sqrt n\rfloor).
                                                               \tag{HY.1}
$$
At every earlier grade $2\le n<J$, all the readings of (HE.1) in angular modes through $K_n$ are **exactly equal** to their initial values. This includes $e_2$. In particular the full cutoff $K$ applies except possibly at
$$
                            n<(K/B)^2=O(M^{2\tau}l_M^2).
$$
The movement estimate of HX also applies to the unretained angular tail. The constants and the lower threshold for $M$ in HX can be increased for this conclusion.

We prove the additional rank and uniformity statements required by the earlier rows. The enlargement of the list uses no new hypothesis about the values of those rows. We still use the genuine pretuned member as in HE, with (HD.1) and with the simple zeros of $\omega$ at $0,\pi$ already used in HS6. The latter properties for the normalized pair hold by the same closeness and evenness as in HD1.

Choose the working $\epsilon_0$ smaller than $\tau/8$ throughout HX. Enforce $\sigma$ near one at the end so the choice of $A$ in HX4 still gives $A(1-\sigma)<\epsilon_0/2$. Then in addition to (HX.3) we have for some $\gamma_0>0$ independent of $\sigma$
$$
           h B\log^2 M\le M^{-\gamma_0},
              \qquad B\ge\sqrt M,\qquad K_n=K\quad(n\ge J).
                                                               \tag{HY.2}
$$

## HY2. Conversions with varying bandwidth

At every step work on the same annulus as HX, now testing all relevant grades $2\le n\le N$ with the cutoff $K_n$ for each one. Normalize the real dual vector $\psi^0$ in the combined unweighted norm after the sign and scaling conventions of HD4. Denote by $\psi_{np}$ the part of the cylinder coefficient $\psi_n$ coming from the initial grade $p\ge n$. There are constants $C,\gamma_1>0$ with the following estimates on a common fixed angular strip and all its subwidths $0\le a\le a_0$:
$$
 \begin{split}
   \psi_{nn}&=\psi_n^0,\\
   \|\psi_{np}\|_a&\le e^{a K_p}\|\psi_p^0\|_2
               \left[(C M^{-\gamma_1})^{p-n}
                 +\mathbf 1_{p-n\ge J/2}(C\lambda)^{c(p-n)}
                    \right] \quad(p>n).
 \end{split}                                                     \tag{HY.3}
$$
Here $c>0$ is fixed and $\lambda$ can be decreased in advance. In particular on the real circle $\|\psi-\psi^0\|_{\ell^2 L^2}=o(1)$, and upper bounds $C e^{K a}$ remain available.

Indeed follow all descending paths from $p$ with $K_p$ in place of $K$ in the symbol estimate of HW3 and HD4. For a small step from $v$ dropping $\Delta$ units the normalized cost, apart from $C^\Delta$, is
$$
       \left[d\log M\,(\sqrt v+K_p/\sqrt v)\right]^\Delta
       \ \le\ M^{-\gamma_1\Delta}(p/v)^{\Delta/2}
$$
by (HY.2) and $K_p\le B\sqrt p$. A step of size $\Delta>J/2$ has $v>J/2$ and uses the $C^\Delta(d/h)^\Delta$ estimate from (HX.3).
 The integral of $\log(p/x)$ on $(n,p)$ is at most $p-n$, so the extra ratios are absorbed in $C^{p-n}$. The path losses on the Fourier input cost at most $e^{C(p-n)}$ in addition to $e^{aK_p}$ by the local width estimate of HW3. A path with a large step uses $p-n>J/2$, and for sufficiently large $M$ the short factors apart from the ratios are at most $\lambda$ as well. This proves (HY.3) after summing the paths.

Two consequences of this argument will be used. For $m\ge n$ write $B_m^*=B\sqrt m$. If $a\le a_0$ and $a B\le c_0\sqrt m$ for a small fixed $c_0$, then
$$
                          \|\psi_n\|_a\le C e^{C m}.
                                                               \tag{HY.4}
$$
Indeed $aK_p\le c_0\sqrt{m p}\le c_0(m+p)$, so (HY.3) pays the sum over $p$ with room. More sharply at $a\le c_0(i+1)/(B\sqrt n+n)$ with $0\le i\le n$ one has $\|\psi_n\|_a\le C e^{C(i+1)}$ by
$$
            (i+1)\sqrt{p/n}\le i+1+2(p-n) .
$$

The other consequence is a derivative estimate. Given a fixed order $I$ and power $P_0$ as large as desired, we have for every angular function $f_n$ used in (HJ.2) at the current grade
$$
                 \|\partial^j f_n\|_2
                    \le C_{I,P_0} (B\sqrt n)^j\|f_n\|_2
                                        +M^{-P_0}
                      \quad (0\le j\le I).
                                                               \tag{HY.5}
$$
Use the original member for the coefficients, as in HI2.
 To verify (HY.5), split (HY.3) at $p=n+C_*$ with $C_*=C_*(I,P_0)$ sufficiently large. The later inputs contribute less than any required fixed $M^{-P_1}$ to all these real derivative norms. This follows by Cauchy at width $1/K$, since $e^{K_p/K}\le e$ and the two decreasing factors in (HY.3) pay the fixed polynomial cost. The same is true after the fixed differential operators and multipliers defining $f_n$. The earlier inputs have bound $\exp(C_{I,P_0}B\sqrt n)$ on a smaller fixed strip by (HY.3). Fourier truncation at a sufficiently large fixed multiple of $B\sqrt n$ now proves (HY.5) by the proof of (HJ.2). Take $P_1$ large enough to pay for the extra factor $(B\sqrt n)^j$. This argument uses the entire angular functions after conversion, not a projection of their differential images.

## HY3. The low singular tests and their regular corrections

We repeat the contour proof of HX3, this time retaining the grades $n<J/2$ as well. The part of relative index $i\ge J/4$ has the same bound $O(e^{-cJ})$ on the contour since (HX.5) and the narrow-width input estimate $C e^{\epsilon J}$ still apply. The narrow-width computation in (HX.5) involves no lower bound on $n$. For $i<J/4$ with $i\le n$ the singular expansion of the current test and the Jacobian coincide through these orders with the ones calculated for the original member with the same $\psi_n$. Replace the regular factor by the original one by the difference estimate in HX2.

For $n<i<J/4$ one must also justify replacing the actual **regular correction of the singular test** by the original one. We give the details. Use the same cutoff at a sufficiently small fixed multiple of $h$ in the two constructions and compare in pulled-back variables in the collar, using the same fixed frame tests away from it. All the singular polynomials in the cutoff through $n+2$ are identical. Denote them with the common cutoff by $\Xi$.

In the common chart the difference of the two residuals in (HD.7) is bounded by
$$
                  M^C C^{n+1} h^{-n} e^{-12K}
                                                               \tag{HY.6}
$$
on a fraction of the angular width $\epsilon J/K$. On the cutoff annulus this follows from the coefficient differences of size $C e^{-20K}$ in scaled variables and the singular bound in HX3, which costs $M^C e^{\epsilon J} C^{n+1} h^{-n}$ before fixed derivatives. Inside that annulus the operator difference in the log-cylinder equation has the additional factor $(r/h)^{J+1}$ up to a fixed constant by the coincident jets and the scaled Cauchy estimate on a larger disk. In ordinary variables the factor $r^{-2}$ from undoing the cylinder multiplication leaves an integrable power even on multiplying by the singular bound proportional to $r^{-n}$, since $n<J/4$. Summing on dyadic annuli proves the same bound there. The same estimates apply to coefficients of the change of density in the pulled-back weak forms.

Consequently the difference of the global regular subtractions has the bound (HY.6) in translated energy, allowing $e^{-11K}$ there. Indeed subtract the two linear systems of HS3 or HE2. The change in the inverse on each translated problem is $O(e^{-20K})$ by the real and translated chart bounds, and the new residual difference has just been estimated. All finite-dimensional projections, frame coefficients and the retuning matrices have the same small perturbation estimate by the fixed gaps, normalization and smooth estimates off the edge. More explicitly the responses on the remote control supports use the regular corrections restricted there against smooth compactly supported data. Their difference is bounded by the difference of the energies and that of the fixed smooth operators on the real charts, by local regularity on the fixed supports. The real control matrix is uniformly invertible and varies by $O(e^{-20K})$ there by the same argument for the regular fields. This covers the additional constant matrices times the current regular fields in HS3.

In the inner region the difference of the tests has no singular term left. Apply the annular estimates and the Mellin equations of HD3 on the narrowed strip to the difference. At $r\asymp s$ the initial bound is $M^C C^{n+1}e^{-10K}s^{-n}$ because $s\le h$. In the annular second derivative argument the additional source from the operator difference costs the same bound by (HX.5) and the preceding small coefficient estimates. The recurrence for the difference has either this smaller starting bound or an insertion of the operator difference in a path, also in the cutoff commutator. The same scaled estimates as in HX3 therefore give the bound
$$
                        M^C C^{i+n+1}h^{-i}e^{-9K}
$$
for coefficient differences at relative order $i$ of the normalized products when $n<i<J/4$. Fixed polynomial factors and narrowing the angular strip by fixed fractions are harmless here. Since $J=o(K)$, all these replacements in the contour use a total error $O(e^{-cK})$. This justifies calculating the contour through relative orders $i<J/4$ with the fixed original member and the **current converted inputs** at every grade.

## HY4. Tail estimates for the original member at the new widths

At $i\le n$ the estimate (HI.2) holds with $C(\sqrt M+K/\sqrt J)$ replaced by $C B$. For this use the second bound following (HY.4) and the derivative cost $C(B\sqrt n+n)$ in the proof of (HI.2), so that the cost per degree after the factorial ratios is at most $C(B+\sqrt n)\le C' B$. All statements in this paragraph concern the real angular coefficient bounds.

For $n<i<J/4$ take the angular width $c\sqrt i/B$, with $c$ fixed small. By (HY.4) this costs $C e^{C i}$ in angular $L^2$ norm, and $M^C e^{C i}$ in supremum on a smaller strip. Compute the singular test on the original fixed member using an auxiliary cutoff at radius $c'/B$, legitimate by the cutoff independence of HW4.
 For the singular expansion through $n+2$ the cost per angular derivative is at most $C B\sqrt i$, since $n\le i$. Therefore the analogues of (HS.8), (HS.17) cost
$$
             M^C e^{C i}
                    \big(C B\sqrt{i/n}\big)^j,\qquad j\le n+2.
$$
The extra power of $i/n$ costs at most $C^i$ by $\log(i/n)\le i/n$. Thus the residual and global regular corrections cost at most $M^C e^{C i}B^n$ as in HW4. The subsequent Mellin computation at target $i$ uses the same angular derivative cost, and its step bound before the relative radial scaling is $C^j B^2 i/(1+|x|)$. Use that $B^2\ge M\ge i$ and the factorial estimate over distinct centers. After taking out $B$ per unit of shift the full path costs at most $C^i$, since all shifts have order at least two. Use the cutoff at a sufficiently small fraction of $1/B$ for the large overshoot tail as in HW4. This proves
$$
                     \|A_{n,i}\|\le M^C (C B)^i
                                                               \tag{HY.7}
$$
for the normalized product on the original member in the required range $n<i<J/4$, again absorbing the regular factor and analytic Jacobian. The same bound with an extra fixed constant holds at $0\le i\le n$ as proved above.

Since $d B\le M^{-\gamma_0}$, a fixed $I$ sufficiently large gives the $M^{-50}$ total tail on the contour past order $I$ by (HY.7) and the already discarded tails. We have thus accounted for the full actual regular contributions at all low grades before interpolation. When using (HJ.8) we still need only $k\ge0$, so those terms with $i>n$ never enter the subsequent algebra.

## HY5. Separation and nonlinear correction

In HJ1–HJ2 now use the weights
$$
             \rho_n=\sqrt n+B^2,\qquad D_n=\sqrt{n\rho_n}.
$$
Use (HY.5) with $P_0$ sufficiently large for all the fixed derivatives of the argument. This gives (HJ.3), (HJ.4) and the first inequality of (HJ.5) with an additive error at most $M^{-40}$ after all fixed factors are paid. Indeed every factor differentiated or multiplied in those estimates has at most polynomial cost in $M$ at these fixed orders. The arbitrary power in (HY.5) can be selected after $I$ and before taking $M$ large. Alternatively keep the fixed undifferentiated coefficient bounds of HJ and use $D_n\ge B\sqrt n$ at every application of the derivative estimate. The numerical inequalities in (HJ.6) require only $\sqrt n\le\rho_n$ and $D_n^2=n\rho_n$, so the same counting applies.

We claim (HI.1) for this full graded list. If it fails, (HJ.8) holds for the retained contour terms. The estimates (HI.3) follow with
$$
                         \epsilon=d^2(\sqrt M+B^2)=o(1)
$$
by the same extraction, adding the equation $k=0$ for the chamber $n=2$ whose leading term is $d^2 B_2(\psi_2)$ using the **operator notation** of (HS.20). Its other orders start at four as in HJ3. Here $B$ without a subscript in the formula for $\epsilon$ denotes the scale in (HY.1). The orders two and three in (HS.20), (HE.2) and the first inequality of (HJ.5) give all these estimates including the low exterior grades. For $n$ large use the coercive identity of HI2, and for the bounded remaining $n$ use the first-order formula of HS6 and (HS.29), valid since $(n+2)/6>1/2$.
 Both yield
$$
                  X_n\le C(\|B_n(\psi_n)\|+\rho_n\|P_n\|)
                                                         +M^{-30}
$$
using (HY.5) on the parallel component. The same absorption as in HI2 forces $\|\psi\|_{\ell^2L^2}=o(1)$, contrary to (HY.3).

The rest of the argument uses fixed strips and is unchanged. Indeed (HY.3) gives the same fixed-strip upper bounds, and (HX.3) still holds with the chosen smaller $\epsilon_0$. The polynomial profiles of HI3 realize a physical right inverse to the entire derivative at this step with cost $e^{C N}$. The nonlinear argument of HI4 with its current chamber and exterior gives (HI.4) for the enlarged list. In the choice of the targets of HX4 the only additional entries have zero increments. Thus the bounds on the norms of the target vectors apply exactly as stated there after choosing the constants for this version. In particular all choices can still be made before fixing $\sigma$ sufficiently close to one and the lower bound on $C_0$ in (HX.2). The successive enlargements retain all the added entries at their **actual** initial values, with the same true fields and movements as in HX. This proves HY.

If the initial member has a low failure, retaining its value does not repair it. The estimate describes which already solved angular equations could be protected when moving the block. It is not a construction of the initial solution to the missing equations.
