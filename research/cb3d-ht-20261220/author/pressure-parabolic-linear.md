# A jointly analytic parametrization of the two linearized parabolic wall traces

Author calculation for the local model in [parabolic.md](parabolic.md), §§1–3. The free data here are the odd coefficients of a transformed trace. This differs from prescribing every even coefficient of the original graph. In particular we obtain **arbitrary analytic angular profiles** as the coefficient of $t^2$ in the graph displacement. We do not assert a nonlinear or outgoing realization.

## 1. Statement and variables

Retain the signed coordinates, symmetries and model phases $P,Q$ of (133), with $L>0$ fixed. Write $T_n$ for the direct transform at angular order $n\ge0$. On a Fourier mode let
\[
        Y=T_n^{-1}(Pb),\qquad
        g=Q/P=t^4+c t^6+O(t^7),\quad c=2v_0/21 ,
        \qquad R_g=T_n^{-1} g(t) T_n .
\]
A product between operators denotes composition, with scalar functions acting by multiplication. Let $\Pi_2$ keep powers of degree $2\bmod4$. The two exact zero-trace compatibility equations from (134) read
\[
                  \Pi_2Y=0,\qquad \Pi_2 R_gY=0.                       \tag{PA1}
\]
The condition $b(0)=0$ implies $Y=O(t^2)$, hence actually $Y=O(t^3)$ by the first row. We prescribe the odd powers of $Y$ from degree three onward and solve for the remaining powers. The leading free coefficient $Y_3$ is exactly $b_2$.

**Claim.** Every analytic germ in $t$ and real-even periodic angle $\varphi$, odd in $t$ and of order at least three, occurs as the odd part of $Y$ for a unique jointly analytic signed graph variation satisfying both linear rows. The two symmetric gauged corrections in (133) may be chosen jointly analytic with all free homogeneous additions zero. More precisely, on a single order $n$, suppose the free odd coefficients have absolute values at most $B_n H^m$ at degree $m$, with $H\ge1$ fixed. Then on sufficiently small disks of radius $r$ the graph and the corrections satisfy
\[
       \|b\|_r+\|W_P\|_{r,r}+\|W_Q\|_{r,r}
                          \le C_r B_n\exp(Cr(1+n)).                   \tag{PA2}
\]
The upper bound on $r$ and $C$ depend on $L,H$, and $C_r$ is independent of $n$. This gives arbitrarily small exponential loss by reducing $r$.

## 2. Two transforms with their own kernel bounds

The inverse has a direct integral representation of the same kind as $T_n$. Put $V=V_n$, and use
\[
     S f=f+\int_{-x}^x J(x,t)f(t)\,dt,\qquad
     J_{xx}-J_{tt}=V(t)J,\quad
     J(x,x)=\tfrac12\int_0^x V,\quad J(x,-x)=0.
\]
Indeed the endpoint derivatives give $(Sf)''=S(f''+Vf)$, now with the potential in the integrated variable. Initial values and first derivatives are preserved. Then $ST_n$ commutes with the ordinary second derivative and preserves these two data, so it preserves every Taylor coefficient by differentiation. This gives $S=T_n^{-1}$ on analytic germs. For either kernel, on a sufficiently small disk of radius $r$ put $N=1+n$. We have $|V|\le C N^2$ on a fixed enlarged disk. The double-integral series in the two characteristic coordinates, on $t=\tau x$ with $-1\le\tau\le1$, is bounded by
\[
     C N^2 r \sum_{j\ge0}\frac{(CN^2r^2)^j}{(j!)^2}
        \le C N^2 r e^{C N r}.
\]
The two transforms have operator norms at most $C e^{C N r}$ on bounded holomorphic functions of the disk. They preserve leading terms and have no shift of one power. These bounds alone do not show stable inversion of the submatrix in (PA1).

## 3. Commuting the multiplication through the transform

