# Detector geometry, timing error, and prior work

[Model](model.md) · [Footprint](footprint.md) · [Fixed cadence](fixed-cadence.md) · [Optimized timing](optimized-timing.md)

## The number of tests on an adjacent plaquette

The [random-wait protocol](optimized-timing.md) gives a fixed-confidence upper bound of $`O_p(L^6)`$ individual site tests on $`C=\{0,1\}^2`$ for $`0\lt |\delta|\leq\delta_L`$. That dependence on $`L`$ is unavoidable on this layout, even with unrestricted waits. The explicit upper bound on elapsed time is $`O_p(L^8/|\delta|)`$ in the same detuning range.

To prove the test bound, choose the normalized joint energy eigenvector

```math
\psi(x,y)=\frac{2}{L}\sin\!\left(\frac{2\pi(x-1/2)}{L}\right)
                        \sin\!\left(\frac{2\pi(y-1/2)}{L}\right).
```

For all $`v\in C`$, $`|\psi(v)|^2=\kappa_L^2/4`$, where $`\kappa_L=4\sin^2(\pi/L)/L`$ is the least restriction singular value from the [model](model.md#plaquette-visibility). Consider any no-click branch with at most $`N`$ tests up to the deadline. Let $`a_j`$ be its actual unnormalized click amplitude at test $`j`$. Let $`f_j`$ be the amplitude at the same site and time for the freely evolved input. Write $`u`$ for the freely evolved final vector and $`z`$ for the surviving final vector. Free evolutions preserve their mutual overlap. Each removal along the no-click branch changes that overlap by $`-\overline{f_j}a_j`$. Consequently the total click probability $`P_{\rm click}`$ obeys

```math
P_{\rm click}=1-\|z\|^2
=2\operatorname{Re}\sum_{j=1}^N\overline{f_j}a_j-\|u-z\|^2,
\qquad
\sum_{j=1}^N |a_j|^2=P_{\rm click}.
```

Cauchy–Schwarz gives $`P_{\rm click}\leq4\sum_j|f_j|^2`$, the quantum union bound in the free interaction picture. [Gao](https://doi.org/10.1103/PhysRevA.92.052331) · [O’Donnell and Venkateswaran](https://arxiv.org/abs/2103.07827)

Our initial eigenvector thus gives $`P_{\rm click}\leq N\kappa_L^2`$. This holds separately for each draw of a randomized timing policy with a deterministic cap of $`N`$ tests. It also permits a policy that chooses the next test upon learning that the preceding tests gave no click. Achieving confidence $`p`$ therefore requires at least $`p/\kappa_L^2=\Omega_p(L^6)`$ tests on this particular plaquette. If the apparatus imposes elapsed separation $`h\gt 0`$ between successive individual tests, it also requires time at least $`h(\lceil p/\kappa_L^2\rceil-1)`$.

The size-dependent upper bound requires the split gaps to remain separated from the gaps between different isotropic energies. The [explicit detuning range](model.md#fourier-sectors) enforces this ordering. A general elementary bound is $`g_L\geq8^{1-\varphi(L)/2}`$, where $`\varphi`$ is Euler's totient. Every nonzero difference between isotropic energies is an algebraic integer in the real cyclotomic field of degree $`\varphi(L)/2`$. Its field norm is a nonzero integer and each conjugate has magnitude at most eight. This bound supplies an explicit range, and a useful larger range can be computed from the finite isotropic spectrum. The [time converse](footprint.md#short-deadlines-on-an-isotropically-dark-state) gives an elapsed lower bound of order $`L^2/|\delta|`$ for every four-site layout. The matching count of tests applies to the adjacent plaquette. Other four-site geometries can have different restriction singular values.

## Timing errors

### A timing error independent of the fresh random wait

Choose a fresh random prewait $`t`$ for each burst. Let the implemented prewait be $`t+J+\xi`$, where $`|\xi|\leq J`$ and $`\xi`$ is independent of the fresh draw conditional on the past. The shift $`J`$ keeps the implemented time nonnegative. The characteristic function of the wait on an energy difference $`\omega`$ acquires the factor $`e^{-i\omega J}\mathbb E(e^{-i\omega\xi}\mid\text{past})`$. Its modulus is at most one. The damping of off-diagonal energy blocks in the [averaged detection proof](optimized-timing.md) therefore still holds even when the error law changes with the past. The additional elapsed time is at most $`2J`$ per burst. At fixed $`L`$, errors as large as $`J=O_L(|\delta|^{-1})`$ satisfy the same deadline scaling under this conditional independence assumption.

### Errors that may depend on the requested times

For a single burst let $`\gamma`$ bound the sum of the absolute timing errors in its waits and internal intervals. Every implemented interval is assumed nonnegative. Model the tests with orthogonal registers recording each possible first click or survival. The norm distance between the ideal and implemented vectors in these registers is bounded by $`\|H_\delta\|\gamma`$. Indeed, at an interval error $`e`$ the unitary changes in operator norm by at most $`\|H_\delta\||e|`$. Substituting one interval at a time gives the bound for the entire burst, since the test records define isometries. The same estimate holds for the projection onto click records.

If the unperturbed burst has click probability at least $`q_L`$ averaged over its prewait for every input, the reverse triangle inequality in the space of square-integrable click vectors gives implemented probability at least

```math
\bigl(\sqrt{q_L}-\|H_\delta\|\gamma\bigr)_+^2,
\qquad x_+=\max\{x,0\}.
```

This argument is conditional on the input and history of each burst, and the errors may depend on the current requested times. In particular, $`\gamma\leq\sqrt{q_L}/(2\|H_\delta\|)`$ ensures success probability at least $`q_L/4`$. The nominal construction gives $`q_L\geq c\kappa_L^2`$ with a numerical constant $`c\gt 0`$. Hence a sufficiently small constant times $`L^{-3}`$ is a sufficient absolute error budget per burst throughout the stated detuning range. The extra elapsed time is bounded by this same interval-error budget.

This tolerance also gives a finite random clock. Use a uniform grid of $`2^b`$ points in place of each of the two uniform draws on $`[W,2W]`$. Coupling each draw to its rounded-down value gives a total prewait error at most $`2W/2^b`$. Taking $`b=\lceil\log_2(2W/\gamma)\rceil`$ is sufficient, so $`O(\log(L^5/|\delta|))`$ independent bits per burst suffice at the explicit random-wait bound. The rounded schedule retains the same worst-case elapsed time and test-count orders.

### Small timing errors near the short fixed cadence

The inverse-square lower bound persists under sufficiently small bounded deviations from the fixed nonaliasing cadence, even if the delays vary from cycle to cycle. Let $`D`$ be the sum of all isotropic energy eigenspaces' dark subspaces for $`C`$, and put $`B=D^\perp`$. Each isotropic evolution preserves both spaces, and every site test acts as the identity on $`D`$ and preserves $`B`$ on a miss. The nominal no-click period map restricted to $`B`$ has spectral radius less than one by the [unit-circle argument](fixed-cadence.md). Some fixed number of periods, grouped into a block, then has isotropic no-click norm on $`B`$ at most $`q_0\lt 1`$.

If every interval changes by at most a sufficiently small constant, independent of $`\delta`$, the isotropic no-click map on $`B`$ for any such block has norm at most a common $`q\lt 1`$. This follows by the same telescoping estimate in the intervals. The blocks have bounded duration and duration bounded away from zero. At the implemented times the detuned and isotropic block maps differ by $`O_L(|\delta|)`$ in norm, both for their no-click maps and for their stacked click amplitudes. Starting in $`D`$, let $`b_j`$ denote the norm of the unnormalized surviving bright component at the start of block $`j`$. Then $`b_{j+1}\leq q b_j+O_L(|\delta|)`$, so $`b_j=O_L(|\delta|)`$ uniformly. The isotropic click map annihilates $`D`$. The norm of all click amplitudes within the detuned block is therefore $`O_L(|\delta|)`$. Adding probabilities for disjoint blocks gives $`P_{\rm click}\leq O_L((T+1)\delta^2)`$ by any time $`T`$, including a final partial block. This proves the robust lower bound. A matching upper bound under arbitrary variations of the short cadence would require further control of the surviving dynamics.

## Relation to earlier results

- Graph controllability identifies static site sets by the restrictions of degenerate eigenspaces. Notarstefano and Parlangeli give Cartesian-product layouts for observability of simple tori. Li, Li, Liu, and Hu give exact control-node placement for torus grid Laplacians. The footprint theorem uses this connection and gives a direct Fourier proof for the even square torus. Its dynamical extension quantifies an elapsed detection deadline at each installed footprint. [Notarstefano and Parlangeli](https://skoge.folk.ntnu.no/prost/proceedings/ifac11-proceedings/data/html/papers/3618.pdf) · [Li et al.](https://doi.org/10.1109/TAC.2026.3698015)
- Thiel and coauthors characterize eventual dark and bright subspaces. Liu and coauthors describe diverging mean first transition times at fixed sampling when phases merge. Yin and coauthors study the corresponding finite-cap recurrence resonances. The present deadline ranges over all initial states and all permitted local timing schedules, with Hamiltonian anisotropy setting the small split even at a nonaliasing nominal period. [Thiel et al.](https://doi.org/10.1103/PhysRevResearch.2.043107) · [Liu et al.](https://doi.org/10.1103/PhysRevResearch.2.033113) · [Yin et al.](https://arxiv.org/abs/2506.19832)
- Random probing removes sampling resonances in the first-detection experiments studied by Kessler, Barkai, and Ziegler. Del Vecchio Del Vecchio and Majumdar optimize a random projective detection rate on an all-to-all hopping graph. Our wait distribution supplies a uniform per-burst success bound on a fixed local layout, paired with an elapsed-time lower bound for any allowed timing. [Kessler, Barkai, and Ziegler](https://doi.org/10.1103/PhysRevA.103.022222) · [Del Vecchio Del Vecchio and Majumdar](https://doi.org/10.1088/1751-8121/ae34fe)
- [Quantum-Recurrence-Clock-Correlations](https://github.com/GoGoKo699/Quantum-Recurrence-Clock-Correlations/blob/fb58a5042ca2594bb700fffd7e2cee7e910b02ac/science/model.md) fixes the Hamiltonian and the marginal distribution of the waiting intervals, prepares the initial state in the detector subspace, and studies how serial correlations change capped mean recurrence. The torus deadline fixes a detector budget and guarantees detection for any initial state while optimizing the actual interrogation times.
