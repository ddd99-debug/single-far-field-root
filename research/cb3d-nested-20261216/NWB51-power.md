# NWB51-3. What the prescribed pressure equation still misses if used without the complete Green identity

This is an obstruction to a proposed proof, not a physical example. It retains two actual smooth walls, the entire true chamber eigenspace, the unit plane, the exact outgoing radiation map for any given outer trace, the full angular power form, the incident formula for the **chosen comparison conormal**, and the two opposite finite-slope responses. The real part of the exterior Dirichlet-to-Neumann map is changed by a symmetric operator of rank at most four. That change is not allowed in the problem.

Use physical, ungauged conormals. Write $N$ for the actual exterior Dirichlet-to-Neumann map of $B$ and $D_0$ for the outgoing far map on prescribed boundary traces, so the gauge of NWB51-1 uses $\Lambda=\bar p Np$ and $Dg=D_0(pg)$. Suppose a shell with real axial multiplicity at least two has a mode $\phi$ whose conormal $q_*$ satisfies
\[
              \langle p,q_*\rangle=\langle p,q_B\rangle\ne0,
            \qquad q_B=\partial_\nu p-Np.                         \tag{1}
\]
Suppose also the two real quadratures of $\phi$ are independent. There is no claim that $q_*=q_B$.

There is a real finite-rank symmetric smoothing operator $R$ on the wall with $Rp=q_B-q_*$. In fact let $P$ be the map with real columns $\cos(kz),\sin(kz)$ and $T$ that with real columns $\Re(q_B-q_*),\Im(q_B-q_*)$. The columns of $P$ are independent by the height interval on a smooth enclosing wall. The matrix $P^\top T$ is real symmetric by the imaginary part of (1). Define $P^\dagger=(P^\top P)^{-1}P^\top$ using the real surface scalar products. Then
\[
 R=T P^\dagger+(P^\dagger)^\top T^\top
           -(P^\dagger)^\top (P^\top T) P^\dagger
\]
is symmetric, has range contained in the sum of the two real column spaces and satisfies $RP=T$. Extend complex linearly. This works with full surface measure, including the axial weight, and commutes with rotations in the axial case.

Set $\widetilde N=N+R$, keeping $D_0$ unchanged. In particular $\widetilde N$ remains symmetric for the complex bilinear transpose, has the actual principal symbol, and satisfies
\[
 \Im\langle v,\widetilde N v\rangle
                   =\frac{k}{16\pi^2}\|D_0v\|^2
\]
on the full trace space. The calibrated comparison source is
\[
    ik\nu_z-\bar p\,\widetilde N p=\bar p\,q_*.
\]
Thus the exact two rows of (4) in NWB51-1 are present, with the real slopes, orthogonality and total response powers of that note. Indeed its proof only needs the compact perturbation of the principal term, strict radiation and the true volume equation, all retained. In particular the scalar forward optical equality in (1) has also been enforced. The separate field given by the far map for zero outer total trace and prescribed unit incident wave is unchanged, with scattered pattern $-D_0p$.

## Exact geometry for the test

Use the C095 seed radii at scaled unit wavenumber,
\[
 T_0=(-15+\sqrt{160\pi^2-375})/4,\qquad
 a_0=-\pi+\sqrt{\pi^2+T_0},\qquad b_0=a_0+2\pi.
\]
Take concentric balls of radii $a_0/k,b_0/k$. The radial shell has modes of orders $0,3$. For completeness $a_0b_0=T_0$. In degree zero the independent radial Bessel functions are $\sin r/r,-\cos r/r$. In degree three, up to the common factor $r^{-4}$, the pair is the rotation by $r$ of the coefficients $15-6r^2,r^3-15r$:
\[
 r^4 j_3(r)=(15-6r^2)\sin r+(r^3-15r)\cos r,
\quad
 r^4 y_3(r)=-(15-6r^2)\cos r+(r^3-15r)\sin r .
\]
The determinant for vanishing at both endpoints therefore reduces to
$(15-6a_0^2)(b_0^3-15b_0)-(15-6b_0^2)(a_0^3-15a_0)$.
Dividing by $b_0-a_0$ gives $60\pi^2-45T_0-225-6T_0^2=0$. The nontrivial radial solutions can each be normalized to have outer derivative one by ODE uniqueness. Include the zonal harmonic $P_3(\cos\theta)$ in degree three. In particular the available pressures include $1$ and $P_3$. Now $\int_\Gamma\bar p=|\Gamma| j_0(b_0)\ne0$ since $0<a_0<\pi$. Start from the pressure equal to $\langle p,q_B\rangle/\int_\Gamma\bar p$ times $1$ and add a small complex multiple of $P_3-1\int_\Gamma \bar p P_3/\int_\Gamma\bar p$. Its phase can be chosen so the two real quadratures are independent, retaining (1). The nonzero forward scalar in (1) follows from the optical identity and nonzero Dirichlet scattering.

These balls do not match in the true problem. For all sufficiently large $l$ the $l$th spherical radial shell subproblem has no mode at $k^2$ since its centrifugal potential is at least $l(l+1)/(b_0/k)^2$. A matched plane would give shell modes for all its infinitely many nonzero zonal angular orders, as the outgoing scattered Hankel radial terms cannot cancel nonzero regular Bessel terms identically on the shell. Thus the actual conormal and the chosen one differ.

## Missing physical link

The modified conormal fails the actual exterior Green identity against plane waves. For the genuine problem, the far field of any outgoing field with prescribed trace $v$ is
\[
       (D_0v)(\theta)=\int_\Gamma q_B(-\theta,x)\,v(x)\,dS_x .
\]
Here $q_B(-\theta,\cdot)$ is the true total conormal at incidence $-\theta$. This follows by the outgoing representation and bilinear symmetry of $N$. Keeping $D_0$ but replacing $q_B(d)$ by $q_*$ violates this equality at $\theta=-d$. In particular the matching source in this comparison is not the conormal of the unchanged physical exterior. The example isolates a precise gap in arguments relying on the calibration formula, scalar forward equality, reciprocity of the boundary operator and dissipative power alone.
