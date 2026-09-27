# B2 independent physical review: first frozen version

Review status: scoped classification reconstructed; one explicit matching-hypothesis repair required in statement item 4 and its proof. No original inverse uniqueness result is inferred.

## Bound inputs and independence

Statement SHA256: f38b870cd53975b9e539252255878c536111ef88b512091e40c4d08e4e7e35a3.

Proof SHA256: 858f2a911228b23c28c285d98fe19bd04356e6dc8eadc8ebb9122e645fce66ad.

B2_INPUT_BINDING.json records nine input hashes and the primary-source text hash. B2_FROZEN_INPUT/ preserves the exact first frozen inputs. I read the full STATEMENT.md, PROOF.md, HOSTILE_TESTS_AND_RETURN.md, RESULT.md, computational source and logs, and the complete relevant Colton–Kress definitions and proofs. I had not authored B2. My prior independent source/density tests and A2 review are part of my actual exposure; this is HISTORY_AWARE NEW_CONTEXT, not pristine blind work.

## 1. Boundary identities and first-order equations

The sign correction from the rejected initial note is correct: for P=grad-ikd,

    curl(Pu)=ik d cross Pu,
    div(Pu)=-ik d dot Pu

when (Delta+k^2)u=0. Indeed curl(du)=grad u cross d; the second identity follows by expanding div(Pu) and using d dot d=1.

For F with full boundary trace nu q, signed-distance extension gives

    div F=nu dot partial_nu F+Hq,
    curl F=nu cross (partial_nu F-grad_Gamma q).

The second formula follows without any unrecorded curvature term by splitting F=q_ext nu+E, with q_ext constant in the normal coordinate and E zero on the boundary. The only derivatives of E remaining there are normal derivatives. For u/p=v constant on a complete boundary piece, the drift equation is Delta v+2ik d dot grad v=0. Its normal second derivative is -H partial_nu v-2ik(d dot nu)partial_nu v; differentiating q=p partial_nu v tangentially yields precisely

    partial_nu F=grad_Gamma q-Hnu q-ikd q.

Thus every prescribed component-level scalar solution maps into the stated kernel. Conversely the same identities make both R=curl F-ikd cross F and s=div F+ikd dot F have zero complete boundary trace. They are outgoing Helmholtz fields, so uniqueness gives both first-order equations everywhere in the true connected exterior. Derivatives preserve outgoingness by the fixed-sphere Green representation; no total plane-wave field is improperly declared outgoing.

## 2. The topology step survives hostile testing

The zero extension alpha=1_G p^(-1)F is locally bounded. Its curl is zero in each open piece, and the sole interface curl term is

    nu cross (p^(-1)F) delta_Gamma=0.

This is a global distributional assertion on R^3, not an assumption that the exterior itself is simply connected. It eliminates the potential exterior period obstruction by constructing a field on the simply connected whole space with the tangential jump exactly zero.

The mollified homotopy argument is sufficient. Mollification commutes with curl, and the radial homotopy of a smooth curl-free field has that field as its gradient. Normalizing by the mean over a fixed unit ball controls additive constants on every larger ball: bounded gradients control all differences from the unit ball. Local compactness, or directly Arzela–Ascoli, gives a locally Lipschitz primitive v with grad v=alpha. On each connected material component v=b_j, and continuity makes the exterior trace on every one of that component's boundary pieces equal to the same b_j. No boundary-connectedness assumption is introduced.

The finite-component assertion is valid under the complete one-sided compact smooth-wall hypothesis. A finite cover by connected boundary graph charts meets only finitely many boundary components; each bounded material component meets the boundary and each sufficiently small one-sided graph collar belongs to one material component. An infinite component accumulation would violate that local graph property.

## 3. Scalar return and all wall sources

The field u=pv is continuous and locally Lipschitz globally, homogeneous Helmholtz in each actual open piece, and has normal derivative jump q. Hence

    (Delta+k^2)u=q delta_Gamma

