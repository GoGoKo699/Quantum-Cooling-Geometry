# What contact geometry changes

On a bulk clique with one gateway, the [single-contact compression theorem](single_contact_compression.md) shows that the reset edge constrains both controllers, while the amount of information crossing it depends on the available bulk gates.

An ideal cold contact can erase the qubit that reaches it. Bulk noise continues to act while the controller moves entropy around the register. At a common output time, noise that occurred too far from a contact has had no opportunity to reach an entropy outlet. The [converse](converse.md) makes this causal picture exact even when the controller uses arbitrary local entangling gates or coherent compression.

On a path the right geometric quantity is the sum of distances to the nearest contact, not just the largest distance or the number of contacts:

```math
M(P_n,S)=\sum_{v=1}^n\mathrm{dist}(v,S),
\qquad
\epsilon_*\asymp\min\{1,pM(P_n,S)\}.
```

Here $`\asymp`$ denotes upper and lower bounds by absolute positive constants when $`M>0`$. The [construction](geometry.md) attains this order with ordinary SWAP gates and independent contact resets. No better quantum compression strategy changes the order in this model.

## One endpoint contact

For $`S=\{1\}`$,

```math
M=0+1+\cdots+(n-1)=\frac{n(n-1)}2.
```

The sum counts a triangular region of final noise opportunities. It yields $`\epsilon_*\asymp\min\{1,pn^2\}`$ for $`n\ge2`$. At small target error $`\epsilon`$, the supported chain length has order $`\sqrt{\epsilon/p}`$. Making the cooling schedule longer cannot remove this final-time floor.

For illustration, with $`n=100`$ and $`p=10^{-6}`$, the rigorous converse is approximately $`0.002469`$. The explicit endpoint conveyor has error approximately $`0.004888`$ and the simple analytic upper bound is $`0.0049005`$. These are dimensionless values in the stated round model, not hardware estimates; [verification](../verification/README.md) reproduces the finite formulas.

## The same contact count, different layouts

Take $`n=2m`$. Alternating contacts $`S=\{1,3,\ldots,2m-1\}`$ give $`M=m`$. Cluster the same $`m`$ contacts on the first half, $`S=\{1,\ldots,m\}`$, and instead

```math
M=1+2+\cdots+m=\frac{m(m+1)}2.
```

The optimal whole-register error therefore scales as $`\min\{1,pm\}`$ in the alternating layout and $`\min\{1,pm^2\}`$ in the clustered layout. Both conclusions permit arbitrary local quantum controls. Contact placement changes the asymptotic noise burden even when the number and quality of contacts are identical.

For arbitrary $`1\le m\le n`$, [optimal placement](geometry.md#optimally-placed-contacts-on-a-path) gives the exact minimum distance sum. Its uniform order is

```math
M_{n,m}^{\min}\asymp\frac{n(n-m)}m.
```

At sparse contact density this is $`n^2/m`$. Near full coverage the factor $`n-m`$ matters: when every site is a contact, one parallel final reset initializes the register exactly.

## Cooling from a full face

In a rectangular slab of thickness $`L`$ and cross-sectional size $`A`$, with the full face at one end cold, $`N=AL`$ and

```math
M=A\frac{L(L-1)}2=\frac{N(L-1)}2.
```

Independent longitudinal conveyors attain the same order as the converse, even though the converse permits transverse entangling controls. A cubic $`d`$-dimensional register therefore has small-error scale $`pN^{1+1/d}`$. For a two-dimensional square cooled from one edge it is $`pN^{3/2}`$; for a three-dimensional cube cooled from one face it is $`pN^{4/3}`$.

These statements concern all physical qubits at the same time. Mean energy density, a clean logical subsystem and partial-register cooling are weaker objectives with different attainable behavior. The graph lower bound remains valid beyond paths and slabs, but a matching upper on every graph is not claimed.

## Trading contact area for time

On a square of side $`L`$, the distances to a corner add the horizontal and vertical offsets. Their total is $`L^2(L-1)`$, twice the distance sum for an entire edge. Thus the [grid theorem](grid_cooling.md#one-corner-versus-a-full-face) gives the same accuracy order for either layout. The resources differ. A full edge can sweep each column at once. One corner must first erase the initial register through a single site and then use local compression to limit reheating. At fixed small error the two constructions use order $`L`$ and order $`L^2`$ rounds, respectively.

This distinction matters for a deadline. The distance law optimizes accuracy over all allowed durations. It gives no guarantee that the same error will be attainable within a prescribed shorter time.

## Short paths can still share a bottleneck

When bulk qubits have no mutual couplings, [contact throughput](contact_throughput.md) becomes exactly solvable. A star with $`m`$ data leaves and one reset contact has distance sum $`M=m`$, but each leaf's last contact gate occupies a different round. Its optimal terminal ages are $`1,2,\ldots,m`$, with sum $`m(m+1)/2`$. The resulting error has scale $`\min\{1,pm^2\}`$, despite the graph diameter being only two.

Distance and contact count can both stay fixed while throughput changes. Take eight data qubits and eight reset contacts, with contacts connected among themselves. If each data qubit has its own contact, all eight SWAPs can run together and the exact survival probability is $`[(1+(1-p))/2]^8`$. If all eight data qubits attach only to the same contact, their survival probability is $`\prod_{j=1}^8[1+(1-p)^j]/2`$. Both layouts have 16 physical qubits, eight contacts and distance sum eight. Their final age sums are eight and 36. The remaining contacts cannot clear this shared local gate interface, even though arbitrary joint contact processing is allowed.

This is a design rule within the supplied circuit model: distribute access as well as reset hardware. Collective simultaneous couplings, bulk-to-bulk gates, observed-noise feedback or extra discarded workspace change the admissible operations and need their own analysis. The exact [assignment planner](../verification/README.md#exact-contact-assignment-and-schedule) turns an allowed wiring diagram into a schedule and its certified error.
