# Fixed positive nonrigid step test
AUTHOR_RESEARCH, outside pending req1.

Use the SAME actual spheres and the exact rational real m=1 velocity in S(D), at t=1/10. Build a finite shape-Taylor outgoing trial to order6, with every generated m=0,...,6 harmonic and all terms generated from the SAME actual initial field. No free coefficients are fitted. The base plane is complete; a retained n<=32 Cauchy expansion generates the correction, and the regular-plane higher tail is separately bounded.

The boundary recursion is b_q=-sum_(j<q) h^(q-j) [radial Taylor coefficient_(q-j) U_j]. For a radial mode c_n at radius a=6, c_(n+2)=-[2a(n+1)^2 c_(n+1)+(n(n+1)+a²-l(l+1))c_n+2a c_(n-1)+c_(n-2)]/[a²(n+2)(n+1)]. For the zero-wall total base c0=0,c1=g_l; for every outgoing correction c0=b_l,c1=Lambda_l b_l. This retains the full physical higher response; it does not identify a virtual target derivative.

Compute the finite all-angle far-field difference with exact outward arithmetic. Bound the WHOLE boundary error and composed angular gradient by Cauchy's formula in the shape parameter on |t|=1/2, after exact cancellation through order6. Use complete finite Hankel formulas and full regular-plane tail. Apply the established star-shaped signed-layer error estimate to the actual response. The decisive question is whether this bound is small enough to certify actual descent at t=.1; a failed conservative bound is not a physical no-descent theorem.

No extra stage, new model, helper, or package. This is one bounded dependent test of the already derived negative Hessian, not a numerical campaign or exact endpoint claim.
