# The quadratic boundary response

## JD1. The Eulerian formula

We work on a fixed $t=s/\delta$ interval bounded away from zero. At the beginning of a step the entire enlarged annular chart has the original smooth signed graph, with no prior motion there. The weighted equation is $L=0$ of HA2. Let $p_i$ denote the **actual** coordinate derivative $\partial_q W_i$ on the graph of either field. In this chapter lowercase $p_i$ are functions, not transverse coordinates. For a graph perturbation $q=f+\tau F_*$ write $W^{(1)},W^{(2)}$ for coefficients of $\tau,\tau^2$ of the Eulerian solution, with no factorial in the series. Then
$$
             W^{(1)}=-F_*p_i,\qquad
             W^{(2)}=-F_*\partial_q W^{(1)}
                                   -\tfrac12 F_*^2 W_{qq}        \tag{JD.1}
$$
on that arm. Retuning occurs on separate fixed charts. The two interior equations of these variations are homogeneous on the original domains. Near the rim all wall changes are away from the circle. These identities follow by differentiating on smooth charts and removing the coordinate transport terms, with the fixed-moment normalization unchanged on the reservoir tests. The Eulerian variations are energy fields on each fixed actual member. One can take the chart transport supported only in smooth wall charts disjoint from the rim and all passages, where the ordinary derivative estimates apply.

Write $C=g^{ij} f_{ij}$ in the notation of (JA.2). Twice differentiating the zero trace and using $L$ gives
$$
                H W_{qq}=C p_i+2v\cdot\nabla p_i.
$$
The inward conormal in the form measure $ds\,d\theta$ is
$\mathcal N=H\partial_q-v\cdot\nabla$ on boundary data, where the last gradient is tangential in $(s,\theta)$. If the first variation with boundary value $-F_*p_i$ has inward conormal $-\mathcal N(F_*p_i)$, then (JD.1) becomes
$$
 H W^{(2)}= F_*\,\mathcal N(F_*p_i)
               + F_*(v\cdot\nabla F_*)p_i-\tfrac12 C F_*^2 p_i.  \tag{JD.2}
$$
The first term here refers to the actual first response with the appropriate sign. We use a local expansion of that response below, including an error estimate. The cancellation of terms with $v\cdot\nabla p_i$ in (JD.2) is important.

## JD2. Oscillations and their local conormal series

Take an integer $\lambda$ nearest to $\delta^{-12}$. With $\phi$ a free common phase let
$$
 \kappa_j=a_j s+c_j\theta,\qquad
 (a_j,c_j)=(1,0),(0,1),(1,1),(1,-1),
$$
where the subscript on $c_j$ here is a carrier index only. Use the physical graph oscillation
$$
       F_* =2\sqrt{\epsilon\lambda}\sum_{j=1}^4
                   A_j(s/\delta,\theta)
                       \cos(\lambda\kappa_j+c_j\phi).             \tag{JD.3}
$$
The amplitudes are real for real inputs, smooth compactly supported in a fixed $t$ interval, analytic in angle at a step. Reflection interchanges the last two at $\theta\mapsto-\theta$; the first two are even. Thus $\phi=0$ preserves $J$. We also use complexification and the translated estimates of HE2 in the analysis, with the carrier phases kept separate from the slow amplitudes.

We state and prove the local expansion needed for (JD.2). Use a single carrier covector $\xi=(a,c)$ in this list or its negative. The leading conormal multiplier is
$$
          -\lambda\sigma(\xi),\qquad
       \sigma(\xi)=\sqrt{H g^{ij}\xi_i\xi_j-(v\cdot\xi)^2}.       \tag{JD.4}
$$
For a boundary datum $e^{i\lambda\kappa}b$ remove the exponential from the conormal. For any finite $J$ its local expansion has the form
$$
            \sum_{r=0}^J \lambda^{1-r} N_r(\xi)b .               \tag{JD.5}
$$
Here $N_0=-\sigma$, each $N_r$ is tangential differential of order at most $r$, with smooth coefficients depending on finitely many wall derivatives, and
$$
 \begin{split}
 N_1(\xi)&=\text{multiplication}+
                       i\,\partial_\xi\sigma\cdot\nabla,\\
 N_2(\xi)&=\text{orders at most one}+
              \tfrac12\partial_{\xi_i}\partial_{\xi_j}\sigma\,
                                              \partial_i\partial_j .
 \end{split}                                                      \tag{JD.6}
