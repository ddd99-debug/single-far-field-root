Let k>0 and d in S^2 be fixed, and put p(x)=exp(ik d.x). Let D_- and D_+ be nonempty bounded open subsets of R^3 with complete smooth embedded one-sided boundaries Gamma_- and Gamma_+. Assume their materials, entire boundaries, and own exteriors are connected, and closure(D_-) is compactly contained in D_+. Set Omega=D_+\closure(D_-) and
E={v in H_0^1(Omega;C):(Delta+k^2)v=0}.
This is the complete complex Dirichlet eigenspace, including every multiplicity. The material-outward normals are denoted nu_±. Define
A v(x)=integral_{Gamma_+} exp(ik|x-y|)/(4pi|x-y|) partial_{nu_+}v(y) dS_y, x in D_+,
where the derivative is taken from Omega in the same material-outward direction.

Let a in R^3 and let G be a subgroup of O(3) such that every map x -> a+R(x-a), R in G, preserves each of D_- and D_+. Its action on functions is
(T_R f)(x)=f(a+R^{-1}(x-a)).
Let O_d={Rd:R in G}, and let C^(O_d) be the vector space with basis {epsilon_e:e in O_d}, each vector having finite support, on which G acts by R epsilon_e=epsilon_{Re}.

If there exists v in E with A v=p throughout D_+, then there is an injective G-equivariant linear map C^(O_d)->E. Therefore |O_d|<=dim_C E, and in particular an infinite orbit O_d is impossible. If G is finite and H={R in G:Rd=d}, then the permutation representation on G/H must occur as a subrepresentation of E. Equivalently, for every irreducible complex representation V of G, its multiplicity in E must be at least dim V^H, where V^H is the H-fixed subspace.

Consequently, if any of these necessary representation conditions fails, the complete far fields for the sound-soft obstacles D_- and D_+ cannot agree for the single fixed unit plane wave p (using s(r theta)=exp(ikr)F(theta)/(4pi r)+O(r^-2)).

Two explicit consequences are:
(i) if both obstacles are invariant under all rotations about the same line {a+t e:t in R} and d is not parallel to its unit direction e, their far fields for p differ for every k>0, with no shell nonresonance or multiplicity assumption;
(ii) if both are invariant under inversion x->2a-x and at k^2 the full shell eigenspace has zero even subspace or zero odd subspace, their far fields for p differ. Equal far fields would require nonzero even and nonzero odd shell eigenfunctions at the same k^2, even when the eigenvalue has arbitrary multiplicity within one parity.

There is also a direct phase-sensitive separation test: if a finite sum C=sum_{j=1}^m c_j T_{R_j}, with m>=1, R_j in G and c_j in C, annihilates all of E but does not annihilate p|D_+, then A v=p is impossible. For any x_0 in D_+ with (Cp)(x_0)!=0, the functional lambda(f)=(Cf)(x_0) annihilates A(E) and separates the actual source p.

The common symmetry and representation hypotheses are additional restrictions, not consequences of the general connected-boundary assumptions. The conclusion gives no exclusion for arbitrary nonsymmetric nested pairs or for an axial incidence with a one-point rotational orbit.
