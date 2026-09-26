# Lead static quotient repair: complete two-field normalization

Status AUTHOR_RESEARCH, not fresh accepted. Model gpt-6-astra/ultra; backend UNVERIFIED. 2026-09-26T15:33:12.214Z

## Actual unchanged domains
On a connected true common-fluid component H, let Z=(u,v)=(U1,U2), each the actual original-plane total field on its own true exterior, restricted only to H. Both solve (Delta+k^2)u=(Delta+k^2)v=0. No equality on a hidden H is inferred from exterior equality. Define S=|u|^2+|v|^2. Work locally where S>0; joint zeros are not deleted from a claimed global theorem.

R1 showed the raw ratio u/v has nonintegrable positive weighted energy near a hidden v-zero material wall with u nonzero. This attempted repair uses the projective energy H_P=|v grad u-u grad v|^2/S^2, which has no such single-field denominator singularity. Let J=Im(conjugate(u) grad u+conjugate(v) grad v). Direct calculation gives the exact identity

 Delta log S = 2 H_P - 2 k^2 + 2 |J|^2/S^2 - (1/2)|grad log S|^2.

Proof: Delta S=2(|grad u|^2+|grad v|^2)-2k^2 S. Put C=conjugate(u)grad u+conjugate(v)grad v. For each Cartesian derivative, S(|u_a|^2+|v_a|^2)-|C_a|^2=|v u_a-u v_a|^2. Also grad S=2Re C and Im C=J. Substitute into Delta log S=Delta S/S-|grad S|^2/S^2 and separate real and imaginary parts. Every term has its sign displayed.

## Exact hostile test of the hoped-for coercive repair
The exact local Helmholtz pair u(t)=exp(ikt), v(t)=sin(kt), constant in the other two coordinates, has S=1+sin^2(kt)>=1 and v uprime-u vprime=-k. Thus H_P=k^2/(1+sin^2(kt))^2>0 and J=k e_t. The two-field normalization is smooth across every v zero, but its equation still has the negative -2k^2 term, the genuine phase current, and the log-amplitude gradient. Integrating the displayed identity over one period pi/k makes the Laplacian integral zero while the projective energy remains strictly positive. Therefore removing the singular denominator does NOT produce a nonnegative bulk identity forcing proportionality. This auxiliary local pair is NOT a physical original same-plane counterpair; it checks the asserted local algebraic coercivity step exactly.

At an actual material face v=0,u=a!=0, S=|a|^2 and the boundary normal derivative of log S is 2Re(conjugate(u) partial_n u)/|u|^2. It is not zero merely because v has sound-soft trace. The full material-wall flux and all hidden faces remain in any integrated identity. At simultaneous zeros S=0 this normalization itself needs renewed estimates; no global smoothness through those points is claimed.

## Exact return and first open arrow
On E the hypothetical equality u=v indeed makes H_P=0. A hidden H is a different common-fluid component; this does not continue that zero through either solid. The smooth normalized repair avoids the specific ratio divergence at a single-field zero but yields neither an ordered elliptic equation nor zero hidden-wall flux. The first unsupported implication is a JOINT estimate, derived from original-plane global matching, that controls all current/amplitude/material-boundary terms with a sign forcing H_P=0. No such estimate is established, and no original pair is excluded here. This tested failure changes the phase-coercivity route: single-density half-plane positivity and naive ratio/projective-energy repairs are unavailable without genuinely new pair-specific input.
