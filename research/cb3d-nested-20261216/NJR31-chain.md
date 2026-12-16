# NJR31-4. Exact realization by a single finite chain of axial jets

We strengthen NJR31-1 to preserve the ordered derivative relation between labels. The statement concerns the polarized, upper-end-normalized primitive on a true exterior cylinder $R>\max_{\bar A}\rho$. Use its notation, $D=-i\partial_z$, $f=P(D)u$ with $P(k)=0$, $Y=f_\rho$ and $b=(D-k)f=-iv$. The form $\mathcal V$ may use $b$ in place of $v$. Set
\[
 T_{ij}=\mathcal T(x^iP,x^jP),\qquad V_{ij}=\mathcal V(x^iP,x^jP),
              \qquad 0\le i,j\le n ,
\]
where $x$ denotes the real polynomial argument. Fix any finite list of linear constraints and the bounded-interval and radiation cost of NJR31-1. Include among the constraints vanishing of all derivatives of $f$ through order $2n+5$ at $(R,z_0)$. For every real list $\mu_0,\ldots,\mu_{2n+1}$ there is a single polynomial $P$ meeting the constraints and with arbitrarily small cost, for which exactly
\[
   T_{ij}=\mu_{i+j+1}+k\mu_{i+j},\qquad
   V_{ij}=k\mu_{i+j}-\mu_{i+j+1}.                                  \tag{1}
\]
Conversely under these base point constraints the matrices always have this form, with the list real and unique. No positivity of the moment functional is required. The cost can include any finite additional order of fixed jet labels by increasing the derivative order. The merit of (1) is that positivity cannot be transmitted from the full angular cone to even this ordered finite chain by finitely many conditions, despite the exact pure outgoing end for the whole chain.

## All universal linear relations at the base point

Write $A=\partial_\rho$, $C=\partial_\rho+1/\rho$ in this calculation only. Then
\[
               A b=(D-k)Y,\quad CY=(D+k)b .
\]
Polarized half-line flux of a field $w$ has integrand
$R(\bar w_1 A w_2-\overline{A w_1}w_2)/(2i)$.
Integration by parts on $z\in[z_0,\infty)$ moves $D$ between entries, since all needed base point jets are zero and fixed outgoing derivatives decay at infinity. Consequently the matrices are Hankel, with real coefficients $T_m,V_m$ at $m=i+j$ by Hermitian symmetry. This movement may also extend either label through $2n$ by the chosen constraints.

The second relation is
\[
                T_{m+1}-kT_m+V_{m+1}+kV_m=0,\qquad 0\le m<2n.       \tag{2}
\]
Indeed use $(Y_1,b_1)$ and $(Y_2,b_2)$ for any two labels with orders adding to $m$. Apply $D-k$ to the second entry in the $Y$ form, and $D+k$ to the second entry in the $b$ form. After dropping the common prefactor, the sum of the integrands is
\[
 \overline{Y_1}(D^2-k^2)b_2-\overline{(D+k)b_1} A b_2
 +\overline{b_1}(D+k) A b_2-\overline{(D-k)Y_1}(D+k)b_2 .
\]
Here $A^2 b=(D^2-k^2)b-(A b)/R$ and $A Y=(D+k)b-Y/R$ on the cylinder; their two radial terms cancel. The displayed integrals cancel by parts. This proves (2), hence (1) by setting $\mu_m=(T_m+V_m)/(2k)$ and $\mu_{m+1}=(T_m-V_m)/2$ wherever defined.

## A packet producing either sign of one angular atom

We first construct approximate moments without imposing the extra linear constraints. The limiting data for each packet at an arbitrary $x\in(-k,k)$ are
\[
           T_{ij}=\sigma(k+x)x^{i+j},\qquad
           V_{ij}=\sigma(k-x)x^{i+j},\qquad \sigma=1\ \text{or }-1.  \tag{3}
\]
One may construct any prescribed finite number of packets simultaneously, including repeated labels, so all off-packet polarized entries tend to zero and all costs tend to zero.

Here are details of the approximation argument. In the compact evanescent test of NJR31-1 take one interval on each ray avoiding the isolated zeros of $\widehat s$. Suppress the common factor $c_0=1/[2(2\pi)^2]$. The two sesquilinear kernels at real frequencies $\xi,\eta$ in the union are
\[
 e^{i(\eta-\xi)z_0}\xi^i\eta^j
 \left(
 \frac{(\eta^2-k^2)m(\xi)-(\xi^2-k^2)m(\eta)}{\eta-\xi},
 \quad(\xi-k)(\eta-k)\frac{m(\eta)-m(\xi)}{\eta-\xi}
 \right).
\]
The mixed-interval formula holds because the admittance $m$ is real on both rays. Add the kernel for the cost, restricted to these compact spectral tests, on which the radiation term is zero. It is a sum of integrals over a bounded physical interval, with factors analytic in each frequency, using the radial equation to express all radial derivatives. As in NJR31-1, continue each variable from its own ray into the upper half-plane, taking the conjugate of the continued values in the first slot. Distinct rays are separate labels throughout. The off-diagonal denominator $z-\bar w$ never vanishes between continued points in the open upper half-plane. The original real diagonal on either interval is removable.

