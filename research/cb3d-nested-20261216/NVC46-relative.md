# NVC46-7. Relative compactness for a diverging physical aperture with nondegenerate log speed

Use the genuine two-end setup of NVC46-2 with a persistent compact member and same-side joint point. In physical log time put $\phi(s)=\log y(e^s)$. Assume
\[
    \phi(s)-s\longrightarrow+\infty,\qquad \phi(s)\longrightarrow-\infty,
               \qquad\liminf_{s\to-\infty}\phi'(s)>0.                 \tag{1}
\]
Do not assume an upper or lower bound on the physical ratio beyond these statements. The last assumption is additional. It will be used explicitly.

The real slope $\phi'$ is bounded above. In fact $\phi(s+z)-\phi(s)$ is holomorphic and uniformly bounded for $|z|<c$ at every late real center. The two disk roots are uniformly separated by compactness of one and approach of the other to the circle. As in NEN45-1, on a small relative physical disk at the input the joint branch moves by $O(|z|)$ in disk hyperbolic distance. The inverse chart is univalent on a disk of radius comparable to the output disk distance to the unit circle. Distortion bounds the change of physical value by $C|z|\,\mathrm{dist}(y,L)\le C|z|y$ using the omitted endpoint as origin. This proves the assertion without requiring comparability of the input and output scales. Uniform bounds on fixed derivatives follow. Hence $\alpha=\phi^{-1}$ on the late real interval is real analytic with a fixed complex strip and all fixed positive derivatives bounded there after narrowing, by (1) and local analytic inversion. In particular $c_0\le\alpha'\le C_0$ and $\alpha(s)-s\to-\infty$.

Assume for now the actual anchor pair in affine real quadratures has a convergent real graph representation
\[
      a(s)\to a_*,\qquad w(s)=\psi(a(s))+O(e^s),\qquad \psi''(a_*)\ne0,       \tag{2}
\]
with $\psi$ real analytic. The error holds on a fixed narrower complex strip and the traces are bounded there. We prove the following. For $p>128$ fixed and $\epsilon=1/100$ put
\[
 D(s)=\|a-\mathrm{avg}_{[s,s+1]}a\|_{L^p[s,s+1]} .
\]
Suppose $r_n\to-\infty$ is a sequence of centers such that
\[
 h_n=D(r_n)\ge c e^{\epsilon r_n},\qquad
 D(r_n+t)\le h_n e^{\epsilon|t|}                                     \tag{3}
\]
at every translated center below a fixed upper cutoff. Write $a_n^0$ for its unit-window mean. The following two limits exist after subselection on a common thin strip over every compact real interval:
\[
   f(t)=\lim\frac{a(r_n+t)-a_n^0}{h_n},\qquad
   g(t)=\lim\frac{a(\alpha(r_n+t))-a_n^0}{h_n}.
\]
They satisfy
\[
       g=\mathcal S f,\qquad g^2=\mathcal S(f^2),                     \tag{4}
\]
where $\mathcal S$ is the uncentered convolution of NVC46-2. Both functions and their first two derivatives grow at most as $C(1+|t|)^C e^{\epsilon|t|}$. The real function $f$ has unit oscillation norm on $[0,1]$. This is relative compactness at the actual normalization, not just existence of some constant blowup.

## 1. Uniform translated identity on the real line

