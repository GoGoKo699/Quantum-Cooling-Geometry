# Quantum Cooling Geometry

**How accurately can an entire noisy register be initialized through a few cold contacts?** On a filled rectangular grid of fixed dimension, add up the distances from each qubit to the nearest contact. This sum determines the best achievable error up to dimension-dependent constants, for every placement of the contacts.

With nonempty contact set $`S`$ and independent depolarization $`p`$ per site per round, write

```math
M=\sum_v\mathrm{dist}(v,S),
```

so the [grid theorem](science/grid_cooling.md) gives

```math
\boxed{\epsilon_*=\Theta_d(\min\{1,pM\}).}
```

The error is half the diamond distance to pure-zero replacement. Every physical qubit must be clean at the same time, including removal of correlations with an arbitrary reference.

**One cold corner matches a full cold face in accuracy order** on a cube with $`N=L^d`$ sites. At $`p=c/N^2`$ with fixed $`c\gt0`$ and $`d\ge2`$, the best SWAP-only schedule at that corner has limiting error $`1-e^{-c/4}`$. Local reversible compression reduces the error to order $`L/N`$ using the same qubits. The corner construction takes order $`N`$ rounds. A face can use parallel conveyors in order $`L`$ rounds.

[Proof and circuit](science/grid_cooling.md) · [Worked example](learning/WATROUS_BRIDGE.md#one-corner-or-a-full-edge) · [All results](science/README.md) · [Reproduce the checks](verification/README.md)

On a path the graph converse and a SWAP conveyor give explicit bounds

```math
\boxed{\displaystyle
\frac{1-(1-p)^M}{2}
\le\epsilon_*\le\min\{1,pM\}.}
```

The lower bound permits arbitrary prescribed local entangling gates and contact CPTP maps.

![Two paths with the same number of reset contacts: alternating contacts give distance sum 8, while clustering the contacts on one half gives distance sum 36.](figures/contact-layouts.svg)

The figure uses 16 qubits and 8 contacts. The [general comparison](science/interpretation.md#the-same-contact-count-different-layouts) gives a linear distance sum for alternating contacts and a quadratic one for clustered contacts.

## Results

| Geometry | Distance sum or optimal error scale | Scientific account |
|---|---|---|
| Any finite connected graph with nonempty contacts | Exact lower bound $`[1-(1-p)^M]/2`$ | [Causal converse](science/converse.md) |
| Any fixed contact set on a filled rectangular grid | $`\Theta_d(\min\{1,pM\})`$ | [Local compression and partition](science/grid_cooling.md) |
| Best placement of $`s`$ contacts on a cube of $`N`$ sites | Distance sum of order $`(N-s)(N/s)^{1/d}`$ | [Placement law](science/grid_cooling.md#how-many-contacts-to-install) |
| Any fixed contact placement on a chain | $`\epsilon_*=\Theta(\min\{1,pM\})`$ when $`M>0`$ | [Matching path construction](science/geometry.md#every-fixed-contact-placement-on-a-path) |
| One endpoint contact on an $`n`$-qubit chain, $`n\ge2`$ | $`\Theta(\min\{1,pn^2\})`$ | [Exact conveyor channel](science/geometry.md#a-one-contact-path-conveyor) |
| Best placement of $`m\lt n`$ contacts on a chain | $`\Theta(\min\{1,pn(n-m)/m\})`$; exact minimum distance sum also given | [Contact placement](science/geometry.md#optimally-placed-contacts-on-a-path) |
| Slab of thickness $`L\ge2`$ and $`N`$ qubits, one full cold face | $`\Theta(\min\{1,pN(L-1)\})`$ | [Slab construction](science/geometry.md#rectangular-slabs-with-one-full-cold-face) |
| Every site is a contact | Exact zero error after a final parallel reset | [Output convention](science/model.md#register-contacts-and-round-convention) |

Grid constants can depend on dimension. Missing edges can change the law, as the [shared-contact star](science/contact_throughput.md) illustrates.

## Run the grid controller

1. Bisect a longest side whenever both halves contain a reset site. In each terminal box, choose one contact. A singleton only needs a final reset.
2. Sweep the box along a path that visits each site once. This erases the input, including its reference correlations. Noise during the sweep can leave many excitations.
3. [Compress errors in parallel subboxes](science/grid_cooling.md#a-hierarchy-of-local-compressions). Gather the prescribed code wires on a short path through the contact and sweep that path. Repeat in progressively larger subboxes. Each transfer erases the code and leaves fresh, independent errors that the next stage can handle.
4. Start shorter box schedules later so they finish together. The controller uses predetermined nearest-neighbor layers, no extra wires and at most linear depth in register size. Its asymptotic constants can be large.

## Run the path conveyor

Use the supplied register with its known contact positions. For a single contact at the left end, number the sites from that end. In odd rounds SWAP sites 1 and 2, 3 and 4, and so on. In even rounds SWAP sites 2 and 3, 4 and 5, and so on. Let the stipulated noise act on every site after each SWAP layer, then reset the contact to zero. For a path with more than one site, stop after twice the number of sites minus one rounds. A single contact site by itself needs one reset round.

For several contacts, partition the path into contiguous nearest-contact cells, breaking ties consistently. Use the same alternating SWAP layers inside each cell, starting the numbering at its left edge and resetting its actual contact after every noise layer. Run all cells until twice the largest cell size in rounds, including the cycles in shorter cells. Return every qubit immediately after the final contact resets. Every original carrier has reached a contact and been discarded. The [age calculation](science/geometry.md#every-fixed-contact-placement-on-a-path) gives the error of the resulting replacement state. No measurement data or extra qubits are needed.

## Exact accuracy and an optimal reset schedule

Suppose the noncontact qubits $`B=V\setminus S`$ have no mutual graph edges. Assign each one to an adjacent reset contact, with $`\ell_s`$ qubits assigned to contact $`s`$. The optimum over **all allowed coherent controls, contact maps and durations** is

```math
\boxed{\displaystyle
\epsilon_*(G,S,p)=1-\max_f\prod_{s\in S}\prod_{j=1}^{\ell_s}\frac{1+(1-p)^j}{2}.}
```

A finite assignment calculation chooses the contact loads. Reset the contacts, then SWAP each data qubit once with its assigned contact and reset the contacts after every noisy layer. The schedule uses no extra qubits, has depth $`1+\max_s\ell_s`$, and replaces every input—including its reference correlations—by the stated diagonal product output. The [proof and resource account](science/contact_throughput.md) explain why entangling controls cannot improve the optimum in this model.

For one contact shared by $`m`$ leaves, every leaf is one edge from reset, yet

```math
\epsilon_* =1-\prod_{j=1}^{m}\frac{1+(1-p)^j}{2}
=\Theta\!\left(\min\{1,pm^2\}\right).
```

The quadratic cost comes from final waiting ages $`1,2,\ldots,m`$. Multiple contacts can reduce it by balancing their loads subject to the actual wiring. [Use the exact schedule planner](verification/README.md#exact-contact-assignment-and-schedule).

## Reversible compression through one reset contact

Connect a clique of $`m`$ bulk qubits to one reset contact through a single gateway. The best SWAP/reset schedule has final bulk ages $`1,3,\ldots,2m-1`$ and error of order $`\min\{1,pm^2\}`$. A two-pass reversible compressor uses the same contact and physical qubits to attain the optimal error

```math
\epsilon_*=\Theta_c(pm\log m),
\qquad 0\lt p\le c/m^2
```

for any fixed positive $`c`$ and sufficiently large bulk. At $`p=c/m^2`$, this error vanishes, while the exact SWAP/reset optimum tends to $`1-e^{-c/2}`$.

1. Refresh the bulk with the [gateway SWAP/reset schedule](science/single_contact_compression.md#exact-swap-benchmark). Discard all original carriers through the contact. Continue resetting that contact after every noise layer throughout the controller.
2. Partition the bulk into the prescribed blocks. In parallel, run the [fixed reversible compressor](science/single_contact_compression.md#a-reversible-compressor-with-a-paid-workspace) in each block. Its bounded-size basis permutations and CNOT/Toffoli trees put sparse error patterns on code wires and restore the scratch wires inside each block on the promised fault-free branch. In a fixed order, SWAP all code carriers through the gateway and reset them at the contact, draining the gateway first if it is itself a code wire.
3. Run the same compressor on the whole bulk and drain its code carriers. Return the entire register after the final reset. The controller follows the same schedule in every run. Noise during the transfer and both compression passes contributes to the error, including branches outside the sparse-error promise.

The [gate and resource account](science/single_contact_compression.md#two-compression-passes-under-continuous-noise) charges every layer and site, including scratch, and derives the error from the two-pass schedule.

## Why longer cooling does not remove the floor

At the common output time, some recent noise events are too far from a contact for their entropy to reach it. A selected complete-depolarization event in this terminal region leaves a tracial qubit factor, even after arbitrary allowed coherent processing. Its output has largest eigenvalue at most one half. Counting such locations gives the finite-noise lower bound. The [full proof](science/converse.md) does not assume independent output errors or noiseless exact reset by the controller.

## Read and reproduce

Start with the [scientific overview](science/README.md) and [exact model](science/model.md), then read the [converse](science/converse.md), [grid proof](science/grid_cooling.md), [path constructions](science/geometry.md), and [physical consequences](science/interpretation.md). [Noise and scope](science/noise_and_scope.md) gives the mixed-unitary extension and target-preserving counterexamples. The [LLM reading guide](llms.txt) maps questions to authoritative files.

For a guided conceptual route, use the [Watrous 2018 source bridge and worked three-qubit example](learning/WATROUS_BRIDGE.md), then the [30-milestone map](learning/MILESTONES.md). The [learning entrypoint](learning/README.md) connects the prerequisites to the scientific proofs.

From the repository root:

```bash
python -m pip install -r verification/requirements.txt
python verification/verify.py
python verification/geometry_checks.py
python verification/contact_throughput_checks.py
python verification/check_single_contact.py
python verification/check_grid.py
python verification/make_figure.py
```

The [verification guide](verification/README.md) records numerical scopes, exact conventions and limits. Checks include arbitrary quantum controls and boundary channels, direct channel factorization, reference-sensitive replacement, interior-port trajectories and finite contact placements. Finite checks support the written analytical proofs.

## Scope and attribution

Each round applies disjoint nearest-neighbor unitary gates, independent depolarization on **all** sites including idle qubits, then CPTP operations at the contacts. The output follows the final contact operation. Contacts are ideal resources; bulk measurements, discarded workspace, protected side registers and observation-conditioned feedback are outside the model. All physical outputs must be pure together. Logical cooling, selected-subsystem polarization and thermodynamic heat or work costs are separate tasks.

One-port cooling, SWAP transport, and reversible entropy compression have prior precedents. The results here give explicit accuracy laws for synchronized full-register reset, including when SWAP schedules attain the optimum and when compression beats them. The [related-work comparison](references/RELATED_WORK.md) distinguishes these laws from prior cooling and reset models. The compression uses basis permutations, which also have a classical reversible interpretation.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
