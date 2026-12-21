# Freeing the wall coefficients on a proper open seam arc

## 1. Claim and conventions

Use the physical setting of **airy-collar** with the same fixed circular seam of radius $b$, reference solution (AR3a), mirror $M$, frequency one and actual incident $e^{iz}$. In this chapter the integer $L=24$ labels a threshold for the induction, unrelated to any array distance. The integer $m$ now indexes a transverse degree, not an azimuthal number or the fixed Hölder order in (AR13). The azimuthal Fourier number is $n$.

Fix any proper closed arc of positive length containing the marked point in its relative interior on the seam. There is a single legal physical material whose two open sides are analytic and for which the complex mirror difference has zero jets **of every order at every point of this arc**. The complex pressure on the entire seam vanishes, with transverse arclength derivative $e^{i\theta}$. The crossing stays orthogonal along the entire circle. The positive-volume difference, connected common exterior, connected room, isolated full real doublet at one and arbitrary prescribed finite prefix of both complex readings at the actual visible endpoints are retained. There is a strict reflected-wall mismatch away from the seam. Thus this is an infinite-order construction and not an equal-field counterexample. No upper bound of type (10) is claimed.

We give the proof in several steps. The reference field supplies finitely many low jets. Starting at transverse degree $L$, the wall Taylor coefficients are variables and higher symmetric field jets are not prescribed. The opening in the arc is used to solve a mean condition. The higher real and imaginary coordinates are those of the field after local multiplication by a known angular factor. This is only a convenient basis for *both* coordinates, not a moving phase in the measured scalar.

Use the coordinates $A,U,\theta$ of (AR4), and the physical coordinates
$$
       a=(\rho-b-x)/\sqrt2,\qquad u=(\rho-b+x)/\sqrt2 ,
      \qquad t=\rho-b .
$$
Thus reflection interchanges $a,u$ and $a=b A+O_2,\ u=b U+O_2$. Here $O_j$ means vanishing to transverse order at least $j$ along the whole seam. The formal pressure jets will be read using $F+iW=e^{-i\theta}\sqrt{\rho}\mathcal U$ in physical coordinates before any change by $A\mapsto A+H$. Equation (AR5) in undeformed conformal coordinates has $\partial_\theta$ replaced by $\partial_\theta+i$. In $a,u$ it has scalar principal part $\partial_a^2+\partial_u^2$ in the two transverse variables and potential
$$
                1+\rho^{-2}(\partial_\theta^2+2i\partial_\theta-3/4).
                                                                    \tag{B1}
$$
We use the real reference $V$ of (AR3a) in this basis.

## 2. The one scalar per degree, and the angular mean

For any such real field $Z$ write
$$
     l_j(Z)=[t^{j-1}]\,\partial_x Z\big|_{x=0}
$$
at each fixed $\theta$, where the brackets take the Taylor coefficient including the factorial. If all lower transverse degrees of both components are symmetric up to the orders entering the right side of the recurrence (B1), the antisymmetric part of the homogeneous term of degree $j$ is harmonic in $a,u$. It has zero value on the diagonal and the indicated derivative determines it, by planar harmonic Cauchy uniqueness. In particular, given that $F$ is symmetric through $m-1$ and $W$ through $m+1$ on an open arc, imposing $l_m(F)=0$ gives symmetry of $F$ through $m$. This then allows $l_{m+2}(W)=0$ to impose symmetry through $m+2$ on $W$. Lower coefficients which vanish on an open arc may be differentiated in $\theta$ there. Symmetry through infinite order extends to the endpoints by continuity.

Choose a smooth real $\chi_*$ supported off the chosen closed arc, separated from it, with normalized mean one. Use the actual circle, with mean $\langle f\rangle=(2\pi)^{-1}\int f$. Set
$$
        \mathcal I f=\partial_\theta^{-1}
                          (f-\langle f\rangle\chi_*),
                                                                    \tag{B2}
$$
where the primitive on the right has mean zero. This bounded map gains one Hölder derivative. At each stage the two target equations on the whole circle are
$$
                  l_m(F)=0,\qquad \mathcal I l_{m+2}(W)=0 .        \tag{B3}
$$
Thus there is no artificial condition on the mean of the second scalar; (B3) makes it zero on a neighborhood of the target arc. We impose $F-V=O_L$, $W=O_{L+2}$ on the whole circle by a low system below. In this system the surface displacement starts at order $L-1$. The orders of $F,W$ suffice to start the symmetry induction. The material need not have the entire wall jet of (AR3a).

## 3. Limiting two-dimensional matrix

Two independent profile coordinates at stage $m$ will supply the two coefficients of a planar homogeneous harmonic $T_{m+1}$ of degree $m+1$. The leading increments in the dephased fields in the conformal variables are
$$
          F_m=(T_{m+1})_A,\qquad
          W_{m+2}=- A\,\partial_\theta T_{m+1}.                    \tag{B4}
$$
Here and until the analytic estimates below, the formulas describe a prospective linearization; no application of flat Cauchy data to the actual curved wall is assumed. Normalized physical transverse coordinates give additional nonzero factors $b^{-m}, b^{-m-2}$ in the two leading rows. The nonsingular linear changes back from $A,U$ in lower orders will be tracked.

On the two-dimensional space of planar harmonics of degree $m+1$, the real functionals
$$
             l_m(T_A),\qquad l_{m+2}(-A T)
                                                                    \tag{B5}
$$
in the flat coordinates are independent. If the first is zero, $T_A$ is symmetric. Then $\Delta_{A,U}(A T)=2T_A$ is symmetric, and the second forces $A T$ symmetric. Thus $T=U Z$ with $Z$ symmetric, and both $U Z$ and $A Z$ are harmonic. Subtract their equations multiplied by $A$ and $U$ to see that $Z$ is radial. A radial polynomial for which $U Z$ is harmonic must be constant, by $Z''(r)+3Z'(r)/r=0$. Here $Z$ has degree $m>0$, so it vanishes. This proves independence. By (B2) the second limiting coordinate in (B3) reads the second functional minus its mean. We can take the profile combination corresponding to the second functional to have mean zero. The first is unrestricted. Both input functions then have exactly the same regularity as the two target functions.
