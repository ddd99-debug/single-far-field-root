# N-LW. Both real momentum costs and real translations of an actual column

These are partial results and tests of a mechanism for strict nesting. They do not settle the equality question. We use $c=k/(8\pi^2)$, $S_D=I+ic F_D$ and the FF4 convention of R2176 and NRL-real.md. We use the conjugate-linear first slot. Let $M_a g(\omega)=e^{ik\omega\cdot a}g(\omega)$ for real $a\in\mathbb R^3$, $k>0$. Then $F_{D+a}=M_a^*F_D M_a$. The same holds for $S_D$. The formulas are on the actual sphere, including the radial measure in any meridian reduction. For the fixed pure input, a match makes the competitor coaxial by the generator argument in NRL-1, without any restriction on intersection with the axis.

## NLW-1. Even one body's actual power under real shifts detects every atomless correction

Let $D$ be any admissible nonempty obstacle and $g=\delta_d+h$ a finite angular measure, with $h$ atomless and complex. Then the following property holds only for $h=0$:
\[
               a\longmapsto\|F_{D+a}g\|_{L^2(S^2)}^2
        \quad\text{is constant on a nonempty open set of real shifts}.          \tag{1}
\]
Thus the equality of even one translated power with that of any pure plane experiment over such a set is impossible with an atomless correction. At a nested pair the open set may be arbitrarily small within its clearance. This result uses incidence kept fixed in the laboratory, not reselected at every displacement.

**Proof.** Write $b(\omega)=F_D\delta_\omega$ in angular $L^2$. It is continuous and never zero by Rellich and the nonzero trace of the incident plane. By the translation rule, (1) is the Fourier transform in $ka$ of a compact measure on differences of directions. More explicitly, the pure term is $\|b(d)\|^2\delta_0$, the two cross terms are supported on $\pm(S^2-d)$, and the remaining term is
\[
 \mathfrak b=(\omega-\eta)_*
       \left[\langle b(\eta),b(\omega)\rangle\,
                                   dh(\omega)\,d\bar h(\eta)\right].
\]
Here the push-forward uses the displayed difference map. We claim $|\mathfrak b|$ gives zero mass to the union of those two translated spheres, which contains zero.

Indeed for $\eta\ne d$, the condition $\omega-\eta\in S^2-d$ is
\[
               (d-\eta)\cdot\omega=-|d-\eta|^2/2 .
\]
Its solutions on $S^2$ form a circle or a degenerate circle. The defining plane is uniquely determined by its closest point to the origin, $-(d-\eta)/2$. For distinct $\eta$ these sections therefore have at most two common points. The positive atomless finite measure $|h|$ can give positive mass to only countably many of the sections, by pairwise null intersections and finiteness. These exceptional $\eta$, as well as $d$, have $|h|$ measure zero. Fubini proves the claim for one sphere and the other follows by interchanging the variables. This argument covers singular continuous corrections.

The Fourier transform is real analytic, so constancy on the open set implies constancy everywhere. By Fourier injectivity the entire measure is concentrated at zero, hence $\mathfrak b=0$ since all other terms are carried by the two spheres. Equivalently $\|F_D M_a h\|^2=0$ for every real $a$. Testing against any fixed angular output and using Fourier injectivity gives $b(\omega)dh(\omega)=0$ as a vector measure. A countable dense family of tests and $b(\omega)\ne0$ imply $h=0$.

In particular if a fixed angular unitary is used to transport a true mixed input to a pure one, the transported scattered response cannot obey the full real translation rule even on that single column, unless the correction was zero. A unitary acting only on the output cannot change the measured power in (1). This is stronger than the assertion that the common-kernel space of a fixed pair is finite-dimensional.

**One axial motion for the forward-belt countertest.** For the true R998 correction and, more generally, a nonzero smooth zonal correction supported in $\alpha\le d\cdot\omega\le\beta$ with $-1\le\alpha<\beta<1$, constancy is already impossible along an open interval $a=sd$. Write $u=d\cdot\omega$ and take $u_{\min},u_{\max}$ in the support as its extreme latitudes. The two angular integrals on each latitude can be taken first. Let $B(u)$ denote the angular average of $b(\omega)$ on that latitude. It is real analytic in $(-1,1)$ and tends to $b(d)$ at $1$. This follows directly from the plane trace and the bounded Dirichlet solution map, or local analyticity of the parametrization at each interior latitude. The scalar $\langle b(d),B(u)\rangle$ is nonzero near $1$, so its zeros in the interior are isolated. The atomless self term is supported in the frequency interval $[-(u_{\max}-u_{\min}),u_{\max}-u_{\min}]$ with respect to $ks$. The atom cross term on the negative side has density $2\pi h(u)\langle b(d),B(u)\rangle$ at frequency $u-1$. It has nonzero values arbitrarily close to $u_{\min}-1$, outside the self interval because $u_{\max}<1$. The opposite cross term lies on the positive side. This contradicts constancy by one-dimensional Fourier uniqueness.

