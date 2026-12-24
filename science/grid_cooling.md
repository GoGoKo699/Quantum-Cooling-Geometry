# How one cold site can cool a grid

A single reset at a corner can achieve the same **order of whole-register accuracy** as a reset at every point of a face. It takes a different schedule. First send every input through the contact. Then progressively compress the errors that accumulated during that trip. Shorter transfers leave fewer new errors, so the next pass can combine larger regions of the register.

## The distance law

Let $`G`$ be a filled nearest-neighbor rectangular grid with positive integer side lengths in fixed dimension $`d`$. Choose **any** nonempty contact set $`S`$. Use the [register model](model.md), including arbitrary reference-entangled inputs, disjoint local gates, independent depolarization of strength $`p`$ after every layer on every wire, and contact operations last. The error is half the diamond distance from pure-zero replacement. Write

```math
M=\sum_v \mathrm{dist}_G(v,S).
```

**Theorem.** Uniformly in aspect ratio, contact placement and $`0\le p\le1`$,

```math
\boxed{\epsilon_*=\Theta_d(\min\{1,pM\}).}
```

Only the dimension enters the implicit constants. With all sites contacts one round gives zero error. A prescribed circuit on the given qubits suffices, with at most linear depth in the number of sites. Depth itself is free to vary in the optimization.

