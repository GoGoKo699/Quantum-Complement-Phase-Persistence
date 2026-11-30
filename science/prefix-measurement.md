# Complement sampling after a fixed prefix measurement

[Source model](model.md) · [Unrestricted frontier](persistence-frontier.md) · [Local-Quantum-Complement-Sampling](https://github.com/GoGoKo699/Local-Quantum-Complement-Sampling)

What survives when every specimen loses its prefix coherence before the receiver can act? Collective suffix processing preserves the average-case copy frontier. The worst-case frontier also charges for finding a suitable prefix. Measuring every suffix on arrival can cost more than storing batches of suffixes, even with unlimited classical memory.

## The model and copy frontiers

Use the exact-root [source model](model.md) with $`N=2^n`$ labels, a support $`S`$ of size $`M=N/2`$, and a fixed root order $`q\ge2`$. The phase table is constant for known blocks of $`B`$ calls. Before entering the receiver, each specimen undergoes a fixed computational-basis measurement of its first $`n-m`$ qubits. The receiver obtains the outcome $`z`$ and the remaining $`m`$ suffix qubits. Write $`D=2^m`$, $`L=N/D`$ and $`S_z=\{a:(z,a)\in S\}`$. The prefix $`z`$ has probability $`|S_z|/M`$. The task is to produce a classical label outside $`S`$ with unconditional success at least $`2/3`$ under a deterministic acquisition cap.

Write

```math
F_q(N,B)=\min\!\left\{N,\max\!\left\{N^{1-1/q},(N/B)^{q-1}\right\}\right\}.
```

| Receiver and support guarantee | Optimal hard copy order |
| --- | --- |
| Collective suffix processing, uniform balanced $`S`$, $`m\ge2`$ | $`\Theta_q(F_q(N,B))`$ |
| Collective suffix processing, every balanced $`S`$, $`0\le m\le n`$ | $`\Theta_q(\max\{F_q(N,B),N/2^m\})`$ |
| Each suffix measured on arrival, uniform balanced $`S`$, $`q=2`$ and $`m=2`$, one sufficiently long sign block | $`\Theta(\sqrt{N\log N})`$ |

The upper bounds hold uniformly over permitted phase tables. In the third row, one sufficiently long block means one that accommodates the deterministic cap of the receiver below. The first row specializes to $`\Theta(\sqrt N)`$ in that regime. The third-row receiver may keep arbitrary classical records, including previous prefix outcomes and measurement outcomes. It carries no quantum state between arrivals.

## 1. Exact extraction from measured prefixes

The [inherited finite-batch extractor](coherent-recovery.md#the-finite-batch-instrument) acts on the normalized symmetric occupations of $`b`$ copies from one phase block. Write $`\mathbf n`$ for an occupation and $`\alpha_x`$ for the supplied amplitude. Its input coefficient is

```math
A_{\mathbf n}=\sqrt{\frac{b!}{\prod_x n_x!}}\prod_x\alpha_x^{n_x}.
```

One coordinate $`x`$ must occur between $`q`$ and $`2q-1`$ times, with every other multiplicity below $`q`$. A successful Kraus operator with residual $`\mathbf v`$ maps $`\mathbf n=\mathbf v+q e_x`$ to $`|x\rangle`$ with coefficient

```math
c_{\mathbf v,x}=\sqrt{\frac{(v_x+q)!}{v_x!\, C_q}},
\qquad C_q=\frac{(2q-1)!}{(q-1)!}.
```

Let $`\tau`$ be the actual ordered prefix transcript, with counts $`r_z`$. The accessible normalized occupation basis in this branch is the tensor product of the symmetric suffix-occupation bases of the slots in each prefix. It is indexed by full occupations with these counts. The unnormalized coefficient of compatible $`\mathbf n`$ is $`c_{\mathbf r} A_{\mathbf n}`$, where

```math
c_{\mathbf r}=\sqrt{\frac{\prod_z r_z!}{b!}}.
```

Indeed, $`b!/\prod_x n_x!`$ words belong to the full occupation and $`\prod_z r_z!/\prod_x n_x!`$ of those words have transcript $`\tau`$. The factor is common to every compatible occupation.

In branch $`\tau`$, label the successful operations by $`(\mathbf v,u)`$, where $`u`$ is the prefix of the distinguished address. Map each compatible accessible basis state $`\mathbf v+q e_x`$ with prefix $`u`$ to the suffix of $`x`$, using the same coefficient $`c_{\mathbf v,x}`$. Each input occupation has at most one accepted distinguished coordinate and residual. Different occupied columns of a single operation have orthogonal output suffixes, and each coefficient has magnitude at most one. The successful effects therefore sum to at most the identity. Complete them with a failure outcome.

For fixed $`(\mathbf v,u)`$, the prefix counts are the prefix counts of $`\mathbf v`$ plus $`q`$ occurrences of $`u`$. Every compatible transcript gives the same suffix density contribution in this branch, scaled by $`c_{\mathbf r}^2`$. There are $`1/c_{\mathbf r}^2`$ compatible transcripts. Summing over them gives exactly the successful output of the unrestricted instrument followed by measuring its output prefix. Its success probability remains the [original exact value](coherent-recovery.md#exact-success-probability) $`p_b`$. That value is independent of $`S`$ and of the phase table. The factor $`\alpha_x^q`$ cancels the root phases, so after success the classical prefix has distribution $`|S_z|/M`$ and the suffix is the normalized positive superposition on $`S_z`$. Reintroducing prefix bits as computational-basis registers and directly applying the unrestricted symmetric projection would introduce the extra transcript factor.

To implement the measured-prefix instrument, group the stored suffix slots by their classical prefixes. Encode the local symmetric occupations reversibly, check global eligibility across the groups, and perform the inherited multiplicity-dependent rotation in the distinguished group. Record the output prefix and remove the distinguished suffix's $`q`$ occurrences coherently. Uncompute any extra record that would disclose the distinguished suffix beyond the intended output and residual. The group encoding and cleanup require coherent workspace in addition to the $`mb`$ live input-suffix qubits. See the [occupation implementation](implementation.md#the-coherent-circuit-for-one-batch) for the underlying operations and precision accounting.

Use the [same hard schedule](coherent-recovery.md#a-hard-schedule-with-exact-refresh-boundaries) and count each attempt and discarded tail. To acquire a fixed number of repaired specimens, divide one scheduled list of attempts into that many predetermined groups. Keep the first success within each group. The probability of a group failure can be made any fixed small constant by increasing its deterministic attempt count. Conditional on $`S`$ and any phase tables, the repaired candidates have independent prefix laws in the successful groups. All attempts use fresh calls and every group has a support-independent success probability. The cap uses $`O_q(F_q(N,B))`$ calls when the coherent schedule is selected. If the coherent route costs at least order $`N`$, use the ordinary-label fallback instead.

For a schedule that holds at most $`K`$ input suffix registers in each recovery batch, one may substitute $`\min\{B,K\}`$ for $`B`$ in the batch-size choice while still observing the actual source boundaries. If $`\min\{B,K\}\lt q`$, ordinary sampling gives the order-$`N`$ upper bound. Guards, occupation workspace and any retained repaired outputs are additional resources. In the collective upper bounds, this gives the copy order with the same substitution in # Complement sampling after a fixed prefix measurement

[Source model](model.md) · [Unrestricted frontier](persistence-frontier.md) · [Local-Quantum-Complement-Sampling](https://github.com/GoGoKo699/Local-Quantum-Complement-Sampling)

What survives when every specimen loses its prefix coherence before the receiver can act? Collective suffix processing preserves the average-case copy frontier. The worst-case frontier also charges for finding a suitable prefix. Measuring every suffix on arrival can cost more than storing batches of suffixes, even with unlimited classical memory.

## The model and copy frontiers

Use the exact-root [source model](model.md) with $`N=2^n`$ labels, a support $`S`$ of size $`M=N/2`$, and a fixed root order $`q\ge2`$. The phase table is constant for known blocks of $`B`$ calls. Before entering the receiver, each specimen undergoes a fixed computational-basis measurement of its first $`n-m`$ qubits. The receiver obtains the outcome $`z`$ and the remaining $`m`$ suffix qubits. Write $`D=2^m`$, $`L=N/D`$ and $`S_z=\{a:(z,a)\in S\}`$. The prefix $`z`$ has probability $`|S_z|/M`$. The task is to produce a classical label outside $`S`$ with unconditional success at least $`2/3`$ under a deterministic acquisition cap.

Write

```math
F_q(N,B)=\min\!\left\{N,\max\!\left\{N^{1-1/q},(N/B)^{q-1}\right\}\right\}.
```

| Receiver and support guarantee | Optimal hard copy order |
| --- | --- |
| Collective suffix processing, uniform balanced $`S`$, $`m\ge2`$ | $`\Theta_q(F_q(N,B))`$ |
| Collective suffix processing, every balanced $`S`$, $`0\le m\le n`$ | $`\Theta_q(\max\{F_q(N,B),N/2^m\})`$ |
| Each suffix measured on arrival, uniform balanced $`S`$, $`q=2`$ and $`m=2`$, one sufficiently long sign block | $`\Theta(\sqrt{N\log N})`$ |

The upper bounds hold uniformly over permitted phase tables. In the third row, one sufficiently long block means one that accommodates the deterministic cap of the receiver below. The first row specializes to $`\Theta(\sqrt N)`$ in that regime. The third-row receiver may keep arbitrary classical records, including previous prefix outcomes and measurement outcomes. It carries no quantum state between arrivals.

## 1. Exact extraction from measured prefixes

The [inherited finite-batch extractor](coherent-recovery.md#the-finite-batch-instrument) acts on the normalized symmetric occupations of $`b`$ copies from one phase block. Write $`\mathbf n`$ for an occupation and $`\alpha_x`$ for the supplied amplitude. Its input coefficient is

```math
A_{\mathbf n}=\sqrt{\frac{b!}{\prod_x n_x!}}\prod_x\alpha_x^{n_x}.
```

One coordinate $`x`$ must occur between $`q`$ and $`2q-1`$ times, with every other multiplicity below $`q`$. A successful Kraus operator with residual $`\mathbf v`$ maps $`\mathbf n=\mathbf v+q e_x`$ to $`|x\rangle`$ with coefficient

```math
c_{\mathbf v,x}=\sqrt{\frac{(v_x+q)!}{v_x!\, C_q}},
\qquad C_q=\frac{(2q-1)!}{(q-1)!}.
```

Let $`\tau`$ be the actual ordered prefix transcript, with counts $`r_z`$. The accessible normalized occupation basis in this branch is the tensor product of the symmetric suffix-occupation bases of the slots in each prefix. It is indexed by full occupations with these counts. The unnormalized coefficient of compatible $`\mathbf n`$ is $`c_{\mathbf r} A_{\mathbf n}`$, where

```math
c_{\mathbf r}=\sqrt{\frac{\prod_z r_z!}{b!}}.
```

Indeed, $`b!/\prod_x n_x!`$ words belong to the full occupation and $`\prod_z r_z!/\prod_x n_x!`$ of those words have transcript $`\tau`$. The factor is common to every compatible occupation.

In branch $`\tau`$, label the successful operations by $`(\mathbf v,u)`$, where $`u`$ is the prefix of the distinguished address. Map each compatible accessible basis state $`\mathbf v+q e_x`$ with prefix $`u`$ to the suffix of $`x`$, using the same coefficient $`c_{\mathbf v,x}`$. Each input occupation has at most one accepted distinguished coordinate and residual. Different occupied columns of a single operation have orthogonal output suffixes, and each coefficient has magnitude at most one. The successful effects therefore sum to at most the identity. Complete them with a failure outcome.

For fixed $`(\mathbf v,u)`$, the prefix counts are the prefix counts of $`\mathbf v`$ plus $`q`$ occurrences of $`u`$. Every compatible transcript gives the same suffix density contribution in this branch, scaled by $`c_{\mathbf r}^2`$. There are $`1/c_{\mathbf r}^2`$ compatible transcripts. Summing over them gives exactly the successful output of the unrestricted instrument followed by measuring its output prefix. Its success probability remains the [original exact value](coherent-recovery.md#exact-success-probability) $`p_b`$. That value is independent of $`S`$ and of the phase table. The factor $`\alpha_x^q`$ cancels the root phases, so after success the classical prefix has distribution $`|S_z|/M`$ and the suffix is the normalized positive superposition on $`S_z`$. Reintroducing prefix bits as computational-basis registers and directly applying the unrestricted symmetric projection would introduce the extra transcript factor.

To implement the measured-prefix instrument, group the stored suffix slots by their classical prefixes. Encode the local symmetric occupations reversibly, check global eligibility across the groups, and perform the inherited multiplicity-dependent rotation in the distinguished group. Record the output prefix and remove the distinguished suffix's $`q`$ occurrences coherently. Uncompute any extra record that would disclose the distinguished suffix beyond the intended output and residual. The group encoding and cleanup require coherent workspace in addition to the $`mb`$ live input-suffix qubits. See the [occupation implementation](implementation.md#the-coherent-circuit-for-one-batch) for the underlying operations and precision accounting.

Use the [same hard schedule](coherent-recovery.md#a-hard-schedule-with-exact-refresh-boundaries) and count each attempt and discarded tail. To acquire a fixed number of repaired specimens, divide one scheduled list of attempts into that many predetermined groups. Keep the first success within each group. The probability of a group failure can be made any fixed small constant by increasing its deterministic attempt count. Conditional on $`S`$ and any phase tables, the repaired candidates have independent prefix laws in the successful groups. All attempts use fresh calls and every group has a support-independent success probability. The cap uses $`O_q(F_q(N,B))`$ calls when the coherent schedule is selected. If the coherent route costs at least order $`N`$, use the ordinary-label fallback instead.

For a schedule that holds at most $`K`$ input suffix registers in each recovery batch, one may substitute $`\min\{B,K\}`$ for $`B`$ in the batch-size choice while still observing the actual source boundaries. If $`\min\{B,K\}\lt q`$, ordinary sampling gives the order-$`N`$ upper bound. Guards, occupation workspace and any retained repaired outputs are additional resources. F_q`$. The schedule is an achievable batch-width tradeoff. An optimal law for general intermediate live quantum memory is open.

## 2. Collective suffix processing

### Uniform balanced support

For $`m\ge2`$, feed a repaired specimen to the [local complement decoder](https://github.com/GoGoKo699/Local-Quantum-Complement-Sampling/blob/1d5f10d2ee166ce02dea3bfcdd21bf9f26959d39/science/access-frontier.md). It reflects the suffix about its uniform state, measures it, and appends the measured prefix. Since the repair success is independent of $`S`$, the conditional average success of this decoder is its original value $`(N-N/D)/(N-1)\ge3/4`$. A recovery failure rate at most $`1/4`$ with a uniform-output fallback gives success at least $`11/16`$. The [unrestricted converse](phase-twirl-converse.md) uses the uniform balanced support prior and applies directly because the unrestricted receiver can first perform the same prefix measurement.

### Worst-case support

For the extra lower bound at $`L\ge2`$, take a uniformly chosen union of exactly $`L/2`$ whole prefix fibers, with all phases positive. Every suffix is the same known uniform state and the prefix is an ordinary sample from the occupied half of the prefixes. A successful receiver must output an unoccupied prefix. After $`t`$ ordinary samples with $`d\le t`$ distinct observed prefixes, the best posterior success is $`(L/2)/(L-d)`$ when unobserved prefixes remain. Thus $`\Omega(L)`$ calls are necessary for success $`2/3`$. At $`L=1`$ this term is absorbed by $`F_q(N,B)`$. Together with the unrestricted converse this gives the claimed lower bound.

For the upper bound, write $`f_z=|S_z|/D`$. The uniform-prefix mean is $`1/2`$, so at least one third of prefixes have $`f_z\le3/4`$. Either at least a sixth have $`f_z\le1/4`$, or at least a sixth have $`1/4\lt f_z\le3/4`$. A uniform prefix hits the first set with probability at least $`1/6`$ when that set is large. A repaired specimen hits the second set with probability at least $`1/12`$ when the latter is large, since its prefix probability is $`2f_z/L`$.

Generate a constant number of independent uniform candidate prefixes and a constant number of repaired specimens. Keep the repaired suffixes. Take $`t=O(L)`$ fresh prefix samples using basis measurement and estimate each candidate's $`f_z`$ by $`L C_z/(2t)`$, with $`C_z`$ its observed count. The estimator is unbiased with variance at most $`L/(2t)`$. Choose the constant in $`t`$ so that all constant-many estimates have absolute error at most $`0.01`$ with probability at least $`0.99`$. Then make one of the following choices.

1. If a uniform candidate has estimate at most $`0.26`$, output a uniform suffix there. On the accuracy event, its success is at least $`0.73`$.
2. Otherwise, if a repaired candidate has estimate in $`[0.24,0.76]`$, apply the local uniform reflection to its suffix and measure it. At true density $`f`$ the complement probability in that fiber is $`4f(1-f)`$, since the reflection puts the same amplitude on every missing suffix. Here $`f\in[0.23,0.77]`$ on the accuracy event, giving success at least $`0.7084`$.
3. If neither choice is available, output a uniform label.

A candidate from the relevant large set passes its branch's estimate test on the accuracy event. Choose candidate counts for coverage probability at least $`0.99`$ conditional on recovery, and choose the repair groups for joint success probability at least $`0.99`$. The simultaneous good event then has probability at least $`0.97`$. Even zero success off that event leaves the product above $`2/3`$. The copy order is $`O_q(F_q(N,B)+L)`$, with only a constant number of repaired suffixes held in addition to the active batch and its workspace. The endpoints $`m=0`$ and $`m=n`$ are covered by ordinary sampling and unrestricted recovery respectively.

## 3. Measuring each two-qubit suffix on arrival

In this section $`m=2`$ and $`q=2`$. The receiver must convert every incoming suffix to a classical record before the next arrival. The prefix record and classical history can select any per-arrival measurement.

### Lower bound

For the prior, select $`S`$ uniformly and assign independent fair signs at each supported address and in each block. Pad an early-stopping receiver to its hard cap $`T`$ while preserving its output. Fix a complete transcript, including classical random choices and outcomes. Along that transcript the effects of the adaptive measurements are fixed. The likelihood at fixed support and signs is a product of unnormalized prefix-and-outcome likelihoods. Sign averaging factors by prefix and block.

Fix the output address $`a`$ and reveal in the posterior calculation the exact support mask of all other visited prefixes, on at most $`4T`$ addresses. All likelihood factors from those prefixes are now constant in the mask of the output's prefix. The prior on that remaining four-address fiber is hypergeometric. Each local mask has probability $`2^{-4}(1+O(T/N))`$ when $`T=o(N)`$, uniformly in the revealed mask. This follows by exposing four occupancies from a remaining population whose size and number occupied differ from $`N`$ and $`N/2`$ by $`O(T)`$. Consequently any local posterior calculated at independent occupancy $`1/2`$ changes by only $`O(T/N)`$ in the actual model. The reveal is solely a device for bounding the original posterior by averaging over the revealed values.

Zero visits to the target prefix give prior absence probability $`1/2`$ in the independent model. A single visit has sign-averaged likelihood equal to a sum of nonnegative diagonal effect weights on occupied addresses. Adding $`a`$ increases that likelihood, so the absence posterior is at most $`1/2`$. Two visits in distinct blocks again have a nondecreasing likelihood under adding $`a`$.

For two visits in the same block, let $`L_0,L_1`$ be the transcript likelihoods under target absence and presence, averaged over other independent occupations and all signs. On real sign states it suffices to use the real symmetric parts of the effects. These are positive on real vectors and have real rank-one decompositions. By bilinearity it suffices to compute with two real vectors $`u,v`$. Denote by $`u_0,v_0`$ their components on $`a`$. Over the other suffix coordinates let $`U=\sum_i u_i^2`$, $`V=\sum_i v_i^2`$, $`C=\sum_i u_i v_i`$ and $`H=\sum_i u_i^2v_i^2`$. The fourth moments of independent signed Bernoulli occupancies give

```math
L_0=\frac{UV+2C^2-H}{4}\ge\frac{C^2}{2},
\qquad
L_1-L_0=\frac{u_0^2 V+v_0^2 U}{2}+u_0^2v_0^2+2u_0v_0C.
```

A common normalization from the unnormalized specimens cancels in these likelihood ratios. For $`w=|u_0v_0|`$, the last expression is at least $`w^2+w(\sqrt{UV}-2|C|)\ge-C^2/4\ge-L_0/2`$. Thus $`L_1\ge L_0/2`$, and the absence posterior is at most $`2/3`$ before the $`O(T/N)`$ prior correction. This applies to arbitrary positive effects on a fixed adaptive path.

Conditional on any support, no prefix has probability larger than $`8/N`$. The probability of any triple prefix visit is at most $`64\binom T3/N^2`$. When $`T\le N/16`$, the all-distinct probability is at least $`\prod_{j=0}^{T-1}(1-8j/N)\ge\exp(-8T(T-1)/N)`$. The all-distinct event allows only the zero-visit or one-visit posterior, and the triple event is bounded by success one. The total success is therefore at most

```math
\frac23+O(T/N)+\frac{\Pr(\text{some triple visit})}{3}
-\frac{\Pr(\text{all prefixes distinct})}{6}.
```

For $`T\le\sqrt{N\log N}/8`$, the last probability is at least $`N^{-1/8}`$, which dominates the positive error terms asymptotically. This proves the hard-budget lower bound even when the sign table can persist indefinitely.

### Matching upper bound for a frozen sign block

Fix distinct suffix addresses $`a,b`$ in every prefix. Plan two independent Poisson stages with mean $`\lambda=A\sqrt{N\log N}`$ per stage, with $`A`$ a sufficiently large fixed constant. Pre-draw the counts. If the sum exceeds $`\lceil4\lambda\rceil`$, immediately output a uniform label. Otherwise execute both stages within the same sign block.

Use one-suffix projective measurements. In stage one choose the vector $`\sqrt{2/3}|b\rangle+\sqrt{1/3}|a\rangle`$ as one basis element, and in stage two use $`\sqrt{2/3}|b\rangle-\sqrt{1/3}|a\rangle`$. In both stages complete the basis with the orthogonal vector in the pair span and computational vectors outside it. Record whether an outcome lies in the pair span, and whether it equals the chosen vector. A prefix flags if each stage has exactly one outcome in its pair span and both are chosen-vector outcomes. Output $`a`$ in the first flagged prefix in a fixed order, or a uniform label if there is none.

For the untruncated Poisson analysis put $`x=\lambda/M`$. The flags are independent across prefixes conditional on $`S`$ and its sign table, by Poisson thinning. The flag probabilities by occupancy of the pair are

| Occupied pair addresses | Flag probability |
| --- | --- |
| Only $`b`$ | $`\alpha=\tfrac49 x^2e^{-2x}`$ |
| Only $`a`$ | $`\alpha/4`$ |
| Both | $`(\alpha/4)e^{-2x}`$ |
| Neither | $`0`$ |

In the both-occupied case, the opposite rotations make the product of the two selected outcome likelihoods independent of the relative sign. Requiring exactly one outcome in the pair span per stage penalizes a doubly occupied pair by the additional $`e^{-2x}`$ factor.

For an identified first flagged prefix, let $`h_k`$ be the probability that no earlier prefix flags given that its designated pair has $`k`$ occupied addresses. The other addresses are a uniform $`(M-k)`$-subset. Couple their $`k=1`$ and $`k=2`$ laws by deleting one uniformly chosen occupied address. At most one earlier flag probability changes, and its failure factor lies in $`[1-\alpha,1]`$. Hence $`h_2/h_1\le1/(1-\alpha)`$. The support prior gives the two singleton events equal probability and gives double occupancy probability at most the probability of only $`b`$. The conditional success for the first flag is at least

```math
\left[1+\frac14+\frac{e^{-2x}}{4(1-\alpha)}\right]^{-1}
=\frac23+\frac{2x}{9}+O(x^2).
```

There are order $`N`$ prefixes with only $`b`$ in their designated pair except with probability $`O(1/N)`$. Their count has mean of order $`N`$ and variance $`O(N)`$: the single-pair probability is $`N/[4(N-1)]`$, and the joint probability for two disjoint pairs divided by the squared single-pair probability is $`1+2/[N(N-3)]`$. Thus the no-flag probability is at most $`O(1/N)+\exp(-cN\alpha)`$ for a constant $`c>0`$, and increasing $`A`$ makes it $`o(x)`$. The Poisson overflow probability is exponentially small in $`\lambda`$. Comparing to the untruncated frozen experiment, the truncated receiver loses at most that probability and always obeys its cap. Its total success reaches $`2/3`$ for sufficiently large $`N`$. Fixed small sizes can use the ordinary-sample receiver.

The two basis changes are known one-suffix operations. Their ideal forms, and the independently drawn planned counts, suffice for the copy theorem. For a finite approximation, the success margin is of order $`x`$. One may allocate $`o(x)`$ error to count generation and total measurement error. For example, per-call measurement-channel error $`O(N^{-2})`$ has accumulated error $`o(x)`$ over the hard cap. The corresponding gates and classical processing are separate costs. The collective upper bounds have a constant whole-run margin, with per-attempt accuracy governed by the [existing rare-success accounting](implementation.md#finite-universal-gates-rare-success-must-be-included).

## Attribution and reading route

Benedetti, Buhrman and Weggemans introduced the complement task and calibrated global reflection. [Quantum-Coherent-Collisions](https://github.com/GoGoKo699/Quantum-Coherent-Collisions/tree/219f590010247124f48feffaf244a60f306335f4) supplied the exact occupation extractor. This repository's unrestricted persistence law and its sister's positive-input local decoder supply the two endpoints of the composition. The measured-prefix implementation of the extractor, the worst-case prefix-count term, and the matching frozen-sign on-arrival endpoint are the joint extension. See [related work](../references/related-work.md) for those distinctions and the comparison with adaptive single-copy learning.

Follow the [Watrous bridge](../learning/WATROUS_BRIDGE.md) for instruments, product measurements and symmetric occupations. The [verification guide](../verification/README.md) identifies the finite checks for this extension.
