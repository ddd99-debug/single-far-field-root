# NFL34-5. The loss of absorption sign under wall localization is unbounded even in the local graph norm

Use the actual smooth wall arcs, operator $L$, test space $\mathscr D_m=L^m C_c^\infty(O)$, forms $B_n$ and exchange forms $D_{B_n}$ of NFL34-3. If
\[
             B_n(f,g)\longrightarrow b(T f,T g)
                         \qquad(f,g\in\mathscr D_m)
\]
for any nonzero Hermitian wall form, then even the following local uniform lower bound is impossible:
\[
             D_{B_n}(f,f)\ge -C_K\|f\|_{H^{5/2}}^2
 \qquad(f\in\mathscr D_m,\ \operatorname{supp} f\subset K\Subset O).
                                                                  \tag{1}
\]
Here $C_K$ can depend on the fixed compact set but not on $n$. In particular the obstruction applies to allowing arbitrary numbers of negative directions controlled by the $L^2$ norm, the energy norm, or the full local second-order graph norm. It still holds if (1) is asked only as a lower limit for each fixed test. The same statement for a form genuinely using the top normal jet of order $s$ has threshold $H^{s+5/2}$.

## A critical normal derivative

In one normal variable $t$ and for a nonnegative integer $r$, there exist real compact smooth functions $\psi_N$ on a fixed small interval with uniformly bounded $H^{r+1/2}(\mathbb R)$ norm such that
\[
        \psi_N^{(j)}(0)=0\quad(0\le j<r),\qquad
        \psi_N^{(r)}(0)=d_N\ \longrightarrow+\infty .
\]
Indeed use the inverse Fourier transform, in the convention with derivative multiplier $i\xi$, of
\[
  (\log N)^{-1/2}(-i\xi)^r (1+\xi^2)^{-r-1/2}
                                      {\bf1}_{1\le|\xi|\le N}.
\]
The squared Sobolev norm is bounded by the normalized integral of a function comparable to $1/|\xi|$ at infinity. The order $r$ derivative at zero is comparable to $\sqrt{\log N}$, and each lower derivative is $O((\log N)^{-1/2})$. Subtract the Taylor polynomial of degree $r-1$ and multiply by a smooth cutoff identically one near zero. This gives the asserted functions, by boundedness of smooth cutoff multiplication and the small coefficients of the subtracted polynomial.

## True wall test

Take $h$ with real $b(h,h)\ne0$, put $\epsilon=\operatorname{sgn}b(h,h)$ and use NFL34-3 to find $f_0\in\mathscr D_m$ with $T f_0=h$ and $T(L f_0)=0$. Use a smooth collar of the compact data, with $t$ the normal coordinate, $u$ the tangential coordinate, and $a(u)>0$ the coefficient of $\partial_t^2$ of $L$ on the wall. With $r=2m+2$ set
\[
     f_N=f_0+L^m g_N,\qquad
     g_N(u,t)=-ik\epsilon\,a(u)^{-m-1}h(u)\psi_N(t).
\]
Sum the construction in finitely many charts after partitioning $h$ if needed. Supports remain in a single fixed compact set. Since all lower normal derivatives vanish,
\[
 T f_N=h,\qquad T(L f_N)=-ik\epsilon d_N h,\qquad
                         \sup_N\|f_N\|_{H^{5/2}}<\infty .
\]
The norm bound follows by the one-dimensional estimate in $H^{2m+5/2}$, smooth tangential factors and the differential order of $L^m$. On a fixed smooth compact chart the coordinate changes preserve the necessary Sobolev bounds. This also follows from the integer derivative chain rule and the difference-quotient seminorm of order one half on the top derivatives, since the chart and its inverse are Lipschitz there.

For **each fixed $N$** take the $n$ limit in the asserted localization. The exchange diagonal on $f_N$ tends to $-2d_N|b(h,h)|$, by (1) of NFL34-3. This contradicts (1) upon sending $N\to\infty$. No uniform convergence of the forms on a growing family of probes was assumed. Reversing the phase of $g_N$ produces unbounded positive exchange as well.

For a general finite jet form choose a jet vector $H$ and top component $h$ with $b(H,E_s h)\ne0$, where $E_s$ inserts the top component. This is possible by genuine use of that component and Hermitian symmetry. Prescribe $J_s f_0=H$ as before, now take $r=2m+s+2$ and choose the constant phase of $h$ so the additional exchange diagonal is negative. The pulse preserves $J_s f_0$ exactly while changing $J_s(L f_0)$ by a multiple of $d_N E_s h$. Its norm is bounded in $H^{s+5/2}$, giving the same contradiction.

For a bounded local $L^2$ wall norm without derivatives this regularity threshold for the limiting exchange inequality is sharp. For $s'>5/2$, both $T f$ and $T(L f)$ are bounded into $L^2$ by $\|f\|_{H^{s'}}$ on fixed compact data. This follows directly in a flat chart from Cauchy-Schwarz in the normal Fourier variable, since $(1+|\xi|^2)^{-(s'-2)}$ is integrable. This last observation only concerns the inequality for the limiting form. It supplies no oscillator approximation to that form.

The obstruction uses arbitrary smooth compact tests and still permits a future method calibrated only on the physical pair or one retaining a genuine remote term. It does not assert that a negative contribution of this size occurs when evaluated only on the physical solution.