$$
The multiplication in the first line can be complex. Only its even carrier average will be needed.

Here are details of construction and error control. In $y=q-f\ge0$ the principal part has normal coefficient $H$, cross coefficients $-2v^i$, and tangential metric $g^{ij}$, evaluated with $R_c(s,y+f)$ off the wall. Substitute
$$
       e^{i\lambda\kappa}
       \sum_{r=0}^J\lambda^{-r} e^{-\beta z}U_r(z,s,\theta),
       \qquad z=\lambda y,\qquad
                    \beta=(\sigma-i v\cdot\xi)/H .
$$
The leading normal operator before removing the decay is $H\partial_z^2-2i(v\cdot\xi)\partial_z-g^{ij}\xi_i\xi_j$. It kills $e^{-\beta z}$ and after conjugation is $H\partial_z^2-2\sigma\partial_z$. Set $U_0=b$, and at each stage invert this last operator on polynomials, requiring $U_r(0)=0$ for $r>0$. It is invertible with that condition by descending coefficients. The source is polynomial by Taylor expansion in $y$ and differentiating the exponential. Each loss of one power of $\lambda$ permits at most one more tangential derivative on $b$. Taking the conormal gives (JD.5). For the top derivative symbols, insert the amplitude $e^{i\eta\cdot(s,\theta)}$ and compare with the same construction at $\xi+\eta/\lambda$ on a constant amplitude. The recursion is unique and the degree-$r$ part in $\eta$ at step $r$ comes only from Taylor expansion of $-\sigma(\xi+\eta/\lambda)$, giving (JD.6).

Cut off for $y$ larger than a sufficiently small fixed multiple of $\delta$, staying off the other chamber wall and in the fixed chart. The cutoff errors are exponentially small in $\lambda\delta$ with fixed derivative losses. In the remaining residual the first omitted order is $\lambda^{1-J}$. Each factor $z^d e^{-\beta z}$ and any fixed number of its derivatives is bounded by a constant times $e^{-c z}$, also on small complex translations. With each underlying amplitude derivative of order $l$ bounded by $C_l\delta^{-l-C_0}$, the residual through any fixed $k$ derivatives is bounded by
$$
     C_{J,k}\lambda^{1-J+k}\delta^{-J-2-k-C_0}
$$
times finite coefficient bounds, after enlarging fixed constants. This follows directly from the recurrence count through $J+2$ tangential differentiations and the Taylor remainders, using $\lambda\delta>1$. Background coefficients in the operator are the fixed chart coefficients. Input bounds $C_l$ can include the actual-field bounds of HE2 on the annulus and any fixed angular derivative losses. Thus the residual may be made $O(\delta^N)$ in any needed finite norms by choosing $J$ large depending on those orders and $N$. The convention on symbols below is to retain sufficiently many terms first, then impose sufficiently small powers of derivative losses on slow angular data as in JG.

To see that this gives the physical conormal variation, compare the local approximate solution for the first Eulerian boundary value to the actual derivative. In the physical problem the zero-boundary inverse of HE1 applies to the residual, using its small local norm. In the chamber the approximate extensions have zero fixed moments and meet the required traces. Their weak residual against either unscaled mode is $O(\alpha\delta^N)$ by the local $O(\alpha)$ energy, with the normalized fields as in U7. Equivalently Green's identity pairs each oscillatory boundary value against the conormal of the unscaled mode with this bound. Since the varied fields have been divided by $\alpha$, the matrix derivative requiring compensation is $O(\alpha^2\delta^N)$ by (F.8) or the corresponding Hadamard identity. Its compensation on the three remote patches has the same size, and the normalized chamber remainder is $O(\delta^N)$ in energy by U7. In the physical problem the remote contribution is likewise $O(\delta^N)$ in scaled units by HE1. This argument is applied to the whole first variation or separately to a carrier with the indicated factors, absorbing any fixed inverse powers in $N$. Local smooth estimates on the annulus give arbitrary fixed derivative accuracy in (JD.5) after increasing $N$. Since the extensions are supported off the rim, their first-order row outputs are smaller than any prescribed power by the same estimates on an inner collar of radius comparable to $\delta$. The exact statements here need only arbitrarily high **fixed algebraic** accuracy.

## JD3. The slow part of the quadratic trace

