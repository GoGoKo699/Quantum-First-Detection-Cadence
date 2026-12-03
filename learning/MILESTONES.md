# Project understanding map

The first **11 background milestones** build the operational model, from one site test to a worst-case deadline. The **19 narrative milestones** use that model to derive the footprint thresholds, the universal time lower bound, the two timing laws, and their joint interpretation. Each milestone identifies earlier dependencies and the scientific step it supports. Read the [anchor bridge](FIRST_DETECTION_BRIDGE.md) alongside the map.

For the Markov-clock application, use the [measurement and clock bridge](MARKOV_CLOCK_BRIDGE.md) with M03–M05 for outcome maps, M19–M22 for dark-mode leakage, and M24 and M26 for the conditional click bound and elapsed time.

## Background and preliminaries

### M01 One particle on a periodic lattice

**Question.** What does the walker state describe?

**Target.** Represent one particle by a normalized vector of amplitudes on sites and identify a site occupation probability as a squared amplitude.

**Dependencies and connection.** This is the starting point. The site basis gives the detector its physical address. [Model](../science/model.md)

### M02 The hopping Hamiltonian

**Question.** How does a particle spread from one site?

**Target.** Read off horizontal and vertical hop amplitudes from $`H_\delta`$ and identify their difference as the control parameter.

**Dependencies and connection.** M01. Free propagation under $`H_\delta`$ sets the relative phases that a detector can resolve. [Model](../science/model.md)

### M03 One binary site test

**Question.** What happens after the detector stays silent?

**Target.** Use $`P_v`$ for the click outcome and $`Q_v=I-P_v`$ for the null outcome. Explain the back action of a local null result on a coherent state.

