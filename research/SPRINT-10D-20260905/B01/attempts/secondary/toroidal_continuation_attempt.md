# Toroidal continuation attempt: original terminal unresolved

The exact auxiliary seed is in toroidal_seed.md. No target-plane pair or nonlinear continuation is claimed here. This calculation concerns that toroidal seed, not the spherical-annular plane-forcing calculation assigned to the other lead.

# Exact first-variation equation

Write $S_a,S_b$ for its inner and outer boundaries. Their normal traces are
$g_a=e^{im\phi}a$ and $g_b=e^{im\phi}b$, where $a,b$ are real, nowhere-zero meridian functions. Let $T$ take Dirichlet data on $S_a$ to the trace on $S_b$ of the unique outgoing exterior Helmholtz solution. The actual connected exterior of the inner solid torus defines this operator, without truncation.

For the illumination path $q_t=q_R+t(p_d-q_R)$ and real normal displacements $h_a,h_b$, equality of the first scattered far-field variations gives a common outgoing variation. Its boundary trace on $S_a$ is $-p_d-g_a h_a$, since $q_R=0$ there. The total first variation on $S_b$ is therefore
\[
p_b-Tp_a-T(g_a h_a)=-g_b h_b.
\]
Eliminating the real $h_b$ gives the necessary and sufficient trace-reality equation at this linear level:
\[
\operatorname{Im}\left[e^{-im\phi}T(ae^{im\phi}h_a)\right]
=\operatorname{Im}\left[e^{-im\phi}(p_b-Tp_a)\right].
\tag{TL}
\]
After solving (TL), the preceding boundary identity recovers a real $h_b$ by division by $g_b$. This is a first-variation statement only.

The axisymmetric surfaces make $T$ diagonal in azimuthal Fourier modes. Write $T_j$ for its meridian action in mode $j$ and define $\overline T_jf=\overline{T_j\overline f}$. For a real displacement, $h_{-n}=\overline{h_n}$. The $n$th Fourier coefficient of the left side of (TL) is
\[
\frac1{2i}\big(T_{m+n}-\overline T_{m-n}\big)(a h_n).
\tag{TS}
\]
The prescribed plane wave has azimuthal mode zero. Hence the right side of (TL) has only the modes $n=\pm m$. In particular, if $P=p_b-T_0p_a$, the $n=m$ equation is
\[
\big(T_{2m}-\overline T_0\big)(a h_m)=-\overline P.
\tag{TP}
\]
This differs from the zero sector $T_m-\overline T_m$, whose cancellation can be much more severe.

# Cylindrical auxiliary model and its limitation

This model is not a bounded three-dimensional obstacle and does not supply Sommerfeld admissibility for the original task. It is used only to inspect the transfer in (TS).

In a straight cylindrical model with longitudinal modes $j/R$, put $\kappa_j^2=k^2-j^2/R^2$. When both effective wavenumbers are positive, the transfer between transverse circles of radii $a<b$ in meridian angular mode $\ell$ is
\[
\tau_{j,\ell}=\frac{H_\ell^{(1)}(\kappa_j b)}{H_\ell^{(1)}(\kappa_j a)}.
\]
For fixed positive effective wavenumbers and $\ell\to\infty$, the integer-order Bessel series gives
\[
\tau_{j,\ell}=(a/b)^\ell
\left(1+\frac{\kappa_j^2(b^2-a^2)}{4\ell}+O(\ell^{-2})\right)
+i\,\hbox{a factorially smaller term}.
\]
Consequently, for fixed $mn\ne0$,
\[
\tau_{m+n,\ell}-\overline{\tau_{m-n,\ell}}
=(a/b)^\ell
\left(-\frac{mn(b^2-a^2)}{R^2\ell}+O(\ell^{-2})\right).
\tag{TC}
\]
The implied remainder here is for fixed $R,m,n,a,b$; it is not a uniform estimate when those parameters vary. For $n=0$ the displayed real leading terms cancel to all orders and the remaining imaginary transfer has factorially small size. Thus a nonzero azimuthal winding can change the large-meridional-order linear inversion problem in the plane-forced sectors.

The exact series normalization, full remainder audit, all low modes and convergent inversion for the plane-forced sectors are now proved in `cylindrical_first_variation.md` and have passed the actual verifier in `candidate_cylindrical_linear_v1`. This completes the cylindrical first-order calculation. It does not solve (TP) on the actual Euclidean torus.

# Hostile tests against premature continuation

1. The all-mode inverse and the low modes are now checked for the cylinder. Bounded invertibility for the actual curved-torus transfer remains unproved.
2. The plane forcing lies in $n=\pm m$ only at first order. The exact second-order zero-sector equation is derived in `toroidal_hostile_attack.md`; its constant compatibility cancels by flux conservation. An explicit real entire zero-mean forcing nevertheless has no distributional preimage. The special plane-forced higher coefficients need an additional range argument.
3. Exact local conjugation removes the common first-derivative curvature, but the actual outgoing Green kernel has the explicitly computed diametric contribution in (H7). Controlling the full global transfer relative to the small mode-potential difference requires more than local coefficient convergence.
4. Even a convergent local deformation would start from the wrong illumination. A terminal pair must reach $t=1$, retain two distinct smooth admissible boundaries with connected exteriors, and satisfy the exact coefficient-one plane-wave and outgoing conditions.

# Exact next mathematical obligation

Establish or refute the full range condition (TP) for the explicit finite-$R$ toroidal seed in a convergent function class. For the exact second-order forcing now written in the auxiliary model, control its nonconstant Fourier coefficients after division by (H5); ordinary analyticity and the verified mean cancellation do not suffice. These remaining implications are unproved. The original terminal first gap remains exclusion or realization of a distinct physical equal-data pair.
