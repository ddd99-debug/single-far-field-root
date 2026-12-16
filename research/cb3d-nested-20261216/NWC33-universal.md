# NWC33-07. Universal growth at the characteristic endpoint

For every legitimate strict nesting, the endpoint cost $K^w_d(T)$ has
\[
             \liminf_{T\to\infty}\frac{\log T}{T}K^w_d(T)\ \ge\ 4\pi .  \tag{1}
\]
This is a causal lower bound on the original geometry. It uses both real signs and the linked shell drive. Neither a nonsingular angular resolvent nor an absence of resonances is assumed. The modulation here is $\bar p$ in the Newton denominator, not the outgoing radial modulation of N231.

Take the fixed finite controls of NWC33-03 with a common $\chi\in C_c^\infty(0,1)$. Denote their smooth amplitudes in momentum directions by $g_-,g_+$. We claim
\[
 \lim_{T\to\infty}\frac{\|\bar p V\|_{\dot H^{-1}}^2}{T\log T}
   =\frac{2\pi}{k^2} (|g_-(d)|^2+|g_+(d)|^2)\|\chi\|_2^2 .               \tag{2}
\]
The leading physical field from NWC33-01 and 03 is
\[
          \sum_{\sigma=\pm}
              r^{-1}e^{i\sigma kr}\chi(r/T)g_\sigma(\sigma\omega).
\]
All omitted terms have $L^2$ norm $O(T^{-1/2})$ on support $r<T+C$, hence Newton norm $O(T^{1/2})$ by Hardy duality. Use the transform $\widehat V(\xi)=\int e^{-ix\cdot\xi}V(x)\,dx$ and the Newton measure $(2\pi)^{-3}|\xi-kd|^{-2}d\xi$ after modulation. Only a fixed neighborhood of $kd$ matters at the scale of (2), by Plancherel. For $\xi=(k+\tau)\theta$ there, stationary phase on the sphere gives the leading transform
\[
           \frac{2\pi i T}{k+\tau}
            \sum_{\sigma=\pm}\sigma\,g_\sigma(\theta)\,
                                  \hat\chi(\sigma T\tau)+O(1).
\]
Here the other stationary term gives a rapidly small radial Fourier integral. The $O(1)$ is uniform since the angular remainder $O(r^{-2})$ is integrated with measure $r\,dr$ over a fixed-ratio annulus. Its Newton norm over the neighborhood is bounded. In a small product neighborhood of $\tau=0,\theta=d$, the denominator is $\tau^2+2k(k+\tau)(1-d\cdot\theta)$. The angular integral with smooth factor $G(\theta)$ equals
\[
      \frac{2\pi}{k^2}G(d)\log(1/|\tau|)+O(1)
\]
by the substitution $s=1-d\cdot\theta$ and subtraction of the pole value. Thus after $\xi'=T\tau$, the normalized weight tends to the pole multiplier and is dominated by a constant times $1+|\log|\xi'||$, integrated against rapidly decreasing products of transforms. The opposite-sign cross term has zero leading integral by Plancherel, since $\chi(t)$ and $\chi(-t)$ have disjoint supports. Including $(2\pi)^{-3}$ gives (2).

It remains to realize opposite endpoint amplitudes with nonzero absolute value. In (6) of NWC33-03, use the actual generating loads, not just their $L^2$ closure, since this is point evaluation. If both wall evaluations can vary, use only the two independent wall loads. If one of the two evaluations is zero on all wall loads, its physical plane total vanishes on the control wall by reciprocity. It is then a nonzero shell mode. A linked drive with that mode gives a nonzero endpoint evaluation on the missing side, and the other side, if free, is adjusted independently. If both are missing, the two physical plane totals $U_A^{\pm,\delta_d}$ restricted to the shell are independent. Otherwise a proportionality there continues throughout the exterior, with proportionality one since the common plane is order one and both corrections decay. A scattered field satisfying both radiation signs is zero, impossible on $\partial A$. Thus the two evaluations on the full shell eigenspace are independent by the two reciprocity formulas in NWC33-03. The linked drive realizes arbitrary values simultaneously in this last case as well.

The plane pairing divided by $T$ tends to
$(2\pi/(ik))(\overline{g_+(d)}-\overline{g_-(d)})\int\bar\chi$.
Choose $g_+(d)=-g_-(d)\ne0$ and then envelopes approaching the constant one. Equation (2) gives (1). Conversely (2) and Cauchy–Schwarz show that $4\pi$ cannot be improved by this family with a fixed nonzero endpoint pair. If both evaluations vanish, the pairing in NWC33-01 is rapidly small, also for (5) of NWC33-03, whose correction involves a differentiated envelope. The logarithm comes from the full transverse two-dimensional neighborhood of the characteristic endpoint, not from a discarded class of evanescent controls.