Work at first as formal series on one order. Set
\[
             A=T_n^{-1}t T_n,\qquad B=T_n^{-1}\partial_tT_n .
\]
Intertwining and the two elementary commutators for $\partial_t^2+V$ give
\[
          [\partial_t^2,A]=2B,\qquad
          [\partial_t^2,B]=-V'(A),\qquad R_g=g(A).                   \tag{PA3}
\]
For example the derivative of the potential in the second commutator is the ordinary derivative of $V$ before substituting $A$. The substitution is triangular since $A$ raises order by at least one.

Use divided powers $e_m=t^m/m!$ and write
\[
    A e_m=\sum_{d\ge0} a_{m,d}e_{m+1+d},\qquad
    B e_m=\sum_{d\ge0} b_{m,d}e_{m-1+d},
\]
where the negative index is absent, $b_{0,0}=0$, and $b_{m,d}$ here denotes an array rather than the wall displacement. We have $a_{m,0}=m+1$, $b_{m,0}=1$ for $m\ge1$, and both arrays vanish for $d=1$. At $d\ge2$ (PA3) gives
\[
 \begin{split}
 a_{m,d}&=\mathbf1_{m\ge2} a_{m-2,d}+2b_{m,d},\\
 b_{m,d}&=\mathbf1_{m\ge2} b_{m-2,d}
              -[e_{m+d-3}]V'(A)e_m \qquad (m+d\ge3).
 \end{split}                                                       \tag{PA4}
\]
The one missing initial value is $b_{0,2}=-V(0)$ by preservation of the first derivative and $(T_n1)''(0)=-V(0)$. Thus $b_{m,2}$ equals $-V(0)$ for even $m$ and zero for odd $m$.

Uniformly we have
\[
           |a_{m,d}|\le (m+1) u_d (m+d+N+1)^d,\qquad u_d\le C^{d+1}. \tag{PA5}
\]
Here are the details controlling the branching recurrence. Set $u_0=1$, $u_1=0$, $u_2=C_0$ large. For $d\ge3$ put $X=m+d+N+1$. In evaluating $V'(A)e_{m'}$ for $m'\le m$ in the second line of (PA4), a power $A^q$ can contribute only if
\[
                  q+d_1+\cdots+d_q=d-3 .
\]
For $q=0$ use the empty product, possible at $d=3$. The intermediate indices are increasing and at most $m+d-3$. Inductively each factor is bounded by $X^{1+d_i}u_{d_i}$, giving $X^{d-3}\prod u_{d_i}$. The ordinary Taylor coefficient of $V'$ at order $q$ is at most $C_0^{q+1}N^2$. Unrolling the second line of (PA4) costs at most $m+1\le X$ terms, and unrolling the first costs at most $2(m+1)$ times the resulting bound. This proves (PA5) if we take the coefficients of the scalar majorant
\[
          u(z)=1+C_0 z^2+\frac{2C_0 z^3}{1-C_0 z u(z)}
\]
after increasing $C_0$. Its coefficients are nonnegative and it is analytic at zero by the implicit function theorem. This establishes the exponential majorant without paying an exponential for each individual iteration depth.

In ordinary powers, the contribution from $A^q$ between degrees $k$ and $j=k+D$ has at most $2^D$ choices of the nonnegative shifts with sum $D-q$. Using (PA5) their total after return from divided powers is bounded by
\[
       C^{D+1}\frac{k!}{j!}j^q(j+N+1)^{D-q}
           \le C_1^{D+1}\left(1+\frac Nj\right)^{D-q}
                                  \qquad (j\ge1,\ D\ge q\ge1).
\]
Here $j!/k!\ge(j/\exp(1))^D$ by the geometric mean of the last $D$ factors. Summing the analytic coefficients of $g$, whose first power is four, gives
\[
        |[t^j] R_g t^k|\le C_2^{D+1}(1+N/j)^{D-4},
        \quad j=k+D,\quad D\ge4 .                                    \tag{PA6}
\]
Shifts below four vanish. The shift four is one and shift five vanishes.

