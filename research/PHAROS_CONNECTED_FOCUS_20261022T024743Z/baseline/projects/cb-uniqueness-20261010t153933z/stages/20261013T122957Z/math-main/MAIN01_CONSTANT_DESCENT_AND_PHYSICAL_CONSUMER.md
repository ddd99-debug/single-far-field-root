# Main01 — exact constant descent and physical interface

Stage10, 2026-10-13, main derivation. UNVERIFIED new mathematics; only the explicitly cited first-row input is accepted. No new fact or general uniqueness is asserted.

## 1. Fixed finite-row convention

Use exactly accepted5c672a0e2a039ba2's frame, actual graph orientations, real unit W=(1-rho)^(1/2)U, h_j, c_(j,1), L_j, and angular Green residual. Assume D0. For a normalized origin n, solve all PDE and both wall coefficients through degree n+5, with

    W_n=h_n H_n,
    z_n(C)=h_(n+2)[C-c_n int_0^s (w/tau)F_n],
    c_n=n(n+3)/(n+2).

The accepted all-n identity and D0 make every such z_n periodic. This is the full inhomogeneous solution. Degree n+4 also contains y_n H_(n+4); its n+5 response must be included before extracting the n+6 raw residual. Write that residual as L_(n+4)y_n+R_n^(2)(C). Define Theta_n(C)=int R_n^(2)(C)/(c_(n+4,1)h_(n+4)). This definition precedes any proposed evaluation.

## 2. Propagate the entire difference, not just its first term

Compare C+eta and C, holding the same lawful choices for other particular sections. Let j=n+2. Linearity of the PDE and of substitution into the FIXED actual walls gives

    Delta W_j=eta h_j H_j,
    Delta W_(j+1)=-eta j h_j[a C_(j+1)+e H_(j+1)].

Let P_(j+2),P_(j+3) be the accepted first-row sections for normalized origin j with its next H_(j+2) coordinate zero. The next difference solves the same complete PDE and the same two ray values as eta P_(j+2). Consequently

    Delta W_(j+2)=eta P_(j+2)+chi(s)H_(j+2).

There is no additional cosine term: it would change the first ray. The second ray is compatible because h_j solves its leading transport. The function chi is periodic because both complete finite states and the fixed accepted representative are periodic. At the next odd degree the transverse Laplacian and both ray values uniquely fix the section. Thus

    Delta W_(j+3)=eta P_(j+3)
                   -(j+2)chi[a C_(j+3)+e H_(j+3)].

Every differentiated chi term subsequently enters Q0, as it must. This pays all descendants through n+5; it does not claim the difference is only its first harmonic term.

The degree j+4=n+6 raw residual is therefore

    Delta R_n^(2)=eta R_j^(1)+L_(j+2)chi.

Here R_j^(1) is EXACTLY the accepted raw first-row residual for normalized origin j, not its already integrated scalar. The denominator of Theta_n is c_(j+2,1)h_(j+2), the identical denominator defining O_j^(1). Since L_q chi/(c_(q,1)h_q)=(chi/h_q)',

    Theta_n(C+eta)-Theta_n(C)
       =eta O_(n+2)^(1)+[(chi/h_(n+4))]_0^L
       =eta O_(n+2)^(1)=0 on D0.

There is NO extra ratio of origin factors. The equality relies on the raw residual convention being the accepted one; a coefficient-residual implementation must explicitly convert its own sign/factor to that convention. No conclusion is made about n+8.

## 3. Particular and physical-unit changes

Changing the representative at degree n+2 while oppositely changing z leaves the actual complete state fixed. Changing a periodic particular at degree n+4 by chi H_(n+4), with its forced next odd section, changes the new load by L_(n+4)chi; its period is zero. Those are coordinate changes, not permissions to omit the physical particular solution.

For the real unit W=gU, g=(1-rho)^(1/2), g(0)=1, let r=n+6 and W_r=U_r+Q, where Q is determined by lower sections. All lower PDE and wall equations have now been imposed, including the first forced row. Their vanishing implies F_W=F_U+Delta_perp Q and S_(W,i)=S_(U,i)-Q(v_i). Angular Green's polynomial identity yields

    P_r(Delta_perp Q)-r[Q(v1)-sigma_r Q(v2)]=0.

The raw residual is preserved. Any shifted next resonant coordinate is accounted for by the periodic representative argument. This proof uses finite one-sided jets only; it does not require analytic walls, formal convergence, equality in hidden fluid or PDE continuation through material.

## 4. Two actual origins and what an H2 must achieve

Assume equal complete far fields for the original pair. Accepted5c section8 supplies a real two-dimensional space V of actual projections, finite positive even leading degree for each nonzero element, and a one-dimensional real leading section span(h_n). Real constant elimination of equal first sections yields two nonzero ACTUAL projections with distinct finite even origins n<m. Dividing each by its nonzero real leading constant normalizes W_n=h_n H_n; this is linear rescaling of a mathematical projection, not another incident experiment.

Both actual y_n,y_m are periodic. Therefore Theta_n(C_n)=Theta_m(C_m)=0. The constants C_n,C_m are not equal or prescribed. Section2 eliminates their effect on these periods under D0. If the complete second-row calculation gives

    Theta_j/[j(j+5)/(j+4)]=J7+B_j^(2),

then both J7+B_n^(2)=0 and J7+B_m^(2)=0 are necessary. A genuine geometric H2 must prevent these two distinct zeros using only the complete computed coefficients and original geometry/k. Calling H2 'at most one zero' would only rename the desired conclusion. A proved denominator-cleared polynomial with a finite coefficient-sign/root-count test is a possible executable consumer, still unpaid until the full n-dependence is derived.

The complete original q1,q2, all their later coefficients, all wall components and fluid branches remain unchanged. The current reasoning adds no opposite-source estimate and no existence/genericity assertion for D0 or any prospective H2.
