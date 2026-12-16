# NGF51-03. Algebraic rigidity of the kernel ratio

Suppose (4) and (5) of NGF51-02 hold for $a=f(s)$ on an open set, with $f$ nonconstant, $A\ne c$ constants, and the four differences $a-A,s-c,a-s,s-A$ and also $a-c$ nonzero as germs. Then
\[
                             a+s=A+c .                              \tag{1}
\]
The proof is for the three-dimensional coefficient $(k^2+b^{-2})/4$ with **both** terms retained. Simultaneous translation by $-A$ and scaling of all variables by $k$ reduce the formulas to $A=0$, $k=1$ and $c=C_*\ne0$. To simplify the calculation write $C=C_*$ within this proof only, and $D=a'$, $E=a''$.

The quantities in (4) and (5) are now rational in the arguments. Explicitly, with $b=a-s$,
\[
 \begin{split}
 4 I &=s+1/b-1/a=s(1+1/(ab)),\\
 4 J &=a-C-1/b-1/(s-C)=(a-C)(1-1/((s-C)b)),\\
 16 K_A &=s+2(1/b-1/a)+\tfrac13(1/b^3-1/a^3),\\
 16 K_c &=a-C+2(-1/b-1/(s-C))+\tfrac13(-1/b^3-1/(s-C)^3).
 \end{split}                                                       \tag{2}
\]
Neither $I$ nor $J$ is identically zero. Otherwise both vanish by (4), and $ab=-1$, $(s-C)b=1$ imply $a+s=C$ and then $a$ is constant. On an ordinary subdisk we may thus write
\[
             D=\sigma J/I,\quad \sigma\in\{1,-1\},\qquad
             E=(\partial_s+D\partial_a)(\sigma J/I).
\]
With these substitutions (5) is a nontrivial rational equation. For $\sigma=-1$ this follows already along $a=2s$ at infinity: the cubic terms give $(4/3)J^3$ and all other terms are $O(s)$, using $E=O(1/s)$ there. For $\sigma=1$ it follows from the large-scale coefficient (5) below at $a=2s$; that computation substitutes the indicated rational value of $E$ and is valid along the test line without requiring that the test line be a solution. Hence the germ is algebraic in both cases. For clarity the continuation used below is only on this algebraic curve; it does not continue any true pressure through the missing continuum.

## 1. Negative sign

Since $I\,da+J\,ds=0$, (2) gives
\[
             d\left((a-C)s+\log\frac{a-s}{a(s-C)}\right)=0 .
\]
On the compact normalization of the irreducible algebraic relation, $a,s$ are meromorphic. An exact differential of a nonconstant meromorphic function has a pole of order at least two, whereas a logarithmic derivative has at most simple poles. Thus $(a-C)s=D_0$ is constant and $(a-s)/(a(s-C))$ must also be constant. Substitution of $a=C+D_0/s$ would make
\[
             C s+D_0-s^2\quad\text{proportional to}\quad
                         (Cs+D_0)(s-C).
\]
The leading and linear coefficients require $D_0=0$, impossible. This excludes the negative sign.

## 2. Positive sign, a place over infinity

Take a place where $s$ has a pole. Leading powers in $s$ below are the convergent fractional Laurent expansions there, obtained by choosing a local parameter in which $s$ is an integer negative power. This uses only the usual normalization of a plane algebraic curve. At such a place
\[
                              a\sim d s,\qquad d\ne0.               \tag{3}
\]
Indeed if $a$ tends to a finite nonzero limit, then $I\sim s/4$, $J\sim(a-C)/4$. The equation $I a'=J$ first forces the limit $C$, and then $s(a-C)'/(a-C)\to1$, impossible for a nonzero decaying power. If $a$ tends to zero then $I=O(|s|+1/|a|)$ and $I a'=o(1)$, while $J\to-C/4$. Thus $a$ has a pole. If its order differs from that of $s$, $I\sim s/4$, $J\sim a/4$ force equal orders again. If $a/s\to1$ and $b=a-s$ is small, one further has $s b\to\infty$ in modulus. Otherwise multiply the equation for $D$ by $b$ and use
\[
               D(s b+1-b/a)=(a-C)b-1-b/(s-C).
\]
Since $D\to1$, bounded $sb$ is impossible.

