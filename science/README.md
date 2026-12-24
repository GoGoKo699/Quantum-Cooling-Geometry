# Scientific account

How accurately can a noisy physical register be initialized when entropy can leave only through selected reset contacts?

The result is an exact geometry-dependent lower bound for arbitrary local coherent control, with matching order for every nonempty contact set on a filled rectangular grid of fixed dimension. A single corner can match a whole face in accuracy order by locally compressing errors before each transfer. For independent bulk qubits, a contact assignment gives the exact optimum. For a clique served through one gateway, reversible compression beats every SWAP schedule and attains the optimal error order in the weak-noise regime. Every physical qubit is retained, and initialization includes removal of input-reference correlations.

Read in this order:

1. [Model and main statements](model.md): operations, independent noise, output convention, complete-channel error and scope.
2. [Causal converse](converse.md): the surviving tracial-qubit factor, terminal noise count and duration-independent bound.
3. [Geometry and constructions](geometry.md): exact SWAP replacement channel, fixed path contacts, optimal placement and cooled-face slabs.
4. [Cooling a grid](grid_cooling.md) develops a local compressor, accounts for all noisy transfers, and proves the distance law for arbitrary contact layouts and aspect ratios.
5. [Contact throughput](contact_throughput.md): exact arbitrary-control optimum, contact assignment, attaining SWAP/reset schedule and quadratic star bottleneck.
6. [Single-contact compression](single_contact_compression.md): exact routing benchmark, actual gate-cone converse, and a two-pass compressor with charged depth.
7. [Physical interpretation](interpretation.md): register size, spread versus clustered contacts, and dimensional scaling.
8. [Noise and task boundaries](noise_and_scope.md): a mixed-unitary extension, target-preserving counterexamples and physical-output requirements.

[Related work](../references/RELATED_WORK.md) credits prior one-port cooling and transport constructions. [Verification](../verification/README.md) documents finite channel calculations, reference-sensitive tests, trajectory checks and their limits.

For the channel-language prerequisites and a complete three-qubit example, start with the [Watrous 2018 bridge](../learning/WATROUS_BRIDGE.md). The [30 milestones](../learning/MILESTONES.md) join those foundations to the mechanism and constructions above.
