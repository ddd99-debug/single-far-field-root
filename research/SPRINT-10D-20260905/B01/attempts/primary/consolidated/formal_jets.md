# Formal nonlinear jet construction: working proof

Status: author derivation, not separately service checked. It uses the complete C8 transversality proof, whose actual check is pending. Even if correct, this is a statement about formal coefficients, not convergence or terminal A/B.

# definition def:angular-entire-coefficients

## statement

Let E_R be the vector space of functions entire in the complex variable mu and real on the real line; put E_C=E_R+i E_R. Every such function has Legendre coefficients decreasing faster than every exponential on[-1,1]. Conversely a Legendre series with that coefficient decay defines an entire function of mu. Products, conjugation F#(z)=conj(F(conj(z))) and differentiation preserve these spaces.

For a boundary trace in E_C on r=a, the outgoing spherical series with that trace is defined on every compact annulus0<r0<=r<=r1 and has entire angular dependence. Indeed the quotient h_l(r)/h_l(a) grows at most exponentially in l on each such annulus, by the normalized Hankel asymptotic, while the trace coefficients decrease faster than every exponential. All fixed derivatives preserve convergence. The field is outgoing by the bound in C7. Denote this exact extension operator by E_a.

# lemma lem:augmented-linear-solver-on-entire-data

## statement

At the transverse C8 seed, the linearized correction equation with two real amplitude/phase adjustment columns has a unique solution for every entire scalar source with zero mean. Its inner and outer boundary corrections belong to E_R, and its outgoing field has trace in E_C.

## proof

The shifted high block is invertible, so the shape operator is Fredholm of index-3. C7 proves its kernel is zero. Its image is contained in the zero-mean output space, in which it has codimension two. C8 proves that the two parameter columns have independent images in that quotient: this is precisely its nonzero amplitude/phase compatibility Jacobian. Adding those columns therefore makes the operator bijective between the weighted shape Hilbert space plus R2 and the weighted zero-mean output space.

Entire source coefficients and the two fixed parameter columns belong to that weighted Hilbert space. Solve there. After subtracting the two parameter terms, the remaining source is still entire. At every shifted cutoffN, the uniform inverse bound gives a tail estimate by the source tail and C_N times the total solution norm. The source tail decreases faster than every exponential, as does C_N. Thus the solution coefficients have the same property; undoing the fixed exponential weight preserves it. The inner correction is in E_R.

The inner trace equation now fixes the outgoing trace in E_C, and E_a gives the actual outgoing field. Its outer numerator is entire. The solved imaginary equation says that the quotient by g_b=constant*(1-i*c*P3) is real on the interval. The coprime reality lemma in nonlinear_residual.md cancels all possible poles, so the outer correction also lies in E_R. Uniqueness follows from the weighted augmented bijectivity and the nonvanishing real-sphere normal derivative.

The parameter columns used here are derivatives of A_eta z0-F_eta at the first-order solution. Differentiating the exact C8 elimination of the shape variable identifies their cokernel coordinates with the columns of the C8 compatibility Jacobian, up to an irrelevant common sign. No independent assumption on these columns is introduced.

# Proposed formal construction

Use ordinary power series, so coefficient n has no factorial normalization. Choose one of the C8 unit phases gamma0=exp(i theta0). Seek real formal series

v(t)=v*+sum_(n>=1) v_n t^n,
theta(t)=theta0+sum_(n>=1) theta_n t^n,

and radius graphs

r_a(t,mu)=a+t Z_a(t,mu),
r_b(t,mu)=b+t Z_b(t,mu),

with Z_a,Z_b having coefficients in E_R. Prescribe the incident series exactly as

I_t=(1-t)exp(i theta(t))q0_v(t)+t p.

Write the common total series as

U_t=(1-t)exp(i theta(t))U_seed_v(t)+t p+t W(t),

where every coefficient of W is an actual outgoing Helmholtz field. The incident part is exactly I_t and all other terms are outgoing. A nonzero plane coefficient is present at every nonzero formal parameter, but no convergent curve is yet asserted.

At t0 the seed traces vanish. Dividing the two composed trace equations by t gives a formal residual whose leading equations are the first-order C7 system. Set their initial shape and outgoing coefficients to that solution. The derivative of these leading equations in the shape/outgoing corrections and the two parameters is the augmented solver of the lemma.

Suppose coefficients have been determined through order n-1 in the divided trace equations. In their next coefficient, the new unknown coefficients enter linearly through this same derivative; all remaining terms are determined by earlier coefficients. This follows directly from substitution into a formal Taylor expansion: a new coefficient at order n can enter a nonlinear term only multiplied by zeroth-order coefficients, which is exactly differentiation at the initial solution. The radial Taylor coefficients, products and parameter-dependent seed coefficients are all entire in mu. The new source therefore lies in E_C at both boundaries.

The inner coefficient determines its outgoing trace before any outer compatibility is imposed. The constant outer compatibility is automatic. To see this without assuming a nonlinear branch, truncate all previously constructed series and the proposed next inner correction to finite polynomials in t. Their field coefficients solve Helmholtz on a common annular neighborhood, and their finite radial graphs are smooth and nested for all sufficiently small real t. The inner trace vanishes through the current order; lower outer trace coefficients vanish by the induction hypothesis. Apply Green's flux identity to these actual finite truncations. Its first potentially nonzero coefficient is the integral of the current outer residual paired with the base normal derivative. The inner contribution is zero at that order. Thus the scalar source for the linearized equation has zero mean. The reference surface area factor is the fixed nonzero constant b^2; changes of normal derivative and area multiply lower residual coefficients, which are already zero.

The augmented entire-data solver then determines the new real parameter coefficients and the new inner correction. The outgoing field and real entire outer correction follow as in the lemma. This completes the induction for any prescribed finite order, using only finite algebraic operations at that stage and the exact linear inverse.

# What this working argument would establish

Subject to completing its bookkeeping and the C8 check, it gives a unique formal amplitude/phase and boundary series for the chosen initial phase, with entire angular coefficients, and a common outgoing field at every coefficient. Every formal trace coefficient vanishes. Any finite truncation can be realized as two analytic radial graphs for sufficiently small real t, but their exact physical far fields have not been shown equal.

# What it does not establish

No uniform bound on the coefficient sequence in n is proved. Entire regularity in mu at each n is compatible with supergeometric growth in n. The explicit quadratic shift example in nonlinear_residual.md has smooth coefficients at every formal order but no nonlinear nonzero-parameter solution. Consequently neither convergence of these formal series nor even a local exact mixed-incidence pair follows from the present argument. Graded entire-function majorants, or an exact physical obstruction to them, remain the next task. Reaching pure incidence at t1 is still a later, separate obligation.
