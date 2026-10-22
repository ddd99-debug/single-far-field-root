1. Finite dimensionality, smoothness and connectedness.

The shell Omega is a bounded smooth domain with two separated whole boundary components. It is connected: an arbitrary point in Omega can be joined to infinity by a path in the connected exterior of D_-. Until its first exit from D_+, the path lies in Omega. Its terminal segment reaches the connected inner collar of Gamma_+, which is disjoint from closure(D_-) by strict compact nesting. Thus all components of Omega meet the same connected collar.

For v in E, integration by parts gives ||grad v||_2^2=k^2||v||_2^2. If E were infinite dimensional, an L^2-orthonormal sequence in it would be bounded in H_0^1(Omega), contrary to compactness of the embedding into L^2. Thus E is finite dimensional. Dirichlet elliptic regularity on the smooth shell gives v in C^infinity(closure(Omega)). None of this restricts its dimension or discards an eigenfunction.

2. The whole-interior layer map is injective.

Write q=partial_{nu_+}v and H=S_+q for the outgoing single layer in all of R^3. It satisfies (Delta+k^2)H=-q delta_{Gamma_+}, is H^1 locally and continuous across Gamma_+, and is outgoing in the complete exterior of D_+. These are the usual single-layer properties for a smooth closed surface and smooth density; they also follow by distributional convolution with Phi_k, whose Helmholtz source is -delta.

If Av=0 throughout D_+, the interior trace of H is zero. Continuity gives zero exterior trace; exterior Dirichlet uniqueness makes H=0 in the connected exterior. Hence H is zero almost everywhere globally and its distributional equation gives q=0. The shell field v thus has both zero value and zero normal derivative on Gamma_+. Extension by zero across this wall is a weak Helmholtz solution, because both interface terms in Green's formula vanish. Interior elliptic regularity and unique continuation imply v=0 near the wall and then on connected Omega. Therefore A is injective.

3. Covariance retains phase.

The stated symmetries preserve Omega and its Dirichlet boundary condition, and commute with the Laplacian. Thus T_R preserves E. The material-outward normal is carried to R nu_+ by x->a+R(x-a), and surface measure is unchanged, also for orientation-reversing R. Since |Rx-Ry|=|x-y|, a change of variables in the entire outer-wall layer integral gives
  A T_R v=T_R A v.                                      (1)
This uses the full phase of the integral, not its modulus.

For e in S^2 put h_e(x)=exp(ik e.(x-a)). One has
  T_R h_e=h_{Re},  p=exp(ik d.a)h_d.                    (2)
The scalar in (2) is known and has modulus one. It is not a change to the prescribed physical illumination: it only normalizes the mathematical cyclic vectors below.

Assume Av=p and set v_0=exp(-ik d.a)v. Then Av_0=h_d. For any e in O_d choose R with Rd=e and set w_e=T_R v_0. Equations (1)--(2) imply Aw_e=h_e. If another R gives the same e, both resulting fields have the same A image and are equal by injectivity. Hence w_e is well defined. Moreover T_R w_e=w_{Re} for every R in G.

4. Independence of every finite collection of source directions.

Let e_1,...,e_M be distinct unit vectors and suppose sum_j z_j h_{e_j}=0 on the nonempty open set D_+. Choose x_0 in D_+ and a vector b in R^3 for which the M numbers e_j.b are distinct. Such a b exists because the excluded set is the finite union of proper planes {(e_i-e_j).b=0}. For t in a sufficiently small real interval, x_0+tb lies in D_+. Differentiating the asserted identity there at t=0 to orders n=0,...,M-1 gives
 sum_j z_j exp(ik e_j.(x_0-a))(ik e_j.b)^n=0.
The coefficient matrix is a Vandermonde matrix with distinct nodes ik e_j.b, so all z_j are zero.

If sum_j z_j w_{e_j}=0, applying A and this independence result gives all z_j=0. Thus epsilon_e->w_e defines an injective linear map from the finite-support permutation module into E, and it intertwines G by step 3. Choosing dim E+1 different directions rules out an infinite orbit. A finite orbit gives the dimension bound.

For a finite G, O_d is identified with G/H by RH->Rd. Finite complex group representations are completely reducible, and the multiplicity of an irreducible V in the permutation representation C[G/H] is dim V^H. To recall the finite-dimensional algebra behind the latter equality: an equivariant map from C[G/H] to V is determined by the image of epsilon_H, which must be H-fixed, and each H-fixed vector defines such a map by epsilon_{RH}->R v. Its dimension is therefore dim V^H; complete reducibility identifies this dimension with the irreducible multiplicity. An injection into E forces at least these multiplicities in E.

5. Equal single-plane far fields imply the source condition.

Let U_±=p+s_± denote the actual exterior solutions for the fixed prescribed source. If F_-=F_+, Rellich's lemma and unique continuation give U_-=U_+ in G_+. The shell restriction w=U_-|Omega belongs to E and satisfies partial_{nu_+}w=q_+[p], the complete outer obstacle normal derivative.

For clarity, the whole-interior layer representation has the sign used in A. Extend U_+ by zero in its material and call the extension W_+. The zero Dirichlet trace and material-outward orientation give
  (Delta+k^2)W_+=q_+[p] delta_{Gamma_+}.
Thus W_+-p and -S_+q_+[p] have the same distributional source and are outgoing at infinity. Their difference is an entire outgoing homogeneous Helmholtz field and is zero. This last uniqueness follows by Green's identity on a ball (zero imaginary flux), its outgoing far-field expansion (nonnegative far-field norm), Rellich's lemma and unique continuation. Hence
  W_+-p=-S_+q_+[p].
Inside D_+, W_+=0, so S_+q_+[p]=p throughout D_+. It follows that Aw=p. Steps 3--4 therefore apply to any proposed equal-far-field pair.

The classical exterior uniqueness, Rellich lemma, unique continuation and smooth-layer mapping used here have their usual real k>0, smooth bounded complete-boundary hypotheses. No inverse theorem or symmetry-based uniqueness result is being imported as a black box.

6. The two explicit consequences and the separating functional.

For rotations about the line {a+t e:t in R}, write d=(d.e)e+d_perp. If d is not parallel to e then d_perp!=0 and its rotations give infinitely many distinct directions. Step 4 contradicts finite-dimensionality of E. This proves (i) at every fixed k>0.

For inversion R=-I, the orbit is {d,-d}. The two independent vectors w_d,w_{-d} obey T_{-I}w_d=w_{-d}. Their sum and difference are nonzero even and odd eigenfunctions, respectively. This proves (ii) without imposing simplicity on either parity sector.

Finally, if C annihilates E, (1) gives CAv=ACv=0 for every v in E. If Cp is nonzero somewhere in D_+, choose x_0 there and set lambda(f)=(Cf)(x_0). Then lambda(Av)=0 for all v in E and lambda(p)!=0, proving the separation claim. This is a test of the complete interior source; no far-field intensity has replaced it.

The method is a source-covariant adaptation of the classical finite-multiplicity/Schiffer mechanism. No worldwide novelty is claimed. Its exact first missing hypothesis for general nesting is the existence of nontrivial common symmetries with a sufficiently rich orbit or a deficient shell symmetry sector. Such symmetries cannot be inferred from CB. For trivial G, the criterion reduces to dim E>=1 and leaves the original source-nonmembership problem open.
