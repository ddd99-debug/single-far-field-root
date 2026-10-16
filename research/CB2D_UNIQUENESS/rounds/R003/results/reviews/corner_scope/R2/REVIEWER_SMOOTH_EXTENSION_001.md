# R003/R2_corner reviewer-authored smooth-extension supplement

RH_MODE=RETHLAS_ONLY. Author of this supplement: reviewer R2, gpt-6-astra / ultra. **This is not independently approved by this audit.** It is a possible repair of the exact C-infinity real-extension justification in frozen M_CORNER_ORIENTATION_005, not a new scattering theorem.

## Lemma: local smooth extension from a product of half-neighborhoods

Let f be complex-valued on a local real coordinate product with normal coordinates t_1,t_2>=0 and tangential coordinates y. Suppose f and every mixed partial derivative have continuous one-sided extensions to that closed product. After shrinking the chart, there is a C-infinity function on a full real neighborhood that equals f on the original closed product and has its same boundary jets. No holomorphy outside the original domain is asserted.

## Proof

It is enough to extend across one normal coordinate t while retaining any remaining nonnegative normal coordinate among the parameters y, and then repeat. Work on a smaller compact parameter box inside the original tangential chart, so every prescribed finite collection of derivatives is bounded there. A cutoff in the tangential variables can be inserted outside an even smaller box if desired.

Set f_n(y)=partial_t^n f(y,0), which has continuous derivatives of every order in y, including the remaining one-sided normal coordinate. Choose a real C-infinity cutoff chi on the line, equal to one for |x|<=1 and zero for |x|>=2. For t<=0 put

    E_n(y,t)=chi(lambda_n t) f_n(y) t^n/n!,

where lambda_n>=1 will be chosen. For a fixed total derivative order r and n>r, the product rule gives, uniformly on the chosen parameter box,

    sup |partial_y^alpha partial_t^j E_n|
        <= C_{n,r} lambda_n^(r-n),   |alpha|+j<=r.

Indeed, a term differentiating the cutoff k times contains lambda_n^k, a remaining power of t of degree n-j+k, and a derivative of f_n. On the support, |t|<=2/lambda_n, so its lambda power is j-n<=r-n. All combinatorial constants and the finitely many derivatives of chi and f_n are absorbed in C_{n,r}.

For n>=1 choose lambda_n large enough that every such bound is <=2^(-n) simultaneously for all integers 0<=r<=floor(n/2). The finitely many n with floor(n/2)=0 are harmless, and lambda_0 may be arbitrary. Such a choice is possible because r-n<0 for n>=1 in this range.

Now define on t<=0

    E(y,t)=sum_(n>=0) E_n(y,t).

For every fixed r the tail with n>=2r+1 converges uniformly with all derivatives of total order at most r. The remaining terms are finite in number. Thus E has continuous derivatives of every order up to t=0 and up to any remaining parameter boundary. At t=0, each fixed chi(lambda_n t) equals one in a neighborhood of zero. Consequently

    partial_t^m E(y,0)=f_m(y)

for every m, with the same identity after any parameter derivative. Termwise evaluation is justified by the derivative convergence just proved; only the term n=m contributes.

Define the extended function to equal E for t<0 and the original f for t>=0. All derivatives from the two sides match. Induction on derivative order, using the ordinary one-dimensional difference quotient in t at the joining hyperplane, shows that the glued function is C-infinity. It still has continuous derivatives to any remaining one-sided parameter boundary.

Apply this construction first to t_1 and then to t_2, treating the already extended t_1 as a parameter in the second step and shrinking compact charts if necessary. The second extension leaves all t_2>=0 values unchanged. The resulting full-neighborhood function equals the original f wherever t_1,t_2>=0 and retains every original jet. This proves the lemma.

## Application to the frozen corner argument

Flatten the two original smooth walls in real tubular coordinates. Apply the lemma to the actual F and pull back the resulting real extension to the original z,w coordinates. Its boundary jets are the actual jets; therefore F_conjugate(z)=F_conjugate(w)=0 at the corner and its real w-Jacobian is multiplication by the nonzero F_w. The C-infinity real implicit-function theorem gives one fixed C-infinity graph w=phi(z,conjugate(z)) on a full real neighborhood.

Where both exterior inequalities hold, this extension equals the original holomorphic F. There the implicit graph is holomorphic, and none of its values outside the actual product is used as a physical field. The signed-distance function a(s,t)=delta_*(phi(gamma(s)+t nu(s))) is now C-infinity on a full real chart. At a good tangent corner a_t=-lambda!=0, so its zero set is t=h(s) with one fixed C-infinity h. This supplies the exact smoothness requested in the frozen statement; all orientation, accessibility and branch-retention arguments remain the original ones.

## Scope and first open implication

The proof is reviewer-authored and requires separate scrutiny before it can repair the author-side dependency boundary. A single finite-r reflection formula by itself does not supply this C-infinity extension. The supplement changes no source, phase, sheet, incident field, or resonance and asserts no N2/X2 exclusion.

First open implication for this supplement: independent validation of the displayed smooth-extension construction and its applicability to the already reconstructed one-sided source jets.

No external theorem beyond smooth cutoffs, the product rule, uniform derivative convergence, and the local smooth implicit-function theorem is used. No numerical computation is involved.
