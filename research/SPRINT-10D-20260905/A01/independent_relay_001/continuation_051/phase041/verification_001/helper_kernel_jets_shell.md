# Independent audit of the kernel, source jets, and nested shell

Run: `20260917T214214Z_25017aebc1fc`  
Role: independent mathematical helper `audit_kernel_jets_shell`  
RH_MODE: `AUDIT_RH`  
History visibility: the supplied statement and proof, supplied verification contract, and required sequential-verification skill. No prior mathematical reports were read.  
Model requirement: `gpt-6-astra`, reasoning effort `ultra`.

## Scope and assessment

This note audits proof sections 2–4 in textual order against claims A–C. Section 1 and Appendix F are dependencies to be independently adjudicated by the parent verifier; they are not certified by this helper note. On those stated foundations, I found no mathematical error or unresolved proof gap in sections 2–4. In particular, the signs, normalization constants, source-direction quantifiers, exact projection, and shell dimension bound survive independent derivation.

The assessment is restricted to A–C. It neither proves nor refutes the original obstacle-uniqueness target. The first unproved arrow in that original-target route remains the proposed passage from equality of one incident column to all-source Green-function equality. This is not an unproved arrow in the scoped A–C theorem, which expressly diagnoses rather than uses that passage.

## Hypotheses and dependencies

The arguments use real `k > 0`, the coefficient-one incident wave, bounded smooth one-sided obstacles with connected full exteriors, and a nonempty admissible ball of radius `1/k` for A. B uses only the unbounded common exterior; it does not continue into inaccessible bounded common components. C additionally uses compact containment of the closure of A in O and a nonempty shell. It does not require the shell to be connected or its eigenvalue to be simple.

Conditional foundations are: the actual exterior Dirichlet inverse with smooth boundary data; local and boundary regularity; reciprocity and separate outgoingness of the actual Green function; differentiability and analyticity in the incident direction; full-sphere outgoing expansions and Rellich; and unique continuation on a connected exterior. All are explicitly assigned proofs in section 1/Appendix F. No historical uniqueness verdict or cited Ramm theorem is needed for the calculations audited here.

## Section 2: physical source expansion and missing angular jets

1. The expansion of the actual boundary source has leading factor `exp(ikr)/(4*pi*r)` times `exp(-ik*omega.z)`. Thus the incident direction in the leading total field is `-omega`, not `omega`. Applying the fixed boundary inverse and adding the free field gives the stated coefficient `U_D(x,-omega)`. The same operation preserves finite-order angular expansions and compact x derivative norms, provided the stated inverse and local regularity foundations hold.

2. Writing an outgoing source field as `exp(ikr) sum_n r^(-n-1) a_n(omega)`, direct differentiation gives, for each term,

   ```text
   (Delta+k^2)[exp(ikr) r^(-n-1) a_n]
     = exp(ikr) {
         -2ik n r^(-n-2) a_n
         + r^(-n-3) [Delta_S+n(n+1)] a_n
       }.
   ```

   Equating the coefficient of `r^(-n-3)` yields exactly

   ```text
   2ik(n+1) a_(n+1) = [Delta_S+n(n+1)] a_n.
   ```

   In particular, the first correction has sign `+Delta_S/(2ik)`. The existence of the physical expansion, rather than a formal ansatz alone, justifies comparing its coefficients. The antipodal map commutes with `Delta_S`, so using `V(x,-omega)` introduces no additional sign in this radial correction.

3. For `s=1/tau` and `y=-tau*d+eta`, the exact identities are

   ```text
   rho = tau sqrt(1+s^2 |eta|^2),
   alpha = -y/rho = (d-s*eta)/sqrt(1+s^2 |eta|^2),
   rho^(-1) = s (1+s^2 |eta|^2)^(-1/2).
   ```

   They give the claimed first coefficient

   ```text
   C_1(x,eta) = Delta_S V(x,d)/(2ik) - eta.grad_S V(x,d).
   ```

   There is no order-`s` correction from the factor relating `rho` and `tau`.

