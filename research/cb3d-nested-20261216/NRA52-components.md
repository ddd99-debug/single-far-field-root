# NRA52-5. Entire finite-slope components at a steep pressure window

Keep the genuine NNT42 expanding alternative and the strict steepness hypothesis of N424. One can select its records so that the results below hold. They apply to **any fixed** input angle $\alpha$ with nonzero remote profile along a subsequence. Such an angle exists for a bounded angular return by NRA52-2 §1. No fixed angle is presumed in the full moving-record alternative.

Write $\alpha\to\beta$ for a finite Julia slope of NEE51-9. Thus there is a genuine active output at each $\alpha e^{-rz}$ with argument $\beta e^{-r\Lambda z+o(r)}$, $\Lambda\ge\lambda>1$. These are actual angular slots of the finite holomorphic correspondence. Form the weakly connected component of $\alpha$ in this directed relation. After a common subsequence, every vertex in the component has nonzero profile for the same entry. The statements hold at each fixed vertex, with no growing-depth limit taken in the physical estimates.

1. At every vertex all but at most one of its $d$ outgoing active slots have finite Julia slope. There are no self-steps or reciprocal pairs. All steps to the same target from a given input have the same limiting slope. No simplicity of those slots is asserted.
2. Put $b=37/(38p)$ with $p=14/3$ and $c=-\log(1-b)$. For each such edge,
\[
 M_\beta\ \ge\ e^{p\log\Lambda-c_e}M_\alpha,\qquad
 0<M_\alpha\le1 ,                                                     \tag{1}
\]
where $M_\alpha$ is the real-ray supremum of NRA52-1. One may use $c_e=c$, and $c_e=0$ if both normalized physical charts of that edge are constant. If just one is constant one may take $c_e=-\log(1-11/(19p))$.
3. Thus every infinite path from this vertex has a positive lower frequency of steps connecting nearby physical windows with **bounded** slope. More precisely let $\epsilon=\tfrac12p\log\lambda$. Count steps among the first $m$ with at least one nonconstant normalized physical chart and
\[
                     p\log\Lambda<c+\epsilon .
\]
Their number $N_m$ satisfies
\[
                 c N_m\ge\epsilon m+\log M_\alpha .                 \tag{2}
\]
In particular one can take such a path, since $d\ge2$. Nonconstant chart means the physical gap at the scaled centers is at most a fixed multiple of the larger physical clearance on this edge, along the common subsequence. This multiple need not be uniform over the whole path.

## 1. Record selection with an asymptotically vanishing compact error

In N424 §1 take $M=M_j\to\infty$ slowly enough that
\[
                     M_j Q_j \int_{s_0}^{T_j} L(v)\,dv=o(T_j).
\]
This is possible by the square integrability used there. The same record excess remains, and all the backward bounds before the selected radii remain valid. In particular the compact and intermediate exterior comparison at a **fixed** earlier window point $\alpha e^{-r_j z}$, $\Re z>1$, now gives an additive error $o(U_j)$ for the winning entry, uniformly over exterior arguments of modulus at most $Q_j$. To check the change to N424, the starting term there still has log $o(T_j)$ and the convolution contribution is at most $C U_j/(M_j-C)$, using the full earlier-radius penalty on the way to the fixed point. The anchor bound at that point is at most $U_j$ up to a harmless fixed factor. Fixed compact arguments are handled by the same bounded paths of N424. None of the kernel estimates subsequently used require an upper bound on $M_j$.

Fix $s>0$ with $|f_\alpha(s)|>.9 M_\alpha e^{-ps}$. At $\alpha e^{-r_j e^s}$ there are at least $d-1$ slots of physical modulus at most $Q_j$ by NLS45-09. At those slots compact and exterior positions are impossible since the normalized remote trace is nonzero while the prescribed plane and sine, even with the weight, are $o(U_j)$ on that modulus range. Hence they tend to the rim.

