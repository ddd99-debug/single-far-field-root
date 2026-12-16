# NGF51-04. The two actual prefix columns at a two-step first loss are independent

In the setting of NGF51-01,
\[
                            [C,D]\ne0                                \tag{1}
\]
as a germ, and the determinant has nonzero terminal limit almost surely. The proof excludes a rank-one family without assuming either incoming positions or endpoint pressures have a smooth physical boundary value at all ideal points.

Suppose there is a positive projected event with rank one. Use the countable charts and conditional conclusions of NGF51-01–03. At every generic ordinary point the vertical curve has the reflection identity there. Consequently
\[
              a+u=A+c,\qquad D=C,\qquad J=-I,\qquad
        I=\int_A^u V(a-t)dt,\quad J=\int_c^a V(u-t)dt                \tag{2}
\]
as actual analytic identities. Here $D=C$ follows from $da/du=-1$ on the vertical curve and $X a=-\alpha$ with $D=\alpha C$. The last identity uses evenness of $V$. On the true motion $da+du=dA+dc$ is not identically zero: otherwise $p\,dA+P\,dc=0$ by NGF51-01 (1), contradicting independence of $p,P$ and nonconstancy of $c$.

For clarity, the exact pressure partials along the true solution give
\[
 \begin{split}
    dC&=L\,da-I p\,dA,\quad L=Q_{aa}-W_{aa}-I W_a,\\
    dD&=M\,du-J P\,dc,\quad M=Q_{uu}-Z_{uu}-J Z_u .                 \tag{3}
 \end{split}
\]
These follow by differentiation and $W_a da=-p\,dA$, $Z_u du=-P\,dc$: the mixed derivatives vanish at all three zeros. The columns $L,M$ are regular evaluations since the normalized second derivative difference loses the highest free input and has next coefficient precisely the primitive difference $I$ or $J$, as in NCC48-01 (2). This is also the derivation of the state velocities in NDT44-01. On the vertical flow these formulas use $dA=dc=0$, so $XC=-L$, $XD=M$ at the actual state.

Apply NGF51-01 (4) to $D-C=0$. We obtain $M=-L$. Now (3), (2) and the true equation (1) of NGF51-01 show
\[
                  L(da+du)=I(p\,dA+P\,dc)=I C(da+du).
\]
Thus the regular column
\[
                     T=L-IC=Q_{aa}-W_{aa}-I Q_a                    \tag{4}
\]
vanishes as a germ. In particular $X T=0$.

We detail one last exact differentiation to avoid implicitly discarding the free input derivative. Using the mixed equation at the zeros gives
\[
     dT=\mathcal R\,da + V(a-A)\, C\,dA,\qquad
     \mathcal R=Q_{aaa}-W_{aaa}-I_a Q_a-I Q_{aa},                   \tag{5}
\]
where $I_a$ holds the endpoints fixed. Indeed $Q_{aau}=V(a-u)Q_a$ and $W_{aaA}=V(a-A)W_a$ at the zeros. The $du$ contributions cancel the upper-end differentiation of $I$. The two lower-end terms give $V(a-A)(Q_a-W_a)dA$. Although $\mathcal R$ need not be regular as written, it has the form
\[
                        \mathcal R=\mathcal R_0+\beta W_a
\]
with regular column $\mathcal R_0$ and regular **scalar** $\beta$. One way to check this is to differentiate the regular evaluation (4) in $a$ at fixed $A,u$ before substituting for the free input $F_a'$. In that evaluation the second derivative difference loses $F_a''$; its coefficient of $F_a'$ is the same as that in $I Q_a$. The remaining dependence on the free input value is linear with scalar kernel in each entry. Its derivative through the memories introduces only the value of $F_a$, not $F_a'$. Thus the sole remaining singular derivative is a scalar multiple of $F_a'$, which can be written as a scalar multiple of $W_a$ plus a regular term. Equivalently take the derivative of (4) with $W_a=0$ in the substituted leg to define $\mathcal R_0$.

The true differential in (5) is therefore
\[
             dT=\mathcal R_0\,da+
                             \big(V(a-A)C-\beta p\big)\,dA .         \tag{6}
\]
The same coefficients apply to the vertical derivative at the initial state, since that uses the same evaluation and the substituted $W_a da=-p\,dA$. Thus $XT=-\mathcal R_0$. It follows from $XT=0$ that $\mathcal R_0=0$. Since $A$ is nonconstant, (6) gives $V(a-A)C=\beta p$ identically. But $[p,C]\ne0$ by NCC48-04. Thus $V(a-A)=0$ identically, forcing the constant difference $a-A=\pm i/k$. This affine mark would extend the genuine low input by the ordinary marked Volterra equation through the terminal point, forbidden by NDT44-01 §1 and first-inward nonextension.

This contradiction proves (1); the endpoint pivot statement uses its regularity and the ordinary holomorphic-germ polarity convention. The result treats the two-step length, not a hypothesis that every earliest loss occurs at that length. The argument requires the actual two independent entries via the nonzero pivots of NCC48-04 and the physical first-inward law. No assertion is made for arbitrary formal holomorphic pressure drivers.