4. Let `P_m(Delta_S)` denote the actual normalized radial coefficient operator. Its contribution is

   ```text
   s^m (1+s^2 |eta|^2)^(-m/2) g_m(-s*eta),
   g_m(v) = [P_m(Delta_S)V](x,(d+v)/sqrt(1+|v|^2)).
   ```

   A term from radial Taylor degree `2j` and chart Taylor degree `p` has `s` degree `m+2j+p` and transverse degree `2j+p`. Hence its contribution at order `n` is homogeneous of degree `n-m` in `eta`. Only `m=0` can have degree `n`, and there its coefficient is exactly `(-1)^n D^n f_x(0)[eta,...,eta]/n!`.

5. Polynomial polarization recovers the full symmetric nth differential from its diagonal values. Thus vanishing of the coefficients as identities in `eta`, for each relevant `x`, gives every incident chart derivative. Conversely, vanishing of all angular derivatives annihilates every finite differential operator `P_m` and every chart Taylor coefficient. This is an equivalence even though individual lower-degree terms of `C_n` can involve derivatives of order greater than `n`.

6. Real analyticity on the connected incident sphere then gives `V(x,alpha)=0` for every `alpha`. The leading source far field of `H(x,.)` vanishes on the entire source sphere. Full-sphere Rellich followed by continuation on E gives `H(x,.)=0`. Applied for all x, this proves `H=0` on `E x E`. As the proof intends, the antecedent here is vanishing of the coefficient functions of x, not a condition imposed at only one isolated x. If imposed at just one x, the same argument concludes only that corresponding row `H(x,.)=0`.

7. Equal original fixed-incidence far fields give an outgoing difference with zero complete observation far field. Rellich and continuation legitimately give `V(.,d)=0`. The calculation does not identify an incident angular derivative with a spatial derivative of that known-zero field. Parallel offsets retain the same limiting source direction. No higher incident jet is silently obtained.

## Section 3: actual ball kernel and full source-sphere mass

1. The free addition coefficient `ik` has the correct sign: the radial jump is

   ```text
   ik*k [j_l(ks) h_l'(ks) - j_l'(ks) h_l(ks)] = -1/s^2.
   ```

   Therefore cancelling its complete boundary trace gives precisely the coefficient `-ik*j_l(ka)/h_l(ka)` in the scattered ball kernel.

2. The large-l estimates give a radial product bounded on compact radial intervals by a constant times

   ```text
   (2l+1)^(-1) (a^2/(r*s))^l.
   ```

   Cauchy–Schwarz and the addition theorem bound the sum of the absolute values of the angular products by `(2l+1)/(4*pi)`. The resulting geometric bound in the proof is therefore correct without a missing exponential loss. Fixed derivatives cost polynomial factors in l and remain summable. At `r=a`, the ratio is `a/s<1`, so the full boundary datum is also reached. On any larger sphere, the resulting trace is smooth and its outgoing harmonic extension is the one supplied by Appendix F; this connects the locally convergent series to the actual outgoing field without inferring outgoingness from individual summands alone.

3. Ball invariance gives `Gamma(Rx,Ry)=Gamma(x,y)`, hence `Gamma(Rx,y)=Gamma(x,Ry)`. Together with reciprocity this makes K symmetric. It also proves that K really is the difference of the scattered fields from sources y and Ry for this one fixed ball. Removing the free singularity before this operation avoids either a diagonal or reflected-diagonal pole.

4. Projection onto `Y_1(omega)=sqrt(3/(4*pi))*omega_1` kills every other harmonic by orthogonality and doubles this odd mode. This gives exactly (3.2). Substituting

   ```text
   h_1(k*rho) = -exp(ik*rho) (k*rho+i)/(k^2*rho^2),
   Y_1(yhat) = sqrt(3/(4*pi))*eta_1/rho
   ```

   and multiplying by `rho^2 exp(-ik*rho)` gives exactly (3.3), including the positive factor `2i` and the factor `1+i/(k*rho)`. Since `j_1(1)=sin(1)-cos(1)>0` and the real-positive radial `h_1` does not vanish, the projection is nonzero when `eta_1` is nonzero. This certifies a nonzero complete kernel using an exact orthogonal projection; it is not a mode truncation.