## 4. The reduced triangular system

At degree $j\equiv2\bmod4$ the shift four in the second row multiplies the already zero coefficient $Y_{j-4}$. For $j=2,6$ there is no new constraint, since $Y_0=0$. For $j\ge10$ put $m=j-6$ so $m\ge4$ is a multiple of four. At shift six the reduced diagonal is
\[
 D_m=[t^{m+6}]R_g t^m
       =c+\ell_{m+4,2}-\ell_{m,2}
       =\frac{2v_0}{21}-\frac{2v_n}{(m+1)(m+5)} .
\]
The shift-two coefficient of the direct transform is the negative of the corresponding inverse coefficient $\ell_{m,2}$ in (138). In particular
\[
          D_m\ge c_L(1+N/j)^2
\]
with $c_L>0$, since $(m+1)(m+5)\ge45$, $v_n=v_0-n^2/L$ and $j=m+6$. All remaining input degrees $k$ are strictly below $m$. For $d=m-k\ge1$, (PA6) divided by this diagonal gives the bound
\[
             C_3^d (1+N/m)^d                                         \tag{PA7}
\]
because the raw shift is $d+6$ and two powers are recovered at inversion.

Inductively, with $D_0$ sufficiently large,
\[
                   |Y_m|\le B_n D_0^m \binom{N+m}{m}.
\]
The prescribed odd coefficients satisfy this for $D_0\ge H$. The binomial is $\prod_{i=1}^m(1+N/i)$, whose ratio to the analogous product at $m-d$ is at least $(1+N/m)^d$. This absorbs (PA7) by a geometric sum. The coefficients of $R_gY$ satisfy the same type of estimate by (PA6), increasing $D_0$ if necessary. For each sufficiently small $r$ the corresponding series therefore have supremum bound
\[
                 C B_n(1-D_0 r)^{-N-1}\le C B_n e^{C N r}.
\]
This proves convergence and uniqueness in (PA1).

Now $b=T_nY/P$ has the indicated bound on a disk of radius $r$ by §2 and the lower bound on $|P(t)/t|$ there. Division by $t$ costs at most $1/r$ by the boundary maximum estimate. The two harmonic-coordinate traces of the desired corrections are $-Y$ and $-R_gY$. In extending a trace of degree $j$ to its normalized symmetric harmonic polynomial, the sum of the absolute monomials on $|u|,|v|\le r$ costs at most $\sqrt2(2r)^j$, since the missing degrees are absent. The series bound at $2r$ followed by the two transforms in §2 proves (PA2).

Finally a jointly analytic odd trace on the circle has Fourier and Taylor bounds $B_n H^m$ with $B_n\le C e^{-\sigma n}$ for some $\sigma>0$, by a common complex strip and disk and Cauchy's formula. Choose $r$ so $Cr<\sigma/2$. The sums converge normally on a smaller strip, preserving all PDE and trace equations. In the reverse direction an analytic $b$ gives an analytic $Y$ by the inverse-kernel bound of §2 and the same strip argument. Hence the parametrization is onto and injective for the graphs. Additional compatible homogeneous zero-trace corrections do not change those graphs.

## 5. What the coordinates permit

One may take $Y_{\rm odd}=t^3 f(\varphi)$ with **any** real even analytic periodic $f$, and then the coefficient of $t^2$ in $b$ is exactly $f$. The higher even coefficients of $b$ are generally affected. Since $V_n(t)$ need not be even, the map between odd coefficients of $Y$ and even coefficients of $b$ cannot be replaced by parity preservation of $T_n$. For example $[t^3]T_n^{-1}1=V_n'(0)/6$ by (137). The estimate proved here does not replace (136) for the original choice of all free even graph coefficients. Nor does a small exponential loss on linear modes close the nonlinear Taylor equations under angular convolution. The fields are local and no exterior Cauchy data have been prescribed by this construction.
