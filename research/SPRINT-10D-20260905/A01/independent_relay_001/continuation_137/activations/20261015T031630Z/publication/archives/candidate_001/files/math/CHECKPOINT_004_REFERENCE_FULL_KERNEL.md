# Checkpoint 004 — the calibration reference has exactly the full three-dimensional kernel

Evidence: AUTHOR_RESEARCH. This strengthens Checkpoint 003, retaining all actual modes. It is an exact argument, not a floating-point spectral scan.

On the dimensionless annulus 1<r<2, completeness of the spherical harmonics and the substitution v(r)=r u_lm(r) decompose the Dirichlet Laplacian into the complete radial operators

    T_l=-d^2/dr^2+l(l+1)/r^2 on (1,2), v(1)=v(2)=0.

Their complete spectra are obtained from the compact one-dimensional Dirichlet inverse; no unproved separated-mode completeness is assumed. Let nu_l,n be their eigenvalues in increasing order with multiplicity. The first radial eigenvalue is simple: the Wronskian of two solutions at the same eigenvalue is constant and zero at r=1, so their initial derivatives determine proportional solutions.

The sine-basis Dirichlet spectrum of -d^2/dr^2 is n^2 pi^2. Min–max therefore gives

    n^2 pi^2+l(l+1)/4 <=nu_l,n<=n^2 pi^2+l(l+1).

For the entire odd-x1/even-x2,x3 subspace there is no l=0 component. All l>=1 radial forms are bounded below by the l=1 ground value, and v_1,1(r) omega_1/r realizes it. Thus the previously defined mu is EXACTLY nu_1,1, with

    pi^2+1/2<=mu<=pi^2+2.

The complete remaining spectrum is separated from mu:

- l=0,n=1: mu-pi^2>=1/2.
- l>=2,n>=1: nu_l,n>=nu_l,1>=mu+[l(l+1)-2]/4>=mu+1.
- l=1,n>=2 (and any higher radial level not already covered): nu_l,n>=4pi^2, so nu_l,n-mu>=3pi^2-2>1/2.

Thus the ENTIRE eigenspace at mu consists of the three l=1 harmonics with the single first radial function. Scaling by rho=sqrt(mu)/k proves

    dim_C E_0=3,
    K_0|E_0=-2I,
    P_0(z)=(z+2)^3,
    Q_0=partial_v^6(K_0+2)^3,
    gamma=-720k^6,
    g0>=1/(2rho^2),
    C_R<=C_ell[1+2rho^2(1+k^2)].

Here E_0 is the full reference eigenspace, not a selected three-mode surrogate. In contrast, the deformed calibrated E_Ft is asserted only to have dimension at least three; any additional actual modes are included by the source estimate. The operator Q_0 has ambient order at most twelve and the kernel bound uses at most thirteen derivatives, so the calibration constants no longer involve an unspecified reference characteristic polynomial.

This may be used with the exact g0-defined C_R of STATEMENT.md or, conservatively, by replacing C_R with the displayed larger bound and recomputing all downstream constants. Either way the paid t interval remains strictly positive and contains no moving gap.
