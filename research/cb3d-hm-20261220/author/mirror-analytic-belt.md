# Real analytic exposed patches and two pressure tests at a complex point

HM author proof. The tested patch and a full neighborhood of its central real circle on the wall are analytic. There is no nonanalytic point on that real patch. We use the actual pressure of a true smooth body, the exact incoming characteristic derivative of its analytic continuation, and two fractional terms near a deliberately chosen **nonreal** point. A legal body with the prescribed chamber, selection order and uniform estimates is given in mirror-belt-body.md. Details on the analytic continuation with all angular orders retained are in mirror-belt-continuation.md.

## 1. Coordinates and test

Use the propagation axis as the physical $z$ direction and $J(x,y,z)=(x,-y,z)$. Center the local longitudinal coordinate at $z_c$, writing $Z=z-z_c$. The incident plane is still exactly $e^{ikz}$, including its factor $e^{ikz_c}$ in these coordinates. Let $\Gamma(\phi)$ be a real analytic simple closed plane curve in $(x,y)$, parametrized by arclength modulo its length, with outer normal $\nu$. Use the coordinates
$$
      (x,y)=\Gamma(\phi)+n\nu(\phi),\qquad
      h(n,\phi)=1+n\kappa(\phi),\qquad \nu'=\kappa\Gamma' .
$$
Take a sufficiently small tube so that $h>0$. Assume $\Gamma(-\phi)=J\Gamma(\phi)$ in the plane. The full body $A$ is $J$ invariant. On a fixed thin belt about $Z=0$ suppose the wall and own fluid are
$$
       n=F_T(Z)=-\epsilon Z^2\exp\!\big(-(T^2+Z^2)^{-1/3}\big),
                \qquad n>F_T(Z),                                  \tag{B1}
$$
with fixed $\epsilon>0$ and sufficiently small fixed $T>0$. There is no need for reflection symmetry in $Z$. The condition on the transverse angular operator is
$$
                   \ker\big(\partial_\phi^2+k^2+\kappa^2/4\big)
                         =\{0\}\quad\text{on periodic functions}.    \tag{B2}
$$
This can be arranged by a choice of scale of the test body at the prescribed $k$. It is not a condition asserted on a general CB pair.

Let $U$ be the actual total field and $q_A$ its true pressure. The family can be taken convergent to a smooth legal body as $T\downarrow0$. What we need uniformly is the strip of analyticity in $\phi$ for the real initial traces in §2 and positive clearance of the comparison patch described next. These are verified for the stated realization in the companion files.

Suppose a nontrivial complex Helmholtz field $Y$ is defined on a fixed neighborhood of some open arc of the central real curve and its nearby wall patch. We may shrink the arc to work a fixed positive distance inside this neighborhood. The comparison estimates below need a uniform interior analyticity radius there, available for all such Helmholtz fields by the local Green formula (the size of the estimates may depend on the field).

**Theorem.** For all sufficiently small $T$ the single real relation
$$
                         [Y,q_A]=0                              \tag{B3}
$$
is impossible on that patch. The notation $[a,b]$ is the determinant on real pairs, equivalently $\Im(\overline a b)$ for physical complex scalars. After complexifying each real component we always use the **bilinear** determinant.

In particular, if the reflected patch is at positive clearance inside the own fluid of $A$ and the tested face is exposed, even the perpendicular part of (10) is impossible with $Y=(\lambda U+V_H)\circ M$ unless $\lambda=0$ and $H=0$. Here $\lambda$ and the entire smooth normal velocity $H$ are real, with no upper bound or bandwidth restriction. By the usual outgoing recovery this also proves
$$
               \lambda\mathcal L(A)+\mathcal L'(A)H=0
                            \Longrightarrow\lambda=0,\ H=0 .       \tag{B4}
$$
The normal projections, full physical traces, and bounded-control consequences are as in mirror-phase-rigidity.md §1 and mirror-phase-cost.md. Only one strictly exposed patch is needed for the final comparison, although the real tube of the own field in (B1) runs around the full planar curve.