Use (JD.5) in (JD.2). Terms with nonzero phase gradient in a product have the exponential with a nonzero covector from the finite set $\pm\xi_j\pm\xi_l$. They can again be removed to any prescribed algebraic accuracy in the rows and the remote compatibility equations. Indeed apply the local extension just proved to their boundary data, whose derivatives after extracting the exponential have the same scaled bounds with a fixed extra power. This also treats radial-only phases. Terms of zero gradient are precisely the two opposite phases of a common carrier. Terms on the remote charts involving the first retuning or its first fields are negligible: the remote velocity at first order is $O(\alpha^2\delta^N)$, and there the first responses after the local extension have the scaled energy bounds just proved, hence the same fixed-patch smooth estimates.

For the opposite-phase terms the factors in (JD.3) give $\epsilon\lambda A_j$ multiplying $N_r(\xi_j)+N_r(-\xi_j)$ applied to $A_j p_i$, with factor $\lambda^{1-r}$. The order-one differential terms cancel at $r=1$. At $r=2$ the principal tensor is
$$
                       T=\sum_j A_j^2 \sigma''(\xi_j).
$$
The differential expression at this order is $\operatorname{div}(T\nabla\,\cdot\,)$ plus multiplication. Here the divergence and gradient use $ds\,d\theta$. To verify the first-order coefficient, the inward conormal has the local symmetry of the Green pairing. Use two of the cutoff extensions of JD2 with opposite phases and arbitrary fixed smooth compactly supported amplitudes in a wall subchart. Green's formula gives equality of their bilinear conormal pairings to arbitrarily high order, since the residuals have that accuracy. Comparing powers for this fixed subchart and letting $\lambda$ tend to infinity proves $N_r(\xi)^*=N_r(-\xi)$ for the formal bilinear transpose. Thus the sum sandwiched by $A_j$ is symmetric, with principal tensor from (JD.6). A symmetric scalar operator of order two minus the stated divergence has only order zero. The result holds as a local identity in the coefficients and hence for the scaled amplitudes too. The last two terms of (JD.2) are scalar multipliers on $p_i$.

It follows that the slow second-order boundary **value**, to any prescribed algebraic accuracy as above, has the common form
$$
       \frac{\epsilon}{H}\{\mathcal C p_i+\mathcal B p_i\},
 \qquad
       \mathcal B=\operatorname{div}(T\nabla\,\cdot\,)
                         +\sum_{r=3}^J\lambda^{2-r} B_r .        \tag{JD.7}
$$
The multiplier $\mathcal C$ may include terms from $r\ge3$. Each $B_r$ has order at most $r$ and uses at most $r$ total derivatives on the amplitude factors and its input, with fixed smooth coefficients. In scaled derivatives the multiplier is bounded by $C\lambda^2$ times fixed amplitude bounds. In particular no order-$\lambda$ first derivative is being ignored.

## JD4. Mean subtraction

In addition to $F/G$ in JB, use a single real mean graph height
$$
         F_{\rm av}=\frac{\epsilon}{H}
                  \left(\mathcal C+\frac{\mathcal B P_1^\nu}{P_1^\nu}\right)
                                                                    \tag{JD.8}
$$
on the annulus. The denominator has a positive multiple of $s$ there. The Eulerian first response to this height subtracts $p_i F_{\rm av}$. Formula (JD.7) on the target data thus has zero first component and second component $-2s B/H$ as in (JB.1), where
$$
      B=\epsilon \mathcal R,\qquad
      \mathcal R=-\frac1{2s}
                 [\mathcal B P_2^\nu-\mu\,\mathcal B P_1^\nu] .  \tag{JD.9}
$$
It will be essential to impose the moments on this **whole** $\mathcal R$ including the retained $B_r$ terms. Its leading differential part is
$$
      -\frac{P_1^\nu}{2s}\,
       \frac{1}{(P_1^\nu)^2}
                   \operatorname{div}((P_1^\nu)^2 T\nabla\mu).   \tag{JD.10}
$$
The terms from $r\ge3$ are lower powers in the scaled annulus estimates. Indeed the crude bound for each after division by $2s$ is $C\lambda^{2-r}\delta^{-r}$ in scaled norms, since $P_i^\nu=O(\delta)$ with the same scaled bounds. In particular the largest such coefficient is $O(\delta^9)$ before angular losses.

The combination (JD.8) also cancels the entire multiplier $\mathcal C$ on the **actual** pressures. The error in the remaining differential terms from replacing $p_i$ by $P_i^\nu$ will be estimated explicitly in JF. All heights are a single ordinary real graph for real data. The construction makes no supplementary change of boundary data in the physical equation.
