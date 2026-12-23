# Quantum-inspired optimisation index

Find classical software that borrows a specific idea from quantum mechanics to solve an optimisation problem. Each project links to its repository and to the method in its documentation, source code or research paper.

**Start with your objective.** For a quadratic unconstrained binary optimisation (QUBO) or Ising problem, try simulated bifurcation or simulated quantum annealing. For a spin glass on a nearly two-dimensional graph, look at SpinGlassPEPS.jl. For a continuous function that you can evaluate but cannot differentiate, start with qpso.

## Implementations

<!-- projects:start -->

| Method | Project | Role | When to use it | Evidence |
| --- | --- | --- | --- | --- |
| Simulated quantum annealing | [OpenJij](https://github.com/Jij-Inc/OpenJij) | Sampler | Use SQASampler to vary the number of coupled Suzuki–Trotter slices in a transverse-field Ising simulation. | [Source](https://github.com/Jij-Inc/OpenJij/blob/main/openjij/sampler/sqa_sampler.py) |
| Simulated quantum annealing | [pqblocks-anneal-sqa](https://github.com/PQBlocks/simulated-quantum-annealing) | Sampler | Run path-integral Monte Carlo on coupled replicas of an Ising model using a Numba CPU kernel. | [Source](https://pqblocks.github.io/packages/anneal-sqa/) |
| Local quantum annealing | [localquantumannealing](https://github.com/josephbowles/localquantumannealing) | Solver | Minimise Ising energy by gradient descent over a product-state approximation to quantum annealing. | [Source](https://arxiv.org/abs/2108.08064) |
| Variational quantum annealing | [Variational Neural Annealing](https://github.com/VectorInstitute/VariationalNeuralAnnealing) | Research code | Reproduce the authors’ quantum annealing experiments with recurrent neural network wave functions on spin glasses. | [Source](https://arxiv.org/abs/2101.10154) |
| Simulated bifurcation | [pqblocks-bifurcation](https://github.com/PQBlocks/simulated-bifurcation) | Solver | Compare ballistic and discrete oscillator dynamics on the same dense Ising or QUBO instance. | [Source](https://pqblocks.github.io/packages/bifurcation/) |
| Simulated bifurcation | [pqblocks-sparse-bifurcation](https://github.com/PQBlocks/sparse-bifurcation) | Solver | Use discrete bifurcation with compressed sparse row storage when most pairs of spins are uncoupled. | [Source](https://pqblocks.github.io/packages/sparse-bifurcation/) |
| Simulated bifurcation | [Simulated Bifurcation for Python](https://github.com/bqth29/simulated-bifurcation-algorithm) | Solver | Express a quadratic objective in Python and run coupled oscillator trajectories in PyTorch on a CPU or GPU. | [Source](https://github.com/bqth29/simulated-bifurcation-algorithm/blob/main/README.md) |
| Tensor network contraction | [SpinGlassPEPS.jl](https://github.com/euro-hpc-pl/SpinGlassPEPS.jl) | Solver | Use projected entangled pair states to guide a branch-and-bound search for low-energy spin configurations on quasi-2D graphs. | [Source](https://euro-hpc-pl.github.io/SpinGlassPEPS.jl/dev/) |
| Quantum-inspired evolution | [pqblocks-qiea](https://github.com/PQBlocks/quantum-inspired-evolutionary) | Solver | Sample binary candidates and rotate the probability amplitudes of each simulated Q-bit towards the best observed solution. | [Source](https://github.com/PQBlocks/quantum-inspired-evolutionary/blob/main/README.md) |
| Quantum particle swarm | [qpso](https://github.com/ngroup/qpso) | Solver | Optimise a bounded continuous function with the QDPSO particle update derived from a delta potential well. | [Source](https://github.com/ngroup/qpso/blob/master/README.md) |

<!-- projects:end -->

## How projects qualify

A project needs publicly inspectable code, a concrete optimisation objective and a documented link between the search algorithm and a quantum model or representation. For example, simulated bifurcation evolves classical oscillators inspired by quantum bifurcation machines. For a package with multiple algorithms, only the method named in the table is in scope.

An Ising or QUBO interface alone does not qualify a project. The index excludes hardware-only services, generic circuit simulators and projects that only prepare instances or measure results. Inclusion makes no claim of quantum advantage or guaranteed optimality.

**Comparison tools.** The [broader PQBlocks optimisation catalogue](https://pqblocks.github.io/packages/optimization/) also covers classical simulated annealing, adaptive temperature schedules, population annealing and parallel-trial digital annealing. Its QUBO converters and benchmark harness can help compare methods. These six projects are outside this index.

## Comparing results

Check how each solver counts a pair of spins and which sign it uses for the coupling. For example, the energy of a single edge with coefficient +1 and equal spins is +1 under the convention `E = J s₁ s₂` and −1 under `E = −J s₁ s₂`. Recompute returned solutions against the original objective, including any constant offset. Report the time budget, hardware, seeds and distribution of results across runs.

## Data and contributions

[projects.json](projects.json) contains one record per repository. To [suggest a project](CONTRIBUTING.md), include a primary source that explains how the method works. Run `python3 check.py --write` after editing the data, then `python3 check.py` to check the records and table offline. Reviewers verify source content and link availability separately.