## 2. Actual characteristic derivative

Write $w=\sqrt h\,U$ in pairs. The physical operator in this collar is exactly
$$
      (\partial_n^2+\partial_Z^2+\mathcal P(n))w=0,\qquad
 \mathcal P(n)=k^2+\frac{\kappa^2}{4h^2}
       +h^{-1/2}\partial_\phi\big(h^{-1}\partial_\phi(h^{-1/2}\,\cdot\,)\big).
                                                                    \tag{B5}
$$
This follows from the volume density $h$ and conjugation of the normal divergence term. In particular $\mathcal P(0)$ is the operator in (B2). Use the complex characteristics
$$
            s=n-iZ,\qquad t=n+iZ .
$$
The equation becomes $4w_{st}+\mathcal P((s+t)/2)w=0$. By real analytic Dirichlet regularity, the actual solution is analytic near each point of the central curve for fixed $T>0$. A direct proof of this initial fact is included in the continuation file.

At imaginary $Z=i\tau$, $0\le\tau<T$, the wall formula gives
$$
       D(\tau)=\epsilon\tau^2 e^{-(T^2-\tau^2)^{-1/3}},\qquad
       s=\tau+D(\tau),\qquad t=-q,\quad q=\tau-D(\tau).
$$
Extend $D$ by zero at $T$ with every derivative zero there. Both parameters $s,q$ increase from zero to $T$, since $\sup|D'|$ is small for small $T$. Denote by $s=m(q)$ and $q=\ell(s)$ the resulting inverse maps. We have $q\le m(q)$ and $\ell(s)\le s$.

Define the two actual initial functions on $0\le n\le T$ by
$$
       u_0(n)=w(n,0),\qquad g_0(n)=\tfrac12(w_n+i w_Z)(n,0),
$$
where the pair notation and the angular variable are implicit. They are evaluated on a genuine real interval in the own fluid up to its wall. Solve first on $0\le t\le s\le T$
$$
 H_+(s,t)=g_0(s)+\tfrac14\int_t^s
   \mathcal P((s+b)/2)
      \left(u_0(b)+\int_b^s H_+(a,b)\,da\right)db .
                                                                    \tag{B6}
$$
Then on $0\le s,q\le T$ solve
$$
 H(s,q)=H_+(s,0)+\tfrac14\int_0^q \mathcal P((s-b)/2)
                        \int_{m(b)}^s H(a,b)\,da\,db .
                                                                    \tag{B7}
$$
The inner integral is oriented. The full square in (B7) is useful even though the physical analytic germ initially used satisfies $s\ge m(q)$.

For small $s$ these equations give the actual $w_s$, with $t\ge0$ for (B6) and $t=-q\le0$ for (B7), in the indicated triangles. Indeed integrate (B5) in $t$ from $t=s$ to the evaluation point, using $w(s,b)=u_0(b)+\int_b^s w_s(a,b)\,da$ for $b\ge0$ and $w(s,-b)=\int_{m(b)}^s w_s(a,-b)\,da$ on the other side by the continued Dirichlet value. No continued Dirichlet equation is assumed in advance away from the physical germ. Mirror-belt-continuation.md proves the following facts about the two integral equations.


* They converge by iteration on the stated sets for all sufficiently small $T$, including the entire angular operator on a fixed strip. For fixed real $q$ the function $H(s,q)$ extends analytically in $s$ through $s=T$. The trace
$$
                         P(s)=H(s,\ell(s))
$$
is analytic for $0<s<T$ in $s$ and the real angle. It is even in $\phi$ by symmetry of the true problem.
* Let $\overline H$ denote the solution with the **analytic comparison line** $m(b)=b$ and the same terminal data $H(s,T)$, solved backwards on a small square near $(T,T)$. A bar in this notation denotes a comparison, never complex conjugation. Then $\overline H$ is analytic through that point in all variables. Write $P_0(s)=\overline H(s,s)$. For every nonzero constant complex linear combination of the two real-field components, the corresponding scalar function of $(s,\phi)$ in $P_0$ is not identically zero near $T$.