The [terminal-noise converse](converse.md) gives the lower bound $`[1-(1-p)^M]/2`$. It remains to attain its order. The main difficulty is a large box with a single reset. We first prove an upper bound for such a box and then [partition a general layout](#from-one-contact-to-any-layout).

## The first sweep

Use $`n=\prod_i L_i`$ for the number of sites in one box and $`R=\max_i L_i`$ for its longest side. Here $`R`$ denotes a length, independent of the chosen contact. Take $`R\ge2`$. We seek error $`O_d(x)`$ where $`x=pnR`$. Assume $`x\le1`$ since the error is always at most one.

Choose a Hamiltonian path by traversing successive parallel slices in opposite directions, recursively down to a line. Apply the [path conveyor with an arbitrary contact](geometry.md#every-fixed-contact-placement-on-a-path) for $`2n`$ rounds. Alternate the two matchings of the path and reset the contact after each noise layer. All original carriers are discarded. This makes the channel replacement, including on every subsequent failure branch, since later operations act on this register alone.

The output is a diagonal product. A surviving carrier of age $`a`$ has excitation probability

```math
q(a)=\frac{1-(1-p)^a}{2}\le pa/2.
```

Each age is at most $`2n`$, so each excitation probability is at most $`q_0=pn`$. The expected total can still be large. On an endpoint path through an $`L^d`$ cube at $`p=c/(nL)`$ for fixed positive $`c`$, the odd ages give mean $`\Theta_c(n/L)`$ excitations. For $`d\ge2`$ this diverges. Independence bounds the variance by the mean, so any fixed bound on the **total** weight fails with probability tending to one. The controller starts by compressing small subboxes in parallel.

## A hierarchy of local compressions

Use stages $`j=1,\ldots,2d-1`$. Define $`a_j=j/(2d)`$, $`V_0=1`$ and

```math
V_j=\prod_i\min\{L_i,R^{a_j}\}.
```

In each axis partition the sites into $`\lceil L_i/R^{a_j}\rceil`$ intervals with sizes differing by at most one. This yields subboxes of volume $`\Theta_d(V_j)`$ and maximum side at most $`2R^{a_j}`$. Between stages change the gate list to use the new partition. No physical relocation is needed for this change. Three bounds explain the choice of total stage count.

```math
\frac{V_j}{V_{j-1}}\le\sqrt R,\quad
\frac{V_j}{n}\le R^{-1/(2d)},\quad
\frac{n}{V_{2d-1}}\le\sqrt R.
```

The first and third use a factor at most $`R^{1/(2d)}`$ per axis. The middle bound uses one longest axis.

**Compress.** In every subbox apply a reversible circuit mapping each basis string with at most $`t=2d^2`$ ones to a string supported on a prescribed list of $`O_d(\log(2R))`$ code wires. The [circuit below](#a-compressor-without-external-workspace) includes all scratch inside the subbox. Its depth on unrestricted pairs is quadratic in the logarithm of subbox volume. [Local routing](#permutations-on-a-mesh) therefore gives parallel depth

```math
O_d(R^{a_j}\log^2(2R))=O_d(R).
```

Take the identity map at the contact during compression. Charge as failure **any** complete depolarization during these layers, including internal routing, temporary wires, the contact and all idle sites. Its probability summed over all stages is $`O_d(pnR)`$. The weight promise will be checked separately. On success all possible ones lie in a known set of $`K_j`$ code positions with

```math
1\le K_j\le n,\qquad
K_j=O_d(n\log(2R)/V_j).
```

**Gather and reset.** Choose a contiguous segment of the original path of length $`K_j`$ containing the contact. Use a fixed permutation of the entire box to move the code carriers to the segment, pairing all remaining sources and destinations arbitrarily. This takes $`O_d(R)`$ SWAP layers, with identity contact maps. Run the alternating conveyor only on that segment for $`2K_j`$ rounds, now resetting the contact every round. A one-site segment just uses resets. Every site outside still experiences noise.

**Why this restores a product distribution.** Condition on success up to the end of the compressor, without conditioning on noise in the gather or reset operations. Even for a fixed incoming pattern of code bits, every code carrier is discarded. Each surviving carrier started as zero outside the code or at a fresh reset. The independent noise acts at disjoint spacetime locations on those trajectories. Hence the final state is a product independent of the code values. Averaging over any correlated code pattern gives the very same product. Each site has excitation probability at most

```math
q_j=C_d p(R+K_j)
```

for a suitable constant. Intermediate transfers can take much longer than $`R`$. Treating every noise event in those transfers as fatal would lose the bound. This calculation includes all those events.

## Summing the errors

At the start of stage $`j`$, conditional on earlier success, the number of ones in each subbox is a sum of independent Bernoulli variables. Its mean $`\mu_j`$ is at most a constant times $`V_j q_{j-1}`$. For $`j=1`$ substitute $`q_0=pn`$ and $`V_1\le\sqrt R`$. For later stages substitute the code bound from the preceding stage. In both cases,

```math
\mu_j\le C'_d x
\left(R^{-1/(2d)}+\frac{\log(2R)}{\sqrt R}\right).
```

If more than $`t`$ sites are occupied, some subset of $`t+1`$ sites is occupied. Summing their probabilities gives at most $`\mu_j^{t+1}/(t+1)!`$ per subbox. There are at most $`n\le R^d`$ subboxes per stage. Since $`t+1\gt2d^2`$, the factor

```math
R^{d-(t+1)/(2d)}\log^{t+1}(2R)
```

is bounded for fixed $`d`$. Also $`x^{t+1}\le x`$. Summing over the fixed number of stages bounds the probability of any broken weight promise by $`O_d(x)`$. These conditional events are used only to analyze the state. The physical controller follows a fixed schedule with no measurement record or postselection.

In the last stage $`K_{2d-1}=O_d(\sqrt R\log(2R))=O_d(R)`$. The probability of any final excitation on success is at most $`nq_{2d-1}=O_d(x)`$. For a diagonal state this probability equals its trace distance to pure zero. Add the probability of any failure by convexity. Since the initial sweep made the full channel replacement, this proves the required half-diamond bound.

The initial sweep takes $`2n`$ rounds. Each stage adds $`O_d(R+K_j)`$ rounds, so the entire one-contact schedule costs $`O_d(n)`$ rounds, at most $`O_d(n^2)`$ elementary gates and $`O_d(n)`$ resets. All temporary wires count toward the $`n`$ physical outputs.

## Permutations on a mesh

Any prescribed permutation on a box of maximum side $`B`$ takes $`O_d(B)`$ disjoint nearest-neighbor SWAP layers. This is the [routing via matchings](../references/RELATED_WORK.md#routing-and-local-compression) construction. On a path, use odd-even transposition sorting on the **known destination labels** to precompute the SWAPs. For the induction step, slice the grid into parallel lower-dimensional faces. Draw one edge per carrier from its source face to its destination face, using separate copies of the face set on each side. The resulting bipartite multigraph is regular of degree equal to the number of sites per face.

Hall's theorem gives a perfect matching because each set of left vertices sends as many edges per vertex as each right vertex can accept. Remove that matching and repeat. Assign the matchings bijectively to within-face positions. First route inside each source face to the assigned positions, then along each transverse line to the destination faces, then inside those faces to final positions. Each line has one carrier per destination face. The depth recurrence is $`D_d\le2D_{d-1}+B`$, as required.

To simulate one arbitrary disjoint pair layer, permute the pairs to successive neighboring slots of a Hamiltonian path, apply the gates and undo the permutation. All SWAP lists depend only on the specified circuit. The compiler does not inspect any qubit values.

## A compressor without external workspace

For fixed $`t`$, a block of $`u`$ sites can encode all strings of weight at most $`t`$ on $`O_t(\log(2u))`$ prescribed sites in $`O_t(\log^2(2u))`$ unrestricted-pair depth. The operation on every basis input is a permutation. The construction extends the [two-error circuit](single_contact_compression.md#a-reversible-compressor-with-a-paid-workspace) from first and last addresses to lists of occupied addresses.

**Make the scratch.** Fix a sufficiently large integer $`A=A(t)`$. For $`u\lt A`$ keep all wires as code. Otherwise form $`k=\lfloor u/A\rfloor`$ groups of sizes between $`A`$ and $`2A-1`$. In each group label the weight-at-most-$`t`$ strings in weight and then lexicographic order, leaving zero labeled zero. Put the label on the first

```math
h=\left\lceil\log_2\sum_{i=0}^{t}\binom{2A}{i}\right\rceil
```

wires, with all other wires zero. Complete the partial injection to a permutation by closing its open paths and fixing unused strings. These group permutations have constant size at fixed $`t`$ and admit [exact synthesis](https://doi.org/10.1103/PhysRevA.52.3457) without additional wires. On the promise they yield at least $`k(A-h)`$ clean wires. At most $`t`$ groups are occupied. Consequently each of the $`h`$ lanes formed from corresponding label bits has weight at most $`t`$. Process the lanes serially and reuse the scratch.

**Record one lane.** Pad its $`k`$ bits with available clean zeros to the next power of two $`P\lt2k`$. At each node of a binary tree store the ordered list of the first $`t`$ occupied leaf addresses relative to that node, with a validity flag per slot and zeros for missing entries. Leaves need only the input occupancy. At height $`b`$, merge the left and right lists in order, prefix each valid address with its child side, and keep at most $`t`$ entries. The two lists of validity flags select the source of every output bit. For each possible flag pattern use controlled XORs to write the selected bits into fresh zero targets. The pattern length is at most $`2t`$, so this needs constant work per output bit at fixed $`t`$. The gates can be applied sequentially per node with all nodes of that height parallel.

A level costs $`O_t(b+1)`$ depth. Storing all nodes takes $`O_t(P)`$ wires since the sum of $`(b+1)/2^b`$ is bounded. Copy the root list to the retained code, then reverse the tree to restore its scratch.

**Clear the input.** For each retained slot in turn, propagate its validity down a binary decoder tree. At each split copy the address bit by a CNOT tree into one scratch control per node, write left and right flags into fresh targets with negatively and positively controlled Toffoli gates, then reverse the fanout. XOR leaf flags into the original lane and reverse the decoder. Valid addresses occur exactly once, hence all lane bits clear. A missing address clears nothing. Decoding takes $`O_t(\log^2(2k))`$ depth and $`O_t(k)`$ scratch. The single-leaf case copies and clears the lone occupancy directly.

Padding, the two trees and fanout together use at most $`C_t k`$ workspace for a constant independent of $`A`$. The $`h`$ retained codes need at most $`ht(1+\lceil\log_2 k\rceil)`$ wires. Because $`h=O_t(\log A)`$, a constant $`A`$ can make $`k(A-h)`$ cover both allocations for every $`k\ge1`$. This proves the promised depth and width. The constants can be large. No finite-device speedup follows from this asymptotic construction.

## From one contact to any layout

Bisect a longest side of the current box as evenly as possible. Recurse **only if both halves contain contacts**. Otherwise keep the entire box and choose one of its contacts. A box of one site is always a contact and needs only a final reset.

Consider a larger terminal box of volume $`n`$ and longest side $`R`$. Its prospective split has an empty half $`H`$ of volume at least $`n/3`$. In every axis cut on the way to this box, the last split was made at length at least $`R`$. Thus in each previously cut axis and the present split axis the extent of $`H`$ is at least $`\lfloor R/2\rfloor\ge R/3`$. Axes never cut span the entire ambient grid.

In each cut axis of length $`b`$ in $`H`$, drop $`\lfloor b/4\rfloor`$ sites from both ends. At least $`2^{-d}`$ of the half remains. Any path from one of those sites to **any** contact has to leave $`H`$ through a cut axis and takes at least $`R/12`$ steps. This includes paths to contacts outside the terminal box. It follows that

```math
\sum_{v\ \mathrm{in\ box}}\mathrm{dist}_G(v,S)
\ge \frac{nR}{36\cdot2^d}.
```

Run the one-contact circuits independently inside these disjoint boxes, using identity maps on unused contacts. Stagger the starts so all boxes finish together. Preceding idle noise is harmless because the initial sweep replaces arbitrary inputs. The error for the product of the replacement channels is at most the sum of the box errors by trace-distance telescoping. Summing the last bound proves the theorem at the actual global distances.

## How many contacts to install

On an $`L^d`$ cube of $`N=L^d`$ sites, the minimum distance sum over $`s`$ contacts, $`1\le s\le N`$, has order

```math
\Theta_d\big((N-s)(N/s)^{1/d}\big).
```

For $`s\le N/2`$, the union of graph balls of radius $`r`$ around the contacts covers at most $`s(2r+1)^d`$ sites. If $`(N/s)^{1/d}`$ is large, choose $`r`$ a small fixed fraction of that scale rounded down, leaving at least half the grid uncovered. For bounded scale use $`M\ge N-s`$. For the upper bound divide each axis into $`\lfloor s^{1/d}\rfloor`$ balanced intervals, place one contact per product cell and add any remaining contacts. Every site lies within $`O_d((N/s)^{1/d})`$ steps of a contact. If $`s\gt N/2`$, take $`N-s`$ disjoint adjacent pairs on a Hamiltonian path. Designate one contact per pair and make all remaining sites contacts. This gives $`M=N-s`$ exactly. The theorem converts these distances directly into the optimal error order.

## One corner versus a full face

For $`L\ge2`$, one corner has distance sum $`dN(L-1)/2`$. A [full face](geometry.md#rectangular-slabs-with-one-full-cold-face) gives $`N(L-1)/2`$. Their optimal errors have the same order. The face permits a simple depth-$`2L-1`$ solution, while the one-corner construction uses $`O_d(N)`$ rounds.

Restrict two-qubit gates to SWAPs, retaining arbitrary one-qubit rotations and operations on the one contact. On the maximally mixed input, carriers remain in product. At most one surviving carrier can depart from the contact per round. Ordered by increasing age, last departures therefore have ages at least $`1,2,\ldots`$. An untouched carrier remains maximally mixed. By covariance of depolarization under rotations, the all-zero probability is at most

```math
\prod_{j=1}^{N-1}\frac{1+(1-p)^j}{2}.
```

This implies error $`\Omega(\min\{1,pN^2\})`$ by bounding each factor by $`\exp(-(1-e^{-1})\min\{1,pj\}/2)`$. A snake conveyor matches that order. At $`p=c/N^2`$ for fixed $`c\gt0`$, the logarithm of the product tends to $`-c/4`$ because the sum of the quadratic remainders is $`O(p^2N^3)`$.

In fact for fixed $`d\ge2`$ the optimal SWAP error tends to $`1-e^{-c/4}`$. For even $`L`$, view the grid as $`L`$ rows of length $`L^{d-1}`$ by snaking through the other dimensions. Reserve column one for the return trip and snake through the other columns, forming a Hamiltonian cycle. Alternate its two perfect matchings and reset the contact after each round. Each original carrier moves around the cycle in one direction and hits the contact within $`N`$ rounds. The fresh carriers then have ages $`0,\ldots,N-1`$, attaining the product bound exactly. For odd $`L\ge3`$, first run the full path sweep, then use the even-row cycle on the box of $`L-1`$ rows containing the contact. The remaining row of $`N/L`$ sites heats for at most $`N`$ more rounds, adding error $`O(pN^2/L)`$. Its contribution vanishes and the even-row volume divided by $`N`$ tends to one.

At the same noise level the unrestricted error is $`\Theta_{c,d}(L/N)`$, tending to zero. The controller uses reversible basis permutations. Its advantage is over routing whole qubits through the contact. The [finite checks](../verification/README.md#cooling-a-grid) test the layout bound, routing, address lists, cycle ages and the noisy transfer identity.
