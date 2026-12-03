# Fixed periodic monitoring

The four corners of a plaquette suffice for complete detection at small nonzero detuning. A fixed periodic schedule on these sites pays a quadratic time cost as isotropy is approached. The proof below allows separate tests at arbitrary fixed positions within each period, including consecutive tests at the same time.

## Setup and result

Use the [torus model](model.md) at fixed even $`L\ge4`$ and write $`U_\delta(t)=e^{-iH_\delta t}`$. Fix a period $`T\gt 0`$ and a sequence of site tests $`v_1,\ldots,v_r`$ at offsets $`0\le s_1\le\cdots\le s_r\le T`$, independent of $`\delta`$. The visited set is the plaquette $`C=\{0,1\}^2`$, with each corner visited at least once per period. Let $`s_0=0`$, $`Q_j=I-|v_j\rangle\langle v_j|`$, and define the one-period no-click contraction

```math
F_\delta= U_\delta(T-s_r)\,Q_r U_\delta(s_r-s_{r-1})\cdots Q_1 U_\delta(s_1).
```

Assume distinct eigenvalues of $`H_0`$ give distinct phases under $`E\mapsto e^{-iTE}`$. The condition $`0\lt T\lt 2\pi/(\max\operatorname{spec}(H_0)-\min\operatorname{spec}(H_0))`$ suffices. Write $`\rho(F_\delta)`$ for the spectral radius. There exist $`a,b,\delta_0\gt 0`$ such that

```math
a\delta^2 \le 1-\rho(F_\delta)^2 \le b\delta^2
\qquad (0\lt |\delta|\lt \delta_0).
```

For every fixed desired detection probability $`p\in(0,1)`$, the earliest guaranteed detection deadline over all unit initial states is $`\Theta_{L,\mathrm{schedule},p}(\delta^{-2})`$ in physical time, through either sign of $`\delta`$.

## Amplitudes and the isotropic dark subspace

For an initial vector $`x`$, set $`x_0=x`$ and $`x_j=Q_j U_\delta(s_j-s_{j-1})x_{j-1}`$. The amplitude of the first click at test $`j`$ is $`a_{j,\delta}(x)=\langle v_j|U_\delta(s_j-s_{j-1})x_{j-1}\rangle`$. The no-click trajectory is unnormalized. Orthogonal projection and telescoping the free evolution give, respectively,

```math
\begin{aligned}
\|x\|^2-\|F_\delta x\|^2
  &= \sum_{j=1}^r |a_{j,\delta}(x)|^2, \\
U_\delta(T)x-F_\delta x
  &= \sum_{j=1}^r U_\delta(T-s_j)|v_j\rangle\,a_{j,\delta}(x).
\end{aligned}
```

Write $`A_\delta x=(a_{j,\delta}(x))_{j=1}^r`$. Both $`F_\delta-F_0`$ and $`A_\delta-A_0`$ are $`O(|\delta|)`$ in operator norm. For example, Duhamel's formula bounds $`\|U_\delta(t)-U_0(t)\|`$ by $`|\delta|t\|V\|`$, and the products in $`F_\delta`$ and in the amplitude rows have fixed length.

If $`F_0x=\lambda x`$ with $`|\lambda|=1`$, the two identities give $`A_0x=0`$ and $`U_0(T)x=\lambda x`$. The phase condition puts $`x`$ in one eigenspace of $`H_0`$. Its evolution before the tests is then a scalar phase, so $`A_0x=0`$ means that $`x`$ vanishes at every tested site. Conversely, each eigenspace vector that vanishes on the plaquette supplies a unimodular eigenvector of $`F_0`$. The [footprint proof](footprint.md) gives an energy-zero eigenspace of dimension $`2L-2\gt 4`$, so such vectors exist.

Let $`\mathcal D`$ be the span of all the unimodular eigenvectors of $`F_0`$. For each such vector, contractivity and equality of its norm before and after $`F_0`$ imply $`F_0^*F_0x=x`$. Hence $`F_0^*x=\overline\lambda x`$. Thus $`\mathcal D`$ reduces $`F_0`$. On $`\mathcal D`$ the operator is unitary, and on $`\mathcal D^\perp`$ its spectral radius is strictly less than one. Also $`A_0\mathcal D=\{0\}`$.

## The two-sided spectral gap

Choose a unimodular eigenvalue of $`F_0`$. Eigenvalue continuity gives an eigenvalue $`\lambda_\delta`$ of $`F_\delta`$ approaching it, with normalized eigenvector $`w_\delta`$. Since $`\mathcal D`$ reduces $`F_0`$, projection of the eigenvector equation onto $`\mathcal D^\perp`$ gives

