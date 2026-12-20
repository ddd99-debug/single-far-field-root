# Weak $L^2$ on the true aperture by inserting a screen in a Poisson test

HM author contribution. Use the geometry of k-dyadic.md and unit frequency. There is **no** bound on the positive graph height or slope. All the following upper bounds are determined by the measured pressure, the fixed negative room and fixed local cutoffs. We assume both equations of (4) for the actual specified plane. The result also holds separately on each real projection, using the same projection of the recovered traces $g,h$ and of the measured $\beta$.

## 1. Result

For any measurable $E_0\subset I$,
$$
           \boxed{\quad
           \int_{E_0} (|h|+|\nabla_u g|)\,du
                        \le C_{\rm w}|E_0|^{1/2} .\quad}               \tag{L1}
$$
In particular $h,\nabla_u g$ are bounded uniformly in $L^{2,\infty}$, and hence in $L^p$ on $I$ for every $1\le p<2$. The sharp local slit test of k-dyadic.md §5 rules out a full $L^2$ estimate from the local ingredients alone. The capacity estimate of k-dyadic.md §7 continues to hold.

The main argument is for $h$ and uses a real auxiliary **Poisson** problem. Its interior screen is a comparison device for that problem only. The Helmholtz field in the physical chambers is unchanged throughout.

## 2. Localization, with no height dependence

Take a real quadrature $w$ of the actual mode, or perform the proof twice for the full complex field. With $\chi$ as in k-dyadic.md §2 put $W=\chi w$. This can be viewed as a smooth Dirichlet function in a bounded smooth auxiliary domain $D_*$ whose upper wall agrees with the graph throughout the support of $\chi$ and whose remaining wall is clear of that support. Indeed the actual own field is smooth up to its genuine wall, and the localized function can be set to zero everywhere else. Extend the graph outside the aperture by its fixed negative collar and cut it off smoothly to zero in the planar coordinates beyond that collar. Take the lower side of the resulting graph, closing the distant sides and bottom smoothly with a fixed housing below it. For example take the extended heights $\ge-1$, a bottom below $-3$, straight vertical sides past the footprint, and round the upper and lower ends of the sides within distances $1/4$ of their respective levels. Shrink the negative collar and choose the local cutoff inside it first. The wall has outward $n_x\ge0$ wherever $x\ge-2$, and a fixed lower bound $x\ge-d_*$ on the whole domain. The height over $I$ itself can be arbitrary. The planar patch $I$ is interior.

We have
$$
                  -\Delta W=L,\qquad W|_{\partial D_*}=0 .
$$
The load $L=\chi w-2\nabla\chi\cdot\nabla w-(\Delta\chi)w$ has fixed bounded support and $\|L\|_2\le C_L$ by k-dyadic.md §1. This uses (A1)–(A3) of aperture-cone.md and no unknown data at the disk. The traces of $W,W_x$ on $I$ are $g,h$. The support and cutoff can always be taken in $|x|<1$.

Let $U$ be the zero Dirichlet solution of $-\Delta U=|L|$ in $D_*$. Then
$$
      \|\nabla U\|_2\le C_S\|L\|_{6/5}
$$
by the whole-space Sobolev inequality after zero extension. Similarly for $W$. In particular these two bounds cost no domain diameter factor. Write $P=W_x$ and let $H$ be the harmonic extension in $D_*$ of its absolute boundary values $|P|$. It is nonnegative, continuous to the boundary and of finite energy. The latter follows by the energy minimization with the $H^1$ lifting $|P|$. For either field $v=U,W$ the vertical multiplier $b=\eta(x)e_x$, with $\eta=1$ on $x\ge-1$ and zero on $x\le-2$, $0\le\eta\le1$, gives
$$
 \int_{\partial D_*}\eta n_x |\partial_n v|^2
       \le C_b\left(\|\nabla v\|_2^2+\|\nabla v\|_2\|L\|_2\right).
$$
Indeed integrate the divergence of $2(b\cdot\nabla v)\nabla v-b|\nabla v|^2$ and cancel the Hessian terms. The whole left side is nonnegative with this cutoff. The smooth fixed-member integration can use approximation of $|L|$ in $L^2$ and ordinary Dirichlet regularity. Now $|P|=|n_x\partial_n W|$ on the boundary, supported where $\eta=1$ and $n_x\ge0$. By Green, harmonicity of $H$ and Cauchy–Schwarz in the last two inequalities,
$$
       \int_{D_*} H |L|
          =-\int_{\partial D_*}|P|\partial_n U\le C_H .               \tag{L2}
$$
Here $C_H$ depends only on $C_b$, the Sobolev constant, $C_L$ and the fixed load support. The actual pressure bound $\int_{\Gamma_-\cup\Gamma_+} n_x|q|^2\le S$ can alternatively be used for $W$.

Let $z\in H_0^1(D_*)$ solve $-\Delta z=\partial_x L$. The energy estimate gives $\|\nabla z\|_2\le\|L\|_2$. By vertical integration up from the fixed bottom on the zero extension,
$$
             \|z|_I\|_2^2\le d_* C_L^2 .
