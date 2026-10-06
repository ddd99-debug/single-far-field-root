# Lead003 — complete-wall test of the continuous-source construction

AUTHOR_RESEARCH / standard full-operator discrimination. It is a test of A's chosen infinite axial source, not a new physical endpoint, not a general exclusion, and not a revival of C119.

## Fixed genuine geometry, complete trace spaces

Fix any actual candidate smooth axial radial A compactly inside B with the closed source segment S strictly inside A. Let Y_A=H^(1/2)_ax(boundary A;C),Y_B=H^(1/2)_ax(boundary B;C), with their true surface charts. Define
T_A h=(integral_S h(t) exp(i|x-te3|)/|x-te3|dt)|A,
T_B analogously, and E=Tr_B P_A for the complete physical outgoing exterior Dirichlet solve.
All are complex-linear. T_A,T_B are bounded from L2(S) into smooth boundary functions by the strictly positive source separation; E:Y_A->Y_B is bounded for this FIXED geometry. No uniform inverse or real shape solvability is assumed.

Every source field is outgoing and source-free in the whole G_A, so exact own-exterior uniqueness gives T_B=E T_A. With actual residuals r_A=p_A+T_Ah,r_B=p_B+T_Bh and F_AB=p_B-Ep_A=U_A[p]|B,
r_B=F_AB+E r_A.                                   (G1)
This retains both complex phases and every mode. In particular
||F_AB|| <= ||r_B||+||E|| ||r_A||,
and the complete product residual is at least ||F_AB||/sqrt(1+||E||^2), for EVERY h regardless of its size.

The right side is a property of the actual original-p response at these same walls. It has not been evaluated nonzero for a new family. Thus (G1) cannot be counted as a new obstruction. It precisely forbids treating two complete wall corrections as independently reachable by one internal density.

## Density of one-wall axial control: proof and limitation

The one-wall range of T_A is dense in Y_A. To check this without assuming a scattering inverse, take a continuous complex-linear functional ell annihilating that range. Represent it by an axial density in H^(-1/2) on A under the bilinear dual pairing. Its single-layer potential v(y)=ell_x[exp(i|x-y|)/|x-y|] is regular Helmholtz and axial throughout A. Annihilation of every L2 h implies v(te3)=0 for all t in the segment. Near an interior axis interval, analytic axial Helmholtz recurrence gives
v(rho,z)=sum_n (-1)^n rho^(2n)(partial_z^2+1)^n v(0,z)/(4^n(n!)^2);
hence v is zero on an open set, and then throughout connected A. The single layer has continuous value trace, so its outgoing exterior is zero by Dirichlet uniqueness. Its normal jump is the density, therefore ell=0. The standard single-layer trace/jump facts here apply to a smooth real wall and the indicated Sobolev density; this argument claims no new trace theorem. Nonaxisymmetric annihilators are not silently included in this axial conclusion.

Accordingly, closure of {(T_Ah,T_Bh)} is the GRAPH of E. It is not all of Y_A direct-sum Y_B. The best simultaneous residual has the exact Hilbert-space infimum
inf_h (||r_A||^2+||r_B||^2)=< (I+E E*)^-1 F_AB,F_AB >. (G2)
Indeed density allows minimization over xi=r_A in Y_A; completing the positive quadratic ||xi||^2+||F_AB+E xi||^2 gives the formula. The adjoint uses the fixed trace-space inner products; it is not a physical real shape inverse.

Even if the infimum is zero, density does not supply a bounded h or exact representation. F_AB=0 is the physical matching condition already being sought, while p_A in Range(T_A) is an additional limitation of this sufficient source ansatz. No failure of the latter excludes all physical pairs.

## All-order compactness test, not a constructed solution

If finite cap interpolants h_N remain bounded in L2(S), a weakly convergent subsequence produces a limit h. The separated analytic kernels give convergence of fields with all derivatives on each compact source-free real domain. If, IN ADDITION, the two global wall graphs have a common positive complex neighborhood, uniform analytic bounds, nonclosing gap and source clearance, convergent subsequences and genuinely uniform all-order complex trace conditions can pass to two complete zero walls. Finite cap jets alone do not supply these hypotheses.

For polynomial moments m_n=int h(t)t^n dt, all choices must obey the full dual bounds
|sum c_n m_n| <= ||h||2 ||sum c_n t^n||_L2(S)
for every finite polynomial. Treating derivative multipoles or cap jets as independent unlimited coefficients discards this complete source constraint. The finite Gram inverse in A003 gives no uniform version of it as its dimension grows.

Thus the executable next construction test is a bounded-source, common-domain all-order REALNESS and global closure argument, or a real contradiction for that full sequence. No such estimate follows from finite interpolation, its optical identity, or generic one-wall density. This record exposes the first global failure of a naive approximate-control passage; it is not the stage's new carrying theorem.
