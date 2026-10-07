# Exact local exclusion in each fixed finite-dimensional analytic return family

AUTHOR_RESEARCH, C088 R4. RH_MODE=RETHLAS_ONLY. This is a scoped full-response static corollary of the all-N wall-jet obstruction. It is neither arbitrary-obstacle uniqueness nor a global continuation theorem. No independent fresh verification is claimed.

## 1. Exact selected statement

Use the original fixed k>0,d and the exact high-multiplicity auxiliary seed, constants A,B,a,b and I0 from FINITE_ORDER_RETURN_PROOF.md. Let Q be an open neighborhood of0 in a FIXED finite-dimensional real space R^M. For j=1,2 suppose

    r_j: Q -> C∞(S²;R)

is real analytic into C^m(S²) for every nonnegative integer m, with r_1(0)=a, r_2(0)=b. Assume these are common-domain maps on Q; every r_j(x) is a smooth real radial function. After shrinking Q, positivity and a positive radial gap hold, so

    D_j(x)={rho omega:0<=rho<r_j(x,omega)}

are distinct nested bounded smooth obstacles with connected exteriors. The graph family itself is unrestricted within these hypotheses; it need not have finite spherical-harmonic support.

For alpha,epsilon in C let the common incident field be alpha I0+epsilon p_d. There exists a neighborhood V of (0,1,0) in Q×C×C, treated as a real finite-dimensional space, such that the exact full complex far fields of D1(x),D2(x) agree for this common incidence at a point of V ONLY IF epsilon=0.

This is a local STATEMENT ABOUT ACTUAL STATIC PARAMETER POINTS. No path hypothesis is assumed in its conclusion. Its neighborhood depends on the chosen finite-dimensional analytic graph family; no uniform neighborhood over all such families or over the infinite-dimensional smooth shape space is asserted. The original pure plane point (alpha,epsilon)=(0,1) is generally far from this auxiliary base and is not excluded globally by this theorem.

## 2. Exact imported curve-selection theorem

The sole external geometric theorem used here is the following complete statement. Let Omega be open in R^n, let Z be semianalytic in Omega, and let x0 in Omega belong to the closure of Z. Then there are eta>0 and a curve c:[0,eta)->Omega, real analytic at0, with c(0)=x0 and c(t) in Z for every 0<t<eta. If x0 is not in Z, this curve is nonconstant. Real analytic at0 means its coordinates have convergent power series there, not merely that they are analytic for t>0.

Source: Jesus M. Ruiz, *Basic Properties of Real Analytic and Semianalytic Germs*, Publications de l'Institut de recherche mathematiques de Rennes, 1986, fascicule4, pp.29–51; paper_id `PSMIR_1986___4_29_0`; theorem_id `Curve Selection (7.2)`, printed pp.40–41; arXiv id not applicable. Primary URL: https://www.numdam.org/item/PSMIR_1986___4_29_0.pdf . The paper's definitions and complete printed proof of (7.2) were read from the locally extracted primary text. Its proof builds the coordinate germs in R{t}, which confirms the endpoint-analytic assertion. The supplied algebraic lemmas are part of this imported classical theorem, not claimed as newly reproved here.

In that source a semianalytic set is locally a finite union of sets defined by finitely many strict real-analytic inequalities and real-analytic equalities. This definition concerns FINITELY MANY real ambient coordinates. It does not supply curve selection in an arbitrary smooth shape space or in a general Banach space.

## 3. Real analyticity of the entire actual far response

Let H=L²(S²;C), regarded as a real Hilbert space. Write

    Delta(x,alpha,epsilon)
       =farfield(D2(x),alpha I0+epsilon p_d)
          -farfield(D1(x),alpha I0+epsilon p_d),

using the same fixed normalization for both obstacles. We show Delta is real analytic into H, with the ENTIRE angular response retained.

As in the all-N proof, choose a fixed containing sphere Sigma_R and extend the radial graphs by cutoff to diffeomorphisms of each fixed truncated reference exterior Omega_j^R, identical near Sigma_R. The map x to this extension is real analytic into each C^m: the extension is linear in the radial displacements, and determinants, matrix products and inverses are analytic in a small C^1 neighborhood of the identity. Set X_j={u in H¹(Omega_j^R): the trace on the inner reference wall is zero}, with X_j* its continuous antidual. The pulled-back Helmholtz variational operator, including the fixed EXACT outgoing DtN Lambda_R on the outer trace, therefore is real analytic in bounded-operator norm X_j->X_j*. Its inverse is real analytic near x=0 by its norm-convergent Neumann expansion around the invertible reference exterior operator. Reference invertibility uses actual outgoing Dirichlet uniqueness and the coercive-plus-compact argument, not any interior or shell spectral nonresonance. Thus the deliberately retained shell resonance does not invalidate this step.

