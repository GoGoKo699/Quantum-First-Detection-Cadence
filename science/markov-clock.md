# Worst-state detection under a two-gap Markov clock

Fix a required click probability $`\eta\in(0,1)`$. On the specified $`4\times4`$ torus, with the four sites probed in the order $`(0,0),(0,1),(1,0),(1,1)`$, the physical deadline is

```math
T_\eta(q,p,\epsilon)=\Theta_\eta\!\left(\frac{q}{p+\epsilon^2}\right).
```

The constants are uniform for $`q\ge2`$, $`q\equiv2\pmod{11}`$, $`0\le p\le1`$ and sufficiently small $`\lvert\epsilon\rvert`$, with $`p+\epsilon^2\gt 0`$. At the origin $`T_\eta=\infty`$. The same-marginal IID clock is the case $`p=1/2`$ and has deadline $`\Theta_\eta(q)`$. Here the unknown initial state is fixed independently of the clock, and the confidence includes the clock randomness.

## Model and dark states

Use $`H=A\otimes I+(1+1/q)I\otimes A`$, with $`A`$ the cycle adjacency matrix. The four free readout rows are $`F_j=\langle v_j\rvert e^{-iHs_j}`$ with $`s_j=(j-1)/16`$ for $`j=1,\ldots,4`$. The burst no-click operator in its interaction picture is $`B=(I-F_4^\dagger F_4)\cdots(I-F_1^\dagger F_1)`$. A burst followed by a gap $`g`$ maps the pre-burst state to the next pre-burst state by $`e^{-iHg}B`$. The test times are the burst start times plus their offsets. Place the first burst at time zero.

The clock has gaps $`a=4\pi q/11`$ and $`b=b_0+\epsilon`$, where $`b_0=7\pi q/11`$. It repeats the previous gap with probability $`p`$ and otherwise switches. Use the uniform stationary marginal, including at the endpoint $`p=1`$. Let $`K=e^{-iHa}`$. The joint energy labeled $`i,j\in\{-1,0,1\}`$ is $`E_{ij}=2[i+(1+1/q)j]`$. Thus $`e^{-iH(a+b_0)}=I`$ and

```math
K_{ij}=e^{-8\pi i(2i+3j)/11}.
```

These nine phases are distinct. At $`p=\epsilon=0`$ there are two deterministic schedules, equally weighted. The dark subspace for the one starting with $`a`$ is $`D_a=\ker[F;FK]`$, and for the one starting with $`b_0`$ it is $`D_b=\ker[F;FK^{-1}]=KD_a`$. Each has dimension 8. The common dark subspace is

```math
D_a\cap D_b=\ker[F;FK;FK^{-1}],\qquad \dim(D_a\cap D_b)=4 .
```

An explicit basis of the common dark space is given by the last four columns of $`[FK^{-1};F;FK;FK^2]^{-1}`$. A perfect alternating cycle has identity free evolution. Its no-click map fixes its dark subspace, and its bright complement has norm strictly below one. Indeed, norm equality for a cycle holds exactly when every free readout in that cycle vanishes. The cycle and its adjoint fix the dark subspace, so it reduces the cycle.

## Uniform rank proof

The two square matrices needed for the survival bounds are

```math
R=[F;FK;FK^2;FK^3],\qquad
M=[F;FK;FH;FKH].
```

Both have smallest singular values bounded below uniformly over the allowed $`q`$. First set all offsets to zero, keeping $`K`$ fixed. Replace the four plaquette rows in each block by the tensor products of the one-dimensional sum and difference rows $`\langle0\rvert+\sigma\langle1\rvert`$, where $`\sigma=\pm1`$. The sum row has support on cycle labels $`0,+1`$; the difference row has support on $`0,-1`$. Their projections onto the common zero-energy sector are orthogonal and nonzero. The four tensor-product rows therefore generate mutually orthogonal four-dimensional sectors under $`K`$ and $`H`$. Each row has nonzero weight at all four joint labels in its sector.

