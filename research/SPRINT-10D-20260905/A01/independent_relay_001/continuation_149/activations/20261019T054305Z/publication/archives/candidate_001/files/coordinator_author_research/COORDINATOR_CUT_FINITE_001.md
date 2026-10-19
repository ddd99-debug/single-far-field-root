# Coordinator actual cut calculation 001

AUTHOR_RESEARCH / intermediate input only. Not independently accepted; not a finite source history or arrival theorem. No generic transversality assumption.

## Exact statement
For any Y=X+iI in the SAME quartic Q, and 0<lambda<1, the real source incidence set on Gamma_lambda is finite, with at most eight distinct points if I!=0. For I=0 it is empty. Multiplicities, coalescing endpoints, closed negative-cut components and all source/root labels must still be retained.

## Complete direct argument
Real incidence q=(Y-Z)^2=0 is equivalent to Z lying on the real circle
Z=X+R(e cos(theta)+g sin(theta)), R=|I|>0,
where e,g are any real orthonormal basis of I-perp. Substitution into P(Z)+lambda is a real trigonometric polynomial of degree at most four. Unless it is identically zero, multiplication by exp(4i theta) gives a nonzero polynomial of degree at most eight, proving the root count including multiplicity.

Here identical zero is impossible, as follows. Put w=e-i g; then sum w_j^2=0 and |w_j|^2=1-n_j^2 for n=I/R. Its fourth Fourier coefficient is R^4 sum w_j^4/16. If zero, the three values u_j=w_j^2 satisfy sum u_j=sum u_j^2=0, hence are a nonzero common multiple of the three cube roots of unity. They have equal modulus. Since sum |w_j|^2=2, each |w_j|^2=2/3, and n_j^2=1/3. A signed coordinate permutation preserving P reduces n to (1,1,1)/sqrt(3). A harmless rotation of the in-plane basis changes only the Fourier phase, so w can be taken as sqrt(2/3)*(1,omega,omega^2), omega=exp(2pi i/3).

The third Fourier coefficient is (R^3/2) sum X_j w_j^3. Since w_j^3 are equal nonzero numbers, its vanishing forces X1+X2+X3=0. In the second Fourier coefficient the quadratic term is zero because sum w_j^2=0; the pure quartic term is zero because |w_j|^2=2/3 is constant and sum w_j^2=0. Its remaining value is (3R^2/2) sum X_j^2 w_j^2. For real X its vanishing forces X1^2=X2^2=X3^2. Three real numbers of equal absolute value with zero sum must all vanish. Thus X=0.

For u in the plane u1+u2+u3=0, the identity sum u_j^4=(sum u_j^2)^2/2 gives the circle value P=R^4/2+R^2-1. However Y=iRn in Q requires R^4/3-R^2-1=0, so R^2=(3+sqrt(21))/2>3 and the circle value is strictly positive. It cannot equal -lambda<0. This contradicts the supposed identically-zero restriction. Signed permutations did not change Q or Gamma_lambda and did not replace the original target direction.

For I=0, q=0 implies Z=Y real; P(Y)=0 and P(Z)=-lambda cannot both hold.

## Exact limits
This argument supplies a finite contact bound for every actual Q target, not a complete cut/surgery. The negative cut on the real plane slice can include a CLOSED component with no endpoints. For example purely imaginary diagonal targets have a large characteristic circle and the whole interior slice can have negative q. Tangencies and repeated roots are retained. No uniform minimum distance, target window radius, source cap, root-cover filling, physical-density nonzero constraint, or new old-atlas exit follows. The actual family may change contact type; its finite parameter stratification would need proof for the chosen original gamma.

Use this only to make the concrete complete cut calculation less generic. It is not an appropriate stand-alone main outcome for C149.