The actual pure input does have constant power for either body, including the hypothetical pair. The new obstruction concerns replacing a mixed match by a fixed change of angular variables. It does not exclude the original pure match.

## NLW-2. Coupled physical momentum thresholds and the backscatter split

Use $Jg(\omega)=\overline{g(-\omega)}$ and let $P_-g(\omega)=g(-\omega)$ without conjugation. Denote
\[
 R_t=S_B^* S_{A_t},\quad
 L_t=\frac{R_t-R_t^*}{2i}+\gamma(R_t-I)^*(R_t-I),\quad
 W=1-d\cdot\omega,\quad V=S_B^* W S_B,\quad \widetilde W=2I-V .
\]
Take $\gamma>0$ fixed as in R2176 Proposition 444 at the original geometry. We do not assume it stabilizes the displaced pair. $J S_B$ is an antiunitary involution with
\[
 (J S_B)R_t(J S_B)=R_t^*,\qquad
 (J S_B)L_t(J S_B)=L_t,\qquad (J S_B) W (J S_B)=\widetilde W .
\]
These follow from $J S_D J=S_D^*$ for the two real obstacles. Also $\widetilde W=C W C^*$ for the linear unitary $C=S_B^*P_-$. For the real translation $A_t=A-td$ the exact product is
\[
 R_t=e^{-ikt V} R_0 e^{ikt W}
     =e^{-2ikt} e^{ikt\widetilde W} R_0 e^{iktW}.                   \tag{2}
\]
Thus considering $W$ and $\widetilde W$ separately gives identical spectra of the two penalized problems for every $t$. Their **joint** effect can be studied by the parallel sum
\[
 P=W-W(W+\widetilde W)^{-1}W,\qquad
 \langle f,Pf\rangle=\min_{g+h=f}
          \{\langle g,Wg\rangle+\langle h,\widetilde W h\rangle\}.
\]
The inverse exists since $W+\widetilde W$ is $2I$ plus compact and both summands are positive and injective. The variational formula follows by completing the square. The minimum is at $h=(W+\widetilde W)^{-1}W f$. In particular $P$ is nonnegative. It is a compact perturbation of multiplication by $(1-(d\cdot\omega)^2)/2$.