```math
(\lambda_\delta I-F_0|_{\mathcal D^\perp})P_{\mathcal D^\perp}w_\delta
=P_{\mathcal D^\perp}(F_\delta-F_0)w_\delta.
```

The inverse on the left is bounded uniformly near the chosen eigenvalue. It follows that $`\|P_{\mathcal D^\perp}w_\delta\|=O(|\delta|)`$. With $`A_0\mathcal D=\{0\}`$ and $`\|A_\delta-A_0\|=O(|\delta|)`$, the total click probability on this eigenvector is $`\|A_\delta w_\delta\|^2=O(\delta^2)`$. This proves the upper bound on $`1-\rho(F_\delta)^2`$.

For the other direction, suppose a sequence $`\delta\to0`$ through nonzero values admits normalized eigenvectors $`w_\delta`$ with eigenvalues $`\lambda_\delta`$ and $`1-|\lambda_\delta|^2=o(\delta^2)`$. The identities above yield

```math
\|A_\delta w_\delta\|=o(|\delta|),\qquad
\|(U_\delta(T)-\lambda_\delta I)w_\delta\|=o(|\delta|).
```

The joint eigenspaces of $`H_0`$ and $`V`$ are independent of $`\delta`$. A joint eigenvalue pair $`(E,v)`$ has phase $`e^{-iT(E+\delta v)}`$. At fixed $`L`$, phases with distinct $`E`$ remain separated by a positive constant for small $`|\delta|`$. Within one $`E`$, the separation between phases from different $`v`$ is at least $`c|\delta|`$ for some $`c\gt 0`$, by the sine formula for their chordal distance. Thus all distinct joint phases are separated by at least $`c'|\delta|`$ uniformly through both signs near zero.

The residual bound for the normal matrix $`U_\delta(T)`$ places $`\lambda_\delta`$ within $`o(|\delta|)`$ of a joint phase. The component of $`w_\delta`$ on all other joint eigenspaces then has norm $`o(1)`$, by orthogonal spectral decomposition and the separation just proved. Pass to a subsequence with the same selected joint eigenspace and a unit limit vector $`w`$ in that space. Amplitude continuity gives $`A_0w=0`$. Since $`w`$ is an $`H_0`$ eigenvector, this means that $`w`$ vanishes at all four corners. The joint eigenspace has injective restriction to the plaquette by the [Fourier calculation](model.md#plaquette-visibility), a contradiction. This excludes the assumed sequence and proves the lower bound on $`1-\rho(F_\delta)^2`$.

## From spectral gap to a physical deadline

After $`n`$ periods, the worst-case survival probability is $`\|F_\delta^n\|^2`$. An eigenvector with eigenvalue modulus $`\rho(F_\delta)`$ survives with probability $`\rho(F_\delta)^{2n}`$. The upper bound on $`1-\rho(F_\delta)^2`$ therefore requires $`n=\Omega(\delta^{-2})`$ for fixed positive confidence.

For a matching upper bound, use the following finite-dimensional observation. For every dimension $`d`$ there is a $`q_d\lt 1`$ with $`\|B^d\|\le q_d`$ for all $`d\times d`$ contractions $`B`$ with $`\rho(B)\le1/2`$. If $`\|B^d\|=1`$, a maximizing unit vector $`x`$ has $`\|B^jx\|=1`$ for every $`0\le j\le d`$. Therefore $`x,Bx,\ldots,B^{d-1}x`$ lie in $`\ker(I-B^*B)`$. Their span is nonzero and $`B`$-invariant by Cayley–Hamilton, and $`B`$ acts as an isometry on it. In finite dimension that action has a unimodular eigenvalue, which contradicts $`\rho(B)\le1/2`$. Compactness of the class of matrices gives a common $`q_d\lt 1`$.

Set $`d=L^2`$ and $`m_\delta=\lceil 2\log(2)/(a\delta^2)\rceil`$. The lower spectral-gap bound ensures $`\rho(F_\delta^{m_\delta})\le 1/2`$, so $`\|F_\delta^{d m_\delta}\|\le q_d`$. A constant number of these blocks, depending on $`d`$ and $`p`$, gives worst-case survival at most $`1-p`$. Since the physical time per period is the fixed $`T`$, the bound is $`O(\delta^{-2})`$. A deadline inside a period is bracketed by its adjacent period endpoints, so the exponent is unchanged.

The fixed-period bound concerns this specified schedule class. [Detuning-aware waits](optimized-timing.md) on the same plaquette achieve linear inverse-detuning time. For related near-degeneracy effects in rank-one recurrence at fixed sampling, see [Yin et al., *Resonances of recurrence time of monitored quantum walks*](https://doi.org/10.1063/5.0265944).
