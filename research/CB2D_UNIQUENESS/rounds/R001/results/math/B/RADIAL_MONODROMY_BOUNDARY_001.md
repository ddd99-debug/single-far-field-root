# B: a universal planar obstruction to the 3D radial product domain

RH_MODE=RETHLAS_ONLY. Scoped author candidate. This is a continuation-method boundary, not a counterexample to inverse uniqueness.

## Statement and hypotheses

Let D be any nonempty bounded smooth sound-soft obstacle in the original planar class, with connected physical exterior, and let U=p+s be its actual field for the original fixed unit-amplitude p(x)=exp(ikd·x), k>0. Fix any center c∈R². For any R₀>0 and any angular annulus A_ρ={ρ^{-1}<|ζ|<ρ}, ρ>1, there is no single-valued holomorphic function H on

    {|r|>R₀} × A_ρ

which agrees, for every sufficiently large positive real r and every ζ=e^{iθ}, with

    U(c+r(cosθ,sinθ)).

Consequently no continuation on (C\K)×A_ρ with K compact can have this agreement. This includes a punctured radial plane and a compact radial segment cut. The statement concerns the actual *total* field and does not use a second incident field.

## Dependencies and exact special-function identity

The actual outgoing radial Fourier coefficients outside an enclosing physical circle satisfy

    s_n(r)=a_n H_{|n|}^{(1)}(kr),       n∈Z, r>R,

with all n retained. This follows by integrating the polar Helmholtz equation against e^{-inθ}, solving the resulting Bessel ODE, and excluding the incoming H^{(2)} solution by the stipulated radiation condition. No assertion about complex convergence of the entire angular series is required: the argument below treats each Fourier coefficient separately.

For each integer n≥0, continuation once counterclockwise around zero gives

    J_n(ze^{2πi})=J_n(z),
    Y_n(ze^{2πi})=Y_n(z)+4iJ_n(z),
    H_n^{(1)}(ze^{2πi})=H_n^{(1)}(z)-4J_n(z).       (M1)

Exact source: NIST DLMF §10.11, equations 10.11.1 and 10.11.6, together with H^{(1)}=J+iY. URL https://dlmf.nist.gov/10.11.E6 ; paper_id=NIST-DLMF-Ch10; theorem_id=10.11.1,10.11.6; arXiv_id=not applicable. The formula refers to analytic continuation, not to evaluating a principal branch at two numerically equal complex arguments.

Proof of the needed identity from the standard defining formulas: for nonintegral ν,

    Y_ν(z)=[cos(πν)J_ν(z)-J_{-ν}(z)]/sin(πν),
    J_ν(ze^{2πi})=e^{2πiν}J_ν(z).

Substitution gives

    Y_ν(ze^{2πi})=e^{-2πiν}Y_ν(z)
                    +2i sin(2πν)cot(πν)J_ν(z).

Taking ν→n yields (M1), since sin(2πν)cot(πν)→2. The first identity also follows from the entire integer-order power series. DLMF §10.8.1 independently displays the logarithmic term (2/π)log(z/2)J_n(z), with all remaining terms single-valued; a 2π increment of argument gives the same 4iJ_n jump. Definitions and their exact assumptions have been checked in the primary source, and raw retrieval is saved beside this file.

## Proof of the obstruction

Assume H exists. Its Laurent coefficient in the independent angular variable,

    h_n(r)=(1/(2πi))∮_{|ζ|=1} H(r,ζ) ζ^{-n-1}dζ,

is a single-valued holomorphic function of r on |r|>R₀. Holomorphy follows from local uniformity on the fixed compact ζ contour. Define the entire radial incident coefficient

    P_n(r)=(1/(2π))∫₀^{2π} exp(ikd·[c+r(cosθ,sinθ)]) e^{-inθ}dθ.

For real r>R, with R sufficiently large to contain the original obstacle and exceed R₀,

    h_n(r)-P_n(r)=a_n H_{|n|}^{(1)}(kr).                 (M2)

The left-hand side is single-valued on the entire annulus |r|>R₀. Identity on a positive real interval identifies its holomorphic germ with the outgoing Hankel germ in (M2). Continuing that germ around a sufficiently large counterclockwise circle remains within |r|>R₀. By (M1), its change on returning is

    -4a_n J_{|n|}(kr).

Single-valuedness forces this holomorphic germ to be zero. The integer-order J function is not identically zero, so a_n=0. This holds for every n. Fourier completeness gives s=0 on every sufficiently large real circle and throughout the far exterior; interior continuation on connected G_D gives s=0 in all of G_D. The whole sound-soft trace would then require p=0 on Γ_D, impossible because |p|=1 at every real point. Contradiction.

This uses no actual field inside D, no analytic-boundary assumption, no modal truncation and no smallness or nonresonance condition. It applies even to a disk and even when the radial center is chosen inside the obstacle.

## Two independent variables and reflection

In complexified Cartesian coordinates Z=x₁+ix₂ and W=x₁−ix₂, the pullback is

    Z=c₁+ic₂+rζ,    W=c₁−ic₂+rζ^{-1}.

The variables r and ζ here are independent complex variables. On the physical slice r>0 and |ζ|=1 one has W=overline(Z). The argument never treats the physical U(Z,overline(Z)) as a holomorphic function of Z alone.

For the full reflected physical phase, H^{(2)} has the opposite monodromy, H_n^{(2)}(ze^{2πi})=H_n^{(2)}(z)+4J_n(z). Thus reflection does not remove the monodromy of each actual continuation. Forming a product of selected amplitudes cannot supply a single-valued field that has already been shown not to exist.

## Scope and first unsupported implication

C138/C139's abstract compact complex-curve lemma is dimension-independent as an assertion about a closed analytic curve with the printed bounds. Its application to the 3D sphere uses a single-valued holomorphic field on a punctured radial product. That field-domain hypothesis fails for the planar physical field already on a complex outer radial annulus. C142's 3D compact-segment product likewise cannot be transferred unchanged.

A logarithmic radial cover or a cut extending to infinity may support legal continuations. The present theorem does not exclude them. On the logarithmic cover, a sequence can escape through infinitely many deck sheets while its projected |r| remains bounded; the compactness in the old disk-comparison proof is therefore not supplied by a bound on |r| alone. On an unbounded cut domain, additional cut ends remain and require new boundary estimates. These are missing hypotheses, not assertions that every possible replacement method fails.

The first unsupported arrow is: a legal planar continuation domain with all sheet/cut endpoints controlled supplies the global closed common-zero curve and growth estimates needed for a rigidity argument. No such arrow is proved here, and inverse uniqueness is not decided.

## Reproduction

Check each real Fourier coefficient by the radial ODE and radiation, compute the integer Hankel monodromy from the two defining formulas above, and apply the fixed-contour identity theorem. A finite number of Fourier modes does not prove the result; the argument quantifies over every n. No numerical script is needed.
