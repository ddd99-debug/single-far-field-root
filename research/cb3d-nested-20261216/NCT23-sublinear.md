# NCT23-02. Sublinear dependence on the test cone suffices in the normal-window argument

Keep the normal-window hypotheses of N169 and N171, including their **raw height** bound on every fixed compact scaled disk. For each required sign replace (C) in N169 by the weaker assumption that its displayed limsup is bounded by $F(C)$, with $F(C)=o(C)$ as $C\to\infty$. One may assume $F$ nonnegative and nondecreasing by applying the norm bound at successive larger integers, using monotonicity of the left side and taking the maximum of the resulting bounds so far. This changes neither conclusion. In particular NCT23-01 applies to normal points with $\lambda/|a|$ bounded.

Here are the changes in the proof. In the estimate N169 (2), with path upper bound $Ls$ and output radius $Cs$, one can take the input radius $10(1+L+C)s$ throughout. This leaves room for the convolution and both rims in N135. The new initial term in (2) is consequently $s F(10(1+L+C))$, and the remaining error is $o_{\Pr}(s)$ for fixed $L,C$ and fixed scaled disk. The expected clock bound of the first-height motion comes from its stopped modulus. The projected base clock is bounded using its stopped modulus on the fixed disk. Both statements allow an extra stop before disk exit.

In N169 §3 the final disk radius $D$ can be very large compared with the first trial level $q_1$. A single use of (2) at cone radius proportional to $e^D$ would therefore not be justified for this purpose. Instead apply (2) **separately for each trial**, with the added stop at the first hit of $\Re u=q_j$. Use $L=2e^{q_j}$ and $C=3e^{q_j}$, since the true modulus bound for every root up to such a stop is $(1+o(1))se^{q_j}$. The output covers the comparison at the first line hit. Take $q_1$ sufficiently large that
\[
           F(10(1+5e^q))<(k/4)e^q\qquad(q\ge q_1).
\]
Now perform the finite sequence of trials and choose the final disk $D$ as in the original proof. There are only finitely many errors $o_{\Pr}(s)$ to combine. In particular a successful trial can be selected from the same Brownian history as the surviving second lift. The probability argument and the logarithmic barrier for the normalized second lift are unchanged.

For N169 §4, first work on the enlarged disk of radius $D+1$. At the initial point the cost for output radius $Cs$ is bounded by $s F(10(1+2e^{D+1}+C))$. The subharmonic extension argument there yields throughout the disk of radius $D$ a uniform input bound with
\[
 F_D(C)=1+(k/2)e^{D+1}+F(10(1+2e^{D+1}+C)).
\]
This is still $o(C)$ for fixed $D$. N169 §5 applies the preceding first-line procedure for its starts in that disk, with $F_D$ replacing $F$ and the first line beyond $D+3$. Its argument using the ordinary first-line density for a near-maximal comparison root does not involve initial cone cost. When perturbing a critical start, preserve the finitely many norm estimates needed at a time by continuity on the tested compact cones.

In N171 §1 take the test annulus to have outer radius $C_1s$ with $C_1=10e^{x_0+2}$ and inner radius $e^{x_0}s/10$. This contains the needed heights with margin on both rectangles for large $s$. Use N169 §4 on the left edges in the disk $D_0=\sqrt{x_0^2+(\pi+\eta)^2}$ with any fixed enlargement $\delta<1/4$ in place of the enlargement 1 above, and an initial input radius at most $C_2 e^{x_0}s$ with $C_2$ fixed as $x_0$ increases. Such a choice follows from the linear-in-$L+C$ enlargement just given, with a factor of 2 for the interior norm-to-supremum inequality. One may retain the maximum of the initial cost and the plane bound as in N169 (4). Even adding $F(C_2e^{x_0})=o(e^{x_0})$ to $(k/2)e^{D_0+\delta}$ leaves the strict gap to the plane at $x_0+1$ by first fixing a sufficiently small angular half-width $\eta$, then taking $x_0$ a sufficiently large fixed constant before sending $s$ to infinity. Both signs are included by taking the larger cost function. No further part of N171 uses (C).

This relaxation preserves the necessity of a suitable height envelope and of the actual pure plane comparisons. A controlled point of NCT23-01 alone need not be at a normal maximum.