If one of these had depth divided by $r_j$ tending to infinity, use the unbounded depth comparison N424 §2. The second leg and corner vanish in the normalized limit. On the first leg one can bound the limsup by $.17 M_\alpha e^{-ps}$ using the **real** radial profile. Here the zero-bend first leg needs a path check if the initial angular separation is tiny. Keep the second leg bent away from the first with the original fixed slope of N420 and take the first leg radial. The opposing terminal depth is much larger than the first, so at comparable running depths on the first leg it might meet the second terminal itself. Instead use the following vanishing-bend limiting argument, which avoids that problem.

Take the original opposing bends of N424 with an arbitrary fixed slope $\kappa\in(0,10^{-3}]$. For each fixed $\kappa$ the exponent 4 tails are uniform in $j$, with constants allowed to depend on $\kappa$. Indeed the separation argument there uses just a positive bend, and the exceptional interval at comparable depths has bounded length. On all earlier fixed backward intervals the first-leg point is in the same scaled window with real part $e^{s+u}$ and imaginary part of modulus $\kappa e^s(e^u-1)$ in the limit, using the Euclidean-depth parameter $u$. The absolute normalized anchor bound is $e^{-p(s+u)}$ there. Before the exceptional interval, the integral with weight $e^{-4u}$ has an absolute bound independent of $\kappa$ by N420 (5)–(7), since the opposite terminal depth ratio is large there, using the fixed large cutoff ratio in N424 §2. The exceptional interval recedes to infinity for each fixed bend, and all contributions from it and later vanish in the limsup for that bend by the exponent 4 tails. Therefore, on passing first to the limsup for each bend and then to $\kappa\downarrow0$, one may use the real profile on every fixed bounded interval and then send that interval to infinity, with the preceding uniform pre-exceptional tail. The higher frequency terms tend to zero by N420 §4. This gives the claimed $.17 M_\alpha e^{-ps}$ upper bound for the first integral in the iterated limit. It contradicts the chosen first endpoint at a genuine root. Thus all the $d-1$ indicated depths are $O(r_j)$ and by NEE51-9 give finite slopes.

## 2. The component and pressure balances

The set of incoming angles at any fixed target $\beta$ is countable. Indeed
\[
                   H_\beta(X)=\sum_Y\Re\frac{\beta+Y}{\beta-Y}
\]
is positive harmonic on the collar. Each incoming angle gives a positive outer atom of its finite boundary measure by NEE51-9 and the radial Poisson formula. Outdegree is finite, so the entire weak component is countable. Diagonal extraction gives profiles and the physical scaled charts for all its fixed vertices and edges. Reciprocity of nonvanishing along edges with different endpoints is NRA52-1. Self-steps are impossible at a nonzero profile by N426.

If the same ordered pair has two different slopes, its common scaled weighted cosine vanishes on both real dilations by N424 and the two true output slots. It is nonzero by the remote-profile argument of NEE51-7 §3. On the real logarithmic strip between the two dilation lines, the energy argument of that same section applies without change. Both lines may have positive offsets, since only their fixed separation is used and one works at sufficiently large time. This gives a contradiction. Reciprocal edges are excluded directly by NEE51-7 §3.

Integrate (1) of NRA52-1 from $s$ to $\infty$, using the decay at infinity. It gives
\[
 M_\alpha\le e^{-pl}M_\beta+b\max(M_\alpha,e^{-pl}M_\beta),
                     \qquad l=\log\Lambda .
\]
This proves (1) here, with the improvements from NRA52-2 §1. A step outside the count in (2) has $\log M_\beta-\log M_\alpha\ge\epsilon$, while a step within it has increment at least $2\epsilon-c$. Summing and using the upper bound 1 gives (2). The characterization of nonconstant charts follows from the normalization of NRA52-1 and the usual local distortion and covering bounds comparing physical clearance with the absolute radial derivative in log depth.

This conclusion strengthens the single successor comparison of NEE51-8 without imposing regularity. It does not imply that all steep records have a fixed initial angle or that a sequence of different active edges of bounded slopes repeats a fixed physical chart.