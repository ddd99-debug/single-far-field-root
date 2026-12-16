# NHC56-2. The high meridian Laurent coefficients come in fixed pairs

Use $x=z+i\rho$, $y=z-i\rho$, $v=y-x$. For the true unweighted continued cosine $C$ put
\[
              G(x,v)=\sqrt v\, C(x,x+v).
\]
On a low simply connected $x$ chart and the full outer $v$ annulus $|v|>R_0$, this is holomorphic and single-valued after fixing a sign. Indeed the sign of the cosine on one circuit of the high argument is exactly canceled by that of $\sqrt v$. We take $R_0$ sufficiently large for all the bounded low inputs considered here. Moving the low chart can change the sign of the entire list, which is left intact. The following exact identity is independent of growth assumptions about the marks.

Write $G=\sum_{j\in\mathbb Z} b_j(x)v^j$ on that annulus. Then
\[
 \begin{split}
       j\,\partial_x b_j
             &=-\tfrac{k^2}4 b_{j-1}+(j+\tfrac12)^2 b_{j+1},\\
       b_n(x)&=\frac{k^{2n}}{[(2n-1)!!]^2}\,b_{-n}(x),
                                           \qquad n\ge1 .          \tag{1}
 \end{split}
\]
Here the derivative is at fixed $v$ in the expansion. To prove this, in the two independent characteristic variables the equation for $\sqrt{y-x}\,C$ is the mixed equation with multiplier $-k^2/4+1/(4(y-x)^2)$. This follows from the three-dimensional radial term $-2(\partial_x-\partial_y)/(x-y)$ before dividing the equation by four and applying the weight. Thus
\[
          G_{xv}-G_{vv}
                  =(-k^2/4+1/(4v^2))G .
\]
The coefficient of $v^{j-1}$ gives the first relation by ordinary compact Laurent convergence. At $j=0$ this gives $b_1=k^2 b_{-1}$. Put $c_0=1$, $c_n/c_{n-1}=k^2/(2n-1)^2$. Assuming $b_r=c_r b_{-r}$ through $r=n$, differentiate at $n$ and use the recurrence at $-n$. The $b_{-n+1}$ terms coincide since $c_n(n-1/2)^2=k^2c_{n-1}/4$. The remaining terms give $(n+1/2)^2b_{n+1}=c_n k^2 b_{-n-1}/4$ as claimed.

In particular the entire positive Laurent tail is fixed by the negative one, with exactly the stated factorials. Two consecutive high negative coefficients as analytic functions of $x$ determine every remaining mode. For instance
\[
           b_{-r+1}=\frac{-r\,\partial_x b_{-r}+
                                     (k^2/4)b_{-r-1}}{(r-1/2)^2},
                                     \qquad r\ge1 .               \tag{2}
\]
This does not authorize differentiation of arbitrary boundary limits. In particular the first few terms retained separately in NHC56-3 are genuine derivatives of the common source, not adjustable parameters.

## Check on the homogeneous correction from NLF55

For $m\ge1$ a proposed additional cosine $(XY)^{m+1/2}F_0(X,Y)$ with $X=1/x$, $Y=1/(x+v)$ and $F_0$ jointly holomorphic at the axes has weighted high expansion
\[
            x^{-m-1/2}v^{-m}(1+x/v)^{-m-1/2}
                 F_0(1/x,1/(x+v)).
\]
There are no nonnegative coefficients. By (1) there can be no negative ones either if it satisfies the equation. This directly excludes the correction of NLF55-7. In contrast a general extra incident belt changes the entire half-sum, so one cannot recover the whole scattered field by the true axial outgoing subtraction of NHC56-1 for that belt. The pairing in (1) by itself is not yet an incident-plane test.