$$
The function $P-z$ is harmonic and lies between $-H$ and $H$ by its boundary values. It remains to control the derivative itself on aperture sets where $H$ is large. A direct estimate on the planar trace of the positive harmonic function $H$ using (L2) alone would require justification.

## 3. The screen estimate

Let $E\Subset I$ be a finite union of closed planar squares. Use the screen $E$ to form the zero Dirichlet solutions $U_E,W_E$ on $D_*\setminus E$ with the same loads $|L|,L$, respectively, in the closure of compact smooth test functions in $H^1$. All four Poisson fields are zero extended to space. Define the positive absorbed charge on $E$ by
$$
                \mu=\big(|L|+\Delta U_E\big)|_{D_*},
$$
and the signed charge $\mu_W$ by $L+\Delta W_E$ there. The supports are in $E$. The measure $|L|+\Delta U_E$ on all space is positive, and $|\mu_W|\le\mu$ by applying the same assertion to $U_E\pm W_E$ with nonnegative loads. To see positivity in full generality, for a nonnegative load $f$ the solution $u_E$ is nonnegative by the weak maximum principle. For an ambient nonnegative smooth test $\phi$ use $\phi\min(1,u_E/\epsilon)$ in the weak problem. The term from differentiating the last factor is nonnegative. Let $\epsilon\downarrow0$, using $\nabla u_E=0$ a.e. on its zero set, to obtain $\int\nabla u_E\cdot\nabla\phi\le\int f\phi$. This proves positivity and compact support gives finite total mass. It does not require regularity at a screen edge.

As $H\ge0$ and $U_E\in H_0^1(D_*)$,
$$
        \int_E H\,d\mu
          \le\int_{D_*} H |L|-\int_{D_*}\nabla H\cdot\nabla U_E
          =\int_{D_*}H |L|\le C_H .                                 \tag{L3}
$$
For example approximate $H$ by smooth nonnegative ambient tests in $H^1(D_*)$ and uniformly on $E$. Extend in $H^1$ through the smooth boundary, take the positive part, cut off and mollify. Harmonicity on a neighborhood of $E$ gives the uniform interior convergence. The ambient charge on $\partial D_*$ need only be nonnegative for this argument.

There is a complementary estimate
$$
                         \int_E |W_x|\,du\le\mu(E).                    \tag{L4}
$$
To prove it put $V=U-U_E$, $V_W=W-W_E$. These solve $-\Delta V=\mu$ and $-\Delta V_W=\mu_W$ in $D_*$ with zero outer trace. The combinations $V\pm V_W$ are nonnegative by their nonnegative interior loads, since the loads are also in $H^{-1}$ by the equations. The weak sign test follows by nonnegative approximation in $H^1_0$. The differences are harmonic near $\partial D_*$ and smooth there. Their outer absorption measures $\nu=-\partial_n V\,dS$, $\nu_W=-\partial_n V_W\,dS$ therefore satisfy
$$
                  |\nu_W|\le\nu,\qquad \nu(\partial D_*)=\mu(E).
$$
The mass equality follows by testing $-\Delta\widetilde V=\mu-\nu$ with a function equal to one on the closure. Hence, with $N(X)=1/(4\pi|X|)$,
$$
                       V_W=N*(\mu_W-\nu_W).
$$
This follows by the distributional equation on zero extension and entire harmonic uniqueness at infinity.

On the interior of the screen let $\mu_W^\pm$ be the negatives of the outward normal derivatives of $W_E$ on the two faces, the upper side labeled $+$. These densities add to $\mu_W$ there by weak Green. The corresponding densities of $U_E$ are nonnegative and separately dominate $|\mu_W^\pm|$ since $U_E\pm W_E\ge0$ with zero trace there. Only smooth open face estimates are needed, or the corresponding local $H^2$ estimates for $L^2$ loads. Thus
$$
       \int_{\operatorname{int} E}(|\mu_W^+|+|\mu_W^-|)\,du\le\mu(E).
