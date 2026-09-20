# Working derivation, AUTHOR_RESEARCH before fresh review

## Actual fields and sources

Use the fixed shell and complete E,N(E),Q of continuation002. Write D_X=X union C, X=A,B; U_X=p+s_X actual on G_(D_X). M=integral_Omega |U_A|^2>0 by unique continuation on connected G_(D_A) and the unit incoming plane. z=Q partial_nuB U_B, J=||z||^2/2>0. v outgoing with B value conjugate(z), all C values0. With the full A-background Green function (L G=-delta), Z(c)=integral_Omega G_(D_A)(x,c) conjugate(U_A(x))dx is outgoing, zero on every A/C wall, and LZ=-conjugate(U_A)1_Omega. Its volume source is retained.

Mixed reciprocity gives 4pi v_infinity(-d)=2J, and 4pi G_(D_A)(x,.)_infinity(-d)=U_A(x), hence 4pi Z_infinity(-d)=M. The latter uses the actual unit plane, not an independently selected adjoint.

For one new common ball with radius epsilon at c outside B/C, the two distinct full Green inverses give

 dJ=-4pi Re(U_B(c)v(c)), dM=-8pi Re(U_A(c)Z(c)).

For any finite fixed distinct centers, the scaled full sphere system has diagonal S0 at the zero-radius corner, off-diagonal block epsilon_j G_D(c_i+epsilon_i xi,c_j+epsilon_j eta), and the complete diagonal regular Green correction. It is smooth in radii and centers into every fixed required Sobolev space; invertibility near0 follows from the full S0 inverse. Negative radii mean only a formal smooth operator extension. Positive radii give actual full whole-wall scattering for BOTH backgrounds, with all interaction blocks. First derivatives add; remainders and derivatives are bounded on a sufficiently small finite-dimensional parameter neighborhood. M and J are smooth real functionals there.

## Far-span case

Put V=v_infinity, T=2Z_infinity. Unless V=lambda T for a real constant, the real span of Re(exp(i phi)(V(omega),T(omega))) is R2. Indeed a real annihilator (a,b) forces aV+bT=0 by varying phi; T(-d)=M/(2pi)>0 rules out a=0, yielding precisely that real proportionality. Removing omega=-d does not change the span by continuity.

Choose two independent phase vectors and their negatives. Along each chosen ray alpha=k(1+d dot omega)>0; arbitrarily remote radii with alpha R=phi modulo2pi give actual derivative vectors equal to -4pi/R times the selected vector plus O(R^-2). Four sufficiently far distinct centers retain a positive cone equal to R2 and a strictly positive kernel vector. Consequently strictly positive coefficients a_j can satisfy sum a_j dM_j=0 and sum a_j dJ_j=-gamma<0. At least one dM_j is nonzero.

Let epsilon_j=t(a_j+b e_j), where e_j selects such a mass column. The smooth divided constraint H(t,b)=(M(epsilon)-M0)/t has H(0,0)=0, H_b(0,0)=dM_j nonzero. IFT yields b(t)=O(t), hence all epsilon_j=t a_j+O(t^2)>0, EXACT M=M0, and J=J0-gamma t+O(t^2). This is an actual finite nonlinear solve, not conservation inferred from the tangent equation.

## Real-proportional case and exact radial zeros

If V=lambda T, the backward values force lambda=q=J/M>0. Rellich on connected G_(D_B) gives v=2qZ there. W=U_A-U_B is an actual outgoing field on that same exterior. If W were zero, U_A has both zero B trace and normal trace G on B, hence its actual shell restriction is in E and G in N(E), contradicting J>0. Thus W_infinity and V are nonzero analytic functions, so their product is nonzero on a nonempty open set.

Choose omega there, away from -d, with k/[k(1+d dot omega)] irrational; countably many latitudes have empty interior. Set alpha=k(1+d dot omega)>0, V0=V(omega), W0=W_infinity(omega). Differentiated far expansions give

 f(r)=r Re(U_A(r omega)v(r omega))=Re(exp(i alpha r)V0)+O(r^-1),
 f'(r)=Re(i alpha exp(i alpha r)V0)+O(r^-1).

For each sufficiently large integer n there is a unique simple zero near t_n=(pi/2-arg V0+n pi)/alpha, at r_n=t_n+O(t_n^-1). This follows from opposite endpoint signs on a C/t_n interval and a derivative bounded away from0 there. The phase increment of exp(2ik t_n) is 2pi k/alpha, irrational. Density of an irrational circle rotation implies infinitely many n with Re(exp(2ik t_n)W0 V0)<-c for fixed c>0. The O(1/r_n) phase error and O(r_n^-3) outgoing product error then give Re(Wv)(r_n omega)<-c/(2r_n^2).

At one such finite center, dM=-(4pi/q)Re(U_A v)=0 with nonzero radial derivative, while dJ=4pi Re(Wv)<0. The divided constraint H(epsilon,r)=(M(epsilon,r)-M0)/epsilon is smooth, H(0,r0)=0 and H_r(0,r0) nonzero. IFT gives r(epsilon)=r0+O(epsilon), EXACT M=M0, and J=J0-gamma epsilon+O(epsilon^2), gamma>0. Only positive epsilon is physical. The coefficient is small of order r0^-2, but nonzero; its actual allowable step depends on the full inverse and remainder constants.

## Still to test before a carrying submission

Give complete operator/regularity proof, all admissibility and source bookkeeping, quantitative IFT step bounds, genuine iteration obstruction at exact M, and scopes. No claim of fixed-M zero infimum or attained zero is established by the preceding local argument. No free z, Z or N(E) has been introduced.
