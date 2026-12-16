# NUP52-03. The real angular jets on the inverse chart form a uniqueness class

For a branch $x(y)$ of NUP52-02 centered at its observed angular endpoints, write its formal real jets as $\sum_{j\ge1}a_j y^j$. The following estimates hold.

* For every $\epsilon>0$,
\[
                        |a_j|\le C_\epsilon\epsilon^j j! .         \tag{1}
\]
* For every $\epsilon>0$ and every fixed $B>0$, after shrinking the cap, uniformly in $N\ge1$,
\[
      \left|x(y)-\sum_{j=1}^{N-1}a_j y^j\right|
              \le C_{\epsilon,B}\epsilon^N N! |y|^N ,
         \qquad \Im y\ge\exp(-B/|y|),\quad 0<|y|\ll1 .              \tag{2}
\]
* If two such angular germs agree to infinite order, they agree identically on their common upper determination. In particular an analytic angular comparison with the same formal coefficients is an actual identity. This does not assert that the series converges.

## 1. Real analytic approximants on disks

We first record the following scale estimate. Use dyadic $r_n=2^{-n}$ and any fixed $L>0$. For every sufficiently large $n$ there is a real-symmetric holomorphic $T_n$ on $|y|<4r_n$, with $\sup|T_n|\le C r_n$, such that
\[
 |x(y)-T_n(y)|\le \exp(-L/r_n)
     \quad(|y|<3r_n,\ \Im y>\exp(-L/r_n)).                           \tag{3}
\]
One can increase the coefficient in either exponent beforehand. Indeed take the branch of NUP52-02 down to $\delta=\exp(-10L/r_n)$ and translate it by $2i\delta$. The imaginary part on the real segment of length $10r_n$ centered at zero lies in $[0,2\delta/\lambda]$. Subtract the Cauchy integral with this imaginary datum, extended by zero off the segment and divided by $\pi$ in the kernel $1/(t-y)$. The resulting function is holomorphic and real on the interior segment after reflection. Its imaginary part is bounded by $C r_n$ in the upper half-disk even without estimating the real part of the integral near the segment. By symmetry, the harmonic gradient bound on smaller disks and one value at $i r_n$ give the full bound $C r_n$ on $|y|<4r_n$. Use this function for $T_n$. On the truncated region the Cauchy integral of the subtracted datum evaluated at $y-2i\delta$ costs at most $C\delta(1+L/r_n)$, and the argument change in $T_n$ costs $O(\delta)$. This proves (3).

The difference $T_{n+1}-T_n$ is therefore exponentially small on a fixed radius disk after scaling just above the origin where the branches agree, for instance on $|y-i r_n/2|\le r_n/8$. By three circles and the bounds on $|y|<2r_n$, it is $\le C\exp(-cL/r_n)$ on $|y|\le r_n/4$ for an absolute $c>0$. For example use concentric radii $r_n/8,\, 4r_n/5,\, 7r_n/5$ about $i r_n/2$. Decrease $c$ if needed. Consequently $x$ is the sum of one initial holomorphic function and differences $g_n$ with
\[
         \sup_{|y|<\kappa r_n}|g_n(y)|\le C e^{-cL/r_n},
                  \qquad\kappa=1/4,                                \tag{4}
\]
where near any given nonzero $y$ this means telescoping to size comparable to $|y|$ and using (3), not summing all the functions outside their disks. The series of jets at zero converges and has the previously specified real values by comparison along the imaginary radius.

## 2. Bounds for all orders

Choose $n_*$ so $r_{n_*}$ is a fixed multiple of $|y|$ between $16|y|$ and $32|y|$. Take $L>64B$ in (3), with room to increase it arbitrarily. Telescope through $T_{n_*}$, using (3) once, at that last scale. The $N$-th remainder from the initial analytic function on a fixed disk is bounded by $C_0^{N+1}|y|^N$ for sufficiently small $|y|$. Each difference in (4) through this telescope has Taylor remainder at most
\[
             C e^{-cL/r_n}(C_1/r_n)^N |y|^N
\]
by the geometric tail bound. The tail of the **jets** for $n\ge n_*$ has the same type of bound: for $t=|y|/r_n\ge1/32$ use $\sum_{j<N}(t/\kappa)^j\le (C_2 t)^N$ with a fixed large $C_2$. Also the last exponential error in (3) is at most $C e^{-L/r_{n_*}}(32/r_{n_*})^N|y|^N$. Summing uses
\[
 \sum_{n\ge n_0} e^{-cL/r_n}(C_3/r_n)^N
      \le C_L (2C_3/(cL))^N N!,
\]
by absorbing $N$ factors into half the exponential and summing the remaining half. Increase $L$ to make the parenthesized constant smaller than $\epsilon$. The fixed initial exponential $C_0^{N+1}$ is bounded by a constant times $\epsilon^N N!$ as well. This proves (2) and hence (1).

## 3. Vanishing jets

Take a difference with zero jets. Choosing $N$ of order $1/(\epsilon |y|)$, using $N!\le N^N$ in (2), shows exponential flatness $\le C_K e^{-K/|y|}$ for every fixed $K>0$ in the indicated region. With $z=-1/y$ this region contains the whole half-plane $\Im z>T$ for large $T$, since $\Im y=(\Im z)|y|^2$. On it the difference is holomorphic and bounded by $C e^{-|z|}$. This forces it to vanish. Indeed a nonzero bounded holomorphic function would have finite negative logarithmic integral on the line $\Im z=T+1$ with Poisson weight from any nonzero point higher in the half-plane, by the disk Jensen inequality and Fatou on the conformally corresponding smaller half-plane. The exponential bound makes this integral infinite. Thus equality of the angular jets implies equality on the actual upper determination by analytic uniqueness.

The estimate $O(\exp(-\exp(n^\alpha)))$ at $r=e^{-n}$ with $\alpha<1$, or even $O(\exp(-r^{-\alpha}))$ with $\alpha<1$, would not give this last conclusion by the argument above. We have used the full rate (1) of NUP52-02; no analyticity of the physical curve at the terminal point was invoked.