$$
For $W=W_E+V_W$ take the $x$ derivative from $x<0$. The lower screen face contributes $-\mu_W^-$. The derivative of the planar Newton potential from below is $+\mu_W/2$ on that open face. This sign follows from the Poisson kernel $P_s(u)=s/[2\pi(s^2+|u|^2)^{3/2}]$ at depth $s>0$ and its approximation to the identity. An edge contribution to the measure would give zero derivative at all separate interior points. Consequently
$$
   W_x(0,u)=\tfrac12(\mu_W^+(u)-\mu_W^-(u))
      -\frac12\int_{\partial D_*}\operatorname{sgn}(x')P_{|x'|}(u-u')
                                                      \,d\nu_W(x',u')
                                  \quad(u\in\operatorname{int} E).
$$
The integrand for a source on the plane is zero on $E$ since it is separated from the screen. Each nonzero Poisson kernel has integral one on the whole plane. Taking absolute values proves (L4), since the edge has zero planar area.

Take $E$ inside the open set $\{u\in I:H(0,u)>\lambda\}$, $\lambda>0$. By (L3) and (L4), $\int_E|h|\le C_H/\lambda$. Exhaust the open set by finite unions of such squares. On its complement $|h|\le\lambda+|z|$. This gives
$$
         |\{u\in I:|h(u)|>2\lambda\}|
                   \le (C_H/2+d_* C_L^2)\lambda^{-2}.               \tag{L5}
$$
Integration of the minimum of this tail bound and $|E_0|$ proves (L1) for $h$. For a complex mode use each real quadrature and add. In particular the argument does not require the sign of a chamber eigenfunction. The positive comparison problem is what provides the sign.

## 4. Tangential derivatives of the aperture value

Use the zero extension of the localized $W$ in $x<0$. Then
$$
       -\Delta W = L + Q_0(u)\,du\big|_{x=f(u)}
$$
in this half-space, with $Q_0$ from k-dyadic.md §3 on the fixed negative collar, $\|Q_0\|_2\le J_0\sqrt S$. The planar Fourier equation integrated from $-\infty$ gives
$$
          \widehat h-|\xi|\widehat g
            =-\int_{-\infty}^0 e^{|\xi|x}\widehat L(x,\xi)\,dx
             -\frac1{2\pi}\int e^{-i u\cdot\xi+|\xi| f(u)}Q_0(u)\,du .
                                                                    \tag{L6}
$$
Indeed the derivative of $e^{|\xi|x}(\widehat W_x-|\xi|\widehat W)$ equals minus the exponentially weighted source. Both terms on the right are bounded in $L^2$. For the volume term use the bounded $x$ support and Plancherel. The adjoint of the graph term evaluates the Poisson extension of the inverse transform at the variable heights $|f(u)|$. Its $L^2$ bound is absolute since the maximal Poisson extension is bounded by a fixed constant times the planar centered maximal function by splitting into concentric annuli. The latter has the usual $L^2$ estimate: disjoint ball selection with fixed dilation gives the weak $L^1$ distribution bound, and one applies that bound only to $|v|>\lambda/2$ at level $\lambda$, then integrates $2\lambda$ times the distribution.

Consequently $|D_u|g$, the multiplier $|\xi|$ applied to $g$, is bounded in $L^{2,\infty}$ by (L5). Each tangential derivative follows by a planar Riesz transform. For clarity, these transforms preserve the stated weak $L^2$ bound. Their multipliers $i\xi_j/|\xi|$ give $L^2$ boundedness and their kernels off zero are constants times $u_j/|u|^3$, from integration of a planar derivative of $P_s$ over $s>0$. For weak $L^1$, split an integrable square-integrable function on maximal dyadic squares of average absolute value above $\lambda$ into its averages there (unchanged elsewhere) and the mean-zero differences. The first part has squared norm at most $4\lambda\|v\|_1$. Enlarged bad squares cost $C\|v\|_1/\lambda$ in area. Outside them the mean-zero differences have total image $L^1$ norm at most $C\|v\|_1$ by subtracting the kernel at each center and integrating the gradient bound $C|u|^{-3}$ against the side length. This proves the weak $L^1$ estimate. Splitting the input at each level $\lambda$ and integrating the weak $L^1$ bound on its upper part and the $L^2$ bound on its lower part gives the strong $L^{4/3}$ bound. Duality gives strong $L^4$. If the input tail satisfies $|\{|v|>\lambda\}|\le B^2/\lambda^2$, its upper part has $(4/3)$-power integral $\le C B^2\lambda^{-2/3}$ and its lower part fourth-power integral $\le C B^2\lambda^2$. Applying these strong estimates and Chebyshev proves the claim. All the actual derivatives at each fixed body are ordinary traces, and $g$ vanishes at the rim so its zero extension has no boundary measure in its first derivatives. This completes (L1).

## 5. A direct test of the full pressure

For the complex mode with $a=h-ig$, the $g$ term is bounded in $L^2$ by §1 of k-dyadic.md. Therefore there is a fixed known constant $C$ for which
$$
              |\langle\beta,\psi\rangle|
                      \le C\int_0^\infty
                         |\{|T^*\psi|>\lambda\}|^{1/2}\,d\lambda       \tag{L7}
$$
by layer cake and (L1). The norm on the right is, up to normalization, the Lorentz $L^{2,1}$ norm. In particular the bound uses the sizes of superlevel sets rather than merely the essential supremum. For the corresponding spherical test use $2 U_K[p_q]|_I$ in place of $T^*\psi$ and the paired numerator of (K5) or its separate real-projection version in k-dyadic.md. The extra factor two comes from the even reflection. The singular-space and spherical square-root logarithm bounds of (D7) can likewise be recovered by interpolation of this norm using the last half-derivative bounds there.

The comparison domain $D_*$ and the screen were used only to prove (L1). Neither is a new wall of the physical problem. The estimate controls every proposed match with the fixed negative data. It does not show that the prescribed pressure belongs to the range, or that weak $L^2$ suffices at an exact match.