Assume for now a true plane match and put
\[
 \mu=\delta_d,\qquad h=ic F_A\mu=ic F_B\mu,\qquad
 \eta=C\mu=J S_B\mu=\delta_{-d}+Jh .
\]
The two measures satisfy $R_0\mu=\mu,\ R_0\eta=\eta$. Fix $\epsilon>0$. For $t>0$ small the negative spectrum of $L_t+\epsilon P$ has at most two eigenvalues, counted with multiplicities. The nonzero first-order signs and exponential rates are controlled by the Hermitian matrix
\[
 \mathcal D=-\big[\langle u_i,L'_0 u_j\rangle\big]_{i,j=1,2},
             \qquad (u_1,u_2)=(\mu,\eta).
\]
For each strictly positive eigenvalue $b$ of $\mathcal D$, with multiplicity, there is one negative eigenvalue $-\lambda(t)$ obeying
\[
              \log(1/\lambda(t))=\frac{\epsilon}{2\pi b\,t}+O(1).
                                                                      \tag{3}
\]
The number of negative eigenvalues lies between $n_+(\mathcal D)$ and $n_+(\mathcal D)+n_0(\mathcal D)$. In particular a first-order zero does not confer any sign. For negative $t$ replace $\mathcal D$ by $-\mathcal D$ and $t$ by $|t|$.

For the axial motion in (2),
\[
 \mathcal D=\begin{pmatrix}
 D_0&2k\overline{h(-d)}\\
 2k h(-d)&D_0
 \end{pmatrix},\qquad
 D_0=k\int_{S^2}(1-d\cdot\omega)|h(\omega)|^2\,d\omega>0 .            \tag{4}
\]
Indeed the squared-difference term has zero derivative on the two null measures. Since $R'_0=ik(R_0 W-VR_0)$, on these nulls $\mathcal D$ is the compression of $k(V-W)$, a smoothing difference. To check this on distributions one may use $(R_0-I)u_i=(R_0^*-I)u_i=0$ in the smooth-kernel terms of $R_0 W-VR_0$. For the first diagonal use $W\mu=0$ and $S_B\mu=\mu+h$, which give $D_0$ without taking the norm of a point mass. The second diagonal is equal by $J S_B$ symmetry. For the off-diagonal, $V\eta=2\eta$ and $(2-W)\eta=(2-W)Jh$, a smooth function whose value at $d$ is $2\overline{h(-d)}$. Thus the splitting is $D_0\pm 2k|h(-d)|$. A vanishing backscatter makes both rates identical.

For an arbitrary smooth inner motion with outward speed $v$, NRL-1 gives
\[
      \mathcal D_{ij}
          =c\int_{\partial A} v\,\overline{q_i}\,q_j\,dS ,
              \qquad q_1=q_A,\quad q_2=\overline{q_A}.              \tag{5}
\]
Indeed the totals of $\mu,\eta$ on $G_A$ are conjugates. The derivative follows from the outgoing shape derivative and Green pairing, as in NRL-1, directly for these incident measures. For $v\ge0$ positive on any nonempty open patch the matrix is strictly positive definite. Otherwise a nonzero combination of the two total fields has zero Dirichlet and Neumann data on an open patch and vanishes throughout $G_A$. Its entire incident wave must then be outgoing, impossible since the two incident measures have independent atomic parts. Thus an actual positive expansion gives precisely two negative eigenvalues as in (3). All other shell resonances are present in $L_t$ and have not been deleted.

**Proof of the threshold reduction.** Temporarily work on two copies of angular $L^2$, with the form
\[
 B_t(g_1,g_2)=\epsilon\sum_{i=1}^2\langle g_i,Wg_i\rangle+
            \langle g_1+C g_2,L_t(g_1+C g_2)\rangle .
\]
The smooth kernel block from the last term is $K_t=(I,C)^*L_t(I,C)$, where $(I,C)$ denotes the row operator. It is $C^2$ in $t$ on smooth angular kernels by translation or by the smooth pulled-back solution map in NRL-1. $K_0\ge0$ and all its rows and columns vanish at the pole $d$, since $L_0\mu=L_0\eta=0$. Its $2$ by $2$ value there has first derivative $-\mathcal D$.

On the codimension-two subspace $\int g_i=0$, the form is bounded below by $(\epsilon-O(|t|))\sum\langle g_i,Wg_i\rangle$ by the double mass estimate of NRL-3. In fact for any smooth scalar test $f$ and a mass-zero $g$,
\[
        |\langle g,f\rangle|
         \le C\|\sqrt Wg\|\,\|f\|_{C^1}
\]
since $|f(\omega)-f(d)|\le C|\omega-d|$. This can be used in each variable of the smooth kernel change. For $\lambda>0$ put
\[
 I_\lambda=\int\frac{d\omega}{\epsilon W+\lambda}
      =\frac{2\pi}{\epsilon}\log\frac{2\epsilon+\lambda}{\lambda},
 \qquad b_\lambda=\frac{1}{I_\lambda(\epsilon W+\lambda)} .
\]
Minimizing $B_t+\lambda\sum\|g_i\|^2$ at fixed vector of masses $a_i=\int g_i$ gives a Hermitian $2$ by $2$ matrix $E(t,\lambda)$. The negative index is exactly that of this matrix by strict positivity on the mass-zero remainder. We have
\[
     E(t,\lambda)=I_\lambda^{-1} I_2-t\mathcal D
                              +O((|t|+I_\lambda^{-1})^2) .         \tag{6}
\]
To see this, write $g_i=a_i b_\lambda+r_i$. The weight part has no mixed term since $\int r_i=0$. In the kernel block, $\int|\omega-d|b_\lambda\,d\omega=O(I_\lambda^{-1})$ and the vanishing rows and columns of $K_0$ control the $b_\lambda$ block to order $I_\lambda^{-2}$. The variation in this block is $-t\mathcal D+O(t^2+|t|I_\lambda^{-1})$ by its uniform first angular derivatives. The mixed remainder is bounded by
$C|a|(|t|+I_\lambda^{-1})(\sum\|\sqrt W r_i\|^2)^{1/2}$.
Completing the square on the mass-zero subspace proves (6). For a positive eigenvalue $b$ of $\mathcal D$, test at $I_\lambda^{-1}=bt\pm C_1t^2$ with $C_1$ sufficiently large. The negative indices differ by its multiplicity. The index is monotone in $\lambda$ and (3) follows for the two-copy problem. For strictly negative eigenvalues of $\mathcal D$ the corresponding directions of (6) remain positive for all small $\lambda$ and $t>0$. This proves the indicated index bounds.

Finally, at fixed $f=g_1+C g_2$ the minimum of the weighted part with the added $\lambda$ term lies between $\epsilon\langle f,P f\rangle+\lambda\|f\|^2/2$ and $\epsilon\langle f,P f\rangle+C_2\lambda\|f\|^2$. The lower bound uses $\|g_1+Cg_2\|^2\le 2\sum\|g_i\|^2$. For the upper bound take the minimizing decomposition at zero, whose two components depend boundedly on $f$. On the zero-sum subspace the weight is strictly coercive by invertibility of $W+\widetilde W$. Therefore the corresponding negative eigenvalue magnitudes of the original one-copy problem and the two-copy problem agree up to fixed multiplicative constants by min-max. These constants contribute only $O(1)$ in (3). The same proof works in the axial subspace if all motions preserve the axis.

If the prescribed plane does not match, even with other genuine matches, $L_0+\epsilon P$ is coercive in the completed two-copy mass norm for its minimizing decompositions **provided** no nonzero combination $a\mu+b C\mu$ is a relative null. To check that condition when $\mu$ is not a null, note that the null space is invariant under $J S_B$, which interchanges $\mu,C\mu$. A combination with $|a|\ne|b|$ would give both measures separately. The equal-modulus possibility is not discarded. For R998 the stronger statement needed here must likewise be checked separately if used. In particular, the one-window no-match assertion of NRL-3 should not be unconditionally transferred to the parallel sum.

## NLW-3. Which mixed countertests survive both costs

Without assuming a pure match let $\mu=\delta_d$ and $\eta_B=C\mu=\delta_{-d}+J(icF_B\mu)$. Define $\mathcal U=\operatorname{span}\{\mu,\eta_B\}$. The number of independent zero-cost directions in the two-copy completion of NLW-2 at $t=0$ is exactly
\[
                        \dim\big(\mathcal U\cap\ker(R_0-I)\big).    \tag{7}
\]
Indeed in each copy complete in $|\int g|^2+\int W|g|^2$. A vector is represented by its mass and its weighted remainder, with zero weighted remainder giving the mass times $\delta_d$. To check this explicitly, the embedding in distributions acts on $f$ by $(\int g)f(d)+\int g(\omega)(f(\omega)-f(d))\,d\omega$ and extends continuously by the Lipschitz estimate. The mass can be varied independently using the normalized $b_\lambda$ of NLW-2, whose weighted norm tends to zero. The smooth-kernel form extends continuously, nonnegatively. Vanishing of the sum of the two nonnegative costs requires zero weighted remainders and then vanishing of $L_0$ on the corresponding combination. R2176 proves (7). If the right side is zero, the total form dominates the completed norm uniformly for small $t$ by the double mass estimate. Otherwise a contrary sequence normalized at $t=0$ would have weighted remainders tending to zero and a limiting unit mass vector annihilated by the kernel form. The same estimate controls perturbation in $t$.

Dimension two is equivalent to the exact plane match. The only other nonzero possibility is a single line $\mathbb C(\mu+\lambda\eta_B)$ with $|\lambda|=1$, by the antiunitary symmetry. This corresponds to agreement of a real standing combination on the larger exterior. More precisely, the actual total at $B$ from this input is $U_B^\mu+\lambda\overline{U_B^\mu}$, the plane and its time reversal. If the input is common, this combination extends to $G_A$ as the total for that same angular input and vanishes on $A$. Conversely such a Helmholtz extension with zero trace on $A$ and the given upper-exterior behavior yields a common input by outgoing uniqueness. No continuation of the other quadrature is implied.

For the true mixed R998 pair, (7) equals **zero**. The two-dimensional axial chamber eigenspace is exhausted by the matched inputs $\mu+h_0$ and $\delta_{-d}+Jh_0+J(ic F_{\rm mix})$, where $h_0$ is the nonzero smooth forward-belt correction and $F_{\rm mix}$ the actual mixed pattern. Their independence follows from their atoms and chamber injectivity. Any combination $a\mu+b\eta_B$ lying in that span must have the same coefficients $a,b$ by comparing atoms. Comparing regular parts makes $a h_0+b Jh_0$ real analytic since both actual far patterns are analytic in observation direction. It vanishes on the open gap between the two belts, hence everywhere, forcing $a=b=0$ by the disjoint supports. Thus both costs together keep a strictly positive margin on this particular mixed pair.

At a pure match the two signed leading coefficients for a local inner expansion with $v\ge0$ are, by (5),
\[
 c\left(\int_{\partial A}v|q_A|^2
                 \ \pm\ \left|\int_{\partial A}v q_A^2\right|\right).
\]
At two fixed nonzero-pressure locations, approximating a sum of point masses by smooth velocities yields in this way the modulus of the sum of the corresponding squared complex pressures. The two numbers differ from the one-pole single cost in NRL-3. They are consistent with a nonconstant pressure phase on a complete wall and do not force a forbidden phase choice.

## NLW-4. A precise limit of fixed-frequency angular tests

This is an operator countertest only. It uses the genuine two-body data of R998 and then explicitly changes the angular identification. It is not an angular characterization of hard-wall scattering.

**Unitary transport of a point plus a smooth profile.** For any smooth zonal complex function $h_0$ and $\mu=\delta_d$ there exists a unitary $U$ on angular $L^2$ with all of the following properties:
\[
 UJ=JU,\quad U-I\text{ compact},\quad U\mu=\mu+h_0 .
\]
Both $U,U^*$ preserve every angular Sobolev space continuously, hence act on distributions, and $U$ is identity on nonzonal functions. In particular $U$ commutes with the axial rotation group. Although $\mu$ is a point, this is possible because $U-I$ need not be smoothing.

Here is a construction. Use the real-valued normalized zonal harmonics $Y_l$ with $Y_l(d)=\sqrt{(2l+1)/(4\pi)}$. The basis $Y_{2j},\,iY_{2j+1}$ is fixed by $J$. In each such pair form the real $2$ by $2$ matrix $X_j(s)$ whose two columns are the real and imaginary parts of the coefficients of $\mu+s h_0$ for $0\le s\le1$. Uniformly for $s\in[0,1]$,
\[
 X_j(s)=\operatorname{diag}(Y_{2j}(d),-Y_{2j+1}(d))+O_N((j+1)^{-N})
\]
for every $N$, and $\dot X_j$ is rapidly decreasing. Choose $L$ large so $X_j$ is invertible with inverse norm $O((j+1)^{-1/2})$ for $j\ge L$. We construct a real skew-symmetric block matrix $A(s)$ with $\dot X=AX$. First set $A_{j,L}=\dot X_j X_L^{-1}$ for $j<L$ and the lower block by negative transpose. Put
\[
 D_L=X_L^t\dot X_L+\sum_{j<L}\dot X_j^t X_j,\quad
 D_j=X_j^t\dot X_j+D_{j-1}^t\quad(j>L),\qquad
 A_{j,j+1}=X_j^{-t} D_j X_{j+1}^{-1}\quad(j\ge L),
\]
with negative transposes and all other blocks zero. Here $t$ on a matrix denotes transpose. Multiplication by $X_j^t$ at each high index verifies $\dot X=AX$, including the finite initial part by the definition of $D_L$. The $D_j$ are uniformly bounded by summability, so the off-diagonal blocks are $O((j+1)^{-1})$. This gives a norm-continuous family of compact skew-adjoint matrices bounded on each polynomially weighted square-sum space, with real entries in the $J$-fixed basis. Extend by zero on all nonzonal sectors. The solution of $\dot U=A(s)U$ starting at the identity is unitary and commutes with $J$, with compact difference from identity by integration. The equation and the inverse flow are bounded in every Sobolev space. Uniqueness in a fixed negative Sobolev space containing the atom proves $U(1)\mu=\mu+h_0$. This proves the claim. The same band bounds also give bounded maps on square-sum spaces with any fixed exponential degree weight.

**What it preserves.** For R998 take this $U$ and define $\widehat S_D=U^* S_D U$ at the original placement of each of the two actual bodies. Then $\widehat S_D-I$ is smoothing, $\widehat S_D$ is unitary with $J\widehat S_D J=\widehat S_D^*$, the relative comparison is exactly $\widehat L_0=U^*L_0 U\ge0$, and the two operators agree on the uncorrected $\mu$. The common smooth scattered part $\widehat h=U^*(ic F_{\rm mix})$ is nonzero. All original relative eigenvalues and the chamber completion with total-field map $T U$ are preserved. If we define movements **formally** by
\[
           \widehat S_{D+a}=M_a^*\widehat S_D M_a ,
\]
the two-cost product (2), (3) and the full matrix (4) follow by exactly the same calculation for these operators. In particular the initial unweighted positivity missing from NRL-6 holds, and both displaced weighted forms and the antiunitary relations are preserved. A different operation, conjugating a real family of shapes by the same $U$ at every parameter, preserves the entire index comparison of NRL-1 and the Gram derivative (5) using the true **mixed** pressures. One cannot silently combine the two operations.

**What it does not preserve.** The genuine laboratory translation of the original R998 mixed incident profile gives the column of $U^*M_a^*S_D M_a U$ on $\mu$. For its scattered part the norm is exactly $c\|F_D M_a(\mu+h_0)\|$. By NLW-1 this cannot be constant on an interval of axial shifts, in contrast to the formally translated model. Thus there is already a discrepancy on one true physical column before considering high angular orders. The countertest shows why unweighted nonnegativity plus the algebra of reflected angular penalties and the formal group rule alone do not force the atom to disappear. It does not transport the actual matching state into a new Dirichlet solution for the same laboratory incident wave.

**Stronger displacement rigidity.** Let $F,G$ be far operators of actual nonempty sound-soft obstacles at the prescribed real frequency, and let $U_0$ be any unitary satisfying
\[
           U_0^* M_a^*F M_a U_0=M_a^* G M_a
\]
on a nonempty open set of real displacements. Then $U_0$ is multiplication by a unimodular measurable function. Indeed the identity extends to all displacements by testing against two angular vectors and using real analyticity. Fourier uniqueness on the bounded difference set gives the intertwining also after multiplying each kernel by any continuous $\chi(\omega-\theta)$, where $\omega$ is input and $\theta$ output. For an open half-space $Q$ of differences take all smooth $\chi$ supported in $Q$. The closed span of the ranges of the resulting $F$ operators is
\[
          L^2\bigl(\{\theta:\exists\omega\in S^2,\ 
                               \omega-\theta\in Q\}\bigr).
\]
For proof, a vector orthogonal to these ranges gives for a.e. $\omega$ a zero pairing in $\theta$ against every such $\chi(\omega-\theta)$, by first taking a countable dense family. Since $\theta\mapsto\omega-\theta$ is injective and the tests determine the restricted measure, the vector times $F(\theta,\omega)$ vanishes a.e. on the open set of pairs. For each incident $\omega$ the analytic far pattern is not identically zero, so its zero set has area zero. Fubini gives the stated range identity since every nonempty open fiber has positive measure. The same holds for $G$. Varying the half-space realizes every angular cap. Thus $U_0$ preserves every cap subspace and its orthogonal complement. It commutes with multiplication by their indicator functions, hence with all bounded measurable multipliers by generation of the Borel sigma algebra and bounded convergence. Applying to the constant function proves the claim. If $U_0$ preserves smooth tests and acts continuously on distributions, its action on a point is then only scalar multiplication.

## NLW-5. What is erased by the reflected endpoint, and what remains on the real displacement ball

Suppose again that a pure match holds. Keep $A$ fixed and translate $B$ by arbitrary sufficiently small real $a$. Write $h=ic F_A\mu=ic F_B\mu$, $g=Jh$, $\eta=\delta_{-d}+g$ and $E_a=e^{ik(\omega+d)\cdot a}$ as a multiplier. Then for $D=A$ or $B$,
\[
 S_{D+a}\eta-\delta_{-d}=E_a^* S_D(E_a-I)g,\qquad
 S_{D+a}\mu-S_D\mu=(e^{ik(d-\omega)\cdot a}-1)h .               \tag{8}
\]
These follow from the exact translation rule and $S_D\eta=\delta_{-d}$. Hence
\[
 \|(S_{B+a}-S_A)\eta\|^2
                   =\|(S_{B+a}-S_A)\mu\|^2                       \tag{9}
\]
for all such $a$, not merely to first order. The same holds for all real $a$ without a nesting assertion. In the first expression the term $c^2\|F_{B+a}g\|^2$ necessarily present in NLW-1 is canceled by $2\Re\langle g,ic F_{B+a}g\rangle$ since $S_{B+a}$ is unitary. Thus the single-column power separation cannot be directly imposed on this relative norm. Equation (9) is also a consequence of conjugation by the fixed involution $J S_A$.

There is nevertheless a strictly nonzero continuous contribution when the displacement is differentiated before taking the norm, including for both walls moving together and the **fixed** reversed input. Let $T$ be any one of
\[
              S_A-I,\qquad S_B-I,\qquad S_A-S_B .
\]
Write $T_a=M_a^*T M_a$ and define the real function
\[
       \mathcal P_T(a)=k^{-2}\sum_{j=1}^3
                     \|(\partial_{a_j} T_a)\eta\|^2 .
\]
The Fourier measure of $\mathcal P_T$, in the variable $ka$, has an absolutely continuous term with density $p_T(\xi)$ for $0<|\xi|<2$. Away from the origin and the shifted spheres $\pm(S^2+d)$ these are the only contributions. With $n$ a unit vector the density obeys
\[
 \lim_{r\downarrow0} r\,p_T(r n)=
  \int_{\omega\cdot n=0}|g(\omega)|^2
          \left(\int_{S^2}|\omega-\theta|^2|T(\theta,\omega)|^2\,d\theta\right)
                d\ell(\omega) .                                  \tag{10}
\]
For every $n$ not parallel to $d$, the displayed real number is strictly positive. In particular $\mathcal P_T$ cannot be constant on any nonempty open real displacement ball. For $T=S_A-S_B$ this is in contrast to its value for $\mu$, which is identically zero since the same translated pair matches the same pure laboratory wave. For a single body the translated derivative power for $\mu$ is a constant.

To prove this, the vector-valued column after differentiating and removing its common outgoing multiplier is
\[
          b(\omega)(\theta)=i(\omega-\theta)T(\theta,\omega)
                    \quad\text{in }L^2(S^2)^3.
\]
The Fourier measure from the two diffuse terms has density at $\xi=r n$ given by
\[
 \frac1r\int_{S^1\subset n^\perp}
 g(\omega_+)\overline{g(\omega_-)}
       \langle b(\omega_-),b(\omega_+)\rangle\,d\ell(s),
 \qquad \omega_\pm=\sqrt{1-r^2/4}\,s\ \pm\ rn/2 .
\]
Indeed the constraint $|\omega_+-rn|=1$ on the first sphere fixes $\omega_+\cdot n=r/2$ with Jacobian $r$ in the latitude coordinate. The product measure gives no mass to the equal or antipodal diagonal, so there are no endpoint atoms in this term. The two cross terms are carried by the shifted spheres as in NLW-1. Smoothness gives (10).

For a single body every column is nonzero. For the difference, vanishing of the plane column in even $m+1$ distinct directions would yield $m+1$ independent shell eigenfunctions, where $m$ is the full Dirichlet multiplicity. Indeed zero output implies equality outside $B$ and the shell restriction of the inner total is a zero-trace eigenfunction. A linear dependence would give an identically vanishing inner total by continuation and hence a radiating entire incident wave, which is impossible for a nonzero finite combination of distinct planes by Fourier uniqueness. The inner integral in (10) is therefore positive except possibly in finitely many directions. Finally $g=Jh$ is nonzero and real analytic in the angular variables, zonal because $A$ is axial. On a great circle perpendicular to $n$ not parallel to $d$, the coordinate $\omega\cdot d$ ranges over a nontrivial interval. Hence the restriction of $g$ cannot vanish identically. This gives strict positivity and the nonconstancy by Fourier uniqueness and real analyticity.

The last calculation measures real leakage of the fixed reversed input under simultaneous displacement. It is compatible with (9): differentiating a squared distance against a fixed endpoint also produces terms involving the second derivative against that endpoint difference. Nor does the equality of the two moved outputs hold on the fixed reversed input. It holds on the shifted reversal $J S_{D+a}\mu=\delta_{-d}+E_a^*g$, which changes with $a$. Setting this input equal to $\eta$ would remove exactly the diffuse term in (10).

## NLW-6. The only unitary recalibrations of a whole real displacement family of physical operators are translation phases

In the last assertion of NLW-4, for two genuine exterior Dirichlet far operators, the unimodular multiplier must in fact have the form
\[
                  u(\omega)=e^{i\alpha+ik b\cdot\omega},
                    \quad \alpha\in\mathbb R,\ b\in\mathbb R^3.    \tag{11}
\]
Thus the two original operators differ just by the angular translation rule. The conclusion concerns an intertwining on **all** inputs, a strictly stronger premise than the given equality of one column in the nested problem.

Write $G(\theta,\omega)=\overline{u(\theta)}F(\theta,\omega)u(\omega)$ almost everywhere as in NLW-4. On
$\mathcal Q=\{\zeta\in\mathbb C^3:\zeta\cdot\zeta=1\}$ with bilinear dot product, both kernels for each fixed real observation $\theta$ are holomorphic in incidence and bounded by $C e^{C|\zeta|}$. Indeed the incident trace is $e^{ik\zeta\cdot x}$ on a compact smooth wall, with at most polynomial factors in its norm and exponential growth in the imaginary direction. The exterior solution and evaluation of its scattered amplitude are bounded linear maps of that trace. Also the real-observation column at every such $\zeta$ cannot vanish identically: Rellich would give zero scattered field with a nonzero incident wall value. The quadric is connected and simply connected since $\zeta=x+iy$ is parameterized smoothly by $n=x/|x|\in S^2$, $y\perp n$ and $x=\sqrt{1+|y|^2}n$. Scaling $y$ to zero retracts it to the real sphere.

For each $\theta$ in a full-measure set the meromorphic function
$u(\theta)G(\theta,\zeta)/F(\theta,\zeta)$ equals $u(\omega)$ almost everywhere on the real sphere wherever defined. We can discard zero rows by nonvanishing of almost every kernel entry, as proved in NLW-4. All these functions agree on overlaps: cross multiplication gives a holomorphic identity true a.e. on the real sphere, hence everywhere there by continuity and on the quadric by the power-series identity theorem on its totally real charts. At every $\zeta$ there is a $\theta$ in that full-measure set with nonzero denominator by nonvanishing of the column and continuity. This constructs a holomorphic representative of $u$ on $\mathcal Q$. It has no zero, or all observation entries of $G$ would vanish at that incidence. Hence $u=\exp L$ for a holomorphic logarithm on $\mathcal Q$ by simple connectedness.

Take a line $\zeta+zv\subset\mathcal Q$, with $v\cdot v=\zeta\cdot v=0$. On this line $u$ is the quotient of two entire functions $g,f$ of exponential type, both nonzero at the center by choosing an appropriate real observation. On the circle of radius $r$, the mean of $\log |f|$ is at least $\log|f(0)|$ by the submean inequality, while the positive part is bounded by $C(1+r)$. Thus the mean of $|\log|f||$ is $O(1+r)$, and the same bound holds for $g$. Consequently the circular mean of $|\Re L(\zeta+zv)|$ is $O(1+r)$. Its Fourier coefficients of order $m\ge1$ are the Taylor coefficients of the holomorphic function multiplied by $r^m/2$. Letting $r$ tend to infinity proves that $L$ is affine on the whole line.

At any real $\omega$ and orthonormal tangent basis $e_1,e_2$ the directions $e_1\pm i e_2$ generate such lines. The second derivative in either direction is the complexified intrinsic Hessian on the sphere, since the normal correction is proportional to $v\cdot v=0$. The vanishing of both derivatives gives $\nabla^2 L=f_0 g_{\rm round}$ on $S^2$, where $2f_0=\Delta L$. Taking divergence and using unit Ricci curvature in dimension two gives $\nabla f_0=\nabla\Delta L+\nabla L$, hence $f_0+L$ is constant. After subtracting this constant from $L$, the resulting function satisfies the ordinary oscillator equation along all great circles. Its value and gradient at a single point determine it on every great circle through that point, so it is the restriction of a linear function in $\mathbb R^3$. Unimodularity on the real sphere makes the constant and the three linear coefficients purely imaginary, giving (11).

This rules out an exact upgrade of the conjugation construction in NLW-4 to a displacement-covariant family of physical far operators. It does not assume that such a family is supplied by an arbitrary pure match.