5. At incident direction d, the plane wave and ball are invariant under R. Uniqueness gives reflection invariance of the actual total field, and subtraction of the invariant incident plane gives the same invariance for the scattered field. Thus the whole leading source far-field coefficient of K vanishes at `omega=-d`. Smoothness in omega and the fact that `omega+d=O(tau^-1)` on bounded offsets give the stated `O(tau^-2)` estimate. The same identity holds as a smooth function of x, so all fixed compact x derivatives obey that estimate.

6. For fixed x, taking the normalized degree-one projection of the complete source far field gives

   ```text
   2i [j_1(1)/h_1(1)] h_1(k|x|) Y_1(xhat).
   ```

   It is nonzero whenever `x_1` is nonzero. The uniform source expansion `K(x,r*omega)=exp(ikr)A_x(omega)/r+O(r^-2)` then gives

   ```text
   lim_(r->infinity) integral_(|y|=r) |K(x,y)|^2 dS
       = integral_(S^2) |A_x(omega)|^2 domega > 0.
   ```

   The limiting integral is over the whole source sphere, so decay on any fixed bounded-offset family does not contradict it. A supplies the advertised actual-operator countertest and no two-obstacle counterpair.

## Section 4: complete nested shell and dimension obstruction

1. Compact separation of the smooth boundaries gives a bounded smooth shell with complete inner and outer boundary components. The shell may be disconnected. Extension by zero from `H_0^1(Omega)` into a containing cube, followed by Fourier tail control, gives compactness in `L^2`. For an `L^2`-normalized shell eigenfunction the energy identity gives `||grad v||_2^2=k^2`. An infinite orthonormal family would therefore have a convergent `L^2` subsequence, a contradiction. The complex eigenspace dimension m is finite.

2. The incidents `q_nu` are derivatives of genuine entire Helmholtz waves. The fixed scattering inverse commutes with these parameter derivatives, including their far fields. Although the resulting incidents may have polynomial growth, their scattered fields are well defined by smooth boundary data and remain outgoing. The incident terms cancel in each A-minus-O difference.

3. Vanishing far-field differences for all observation directions yield equality of the differentiated total solutions throughout the connected exterior of O. Since `closure(A)` has positive distance from `boundary(O)`, the A-field is smooth across that entire outer boundary. Equality with the zero Dirichlet O-field therefore gives zero A-field trace on all of `boundary(O)`. Construction gives zero trace on all of `boundary(A)`. The restriction belongs to `H_0^1(Omega)` and satisfies its weak Helmholtz eigenvalue equation.

4. For an incident q in the finite span, zero restriction to the nonempty open shell implies zero total field throughout connected `E_A` by unique continuation. Consequently the entire incident q equals the negative outgoing scattered field outside a sphere. The full-ball imaginary Green identity is zero for this entire solution; the positive outgoing spherical flux then forces every outgoing coefficient to vanish. Analyticity gives `q=0` globally. This proves injectivity without needing any topological simplification of the shell.

5. After factoring out `exp(ik*d.x)`, the polynomial for `q_nu` has total degree at most `|nu|`. Its highest homogeneous part is exactly

   ```text
   (ik)^|nu| x_1^nu_1 x_2^nu_2.
   ```

   To attain total degree `|nu|`, all differentiations of the exponential must use first derivatives of the direction chart; higher chart derivatives yield fewer linear x factors. Distinct multiindices of a fixed total order give distinct transverse monomials. Descending from the highest degree in any finite linear combination proves independence. There are `(N+1)(N+2)/2` such multiindices.

6. The injective image of these independent incidents lies in an m-dimensional complex shell eigenspace, proving the asserted bound. Infinite jet equality cannot hold for a strictly nested pair. A single-column equality is not excluded when m is positive, and the argument makes no claim for arbitrary nonnested pair topology.

## Findings, limitations, and reproducibility

No critical error or gap was found in the audited sections conditional on the explicit foundational dependencies. No computational evidence is needed or used to carry these conclusions. The radial differentiation, exact `l=1` substitution, degree counting in the transverse chart, and highest-degree polynomial argument above reproduce all potentially sign-sensitive or dimension-sensitive steps by hand.

This helper did not validate the primary-paper attributions in section 5 or the claims about execution of Appendix Q. It did not edit project control files, frozen sources, branches, or the final verification output. Detailed conditional statement checks were appended to this run's `statement_checks` memory channel; this note is input to the independent root synthesis, not a promotion of the original target.
