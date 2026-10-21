# C158 author-side interpolation bridge for P=16, n=40

Status: standard analytic bridge supplied for checking, not an independent acceptance or a physical certificate. This addresses the actual surface_006 parameters. A centre-disc argument with radius tau=1/20 cannot be reused with patch halfwidth h=1/16, since h>tau. The union of the already paid one-coordinate discs does supply a different, explicit contour.

On any real patch I=[c-h,c+h] contained in [-1,1], take its Bernstein ellipse of parameter 2. Its semiaxes are 5h/4 and 3h/4. Every point in the filled ellipse is within distance at most 3h/4=3/64<1/20 of some real point of I. For points whose real part lies in I this follows from the imaginary bound. For the right cap write z-c=h(a cos theta+i b sin theta), a=5/4,b=3/4. If t=cos theta>=1/a, its squared distance to c+h is h^2[t^2-2at+1+b^2], using a^2-b^2=1. This expression decreases on [1/a,1], so it is at most h^2 b^2(1-1/a^2)<h^2 b^2. The left cap is identical, and interior points satisfy the same bound. The nearest real point stays in I, including patches ending at +/-1.

Thus the existing one-coordinate chart and source continuation, proved uniformly around EACH real parameter point with radius1/20, patches to a holomorphic function in a neighborhood of this closed ellipse with exactly the paid bound M. The other coordinate stays real. No simultaneous complex polydisc is presumed. The statement applies separately to g,g_u,g_v once their uniform slice bounds have been paid for the NEW frequency family.

For n Gauss-Chebyshev nodes let I_n be degree n-1 interpolation. If f is holomorphic on the filled ellipse of parameter2 and |f|<=M there, its Chebyshev coefficients satisfy |a_m|<=2M*2^-m for m>=1 by the usual Laurent circle coefficient formula applied to f(c+h(w+w^-1)/2). At the Gauss nodes each T_m aliases to a signed T_r with0<=r<n, or to zero; this follows from cos((2pn +/- r)(2j+1)pi/(2n))=(-1)^p cos(r(2j+1)pi/(2n)). Therefore ||I_n T_m||_infinity<=1 and

    ||f-I_n f||_infinity <=2 sum_(m>=n)|a_m|
                              <=8M*2^-n.

For two real coordinates use the exact decomposition f-I_u I_v f=(f-I_u f)+I_u(f-I_v f). The first term only complexifies u; the second evaluates u at real nodes before complexifying v. With any proved Lebesgue bound Lambda_n,

    ||f-I_u I_v f||_infinity <=8(1+Lambda_n) M*2^-n.

A universal conservative bound at n=40 is Lambda_40<9. Indeed discrete cosine orthogonality gives sum_j l_j(t)^2=(1+2 sum_(m=1)^(n-1) T_m(t)^2)/n <=(2n-1)/n; Cauchy-Schwarz gives sum_j|l_j(t)|<=sqrt(2n-1)<9. Hence80 M*2^-40 is a valid conservative tensor tail. A sharper rigorously certified Lebesgue bound or a weighted L2 argument may improve the final budget. No sampled norm is substituted for the complete interpolation or its tail.

The new M0,M1 must use the full frozen polynomial coefficient budget and its entire fitting frequency interval. This note does not assert that the resulting physical margin is positive.
