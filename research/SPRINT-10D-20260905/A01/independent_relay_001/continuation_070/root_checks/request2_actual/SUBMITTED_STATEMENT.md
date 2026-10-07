# A Green-generated exact spectral tangent and its real-wall outgoing obstruction

This is a NEW standalone extension within mechanism L of C070. It is not the original inverse-obstacle theorem. Fix the original k>0 and unit direction d and the coefficient-one incident p(x)=exp(ik x dot d). Use orthonormal coordinates with d=e3. The complete prior A-D proof is appended as a dependency, not a verdict premise.

Let 0<epsilon be sufficiently small and FIXED. Put lambda_ref(epsilon) equal to the complete xy double eigenvalue of the dimensionless shell between r=1 and r=2+epsilon P2+epsilon^2 H4, with P2=(3n3^2-1)/2 and H4=n1^4-6n1^2 n2^2+n2^4. Set L=sqrt(lambda_ref)/k, A=B_L(0), B={r<L(2+epsilon P2+epsilon^2 H4)}. Let E be the COMPLETE Dirichlet k^2 eigenspace of Omega=B minus closure(A), with its real orthonormal basis e_x,e_y chosen in the x- and y-vector representation. Write g_i=partial_nuB e_i. Reflections R_x and R_z change x1 and x3 respectively. Let p=L(3,0,1), and take epsilon small enough that its four reflected points are distinct, outside closure(B), and inside the known eigenfield continuation radius.

Let G_A(x,y) be the ACTUAL outgoing Dirichlet Green kernel of the inner ball, normalized by (Delta_x+k^2)G_A=-delta_y, zero trace on the whole A boundary. Define

 W(x)=G_A(x,p)-G_A(x,R_x p)-G_A(x,R_z p)+G_A(x,R_x R_z p),
 h_R=Re W, h_I=Im W.

These are auxiliary functions used to test a spectral/physical construction, not changes to the prescribed incident plane.

## I. A genuine closed-shell branch and its exact first derivative

The real normal velocity rho=-h_R/g_x on boundary B extends smoothly across the whole nodal set g_x=0. There is a real-analytic smooth normal-graph family B_s, with B_0=B, inner A fixed, initial normal velocity rho, and three real horizontally even correcting controls. For every sufficiently small real s it is original-admissible, Omega_s is connected, and its COMPLETE isolated Dirichlet eigenspace at the EXACT original k^2 has dimension2. No extra eigenvalues enter this space. The correcting coefficients have zero first derivative and can be chosen even in s.

There is a real analytic eigenframe with e_x(0)=e_x and horizontally odd Eulerian first derivative. On the entire old shell its derivative is EXACTLY h_R. All assertions are local at this fixed positive epsilon; no uniform parameter interval as epsilon tends0 is claimed.

## II. Exactly what continuation this tangent obstructs

There is no fixed connected open set V in the exterior of closure(A), containing a common inner fluid collar and at least one of the four poles, on which this branch admits a parameter-holomorphic H^2_loc(V)-valued homogeneous extension agreeing with e_x(s) on that collar. In particular a jointly holomorphic, locally bounded full homogeneous continuation through a pole is impossible. This does NOT assert that each eigenfield at every nonzero s has a pole there, that all continuations fail, or that every such deformation has any stated infinite angular support.

## III. Failure of the specified outgoing repair under the full real wall condition

For ANY complex constants c_x,c_y with Im(conjugate(c_x)c_y) nonzero there is NO real smooth function r on the whole boundary B such that

                    W=-r(c_x g_x+c_y g_y) on boundary B.       (1)

No finite collection of moments is substituted for this whole trace. Multiplication of W by a nonzero fixed complex constant also cannot remedy(1).

Here is the conditional physical implication, retaining actual domains. Suppose, without asserting existence, that some original-admissible common C is disjoint from closure B and gives an exact same-unit-plane match U_(A union C)|Omega=c_x e_x+c_y e_y. Then its coefficients are phase-independent as above. If C contains all four poles in its interior, W is homogeneous and outgoing on the actual B/C exterior, but W cannot be the outgoing shape derivative of its actual unit-plane field for ANY real B-wall velocity, even when every C wall is also allowed a real displacement. The latter would still require(1) on B. This does not omit the additional required C-wall trace; failure at B alone is sufficient. A real field h_R or a fixed complex rotation of it likewise cannot be a nonzero outgoing physical correction on a connected actual exterior containing the shell and extending to infinity, when the poles are hidden in the solids.

## Scope

No actual same-data pair, physical matching base, controlled near-root, nonlinear inverse, persistent-pole theorem, or exclusion of all nonpolynomial local branches is asserted. Additional full outgoing corrections can change the B trace and are NOT excluded. No field is continued through a solid by Rellich. The original plane coefficient, k,d and whole boundaries remain fixed in every physical implication. Only the scattered field and the shape correction are outgoing. Original full alternative UNRESOLVED; formalization NOT_RUN.
