# Exact generalized curved-face compatibility for every leading order

This is a necessary condition on actual same-data fields. It is neither a finite angular truncation nor a sufficient local-to-global construction. Its use in a complete scoped exclusion is in PROOF.md. The earlier unshifted version remains in evidence/unshifted_candidate/.

## Actual local geometry and one-sided jets

Use X=x1/a, T=sqrt(x2^2+x3^2)/a-1 and (x2,x3)=a(1+T)(cos psi,sin psi). Reflection is X->-X. The crossing circle is X=T=0. Temporarily let b(psi) be an arbitrary smooth periodic real function. The actual plus wall in the unchanged contact belt is parameterized by w=omega1:

    r/a=1+w+(1/2+b)w^2-bw^4,
    X=w+w^2+(1/2+b)w^3-bw^5,
    1+T=(1+w+(1/2+b)w^2-bw^4)*sqrt(1-w^2).

Inversion at dX/dw=1 gives T=g(X,psi), where

    g=X+(b-1)X^2+(1-3b)X^3
       +(-11/8+15b/2-2b^2)X^4
       +(15/8-35b/2+15b^2)X^5+O(X^6).                 (J0)

Each coefficient is a smooth periodic function; the remainder is smooth near the compact circle. The shifted family uses b=-2/5+tau*cos(psi)*sin(psi). Thus b''=-4(b+2/5), whereas b'=tau*cos(2psi). The calculation below keeps b'',b''',b'''' independent, so it does not make the unshifted substitution b''=-4b.

The actual field U obeys on its true side

    U_XX+U_TT+(1+T)^(-1)U_T+(1+T)^(-2)U_psipsi+lambda*U=0,
    lambda=(ka)^2.

Set W=sqrt(1+T)*U. Direct differentiation gives

    Delta_XT W+[lambda+(1+T)^(-2)D]W=0,
    D=partial_psi^2+1/4.                              (J1)

These are changes of coordinates and dependent variable in a physical collar. No PDE extension into material is used. Smooth own-side boundary derivatives determine the formal jets; each identity follows from true-side derivatives and their limits. Farfield equality and actual reflection covariance give even X-jets as proved in PROOF.md.

Let N be the least transverse degree with a coefficient function not identically zero on the circle. The finite-order boundary lemma ensures it exists; every lower coefficient and all its psi derivatives vanish identically. The leading term of(J1) is harmonic in X,T, even in X, and zero on T=X. Therefore

    N>=2, N=2mod4,
    W_N=A(psi)H_N(T,X), H_m=Re(T+iX)^m,

with A smooth periodic and not identically zero. No upper bound on N or nonzero derivative at every seam point is imposed.

## Complete recurrence through first resonance

Put R2=T^2+X^2. Every even homogeneous polynomial has a basis R2^s H_m with 2s+m its degree. The elementary identities are

    Delta_XT(R2^(s+1)H_m)=4(s+1)(m+s+1)R2^s H_m,
    T H_m=(H_(m+1)+R2 H_(m-1))/2 for m>=1,
    T H_0=H_1.

Let I send R2^s H_m to R2^(s+1)H_m/[4(s+1)(m+s+1)]. This is a particular inverse of Delta; the homogeneous harmonic part is retained separately. For j=1,2,3,4 define

    Q_(N+j)=I[-lambda*W_(N+j-2)
       -sum_(h=N)^(N+j-2) (-1)^(N+j-2-h)(N+j-1-h)
                              T^(N+j-2-h)*D W_h],             (J2)
    W_(N+j)=Q_(N+j)+B_j(psi)H_(N+j).

Missing lower-index terms are zero. This is exactly the homogeneous-degree equation from(J1), using (1+T)^(-2)=sum_(r>=0)(-1)^r(r+1)T^r. The coefficient of X^(N+j) in the actual wall identity W(X,g(X,psi),psi)=0 determines B_j for j=1,2,3. At j=4 the coefficient H_(N+4)(1,1) is zero, so B_4 remains free but cannot alter that compatibility.

For h0=H_(N-1)(1,1)!=0, the ratios H_(N+s)(1,1)/h0 for s=-4,...,4 are

    0, 1/2, 1, 1, 0, -2, -4, -4, 0.

Only nonnegative harmonic indices actually enter; for N=2 a binomial factor zero removes any formal negative-index occurrence. Write z=g/X-1. The wall substitution of R2^s H_m divided by h0 is obtained from

    (2+2z+z^2)^s *
       sum_q binomial(m,q)[H_(m-q)(1,1)/h0]z^q,

times X^(m+2s). Only q<=4 is required. Equations(J0)-(J2) are a fully specified finite algebraic derivation for arbitrary N. They keep every harmonic freedom and every possible leading order. There is no assumption about vanishing of physical modes or lobe eigenspaces.

## Exact resulting identity

Define

    M=(N+1)(N+3), a0=b(1+2b), c=1-b+2b^2,
    V_N=-M/8+b/4+(N+2)^2*b^2/2-5M*b^3-2M*b^4
            +(N^2-1)*(b')^2/2-(N+1)*(1+4b)*b''/2.

The degree N+4 wall residual divided by h0 is

    N/M * L_N A,
    L_N A=a0*A''-(N+1)*(1+4b)*b'*A'+[lambda*c+V_N]*A.       (J3)

Since a0'=(1+4b)b', this is precisely the equation used in PROOF.md.

For N=2 the normalized operator, displayed independently by both implementations, is

    (b+2b^2)A''-3(1+4b)b'A'
    +[lambda*(1-b+2b^2)-15/8+b/4+8b^2-75b^3-30b^4
                    +(3/2)(b')^2-(3/2)(1+4b)b'']A.

In particular a constant b is not evaluated using the formula that has already substituted b''=-4b. Setting b''=-4b in the general expression gives the earlier unshifted coefficients (8N+9)b/4 and (N^2/2+10N+10)b^2, as a consistency check only.

## Exact identity certificate and its all-order justification

edge_compatibility_general.js derives the condition directly in Cartesian monomials X^(2i)T^(n-2i) using the original U equation. Its outputs for N=2,6,10 are evidence/general_edge_compatibility.json. These checks alone are diagnostic, not a proof for all orders.

edge_identity_general.js independently implements(J1)-(J2) for W in the harmonic basis. It uses exact BigInt rational polynomial arithmetic, with independent formal variables b,b',b'',b''',b'''',lambda,A,A',... . Its psi derivative obeys the complete needed chain rule. Derivatives above b'' vanish from the final operator; they were not set equal to zero in advance. No higher b derivative is generated through this order because the highest relevant input to D is W_(N+2). The underlying common arithmetic engine is edge_compatibility_general.js; the two PDE recurrences and bases are different.

Here is why the finite algebraic checks certify the universal identity. The discrete parameter N enters as an indeterminate after fixing its residue2mod4, because the displayed harmonic ratios are constants and all wall binomials have degree at most4 in N.

1. The particular bases at orders N+2,N+3,N+4 are respectively
   R2 H_N;
   R2 H_(N+1), R2^2 H_(N-1);
   R2 H_(N+2), R2^2 H_N, R2^3 H_(N-2).
   They follow by applying I and the displayed T multiplication to(J2). At orderN+1 only the free harmonic term appears.
2. Single inverse-Laplacian factors are among N+1,N+2,N+3. The only iterated inversion through this order acts on R2 H_N and contributes (N+1)(N+2). The degreeN+4 forcing can also use the earlier harmonic coefficient B_2, whose possible denominator is N+1, followed by a factor N+3. No repeated factor is introduced. B_1 is polynomial; B_2 has at worst N+1; B_3 at worst (N+1)(N+2). B_3 is only wall-substituted at the final order, not differentiated and inverted again. Therefore every denominator divides Q=(N+1)(N+2)(N+3), up to a nonzero rational constant.
3. A coefficient at offset j has rational growth degree at most j in N. Inductively, a wall substitution from offset i uses at most j-i derivatives, each binomial polynomial of degree at most j-i. Particular inversions divide by a linear factor and T multiplication has constant coefficients; D does not change N-degree. Harmonic wall solves divide by the nonzero constants -2,-4,-4. These operations preserve the asserted bound. Thus, after multiplying by cubic Q, the final coefficient has polynomial degree at most4+3=7. The predicted expression N*L_N/M has no higher degree. Bounding the difference by12 is conservative.
4. There are no exceptional positive allowed N: all N+1,N+2,N+3 and h0 are nonzero. At N=2 the only index reaching0 is H_(N-2); the recurrence never multiplies this term by T afterward. Thus the same symbolic rules apply at the smallest degree as well.

The script checks equality of every formal-variable coefficient at13 distinct integers N=2,6,...,50. All differences are exactly zero in evidence/edge_identity_general.json. A polynomial of degree at most12 with13 distinct roots is zero. The independently proved finite-degree bound therefore turns these checks into an exact algebraic identity certificate for all allowed N. This is distinct from truncating the physical angular or Taylor expansion.

For a hand reconstruction one can use(J2) and the four-term wall substitution directly, avoiding interpolation. The exact scripts, raw outputs, and degree argument are included so reviewers can choose either reconstruction.

## Five-jet scope and limits

A smooth O(X^6) change to g affects the leading wall term only at degree at least(N-1)+6=N+5. Thus the degreeN+4 obstruction depends only on the displayed five-jet along the entire circle. The real controls in STATEMENT.md vanish in a whole seam belt and preserve those jets exactly, while fully changing the actual exterior response.

Equation(J3) is necessary, not sufficient. For unshifted b, its degeneracy at b=0 led to the separate preserved arithmetic-scale attempt. No such degeneracy is present in the final shifted interval. For the shifted family, all possible finite leading orders are excluded by the full-circle positive energy in PROOF.md; there is no need to assert convergence of a formal series or solve a local matching problem.


For a closed symbolic reconstruction of the same recurrence, see CLOSED_FORM_IDENTITY.md and edge_closed_form.js. The lead supplied those expanded coefficient formulas; the author independently checked them against the derived operator. This supplements the full recurrence and does not replace the all-order denominator/degree proof.
