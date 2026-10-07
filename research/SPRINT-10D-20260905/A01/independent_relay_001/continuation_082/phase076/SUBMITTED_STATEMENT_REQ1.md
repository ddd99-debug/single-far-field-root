# C082 selected theorem: full comparison and affine physical transversality

Fix k>0,d in S² and p(x)=exp(ik x·d), coefficient one. Every obstacle below is a bounded open one-sided C∞ subset of R³ with connected exterior, allowing all components and topologies. U_D=p+s_D is its actual sound-soft total field, zero on its WHOLE boundary; only s_D is outgoing. Normalize s_D(rθ)=e^(ikr)F_D(θ)/r+O(r^-2).

Let D1≠D2 have equal complete complex far fields at this fixed k,d. Let E be the unbounded common exterior. After relabeling, Ω=G2\closure(E) is nonempty bounded; hidden fluid is retained. Write u=U2|Ω=u_R+i u_I. No regularity of ∂Ω is assumed.

(A) For a real matrix M and vector b set X(x)=Mx+b and D_j(t)=(I+tM)D_j+t b, for sufficiently small real t. These are actual original-admissible obstacles, still distinct. The incident wave remains the SAME p. Let w_j be the Eulerian derivative of the actual total field at fixed exterior points; it is homogeneous outgoing and has complete wall trace −(X·ν_j)∂ν_j U_j. Let G_X be the derivative at t=0 of the complete far-field difference. If G_X=0, then with S=(M+Mᵀ)/2,
  ∫Ω ∇u_a·S∇u_b dx=0 for every a,b∈{R,I}.
In particular G_X≠0 whenever S is nonzero positive semidefinite or nonzero negative semidefinite. Arbitrary translation and skew part are allowed in this assertion. For each such X and pair there exist c,ε>0 such that ||F_{D1(t)}−F_{D2(t)}||_{L²(S²)}≥c|t| for 0<|t|<ε. No uniform c or fixed-frequency uniqueness is asserted.

(B) Let instead D be any one actual original obstacle and V any bounded GLOBAL component of {U_D≠0} in G_D; or take V=Ω above with D=D2, U_D=U2 and w_D=w2. Let w_D be the actual Eulerian response under X and z_X=(w_D+X·∇U_D)|V. Put m=||U_D||_{L²(V)}>0 and ||v||_{k,V}²=||∇v||²+k²||v||². Then U_D|V∈H01(V), z_X∈H1(V), and
  B_V(z_X,U_D)=2∫V ∇U_D·S∇conj(U_D),
  dist_{||·||k,V}(z_X,H01(V))≥√2 |∫V ∇U_D·S∇conj(U_D)|/(k m),
where B_V(a,b)=∫V∇a·∇conj(b)−k²a conj(b).
If S≥sI with s>0, the last lower bound is at least √2 s k m. More generally if S≥0 has unit eigenvector e with eigenvalue λ>0 and V lies in a slab a<x·e<a+L, the lower bound is at least √2 λπ²m/(kL²). The negative-semidefinite version follows by replacing S by −S. These are complete rough boundary-class bounds, not surface-normal formulas or uniform far-field inverse estimates.

(C) For these fixed D1,D2 and direction d, write F_j(θ;κ) for the actual far field under coefficient-one exp(iκx·d). Then ∂κF1(·;k)≠∂κF2(·;k). For any one actual bounded GLOBAL nonzero component V,
  dist_{||·||k,V}(∂κU_D|k,H01(V))≥√2 ||U_D||L²(V).
For common dilation about any center a, D_j,t=a+t(D_j−a), the fixed-original-k far-field difference has derivative at t=1 equal to k(∂κF1−∂κF2)≠0.

Scope: the theorem is conditional on a hypothetical same-data pair or actual bounded global component. It imposes a new project-level full comparison real-strain restriction and extends the historical nested frequency argument to rough nonnested comparison geometry. It does NOT exclude an isolated original coincidence, construct a physical V, construct a counterpair, provide a nonrigid correction inverse, or prove original uniqueness. Classical comparison/H01 and nested frequency facts are explicitly credited.