The exterior total forcing is (partial_r-Lambda_R)(alpha I0+epsilon p_d), linear in alpha and epsilon. Its pulled-back solution is consequently jointly real analytic in (x,alpha,epsilon) into H¹ on the fixed truncated domain. Subtract the same entire incident field. Near Sigma_R the coordinate map is the identity. The scattered Dirichlet trace on Sigma_R is analytic in H^(1/2), and its normal trace is Lambda_R applied to it. The outgoing Green representation on that fixed sphere expresses the far field as the sum of its two traces paired with smooth angular kernels. This is a bounded linear map to C^m(S²), for every fixed m, and hence to H. Composing proves the claimed real analyticity of Delta.

This proof uses the actual full exterior solution maps. It does not claim access to additional measured incidences. The two scalar coefficients alpha,epsilon are parameters of a proposed physical return family, not additional data used to infer original uniqueness.

An independent primary comparison is Dalla Riva–Luzzini–Musolino, arXiv:2110.05393v2, Theorem4.5, whose full far-field analytic-map proof and geometric definitions were read. That theorem treats a bounded connected C^(1,beta) reference obstacle with connected exterior, injective C^(1,beta) boundary embeddings with injective differential, Im k>=0, and pulled-back C^(1,beta) Dirichlet data; it obtains a real-analytic map to C²(S²). The current reference balls satisfy that geometry. We give the exact fixed-DtN argument above, so no theorem about a different PDE or a nonresonant interior is silently imported.

## 4. One analytic scalar encodes the COMPLETE equality

Define the scalar

    J(x,alpha,epsilon)=||Delta(x,alpha,epsilon)||²_H.

On the underlying real Hilbert space, squared norm is a continuous quadratic polynomial. Hence J is real analytic in the finite real coordinates (x,Re alpha,Im alpha,Re epsilon,Im epsilon). Moreover J=0 if and only if Delta=0 as a full L² function. The actual far fields are smooth, so L² equality is equality for every observation direction. This is not replacement by finitely many observations, moments, multipoles or residual coordinates.

Suppose the theorem were false. There would be points approaching (0,1,0) with J=0 and epsilon!=0. In real coordinates the set

    Z={J=0, (Re epsilon)²+(Im epsilon)²>0}

is semianalytic, defined by one real-analytic equality and one strict real-analytic inequality. Translate the base point to0. The curve-selection theorem yields an analytic-at-zero arc

    t -> (x(t),alpha(t),epsilon(t)),

starting at (0,1,0), lying in Z for every small positive t. In particular the full actual far fields agree on that arc and epsilon(t) is not the zero analytic germ. Its convergent complex power series therefore has a first nonzero coefficient of some FINITE order N>=1: epsilon^(j)(0)=0 for j<N and epsilon^(N)(0)!=0. A real positive coefficient is unnecessary; the all-N theorem permits a nonzero complex coefficient.

Composition of the analytic parameter arc with x->r_j(x) is a C^N curve in every C^m, for each finite N. Thus it is a C^N curve in the C∞ topology required by the all-N physical proof. Positivity, strict radial separation, whole smooth walls and connected exteriors hold in the chosen neighborhood throughout the arc.

Every hypothesis of FINITE_ORDER_RETURN_PROOF.md is now satisfied: exact high-E auxiliary base, arbitrary real graph jets, scalar radial alpha, first finite nonzero plane order N, genuine outgoing scattered fields, and equality of the FULL far fields. That theorem gives a contradiction. Therefore the base point is not in the closure of Z, which is exactly existence of the asserted neighborhood V.

## 5. Scope, checks, and first open arrow

This closes a nonautomatic local static arrow: exact matching points with a nonzero original-plane coefficient cannot accumulate at the high-E auxiliary seed INSIDE any one fixed finite-dimensional analytic shape family. An analytic family with arbitrarily high but fixed smooth angular basis is permitted; finite angular support is never assumed in Section1. Every resonant l3 mode and every other low shell mode remains available.

The closure uses a full exact Hilbert norm and finite-dimensional real-analytic geometry. It does not infer a curve from an infinite-dimensional sequence, use only a finite-mode residual, claim a neighborhood uniform as family dimension grows, or eliminate far-away original-plane coincidences. The all-N theorem separately leaves C∞ flat activation paths open. This static theorem rules out such accumulating static points ONLY in the stated finite analytic family, since there an analytic arc would also exist regardless of how a particular smooth path was parametrized.

Neither theorem solves the original full problem. First open original arrow: extend an incidence-specific static restriction to arbitrary unchanged admissible smooth pairs, with no finite-dimensional-family or auxiliary-seed assumption, or construct an exact admissible original-plane counterpair.

Reproduction: read the all-N proof and its exact high-E algebra; verify the actual fixed-DtN analytic solution map; form the single full residual norm J; check the finite-dimensional semianalytic hypotheses against Ruiz(7.2); then apply the all-N contradiction. No numerical approximation or fresh verdict is used.

Terminal verdict: CHECKPOINT.