Use the two translated true inputs
\[
 P_1(t)=\frac{a(r_n+t)-a_n^0}{h_n},\qquad
 P_2(t)=\frac{w(r_n+t)-\psi(a_n^0)-\psi'(a_n^0)(a(r_n+t)-a_n^0)}
                   {\psi''(a_n^0)h_n^2/2}.
\]
Cut the original anchor smoothly to constants above the fixed range as in NEN45-3. For $j=1,2$ the inputs on a unit interval of index $k$ have bounds
\[
           \|P_j\|_{p/j}\le C[(1+|k|)e^{\epsilon|k|}]^j.            \tag{5}
\]
Indeed apply overlapping means to the first input and Taylor on the real interval to the second. The real profile error $e^{r_n+t}h_n^{-2}$ is bounded by the stated exponential envelope through the fixed upper cutoff by (3), and after it the crude bound $C h_n^{-j}$ suffices.

Set $\alpha_n(t)=\alpha(r_n+t)-r_n$, $d=\exp(\alpha_n(t)-t)$. For either input $P=P_j$ we have the exact equation up to the indicated true error,
\[
 P(\alpha_n(t))+\operatorname{pv}\int_{\alpha_n(t)}^\infty
        \frac{e^z}{e^t-e^{\alpha_n(t)}}\,
        K'\!\left(\frac{e^z-e^{\alpha_n(t)}}{e^t-e^{\alpha_n(t)}}\right)
                     P(z)\,dz
        = O(e^{(r_n+t)/2}h_n^{-j}) .                               \tag{6}
\]
This is the uniform real estimate NVC46-2 §1 after changing the test variable, with no assumption on the length of the opening. Constants are annihilated exactly. The kernel as a function of $z-t$ has the universal principal part $-1/[\pi(z-t)]$ near zero and real analytic plus real analytic times $\log|z-t|$ remainder with uniform bounds for $d\le1/4$. This follows directly from the expansion in NEN45-3 §1; its coefficients depend analytically on $d$ too. On the negative tail down to the lower limit it is bounded by $C e^{z-t}$ and on the positive tail by $C e^{-(z-t)/2}$. For the first estimate use analyticity of $K'$ at zero. Thus bounded $L^{p/j}$ operator estimates hold using (5), including at the moving lower endpoint.

## 2. Joint complex estimate retaining the true early position

Write $\rho=t-iv$, $0<v\le v_0$, with $t$ in a translated unit interval of index $k$ and $v_0>0$ sufficiently small independently of $k$. For each fixed $k$ and sufficiently large $n$,
\[
 \begin{split}
 |P_j(\alpha_n(\rho))-iP_j(\rho)|
   \le &\, C[(1+|k|)e^{\epsilon|k|}]^j v^{-j/p}\\
       &+C\int_0^v
           (|P_j(t-iw)|+|P_j(\alpha_n(t-iw))|)\,dw.                \tag{7}
 \end{split}
\]
The strip widths and constants are common for the limiting estimates, while the threshold in $n$ may depend on $k$.

For verification of (7), continue the residual on the left of (6) holomorphically on a strip over a larger interval. The lower endpoint is the holomorphic $\alpha_n(\rho)$, the pole is at $\rho$. Both stay in the original analytic strip after narrowing by the speed bounds. Along the long real gap between them the complex ratio in the kernel is in a fixed neighborhood of the regular segment below one, except near the pole chart. In particular the lower portion where the numerator may nearly vanish uses the analytic branch of $K'$ at zero. The real integral near $z=\rho$ is defined by continuing the two endpoint logarithms and the averaged pole indentations as in NEN45-6 §2. The distant cutoff is never moved. A uniform crude holomorphic bound $C h_n^{-j}$ follows by subtraction at the pole using original strip bounds and Cauchy estimates on smaller disks, with the remaining gap bounded by the integrable exponential kernel. This does not cost a factor growing with the distance between the endpoints. On the real diameter the right side of (6) is $O_k(e^{(1/2-j\epsilon)r_n})$. A two-constants estimate in upper and lower half disks therefore gives $o(1)$ on a common thinner strip at every fixed $k$.

Return the contour to the real line, leaving the lower leg $\alpha_n(t-iw)$ and the two sides of the cut between $\rho$ and $t$. The pole contributes $-iP_j(\rho)$ as in NEN45-6 §2. The logarithmic cut has bounded jump, and the displaced lower leg has bounded length derivative and a bounded kernel there (in fact $O(d)$). All real tails are controlled by (5), and the real-contour pole costs $C v^{-j/p}$ times the local norm. This proves (7). This step uses the actual inverse $\alpha$ with its uniform strip, not an arbitrary measurable choice of inverse.

Put $M_t=\sup_{0<v\le v_0}v^\delta\max(|P_1(\rho)|,|P_1(\alpha_n(\rho))|)$ with $\delta=2/p$. By (2) and (3), at both of the complex inputs
\[
                  P_2=P_1^2(1+o(1))+o(1)
\]
uniformly on each fixed window. Indeed the unnormalized first coordinate converges to its limit locally uniformly in the strip by normality, and the graph error after division is bounded by $C_k e^{r_n} h_n^{-2}=o(1)$ at either end. At a maximizing $v$, write $x=P_1(\alpha_n(\rho)), y=P_1(\rho)$. Then (7) gives
\[
 v^{j\delta}|x^j-i y^j|
      \le C[(1+|k|)e^{\epsilon|k|}]^j + C v_0 M_t^j+o(1)M_t^j
                                       \qquad(j=1,2).
\]
The two left equations cannot vanish simultaneously at a nonzero pair. Compactness on the unit sphere and a sufficiently small common $v_0$ give $M_t\le C(1+|k|)e^{\epsilon |k|}$. Reflection and the submean inequality ($\delta<1$) on smaller disks give the same bound for both analytic inputs through the axis. Cauchy gives the derivative bounds on a further smaller strip.

Pass to limits in (6) using the new local analytic convergence and the summable tails (5), subtracting at the singular point. Since $\alpha_n(t)-t\to-\infty$ locally uniformly, the integral becomes exactly $-\mathcal S f$ or $-\mathcal S(f^2)$ respectively. The early inputs converge to $g$ and $g^2$ by the same Taylor control. The normalization survives by local analytic convergence. This proves (4) including the stated growth. No assertion of boundedness on the entire line is available at this relative scale.