For $`R`$, the sector matrix is Vandermonde on four distinct phases $`1,x,y,xy`$ and is invertible. For $`M`$, remove the nonzero column weights. The phase multipliers are $`x=e^{-16\pi i\sigma/11}`$ and $`y=e^{-24\pi i\tau/11}`$. The energy increments are $`u=2\sigma`$ and $`v=2(1+1/q)\tau`$. The four rows evaluate $`1,k,E,kE`$ at the four label pairs. Their determinant is $`v^2y(x-1)^2-u^2x(y-1)^2`$. The first term has strictly greater modulus since $`\lvert v\rvert\ge\lvert u\rvert`$ and $`\lvert x-1\rvert\gt \lvert y-1\rvert`$. This also holds at the limiting anisotropy $`1/q=0`$.

For nonzero offsets every matrix entry at fixed $`q`$ can be written as a Laurent polynomial with algebraic coefficients in $`z=e^{-i/(8q)}`$. At $`z=1`$ the determinant is the invertible zero-offset determinant. Hermite–Lindemann implies $`z`$ is transcendental, so the determinant remains nonzero. At the limiting anisotropy use $`z=e^{-i/8}`$ and the same argument. The rank bounds are uniform by continuity in $`1/q`$ on the compact set consisting of the allowed values and their limit, while keeping the displayed $`K`$ fixed. Replacing $`K`$ by $`K^{-1}`$ or shifting all powers of $`K`$ in $`R`$ preserves the corresponding rank bounds by applying a unitary on the right and permuting rows. The exact dark dimensions follow from the independence of the applicable row subsets of shifted $`R`$.

## Four bursts suffice to bound the joint rate

A word of three gaps specifies four bursts. For any fixed word let $`w`$ contain the 16 free readout amplitudes, and let $`c`$ contain the actual first-click amplitudes on the unnormalized no-click trajectory. In the common interaction picture let $`f_j`$ denote the free readout row at the actual time of test $`j`$. Iterating the measurement updates gives $`w_j=c_j+\sum_{k\lt j}(f_j f_k^\dagger)c_k`$. Hence $`\|w\|\le16\|c\|`$. The total detection probability along the word equals $`\|c\|^2`$. This lets a rank bound on free readouts control the sequential measurement, including the backaction from earlier misses.

**Repeats.** Condition on the previous gap label, say $`a`$. The words $`bab,aba,bba`$ have probabilities $`(1-p)^3,p(1-p)^2,p(1-p)^2`$. At $`\epsilon=0`$ their free readouts together sample all powers $`K^{-2},K^{-1},I,K`$. The previous label $`b`$ gives the reflected words and powers. The shifted four-power stack has a uniform lower singular value, which persists under the perturbation $`\epsilon`$. Thus when $`p\le1/2`$ the conditional four-burst click probability for every unit input is at least $`c_1p`$. For $`p\ge1/2`$ use the word that repeats the previous label three times, with probability at least $`1/8`$. Its four powers are consecutive and give a fixed positive lower bound.

**Detuning.** For $`p\le1/2`$ take the all-switching word, with probability at least $`1/8`$ conditioned on either previous label. For first gap $`g\in\{a,b\}`$ define $`G_\epsilon=[F;F e^{-iHg}]`$. The four-burst readout stack is $`[G_\epsilon;G_\epsilon e^{-iH\epsilon}]`$, since the two-gap physical time is $`\pi q+\epsilon`$. Subtract the first pair of bursts from the second and divide the difference by $`\epsilon`$. This converges uniformly to the full-rank stack $`[G_0;-iG_0 H]`$. Its second half uses the same $`H`$ for both starting labels. The original stack therefore has smallest singular value at least $`c\lvert\epsilon\rvert`$. The conditional four-burst click floor is $`c_2\epsilon^2`$.

The larger of the two lower bounds is at least a constant times $`p+\epsilon^2`$. Iterating the bound on disjoint blocks, conditional on the past and the retained state, gives survival at most $`(1-c(p+\epsilon^2))^m`$ after $`m`$ complete blocks.