In this positive sign case (5) of NGF51-02 becomes
\[
  0=D^3(I V(a)-K_A)-(J V(s-C)-K_c)+(D+D^2)V'(b)
                                       +E(D I^2/2+V(b)).            \tag{4}
\]
Also $E I=V(s-C)-V(b)-D^2(V(a)-V(b))$ by differentiating $DI=J$.

If $d\ne1$, then the right side of (4) is
\[
                -\,\frac{d(d+1)}{32(d-1)s}+o(1/s).                 \tag{5}
\]
In fact $D\to d$, $I V(a)-K_A\sim -1/(16d^2(d-1)s)$ and $J V(s-C)-K_c\sim d^2/(16(d-1)s)$ by (2). The correction from $E D I^2/2$ is $d(d+1)/(32(d-1)s)+o(1/s)$ using the displayed formula for $E I$. The other two terms are $O(s^{-3})$. This proves both the nontriviality assertion made earlier and $d=-1$ in the current case.

For $d=-1$, use $t=1/s$, $w=(a-C)/s$. The equation becomes
\[
  -t\,\frac{dw}{dt}
    = w\left(\frac{1-1/((s-C)b)}{1+1/(a b)}-1\right).
\]
The bracket is analytic in $t,w$ near $0,-1$ and divisible by $t^2$, since $a=C+w/t$, $b=C+(w-1)/t$. The constant $w=-1$ solves the equation. A nonconstant fractional expansion tending to $-1$ is impossible by comparing its first varying power on the two sides (the bracket also vanishes at $w=-1$). Hence $a=C-s$ on the germ, as claimed.

## 3. The parallel asymptotic case

It remains to exclude $d=1$, so $b=o(s)$. The exact first-order equation reads
\[
        (s+1/b-1/a)b'=b-C-2/b+1/a-1/(s-C).                         \tag{6}
\]
If $|b|\to\infty$, (6) forces $s b'/b\to1$, contrary to its strictly smaller positive power. If $b\to0$ then $|s b|\to\infty$ by §2, and multiplying (6) by $b$ gives a contradiction. Thus $b\to B\ne0$ with $C=B-2/B$.

The constant term in (4) is $-1/(8B)-25/(24B^3)$. Indeed $E I^2=o(1)$ by the fractional expansion, $(D+D^2)V'(b)\to-1/B^3$, and the first two terms contribute $(-2/B-2/(3B^3))/16$. Thus $B^2=-25/3$. In particular $C+B\ne0$ and $1+2/B^2>0$. Expanding (6) gives
\[
 b=B+\lambda s^{-2}+o(s^{-2}),\qquad
               \lambda=\frac{C+B}{3+2/B^2}.
\]
To see this, the first varying term $b-B$ has a negative power, while the linear coefficient on the right from $b-C-2/b$ is $1+2/B^2>0$. The first nonzero inhomogeneous term is $-(C+B)s^{-2}$, forcing the indicated power and value.

For verification of the next coefficient of (4), from (2)
\[
\begin{split}
 16(I V(a)-K_A)&=-1/b-1/(3b^3)+2/s+(-3B+1/B)/s^2+o(s^{-2}),\\
 16(J V(s-C)-K_c)&=1/b+1/(3b^3)+2/s+
                                      (2C+B-1/B)/s^2+o(s^{-2}).
\end{split}
\]
Here $D-1=O(s^{-3})$, $E=6\lambda s^{-4}+o(s^{-4})$. The derivative with respect to $B$ of the constant term above at this root is $-1/(4B^2)$. Consequently sixteen times the $s^{-2}$ coefficient of (4) is
\[
    -6(B-1/B)+\lambda(3-4/B^2)
        =(B-1/B)\frac{-12-20/B^2}{3+2/B^2}\ne0 .
\]
This is the required contradiction, finishing (1). Only algebraic continuations of the local variation equation were used. No regularity of the physical target on its missing set was needed.