with no double-layer term and with the same positive outward-from-solid sign as the independent source audit. The source is retained, not set to zero.

The definition w=-Phi_k*(q delta_Gamma) has the correct sign because (Delta+k^2)Phi_k=-delta. Then h=u-w is a globally homogeneous distributional solution and therefore smooth/analytic. P h is entire homogeneous Helmholtz and outgoing near infinity, since it is F-Pw there. Entire outgoing uniqueness makes P h=0; the primitive of h/p is consequently one global constant C. Thus u=Cp+w and w=(b_j-C)p throughout material component j, as well as on its wall.

This argument needs neither a nonresonant single-layer boundary operator nor a simply connected exterior. The resonant-density alias from my preliminary sphere test cannot survive B_d q=0: the full vector Dirichlet/Cauchy system fixes the source load. The scalar potential is not an arbitrary density representation being mislabeled as physical flux.

Setting lambda_j=b_j-C gives surjectivity. If q_lambda=0, the outgoing vector Pw_lambda has zero complete trace, hence is zero; w_lambda=cp on connected G, and outgoing O(1/r) decay forces c=0. Nonvanishing p then forces every lambda_j=0. This proves injectivity and the complex dimension m.

The only additive primitive gauge shifts b_j and C together. It leaves every lambda_j unchanged. Physical original scattering requires lambda_j=-1 for every component. Under the physical zero-solid extension all b_j=0 and the entire residual is exactly p, so C=1. The proof does not leave a free incoming coefficient after normalization.

## 4. Pressure identity for unequal component levels

For V_a=a dot Pw, the outgoing conjugated Green identity has outer limit

    2ik integral_(S^2) conjugate(A_lambda) V_a^infinity,

where V_a^infinity=ik[a dot(theta-d)]A_lambda. The complete boundary integrand reduces to -nu_a|q|^2 plus

    conjugate(lambda_j) conjugate(p)
      [a_T dot grad_Gamma q-Hnu_a q-ik(a_d-nu_a d dot nu)q].

On each complete closed material boundary, surface integration by parts uses div_Gamma a_T=-Hnu_a and grad_Gamma conjugate(p)=-ik conjugate(p)d_T. The bracket integrates to zero with the constant factor conjugate(lambda_j). This yields the stated vector law with factor 2k^2 and the stated sign. Nonzero lambda gives nonzero outgoing w and therefore a nonzero far field on an open spherical patch. Its d projection is strictly negative because 1-theta dot d vanishes only at one point.

Every material component and boundary piece is included. The law therefore does hold for unequal lambda_j, and it cannot select the all-minus-one physical vector. This is a correct limitation of the pressure mechanism, not an illumination substitution: the auxiliary total field p+w still has the exact original incoming plane.

## 5. Required correction in the first statement

Item 4 first establishes an equivalence between transformed exterior equality and scalar exterior equality for two arbitrary physical obstacles. Its following sentence asserts that the zero extensions are equal on the unbounded common exterior and their difference is compact, without explicitly assuming either equivalent equality condition. Physical normalization alone does not give these conclusions. The same omission appears at the compactness inference in proof section 6: V_j=1+O(1/r) implies only decay of their difference.

The intended conditional claim is correct and should be stated explicitly: assume the equivalent matching exterior conditions, then V_1=V_2 on E; outside a sufficiently large containing ball every point belongs to E, so Z vanishes there and is compactly supported. The gradient and source identities themselves hold for arbitrary normalized obstacles; the equality and compactness require the matching assumption.

There is an exact countertest to an unconditional reading. Let D be any nonempty sound-soft ball and a nonzero translation vector. Uniqueness gives

    U_(D+a)(x)=exp(ik a dot d)U_D(x-a),
    f_(D+a)(theta)=exp(ik a dot(d-theta))f_D(theta).

