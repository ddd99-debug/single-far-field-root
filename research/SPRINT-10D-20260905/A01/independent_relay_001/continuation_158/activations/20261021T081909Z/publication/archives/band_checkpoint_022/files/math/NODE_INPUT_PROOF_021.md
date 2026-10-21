# Input-node and DCT-entry error, unchanged computations

This author-side refinement supplies explicit rational derivations for the
input allowances already used by all six surface and point audits. No node,
coefficient, family or stored DCT result is changed or reevaluated. The
executed `node_input_audit_021.py` and `NODE_INPUT_AUDIT_021.json` bind each
actual producer/audit and the unchanged sincos/face_chart helper ASTs.

Let u=2^-53, eta=2^-1074. Machin's alternating arctangent brackets give
|PI-pi|<2^-51. All18 factorial reciprocal conversions in the explicit
trigonometric polynomial are checked as exact dyadics against their rational
targets, with error at most u times their modulus. For |t|<=64, the existing
range-reduction/Horner proof bounds the sincos error by2^-40; the executed
Fraction comparison includes42 errors of the PI/2 constant, reduction
roundoff, gamma40, coefficient roundoff, the degree18 Taylor remainder, and
1000eta. The integer reduction may choose either neighbour near a tie: the
argument requires only |m|<=42 and the actual checked |reduced argument|<.787.

For both n=40 and n=16, the actual graph is
theta=(2*j+1)*PI/(2*n). Its absolute input error is at most

    e_theta=2^-51+u(22/7+2^-51)(2+u)+10eta <2^-49.

The computed cosine node therefore has error at most
e_node=e_theta+2^-40. Surface panel centres and the1/16 scale are exact
dyadics. Paying its scale operation and final addition gives

    e_surface <= e_node/16+u(1+2^-40)/16
      +u[1+e_node/16+u(1+2^-40)/16]+10eta
      <2^-44+2^-51.

For the point grid, the rho centre and halfwidth h=1/192 are converted from
Fractions. Every actual converted constant is checked against its exact
rational, with e_c<=u and e_h<=u*h. The product and final affine errors obey

    e_product=h*e_node+e_h(1+e_node)+u(h+e_h)(1+e_node)+eta,
    e_rho=e_c+e_product+u(1+e_c+e_product)+eta <2^-42.

Every one of the192 kappa centres and the halfwidth h=1/64 is an exactly
representable dyadic. The entire new grid lies below17 in modulus, so

    e_product_k=h*e_node+u*h*(1+e_node)+eta,
    e_kappa=e_product_k+u(17+e_product_k)+eta <2^-42.

These errors are approximately4.9662e-15 and1.6118e-14, respectively;
the point audits conservatively retain2^-42 for each input.

For DCT entries, j<=15 and the phase is j*theta. Its additional absolute
error is bounded by

    e_phase=15e_theta+15u(22/7+e_theta)+eta.

The final transform scale is exactly1/16 or1/8, so each entry error is at
most

    e_entry=(e_phase+2^-40)/8
              +u(1+e_phase+2^-40)/8+eta <2^-41.

The phase remains below64, as checked exactly. This proves the delta used
in the two-stage DCT arithmetic audit. Its diagnostic bound is1.1650e-13;
the existing conservative2^-41 allowance remains unchanged. It is an entry
error relative to the exact cosine matrix, not a claim of exact computed
orthogonality. Exact Gauss/DCT orthogonality is used only for the underlying
ideal interpolation; these explicit errors bridge the actual graph to it.

Revision020 completed all mathematical comparisons but raised a ValueError
while attempting to compare a normal Windows path with its extended-path
spelling in the final provenance loop. The full traceback is preserved.
Revision021 normalizes that provenance path and succeeds; no permission
settings or mathematical constants were changed. No approval denial occurred.