For the converse start in a unit vector in $`D_a\cap D_b`$. The probability of a repeat among the first $`n`$ gaps is at most $`np`$. Along a no-repeat history either starting phase applies. Its perturbed two-burst cycle differs in norm from the unperturbed one by $`O(\lvert\epsilon\rvert)`$. At the origin the cycle fixes its dark space and strictly contracts its bright complement, with a uniform contraction bound by compactness. For the unnormalized state on the perturbed trajectory, the bright component is bounded by the recursion $`y_{k+1}\le r y_k+C\lvert\epsilon\rvert`$, $`r\lt 1`$, $`y_0=0`$. The click amplitude map of a pair of bursts vanishes on the original dark space at the origin and changes by $`O(\lvert\epsilon\rvert)`$. The probability of a click through $`n`$ gaps on the alternating history is consequently at most $`C(n+1)\epsilon^2`$. Including repeat words gives $`np+C(n+1)\epsilon^2`$. The same initial state applies to both starting labels.

Every start-to-start gap is between positive constants times $`q`$. The terminal burst adds at most $`3/16`$. Thus every clock realization has completed $`m`$ blocks by $`O(mq)`$, and by time $`t`$ it has started at most $`1+\lfloor t/\min(a,b)\rfloor`$ bursts. For $`p+\epsilon^2`$ bounded away from zero, the initial burst alone has a 12-dimensional no-click subspace, so the worst-state deadline is at least one minimum gap. These comparisons prove the stated law for a deterministic elapsed-time deadline. They charge all waits, including on runs that miss throughout.

## Axis gaps and finite checks

Let $`X_g=e^{-iHg}B`$, let $`\mathcal A_g(Y)=X_gY X_g^\dagger`$, and resolve the unnormalized density matrices by the previous gap. The one-gap positive transfer is

```math
\mathcal L(p,\epsilon)=
\begin{pmatrix}
p\mathcal A_a & (1-p)\mathcal A_a\\
(1-p)\mathcal A_b & p\mathcal A_b
\end{pmatrix}.
```

Its spectral gap is defined here as $`1-\rho(\mathcal L)`$, per gap. The same four-burst proof bounds it below by $`c(p+\epsilon^2)`$. Positivity gives $`\rho(\mathcal L(p,\epsilon))\ge(1-p)\rho(\mathcal L(0,\epsilon))`$, and the detuning-axis estimate below gives the matching upper bound.

- **Repeat axis.** Identify $`D_b`$ with $`D_a`$ by $`K`$. With $`J=P_{D_a}K\big\rvert_{D_a}`$, the first-order compression of the lift on its $`+1`$ eigenspace is $`\mathcal J-I`$, with $`\mathcal J(Y)=(JYJ^\dagger+J^\dagger YJ)/2`$. The lift has a positive eigenvalue at its spectral radius. Semisimplicity and first-order compression give $`1-\rho(\mathcal L(p,0))=p[1-\rho(\mathcal J)]+O(p^2)`$.
- **Detuning axis.** Let $`C_0=X_{b_0}X_a=I_{D_a}\oplus C_{\mathrm{br}}`$. Then $`C_\epsilon=e^{-iH\epsilon}C_0`$ and $`\rho(\mathcal L(0,\epsilon))=\rho(C_\epsilon)`$. The reversed cycle has the same spectrum by exchanging the factors. An eigenvector near eigenvalue 1 has bright component $`O(\epsilon)`$ by the bright resolvent. Since $`I-C_\epsilon^\dagger C_\epsilon=I-C_0^\dagger C_0`$ vanishes on $`D_a`$, its squared norm loss is $`O(\epsilon^2)`$. When an eigenvalue of the compressed Hamiltonian $`P_{D_a}H\big\rvert_{D_a}`$ is simple, its unit eigenvector $`d`$ gives the two-gap norm-squared loss coefficient $`z^\dagger(I-C_{\mathrm{br}}^\dagger C_{\mathrm{br}})z`$, with $`z=(I-C_{\mathrm{br}})^{-1}P_{D_a^\perp}Hd`$. The smallest such coefficient, divided by two, gives the per-gap slope in $`\epsilon^2`$ for the finite examples below. The uniform rank proof covers all $`q`$ without a simplicity premise.