The nonzero f_D is nonzero on an open spherical patch. For a nonzero a the phase factor cannot equal one on an open spherical patch: differentiating its constant value there would make a parallel to every theta in that patch. Thus these two admissible normalized physical fields have different far fields and their zero-extension difference is not compact. This is an unmatched physical pair testing the omitted condition, not a same-data counterexample.

The proof sentence “In its own exterior it is p^-1 F_j” should also explicitly name grad V_j as the subject. The displayed statement formula is already correct; this is a referent clarification.

## 6. Two-ball hostile test and interior-level extraction

The geometry consists of radius-1/k balls whose centers are 4/k apart, hence is an actual smooth two-component obstacle with connected exterior. The complete smooth Dirichlet data -p and 0 admit the exact outgoing solution by the stated direct theorem. It is nonzero. F=Pw is normal on both walls because w/p has constant levels -1 and 0. The kernel equation and pressure sign therefore hold, while U=p+w is zero only on the first wall and equals the nowhere-zero p on the second.

This is an exact auxiliary boundary-return field on an actual admissible geometry. It is not the physical response of the union. The text expressly does not identify it with the first-ball response after dropping the second sphere. In particular, its normal derivative cannot vanish identically on any open patch of the second sphere: both zero Cauchy data there would continue w=0 into the connected exterior, contradicting the first-wall datum. Thus merely deleting its chosen zero extension would delete a real wall source.

The general claim that a nonzero zero-extension source rules out every possible alternate interior continuation would require more work; B2 does not need that claim. Its warning is correctly scoped to an unsupplied continuation. The particular radius 1/k is also below the first Dirichlet eigenvalue threshold, so the example is not relying on a resonant hidden sphere mode.

The compact radial source in hostile test B has the correct normalization: the interior derivative of sin(kr)/(kr) at R=pi/k is -1/R, hence the source is +(1/R)delta_sphere. It is auxiliary and not asserted to be a difference of two physical obstacle fields.

The exact level extraction in test D follows from the global scalar return, not merely its boundary trace: -S_k q=lambda_j p throughout D_j. Thus -p(x_j)^(-1)S_k q(x_j) is independent of the chosen interior point and equals lambda_j. This evaluates a declared mathematical potential inside material, not the unknown physical total field through its solid. Requiring every level to be -1 correctly restores the missing wall condition.

## 7. Sources and computational evidence

I read Colton–Kress, *Inverse Scattering*, preprint 2009-16, geometry paragraph and the complete proofs surrounding Theorems 2.1, 2.4, 2.5 and Lemma 2.2. The source permits finitely many obstacles. Its combined potential has the stated jump signs -u_-=phi and -partial_nu u_-=i phi; the imaginary interior identity proves injectivity without interior nonresonance. The proof applies on every material component. The smooth traces needed here avoid the continuous-data boundary-regularity caveat explicitly noted in the source's uniqueness proof; ordinary smooth Dirichlet regularity is enough.

An independent targeted native kernel search was executed and preserved in B2_SEARCH_NATIVE.json. Its returned results were off-target and were not imported.

The B2 exact_checks.py and archived outputs were read. They concern a parked duplicate finite Bessel-polynomial preflight and are expressly not evidence for this PDE classification. I did not rerun that unrelated script; it writes beside itself, so running the author copy would also modify the author workspace. The current theorem and the two-ball test are analytical. No numerical residual, formal build, proof-service call or author consensus is used as acceptance.

## 8. Terminal strength and next gate

After making the explicit matching condition, the scoped kernel classification, physical level selection, pressure extension and conditional pair source identities are supported by the reconstruction above. They return the vector formulation to the original scalar matching problem and do not strengthen the available measurement.

The first open terminal implication is: the same outgoing scalar germ with actual level -p on every complete wall of both original obstacles, retaining both hidden-fluid continuations, forces the solids to coincide. No such implication is proved here. Its absence is distinct from the actual statement-scope omission in section 5 of this review.

The author has announced a V2 correction. This first-version report remains preserved; exact revised bytes require a separate bound delta review. No author file was edited by this reviewer and no substantive new theorem repair was authored here.