**Dependencies and connection.** M01–M02. Projective back action changes the input to the next free flight. [Anchor bridge](FIRST_DETECTION_BRIDGE.md#translate-the-notation)

### M04 An unnormalized history

**Question.** How do several silent tests combine?

**Target.** Propagate the unnormalized vector through the time-ordered sequence of null projections and free evolutions. Its squared norm gives the joint probability of the null history.

**Dependencies and connection.** M03. Keeping the norm allows a single product to track long sequences. [Fixed cadence](../science/fixed-cadence.md)

### M05 The first-click distribution

**Question.** What probability belongs to a particular test?

**Target.** Obtain the probability of a first click at test $`j`$ from the difference of survival weights immediately before and after that test.

**Dependencies and connection.** M04. The sum of these losses gives cumulative detection by a chosen deadline. [Anchor bridge](FIRST_DETECTION_BRIDGE.md)

### M06 Fourier modes on a cycle

**Question.** Why can the lattice evolution be solved explicitly?

**Target.** Recognize the cycle's plane waves and calculate their energies from the two shifted amplitudes.

**Dependencies and connection.** M01–M02. Signed momenta with equal cosine provide a basic source of spectral multiplicity. [Footprint](../science/footprint.md)

### M07 Joint modes of the square torus

**Question.** What do the normal modes look like in two dimensions?

**Target.** Form tensor products of the two cycle modes and add their weighted axis energies.

**Dependencies and connection.** M06. A pair of axis energies specifies a joint eigenspace, preparing the distinction between energy degeneracy and the degeneracy that survives detuning. [Footprint](../science/footprint.md)

### M08 Energy phases at a sampling interval

**Question.** When can different energies look identical to a periodic detector?

**Target.** Compare energies through their one-period phases and identify when two phases coincide.

**Dependencies and connection.** M04, M07. A nonaliasing condition lets a unimodular vector of a no-click period be identified with a Hamiltonian eigenspace. [Fixed cadence](../science/fixed-cadence.md)

### M09 Exact darkness

**Question.** How can an evolving state avoid every installed detector?

**Target.** Show that an energy eigenvector whose amplitudes vanish on the installed sites loses no norm under every allowed test.

**Dependencies and connection.** M03, M07. One such vector defeats a uniform detection guarantee regardless of timing. [Footprint](../science/footprint.md)

### M10 A one-period contraction

**Question.** What information does a period operator retain?

**Target.** View the periodically repeated no-click map as a contraction and interpret its powers as successive survival maps.

**Dependencies and connection.** M04, M08. Its norm controls finite-time survival. Its eigenvalues identify indefinitely surviving and slowly decaying directions. [Fixed cadence](../science/fixed-cadence.md)

### M11 The operational objective

**Question.** What must a first-detection guarantee quantify?

**Target.** Specify the fixed site budget, arbitrary unknown initial state, required click probability, and elapsed time up to that confidence. Explain how a randomized timing guarantee averages only over the protocol's private choices.

**Dependencies and connection.** M05, M09–M10. These ingredients define the minimax resource question. [Model](../science/model.md)

## Narrative and innovation

### M12 The large isotropic degeneracy

**Question.** Where does the first footprint obstruction come from?

**Target.** Count the $`2L-2`$ plane waves with zero isotropic energy on an even torus by pairing opposite cosine values and accounting for the two singleton momenta.

**Dependencies and connection.** M07, M09. The restriction to fewer site amplitudes has a nontrivial kernel on this eigenspace. [Footprint](../science/footprint.md)

### M13 An observing two-row layout

**Question.** How can $`2L-2`$ installed sites suffice at isotropy?

**Target.** Explain how one full row separates horizontal momenta, and how consecutive samples on a neighboring row resolve the remaining vertical pairs by a Vandermonde argument.

**Dependencies and connection.** M06–M07, M12. The construction attains the dimension lower bound with a fixed placement. [Footprint](../science/footprint.md)

### M14 The first-order splitting

**Question.** Which degeneracy does vertical anisotropy lift?

**Target.** Track each isotropic energy group into sectors labeled by the vertical axis energy. Distinct slopes within a group generate gaps of order $`\lvert\delta\rvert`$ at fixed $`L`$.

**Dependencies and connection.** M07, M12. These gaps supply the inverse-detuning beat time. [Footprint](../science/footprint.md)

### M15 The plaquette restriction

**Question.** Why are four adjacent corners enough to resolve the split eigenspaces?

**Target.** Build the restriction matrix as the tensor product of two adjacent-site restrictions. Each resolves the corresponding pair of opposite momenta by Fourier independence.

**Dependencies and connection.** M06–M07, M14. The four-site restriction is injective on every joint eigenspace, and some of those spaces have dimension four. [Footprint](../science/footprint.md)

### M16 Eventual observability

**Question.** How does a spatial rank test affect repeated detection?

**Target.** Combine nonaliasing with loss accounting to show that a unit-modulus eigenvector of the period operator would have to vanish on every visited site.

**Dependencies and connection.** M08–M10, M13, M15. If each energy eigenspace is observed, period powers contract and eventual detection is certain. [Footprint](../science/footprint.md), [Fixed cadence](../science/fixed-cadence.md)

### M17 Compare whole detector records

**Question.** How can a time lower bound cover different test schedules?

**Target.** Embed the first-click histories and the surviving history in orthogonal output spaces, and bound the change in the complete output when only the Hamiltonian changes.

**Dependencies and connection.** M04–M05, M11. Orthogonal records preserve norms and make a Duhamel bound apply to the whole physical trajectory. [Optimized timing](../science/optimized-timing.md)

### M18 The universal inverse-detuning lower bound

**Question.** Why must every timing strategy wait at least on the splitting scale?

**Target.** Start from an isotropic dark state for the fixed installed set and derive a click-probability upper bound of order $`\delta^2 T^2`$ by time $`T`$.

**Dependencies and connection.** M12, M17. Arbitrary waiting and private timing randomization still obey the bound. [Optimized timing](../science/optimized-timing.md)

### M19 The isotropic dark part of a fixed period

**Question.** What happens to the dark modes inside the period operator?

**Target.** Identify the span of its unimodular modes and explain why the dark subspace reduces the contraction at isotropy.

**Dependencies and connection.** M10, M16. Separation from the damped block controls how the slow eigenvectors move for small detuning. [Fixed cadence](../science/fixed-cadence.md)

### M20 Small mixing gives quadratic loss

**Question.** Why does at least one slow fixed-period state lose only order $`\delta^2`$ probability per cycle?

**Target.** Use the bounded resolvent on the damped block to explain why a perturbed dark eigenvector picks up only order $`\lvert\delta\rvert`$ of bright amplitude.

**Dependencies and connection.** M19. The lost probability is the squared norm of the click amplitudes. [Fixed cadence](../science/fixed-cadence.md)

### M21 The corresponding leakage lower bound

**Question.** Can a fixed-period eigenmode leak at a smaller order?

**Target.** Explain how a residual smaller than the split phase gap would force the mode into a single joint eigenspace where the plaquette has injective restriction.

**Dependencies and connection.** M14–M15, M19–M20. This rules out a slower eigenmode and gives the other inequality for the spectral gap. [Fixed cadence](../science/fixed-cadence.md)

### M22 From spectral gap to deadline

**Question.** How does inverse-square spectral decay become a uniform time law?

**Target.** Use a slow eigenvector for the lower bound and a dimension-dependent uniform bound on powers of contractions for the upper bound.

**Dependencies and connection.** M10–M11, M20–M21. The passage from spectral radius to finite powers handles possible nonnormality. [Fixed cadence](../science/fixed-cadence.md)

### M23 A wait as a spectral measurement resource

**Question.** What does a time-averaged site test do to interference?

**Target.** Derive the averaged phase factor for a uniform wait window. Identify the scale of window that suppresses inter-energy terms.

**Dependencies and connection.** M14–M15, M18. Observable within-energy components can now contribute uniformly to the click probability. [Optimized timing](../science/optimized-timing.md)

### M24 Turn one burst into a uniform guarantee

**Question.** How can a lower bound on one click probability survive an unknown previous history?

**Target.** Apply the spectral block estimate to the conditional state at the start of each new burst, and multiply the resulting no-click bounds.

**Dependencies and connection.** M04–M05, M11, M15, M23. A finite number of bursts at fixed size and confidence attains the inverse-detuning deadline. [Optimized timing](../science/optimized-timing.md)

### M25 Choose a deterministic long period

**Question.** Can timing work with a single detuning-dependent interval?

**Target.** Understand how avoiding finitely many near-alias phase arcs produces a long period with a uniform joint-phase separation.

**Dependencies and connection.** M08, M14–M16, M22. The same four detectors then produce a uniform contraction after a fixed number of repeated periods. [Optimized timing](../science/optimized-timing.md)

### M26 Charge the full burst

**Question.** What changes when consecutive site tests have positive physical gaps?

**Target.** Relate the freely predicted site amplitudes to the actual first-click amplitudes by accounting for earlier removals. Charge the gaps in the physical deadline.

**Dependencies and connection.** M04, M17, M23–M24. A bounded triangular relation preserves the useful detection estimate up to a constant factor. [Optimized timing](../science/optimized-timing.md)

### M27 The footprint and deadline frontier

**Question.** How does the best time change when more sites can be installed?

**Target.** Explain the impossible regime below four sites, the inverse-detuning interval from four to $`2L-3`$ sites, and the bounded-time regime starting at $`2L-2`$ sites.

**Dependencies and connection.** M12–M18, M24–M26. Combining the site-based lower bounds and the schedules gives a fixed-confidence resource law. [Model](../science/model.md), [Footprint](../science/footprint.md), [Optimized timing](../science/optimized-timing.md)

### M28 Size, calibration, and perturbations

**Question.** Which quantities can change the constants in the time law?

**Target.** Trace the dependence on spectral spacing, the least singular value of the site restriction, and timing control. Keep the limit at fixed lattice size explicit.

**Dependencies and connection.** M14–M15, M21, M23–M27. The dependence on these physical quantities sets the scope of near-isotropy extrapolation. [Scope and prior work](../science/scope-and-prior-work.md)

### M29 Interpret the finite checks

**Question.** What does a finite numerical experiment establish?

**Target.** Compare rescaled deadline values and spectral losses for small sizes and both signs of the anisotropy. Explain how a worst-state deadline can be observed through the largest singular value of a survival map.

**Dependencies and connection.** M20–M27. The finite checks test the stated behavior in explicit instances and give a reproducible check on implementation. [Verification](../verification/README.md)

### M30 The complete timing result

**Question.** What does the torus example teach about local quantum detection?

**Target.** Reconstruct the argument from geometric darkness and energy splitting through the fixed-period leakage and the optimal elapsed-time converse. Identify the fixed installed footprint, arbitrary input, and fixed-confidence deadline as the assumptions that join the results.

**Dependencies and connection.** M11, M27–M29. The convergence of static geometry, coherent accumulation, and monitoring back action explains why the same detector array has two different timing laws. [Model](../science/model.md), [Scope and prior work](../science/scope-and-prior-work.md)