| $`q`$ | Repeat-axis gap coefficient of $`p`$ | Detuning-axis gap coefficient of $`\epsilon^2`$ |
| ---: | ---: | ---: |
| 2 | 0.12403 | 1.32837 |
| 13 | 0.12456 | 0.62941 |
| 112 | 0.12458 | 0.54276 |
| $`\infty`$, limiting matrices | 0.12459 | 0.53191 |

The table gives per-gap spectral slopes. For example, at $`q=13`$ and $`(p,\epsilon)=(10^{-4},10^{-2})`$ the full clock lift gives $`(1-\rho)/(p+\epsilon^2)\approx0.38858`$. The proof gives bounds on this ratio throughout the local crossover and bounds on the elapsed deadline at every fixed confidence. The small-$`\lvert\epsilon\rvert`$ condition matters because $`\epsilon=\pi q`$ restores the exact alternating resonance at $`p=0`$.

## Exact deadline at finite parameters

Let $`L_g(t)`$ be the survival effect at a burst start when the outgoing gap $`g`$ is known and $`t`$ units of time remain. Let $`B_t`$ retain the initial burst probes whose offsets are at most $`t`$, and write $`U_g=e^{-iHg}`$. For $`0\le t\lt g`$ use $`L_g(t)=B_t^\dagger B_t`$. For $`t\ge g`$, with $`g'`$ the other gap, use

```math
L_g(t)=B^\dagger U_g^\dagger
   \big[pL_g(t-g)+(1-p)L_{g'}(t-g)\big]U_g B .
```

The worst-state survival is $`\lambda_{\max}((L_a(t)+L_b(t))/2)`$. The first $`t`$ for which that eigenvalue is at most $`1-\eta`$ is the exact deadline. One can restrict the search to the candidate test times $`ma+nb+s_j`$ with nonnegative integers $`m,n`$. This calculation includes the final partial burst when present.

## Reproduce the checks

The [verification guide](../verification/README.md#two-gap-markov-clock) runs the numerical sweep and the independent interval rank certificate. The latter certifies positive singular-value floors across $`0\le1/q\le1/2`$ at fixed $`K`$. The [learning bridge](../learning/MARKOV_CLOCK_BRIDGE.md) develops the ordered burst and the classical gap label from the measurement formalism.

## Connection and scope

[Quantum-First-Detection-Cadence](https://github.com/GoGoKo699/Quantum-First-Detection-Cadence/tree/6051853268c3ae48889d2769d38369d032e6916a) supplies the torus, sequential site probes and the worst-input elapsed-deadline observable. [Quantum-Recurrence-Clock-Correlations](https://github.com/GoGoKo699/Quantum-Recurrence-Clock-Correlations/tree/fb58a5042ca2594bb700fffd7e2cee7e910b02ac) supplies the stationary repeat/switch comparison with matched marginals and the density lift. The four-burst rank estimates establish their joint consequence. The unknown-state observable is the largest eigenvalue of the averaged survival effect. The return observable of the clock repository uses detector-prepared states and a different survival-trace identity.

The comparison with Kessler, Barkai and Ziegler concerns first detection with IID intervals and moments for a specified target and preparation. Yin et al. study near-resonant fixed sampling and return-time statistics. The present result concerns correlated binary intervals, sequential plaquette tests and a fixed-confidence elapsed time uniform over initial states. [Kessler, Barkai and Ziegler](https://doi.org/10.1103/PhysRevA.103.022222) · [Yin et al.](https://arxiv.org/abs/2506.19832)

A common reading is Hamazaki, Mochizuki, Oshima and Fuji, *An introduction to monitored quantum systems and quantum trajectories: spectrum, typicality, and phases*, accepted version arXiv:2512.19922v2. Sections 2.1, 2.3 and 3.1 cover projective measurements, unnormalized outcome maps and composition of the no-click trajectory. This supports both the ordered four-probe burst and the lift with a classical clock label. [Accepted version](https://arxiv.org/abs/2512.19922v2) · [Published version](https://doi.org/10.1093/ptep/ptag055)
