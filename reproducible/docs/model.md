# Resonant superradiant-laser model

## Source and scope

This numerical study follows D. Meiser, J. Ye, D. R. Carlson and M. J. Holland, “Prospects for a mHz-linewidth laser,” *Physical Review Letters* **102**, 163601 (2009), [arXiv:0901.3105v2](https://arxiv.org/abs/0901.3105). The implementation retains their resonant, permutation-symmetric second-order moment closure, Eqs. (2)–(5), and compares it with the collective approximation, Eq. (6). It does not simulate the full many-body density matrix or claim a new laser design. The source PDF is linked rather than redistributed.

The atoms are identical two-level emitters with equal coupling to one cavity mode. All rates below are in inverse seconds. The atom–cavity detuning is zero. Spontaneous decay has rate $\gamma$, incoherent repumping has rate $w$, dipole dephasing has rate $1/T_2$, cavity photon loss has rate $\kappa$, and single-atom Rabi coupling has rate $\Omega$. Atom number is $N$. The optical angular frequency is $\omega_a$, and $\hbar$ is Planck's reduced constant. The reference values are $\gamma=0.01$, $T_2=1\,\mathrm{s}$, $\Omega=37$, $\kappa=9.4\times10^5$ and $\omega_a=2\pi\times429.228\times10^{12}\,\mathrm{s}^{-1}$. The code uses the inherited optical frequency and value of $\hbar$, rather than refitting constants.

“Exact” in the inherited API means the algebraic solution of the closed moment equations. The closure neglects connected third-order moments; it is a physical approximation even when its algebraic equations are solved accurately.

## Steady-state equations

Let $a$ annihilate a cavity photon, $\sigma^-_j$ lower atom $j$, and $\sigma^z_j$ be its inversion operator with eigenvalues $\pm1$. Define $z=\langle\sigma^z_j\rangle$, $\langle a^\dagger\sigma^-_j\rangle=iy$ on resonance, $s=\langle\sigma^+_1\sigma^-_2\rangle$ for distinct atoms, and $n=\langle a^\dagger a\rangle$. All four moments are dimensionless. Write $d_0=(w-\gamma)/(w+\gamma)$, $\Gamma=w+\gamma+2/T_2$, and $D=\Gamma/2+\kappa/2$. In the second-order closure the stationary equations become

$$
\begin{aligned}
0&=-(w+\gamma)(z-d_0)-2\Omega y,\\
0&=-Dy+\frac{\Omega}{2}\left[nz+\frac{z+1}{2}+(N-1)s\right],\\
0&=-\Gamma s+\Omega zy,\\
0&=-\kappa n+N\Omega y.
\end{aligned}
$$

These equations follow by substituting the resonant coherence into the cited equations. The source term $(z+1)/2$ permits weak cavity emission even outside the collective window. Cavity emission reduces inversion, while the incoherent pump both replenishes inversion and damps phase correlations.

For the elimination, define $b=2\Omega/(w+\gamma)$. Then $z=d_0-by$, $s=\Omega zy/\Gamma$, and $n=N\Omega y/\kappa$. The remaining polynomial has coefficients $a_0,a_1,a_2$ defined by $a_2y^2+a_1y+a_0=0$:

$$
\begin{aligned}
a_0&=\frac{\Omega w}{2(w+\gamma)},\\
a_1&=\frac{\Omega}{2}\left[\frac{N\Omega d_0}{\kappa}-\frac b2+\frac{(N-1)\Omega d_0}{\Gamma}\right]-D,\\
a_2&=-\frac{\Omega}{2}\left[\frac{N\Omega b}{\kappa}+\frac{(N-1)\Omega b}{\Gamma}\right].
\end{aligned}
$$

For positive pump and coupling, $a_0>0$ and $a_2<0$: the real roots have opposite signs. The positive root produces nonnegative photon number. At zero pump or zero coupling the free-atom solution is returned directly. Positive photon number alone does not prove validity of a moment closure for every parameter set.

## Collective approximation

Define the single-atom cooperativity $C=\Omega^2/(\kappa\gamma)$ and collective rate $A=NC\gamma$. Dropping noncollective source terms, eliminating the fast cavity coherence, and replacing $N-1$ by $N$ gives

$$
s=\max\left(0,\frac{(w+\gamma)(d_0A-\Gamma)}{2A^2}\right).
$$

The inversion and photon number are then reconstructed using the approximate elimination. In the large-collective-rate regime, the useful comparison scales are $w_{\max}\simeq A$, $w_{\mathrm{opt}}\simeq A/2$, and $P_{\max}\simeq\hbar\omega_a N^2C\gamma/8$. The calculated power is $P=\hbar\omega_a\kappa n$. Testing quadratic scaling in $N$ requires varying the pump with $N$ to stay near the optimum; a fixed-pump scan tests a different limit. The threshold guides in the plots are approximate.

## Spectrum

The regression equation uses the matrix

$$
M=\begin{pmatrix}-\kappa/2&iN\Omega/2\\-i\Omega z/2&-\Gamma/2\end{pmatrix}.
$$

Let $\lambda_s$ be its slow eigenvalue and $\ell=-\operatorname{Re}\lambda_s$ the positive decay rate. For an isolated real pole with correlation proportional to $e^{-\ell|t|}$, Fourier transformation gives a Lorentzian proportional to $(\ell^2+\omega^2)^{-1}$, where $\omega$ is angular-frequency offset. Thus $\ell$ is the angular-frequency half width at half maximum (HWHM). The ordinary-frequency HWHM is $\ell/(2\pi)$ Hz; its full width is $\ell/\pi$ Hz. Multiplying an inverse-second decay rate by $10^3$ does not by itself convert it to mHz. The release plots use decay rates and state that convention explicitly. The legacy `linewidth` key remains a decay-rate HWHM for compatibility.

A growing eigenmode has no stationary linewidth and raises an error. If the eigenvalues form a complex pair, the function returns their common decay rate; it does not claim that the full spectrum is a single centered Lorentzian. A detailed paper-figure width-convention comparison and pole-residue reconstruction remain open.

## Numerical implementation

The quadratic uses a cancellation-resistant evaluation: with discriminant $\mathcal D=a_1^2-4a_2a_0$ and $q=-[a_1+\operatorname{sgn}(a_1)\sqrt{\mathcal D}]/2$, compute the roots as $q/a_2$ and $a_0/q$, using the positive sign for $\operatorname{sgn}(0)$. This avoids subtracting close numbers for weak spontaneous emission. No-root and overflow cases raise errors rather than returning a false zero-emission state.

For real regression eigenvalues, the larger negative root is computed first and the slow root obtained using their product, $\lambda_s=\det(M)/\lambda_f$, where $\lambda_f$ is the fast root. This avoids cancellation of the large cavity and atomic decay scales. The equations and reference parameters are unchanged.

Tests substitute computed moments into all four original equations, compare regression eigenvalues with a direct complex matrix eigensolve, check no-pump/no-coupling limits, verify peak-power scaling at matched pump, and compare an independently integrated time evolution at selected parameters. These test the implementation within the closure; they do not validate the closure against the full quantum system.

At very large pump, inversion depletion may be below floating-point resolution even when the seeded photon flux is resolved. Residual tests therefore normalize by the uncancelled terms in the original equations. An additional asymptotic check compares $y$ with $\Omega/(w+\kappa)$ when $w$ dominates the collective rate and $z\to1$; this follows by retaining the spontaneous seed in the coherence equation.
