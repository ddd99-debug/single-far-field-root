# NST29. An upper barrier for the conditional loss at every pair of levels

Use the single-axial-puncture hypotheses, all actual marks and the fixed tests of NDT28, N211 and N213. Let $m\ge n$ be any large levels. In N213 follow on $X$ the whole initial list with $|Y_n|>1$, with its count before normalization. For $a=2/k$ fix $b>a$ and put
\[
       G_b(w)= -\log|\tanh(\pi w/(4b))| \quad (|\Im w|<b),
\]
extended by zero outside that strip. Write $p_Y$ for the conditional probability given the past at $\tau_n$ and this particular label that $|Y_m|\le1$. There are constants depending only on the fixed experiment and the chosen strip such that
\[
 {\mathbb E}\sum_{|Y_n|>1}
      \Big((\log m-C_b)p_Y-G_b(Y_n/m)\Big)_+
                         \le C_b e^{-c_b m}.                         \tag{1}
\]
The statement is one-sided and unconditional on the initial slope of capacity. No good sequence of levels, tracking a fixed angular selection, or upper cutoff on $Y_n$ is needed. The incident plane and full radiation input are used through the off-strip physical trace estimate. In the central substrips and at comparable levels it has the Green scale in N213 up to the choice of wider bank.

### Uniform off-strip comparison

Fix $\epsilon=(b-a)/4$. In the scaled variables $W=y/m$ the proof of NHJ27-lines gives
\[
              F_m(mW)\le C e^{-c m}
\quad\text{if}\quad
        a+\epsilon\le|\Im W|\le b+1,\quad |\Re W|\le c_* m            \tag{2}
\]
for a sufficiently small fixed $c_*>0$. Indeed the bound (4) of NMA26-price for the two actual scattered entries is $C\exp(m+C\sqrt{|y|})(1+\sqrt A)$ on the radial paths used for the annular Jensen comparison. The plane of the growing sign has modulus at least $\exp(m(1+k\epsilon/2)-O(1))$. Choose $c_*$ small enough for the square-root cost to be less than $k\epsilon m/4$ for all late $m$. The initial product of the two radial totals divided by the square of this plane is exponentially close to one on the initial circle, as it is on compact scaled sets in NHJ27-lines, by the same fixed initial annulus bound. The logarithmic positive part at all later radii is bounded by $C e^{-cm}(1+\sqrt A)$, integrable in the angle with bounded mean factor. All joint comparison points lie beyond the initial circle by uniform physical escape and count no more than the radial product's zeros there. The annular Jensen argument thus gives (2). On the vertical end regions $|\Re W|\asymp c_*m$ we may instead use $F_m(mW)\le C f_m=O(\log m)$ by Poisson comparison in $1/y$ and NFA28-gap, uniformly for $|\Im W|\le b+1$.

### Occupation test

Take $G_b$ truncated above at $M=\log m-C_b$ with $C_b$ large enough to give the constant $M$ on $|W|\le 2/m$. Denote this truncated function multiplied by a smooth real cutoff in $\Re W$ by $q_m$. The cutoff equals one up to $c_*m/3$, vanishes beyond $2c_*m/3$, takes values in $[0,1]$, and has bounded first two derivatives. Then $0\le q_m\le G_b$ and $q_m=M$ on $|W|\le2/m$. Within the strip the truncation gives only a nonpositive Laplacian away from the cutoff, by the derivative jump or the minimum of two harmonic functions away from zero. Extending by zero at the horizontal banks adds a positive line measure whose density is the absolute normal derivative of $G_b$, bounded by $C_b e^{-\pi|\Re W|/(2b)}$. The product terms from the vertical cutoff are bounded by $C e^{-c m}$ on its transition region since both $G_b$ and its gradient decay at this rate there. Thus
\[
          \int F_m(mW)\,d(\Delta q_m)_+(W)\le C e^{-c m}             \tag{3}
\]
by (2) and the vertical comparison. The same estimate holds uniformly after convolving $q_m$ with a nonnegative smooth approximate identity of radius below $\min(\epsilon/2,1/(2m),1/4)$ since the positive part is bounded by convolution of the positive part of the distributional Laplacian and the same support margins apply. In this convolution statement the off-strip comparison (2) may be proved with $\epsilon/2$ and a smaller $c_*$ from the start.

For a smoothed test apply the conformal time change and Itô formula from N213 §3, keeping only the positive part of the drift. The expected positive drift summed over the initial labels is bounded by an absolute multiple of the left side of (3), since the marked continuation is injective on the countable fiber, the occupation of $X$ after $\tau_n$ is dominated by its full occupation up to $\tau_m$, and the projection area formula on the normalization counts the latter against $F_m$. The scale factor $m^{-2}$ of the Laplacian cancels the area change. All nonzero drift lies over the small physical $X$ disk where that occupation comparison applies. For precision the horizontal and vertical terms are over $|Y|\gtrsim m$, so the escape premise suffices. The nonpositive inner truncation need not be estimated, and localization followed by bounded convergence and the integrable positive part gives the conditional upper inequality. The smoothed terminal value is $M$ when $|Y_m|\le1$. Sum the positive parts of the conditional differences, then let the smoothing parameter tend to zero. The initial $q_m$ is bounded by $G_b$ and the unsmoothed function is continuous. Fatou gives (1).

In particular for $|\Re Y_n|\ge Rm$, $R\ge1$, the same-label loss has upper scale $C_b e^{-\pi R/(2b)}/(\log m-C_b)$, with excess in the summed mean bounded as in (1). A new high label can replace a lost one. This argument gives no lower bound for that replacement and does not assert conditional independence of other branches. 