For **any prescribed finite sample list** on those continuations, the simultaneous sample matrices for all these kernels are limits of simultaneous congruences of the original real sample matrices, using the same coefficients for every kernel. To see this, finite differences give all derivative evaluations at an ordinary starting point, in both slots. Taylor sums give evaluation at a neighboring point, including mixed entries with all points retained so far. One may advance one sample at a time in a chain of disks avoiding poles. At each step there are only finitely many kernels and fixed cross entries; take a disk small enough for all of them, including the self-pair. A compact path starting at a regular real point and otherwise in the upper half-plane can be covered by finitely many such steps. The two real starting neighborhoods may be disjoint. Intermediate sample points can be discarded after construction. Composing the finitely many approximations with progressively smaller errors gives the assertion. Finally replace the real point samples by smooth compact approximate masses, then apply the polynomial approximation of NJR31-1 simultaneously to this finite family. The weighted norms there can be taken at arbitrarily high fixed order. This proves approximation by genuine derivative chains, with the cost included. The argument transports kernel matrices, not a holomorphic family of physical fields with complex translation centers.

At $z=x+i\delta$ with $\delta>0$ tending to zero, the continuation of $m$ from the negative evanescent ray has strictly positive boundary imaginary part $M(x)$, and from the positive ray it has imaginary part $-M(x)$. This is precisely the two Hankel Wronskians, since the radial square roots on that band are respectively $-i\sqrt{k^2-x^2}$ and $+i\sqrt{k^2-x^2}$. The leading terms of the sample diagonal are
\[
 \frac{c_0\sigma M(x)}{\delta} x^{i+j}
                 (k^2-x^2,\ (x-k)^2)
\]
with bounded errors on any fixed compact subset of the open band. The local cost kernel stays bounded there. Multiplying the sample vector by
$\sqrt{\delta/(c_0 M(x)(k-x))}$ gives (3). Separate repeated real labels slightly, before sending $\delta$ to zero. For distinct real labels all off-packet entries are bounded before scaling, hence tend to zero afterwards. One then sends the separating perturbations to zero, using a diagonal sequence. This proves the simultaneous packet claim.

## Exact finite constraints and exact real moments

If the list has $L$ complex-linear constraints, produce $L+1$ independent packet copies for each target atom with the same sign, all with mixed terms tending to zero. Within each group take a unit Euclidean coefficient vector annihilating the constraints on the linear combination of the actual polynomials. This only uses finite-dimensional linear algebra. All asymptotic assertions persist uniformly for unit coefficient vectors because the matrix size is fixed. The resulting polynomials satisfy the constraints exactly, including the stipulated base jets, so (2) is now exact on their complex span.

Put $d=2n+2$ and choose $d$ distinct points $x_j$ inside the open band. The vectors $w_j=(1,x_j,\ldots,x_j^{d-1})$ form a real basis. At each point use a positive and a negative constrained polynomial $P_{j,+},P_{j,-}$ from the preceding construction. On a fixed closed ball about the unique real vector $t^0$ with $\sum t^0_j w_j=\mu$, choose a constant $L_0$ larger than all $|t_j|$. Form the single polynomial
\[
     P_t=\sum_j
       \left(\sqrt{L_0+t_j/2}\,P_{j,+}
                   +\sqrt{L_0-t_j/2}\,P_{j,-}\right).
\]
Its exact real moment list is a continuous function of $t$, uniformly tending on that ball to $Wt=\sum_j t_j w_j$, with costs tending uniformly to zero. Indeed all mixed terms vanish in the limit and the diagonal differences are $t_j$. Write the exact list as $Wt+e(t)$. For sufficiently accurate packets the map $t\mapsto t^0-W^{-1}e(t)$ takes the ball into itself. Brouwer's theorem supplies a point with the desired exact list, proving (1).

## Scope of the obstruction

For the prescribed pure incident the full remote chain sees the exact rank-one angular laws, and every fixed finite family of remote angular densities can be made small in $C^m$ by increasing the fixed cost order. The polynomial giving a finite list above depends on that list and on the requested accuracy. There is no uniform infinite-chain bound and no assertion of small traces on the entire enclosing wall. In fact a polynomial with $P(k)=0$ whose generated field vanishes on a complete enclosing wall must be zero, by exterior uniqueness and $P(kc)a(c)=0$ on the real band. Thus passing to full wall constraints is essential. Neither a second physical wall nor a violation of R998 follows.