To verify the relevance of the pressure law, along the real wall $w=0$ and $w_Z=-F_T'(Z)w_n$. Thus
$$
              w_s=\tfrac12(1-iF_T'(Z))w_n
$$
there. Also $w_n$ on the wall is a nowhere-zero real factor times the physical pressure. The scalar multiplier on $w_n$ in $w_s$ is common to the two components. The analytically continued determinant in (B3) therefore implies
$$
   [\,Y(n=D(\tau),Z=i\tau,\phi),\,P(s,\phi)\,]=0
              \qquad (s=\tau+D(\tau),\ 0<s<T) .                    \tag{B8}
$$
This holds first by analytic continuation of the actual real wall germ, then throughout by the just stated real analyticity along the path. For a comparison wave on the specified fixed neighborhood its genuine complex continuation in (B8) exists all the way through the terminal point, using $T$ small enough. In contrast the pressure continuation is justified by (B6)–(B7), not by assuming a holomorphic radius for $U$ reaching that point.

## 3. The two noninteger orders

Put $x=T-s$, $p=1/3$, $c=(2T)^{-1/3}$ and
$$
                      d(x)=\epsilon T^2 e^{-c x^{-p}} .
$$
The constants in what follows may depend on this fixed $T$. For $b\uparrow T$,
$$
 m(b)-b=2d(T-b)\big(1+O((T-b)^{2/3})\big).
                                                                    \tag{B9}
$$
Indeed $T^2-\tau^2=2T(T-\tau)(1-(T-\tau)/(2T))$, so the exponent correction is $O((T-\tau)^{1-p})$. Changing $\tau$ to $\tau\pm D(\tau)$ in the flat factor adds only corrections smaller than every power by the mean-value theorem for the exponent. The corresponding estimate for $s-\ell(s)$ has the same leading part and error.


Consider any fixed scalar combination of the pair and suppose its analytic model pressure is
$$
                  P_0(s)=x^j(b_j(\phi)+O(x)),\qquad b_j\not\equiv0.
$$
The following expansion holds for that component:
$$
 P(s)-P_0(s)=
    \frac{d(x)x^{j+p+1}}{2cp}
       \left(
       \Big(1-\frac{j+p+1}{cp}x^p\Big)\mathcal P(0)b_j
                             +O(x^{2p})\right).                    \tag{B10}
$$
We give the estimates. Denote $H-\overline H$ by $E$ on the terminal square. Subtract the two equations integrated backwards from the same terminal values:
$$
 E(s,q)=\tfrac14\int_q^T \mathcal P((s-b)/2)
       \left(\int_b^{m(b)}\overline H(a,b)\,da
                 -\int_{m(b)}^s E(a,b)\,da\right)db .               \tag{B11}
$$
On $T-x\le s,q\le T$ the first source term after integration is bounded by $C d(x)x^{j+p+1}$ on a fixed smaller angular strip. In fact the inner integral equals $(m(b)-b)P_0(b)+O((m(b)-b)^2)$ there, by analyticity of the model. For any fixed nonnegative integer $j$ the integral of $d(y)y^j$ from zero to $x$ equals
$$
    \frac{d(x)x^{j+p+1}}{cp}
            \left(1-\frac{j+p+1}{cp}x^p+O(x^{2p})\right).
$$
This follows by two integrations by parts using $d'(y)=cp\,y^{-p-1}d(y)$, and bounding the remaining integral by its leading upper bound. The bounded-strip iteration estimate in the continuation file for the second term of (B11) costs a further $O(x^2)$ on a smaller fixed angular strip. Therefore the diagonal $E(s,s)$ to the indicated precision is the integral of the first source alone. Replacing $\mathcal P((s-b)/2)$ by $\mathcal P(0)$ and $P_0(b)$ by its first term costs a relative order $O(x)$ with respect to the common displayed size. Using (B9) gives (B10) for $H(s,s)-P_0(s)$.

Finally replacing $H(s,s)$ by $H(s,\ell(s))$ costs only $O(d(x)^2)$ by (B7). The interval for $b$ has length $O(d(x))$ and $m(b)$ stays within $O(d(x))$ of $s$, while the angular derivatives of $H$ are bounded. This proves (B10). The error assertions are absolute after factoring out the common size, also at zeros of $\mathcal P(0)b_j$.


## 4. Why the analytic comparison wave cannot have this pressure direction

Near the terminal point use the comparison pair
$$
                 \mathcal A(s,n,\phi)=Y(n,Z=i(s-n),\phi).
$$
It is analytic in these variables on a subarc, including $s=T,n=0$. It is not identically zero, since the complex change of variables is invertible and the physical solution is nonzero. Divide out its maximal common power of $n$ in this analytic germ. At the actual evaluation $n=D(\tau)>0$ this does not affect the zero determinant. Write the resulting expansion as
$$
                a_0(s,\phi)+n a_1(s,\phi)+O(n^2),
               \qquad a_0\not\equiv0 .
$$
Since $P-P_0$ and $D$ are flat at $s=T$, (B8) first gives $[a_0,P_0]=0$ by analytic uniqueness. On a smaller open subarc where their first nonzero transverse coefficients are both nonzero, $a_0=r P_0$ with $r$ a power of $x$ times an analytic unit. We may choose such a subarc because the coefficients are analytic and the determinant vanishes. Thus
$$
                  \frac{[P_0,P-P_0]}{D(\tau)}
$$
equals a meromorphic function of $x$ with at most a finite pole at zero, up to a flat error, by substituting the expansion of $\mathcal A$ into (B8) and dividing by $rD(\tau)$. In particular each first nonzero noninteger leading power in the quotient computed below is impossible. Since $D(\tau)/d(x)=1+O(x^{2p})$, (B10) applies with the same two explicit coefficients in this quotient.

Take the least transverse order $j$ of the pair $P_0=x^j(b+O(x))$ around the circle. Formula (B10) gives at the noninteger power $2j+p+1$ the coefficient
$$
                           [b,\mathcal P(0)b]/(2cp).
$$
It must vanish on the tested arc and hence everywhere by analyticity. Since the scalar potential term drops out, $[b,b_{\phi\phi}]=0$. Thus $[b,b_\phi]$ is constant. It is zero by evenness at a fixed angle of $J$. The analytic vector $b$ consequently lies on a fixed complex line, first on a subarc and then everywhere. No sign or reality of the analytically continued components was needed.

Use a constant invertible complex two-by-two change on the pairs, and label the resulting model components
$$
        P_{0,1}=x^j(b_1+O(x)),\qquad
        P_{0,2}=x^l(b_2+O(x)),\quad l>j .
$$
Here $l$ is finite and both functions are nontrivial by the complex-combination assertion of §2. The determinant quotient still has the same meromorphic property up to a fixed nonzero scalar. Its two leading displayed terms, apart from $1/(2cp)$, are now
$$
 \begin{aligned}
 x^{j+l+p+1}\bigg\{&
    b_1\mathcal P(0)b_2-b_2\mathcal P(0)b_1\\
 &-\frac{x^p}{cp}
    \big((l+p+1)b_1\mathcal P(0)b_2
                   -(j+p+1)b_2\mathcal P(0)b_1\big)+O(x^{2p})\bigg\}.
 \end{aligned}
$$
Both exponents are nonintegers, and neither a model Taylor correction of order $x$ nor the shift error of order $x^{2p}$ affects these coefficients. They must both vanish, first on the subarc and then around the curve. Since $l>j$, this gives $b_2\mathcal P(0)b_1=0$, so $\mathcal P(0)b_1=0$ by analyticity. This contradicts (B2). It proves the claimed phase obstruction, including arbitrary real velocities and the original uncorrected field.

The proof uses actual analytic continuation along one specified short path and the full angular operator. A nonreal terminal flat perturbation has been prescribed only in the defining formula of the real analytic wall. No incident correction or fitted pressure is introduced.
