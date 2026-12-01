# Q4841: all uniform right-angled Coxeter deformations are undistorted

**Answer:** yes, for every finite graph and every d>1. This also answers Q4840 (no nonidentity unipotents) and Q4842 (undistorted integral embeddings of virtually compact special groups). All three answers use one new estimate; the two implications were already identified by Douba and are not counted separately here.

**Exact source.** Sami Douba, *Unipotents and Graph Manifold Groups* (McGill PhD thesis, 2022), [record](https://mcgill.scholaris.ca/handle/20.500.14905/127013), [author-posted PDF, p. 62](https://www.ihes.fr/~/douba/Thesis.pdf#page=62), Question 4.0.2: “Is ω_d a quasi-isometric embedding for each d > 1?” Here ω_d is the orbit map into the symmetric space for GL(V), for the Tits–Vinberg reflection representation with symmetric Gram matrix M_d, diagonal 1, entry −d on noncommuting pairs, 0 on distinct commuting pairs. The Coxeter diagram in the question is connected with at least three vertices. The argument also works without those restrictions.

## 1. A positive firing rule with expansion

Let S={1,…,n} and let i∼j mean the generators do not commute. For a reduced word w=s_{i_1}⋯s_{i_m}, start from x=(1,…,1) and apply the transposes of the reflections in the order i_1,…,i_m. The resulting vector is σ_d(w)^T x. For a firing at i with current coordinate a=x_i, transposing the given matrix gives:
- x_i becomes −a;
- x_j becomes x_j+2da when j∼i;
- all other coordinates stay fixed.

The right-angled word normal form says that the possible last letters of a reduced prefix are the letters that can be commuted to its end. They are pairwise commuting, and appending i is reduced precisely when i was not a possible last letter. After appending i to a reduced prefix, the new possible last letters are i and the old possible last letters distinct from i that commute with i. These statements follow from the graph-product normal form (reduced words differ only by commutations; a repeated letter can cancel iff all intervening letters commute with it).

Inductively, negative coordinates are exactly the possible last letters of the prefix; all others are positive. Also, whenever x_j<0 and i∼j, x_i≥|x_j|. Both hold at the initial vector. At a reduced extension i, a>0 by the sign invariant. For a neighboring negative coordinate, the old magnitude is at most a; after adding 2da its new value is at least (2d−1)a. For a positive neighbor the new value exceeds 2da. Thus the new negative coordinates are exactly those given by the right-angle normal form. The new negative coordinate i has all its neighbors greater than or equal to (2d−1)a≥a. For every surviving negative coordinate, its neighbors were positive and their values did not decrease. This proves the induction. It also shows that every coordinate magnitude is nondecreasing throughout a reduced sequence, since an updated negative neighbor of magnitude at most a becomes positive of size at least (2d−1)a.

Set c=2d−1>1. Between two consecutive occurrences of i in a reduced word there is a neighbor j∼i. Use the first firing of such a neighbor after the earlier i. If the earlier i fired at amplitude a, immediately afterward x_j≥ca. Until j fires its coordinate cannot decrease: it is positive and all updates to it are additions of positive amounts. The second firing of i therefore has amplitude at least −a+2dca≥ca. Every first firing has amplitude at least 1 by magnitude monotonicity.

Some letter occurs at least ⌈m/n⌉ times. Its coordinate magnitude after the full sequence is at least c^{⌈m/n⌉−1}. Therefore for Euclidean operator norm and m≥1,
```
||σ_d(w)||₂ ≥ n^(−1/2) c^(⌈m/n⌉−1).
```
In addition every nonempty reduced word ends with a negative coordinate in σ_d(w)^T(1,…,1), whereas the identity has none, so the representation is injective. There is no nonsingularity requirement on M_d.

## 2. From norm growth to the orbit map

At the identity base point of GL_n(R)/O(n), displacement in the standard symmetric-space metric is a constant multiple of the Euclidean norm of the vector of log singular values. In particular, it dominates a fixed positive multiple of log ||σ_d(w)||₂. That gives a linear lower bound in m, up to an additive constant. The upper bound is the maximum displacement of a generator times m, by the triangle inequality and invariance. Any other invariant Riemannian metric is bilipschitz to the standard one by equivalence of norms at the identity base point and homogeneity. Changing the base point changes displacement by at most twice the distance between the base points. Apply the displacement estimates to w⁻¹v to obtain the two-point bounds.

## 3. Companion: Q4840, unipotents

[Douba, Question 4.0.1, p. 61](https://www.ihes.fr/~/douba/Thesis.pdf#page=61). A nonidentity unipotent U has infinite order in characteristic zero, and ||U^k||₂ grows at most polynomially in k by the nilpotent binomial expansion. If U=σ_d(w), w has infinite order, so its powers have word length growing linearly: a right-angled Coxeter group acts geometrically on its proper CAT(0) Davis complex, and infinite-order elements are axial there. Equivalently use undistortion of its cyclic subgroups, as noted by Douba on p. 62. The norm estimate contradicts polynomial growth.

## 4. Companion: Q4842, integral embeddings

[Douba, Question 4.0.3, p. 63](https://www.ihes.fr/~/douba/Thesis.pdf#page=63). Take d=2, for which the matrices are integral and invertible over Z. The norm lower bound means each right-angled Coxeter group embeds undistorted in GL_n(Z): in any fixed finite word generators for GL_n(Z), log operator norm is at most a constant times word length, by submultiplicativity. One can pad with identity blocks for small dimensions. A compact special subgroup H embeds undistorted in a right-angled Artin group by the convex lift of its local isometry to a Salvetti complex (also explained on p. 62). Davis–Januszkiewicz embed this Artin group with finite index in a right-angled Coxeter group. Composing these maps gives an undistorted integral representation ρ of H.

For clarity, if H has finite index in G but is not normal, use the induced integral representation on the direct sum of one copy of Z^n per coset in G/H. Choose the identity representative for H. Every g acts by block permutation, with blocks from ρ, and for h∈H its block on H is ρ(h). The induced representation is faithful: an element in its kernel fixes the H-coset, so belongs to H and is killed by ρ only if it is trivial. The block on H preserves the log-norm lower bound on H. Word metrics on H and G are comparable there. Every g differs from some h∈H by one of finitely many coset representatives, so multiplying by these finitely many matrices changes the ambient word length by a bounded amount. This gives the lower bound on G and the upper bound follows by finite generation. Thus the result includes the full virtual case.

## Source and prior-art audit, 2026-11-30 UTC

Checked thesis printed/PDF pp. 61–63 via the author's PDF and McGill record. Searched the exact question, the author's current publication list, uniform deformation/word-metric variants, unipotent-free right-angled Coxeter representations, and Coxeter numbers-game exponential-amplitude estimates. No full earlier general answer or superseding question edition was located. This is not an exhaustive priority claim.

Douba's thesis already proves unipotent-freeness for selected Galois parameters and discusses the hyperbolic case of the orbit question. [Danciger–Guéritaud–Kassel–Lee–Marquis, JEMS 2025, Theorem 1.8](https://doi.org/10.4171/jems/1539) assumes the absence of commuting disjoint infinite standard subgroups. This excludes right-angled Coxeter groups with standard D_infinity × D_infinity, for example the noncommuting diagram consisting of two disjoint edges with an additional vertex adjacent to all four endpoints. The theorem's Corollary 1.13 makes the hyperbolicity restriction for convex cocompactness explicit, so it does not yield the general symmetric-space orbit bound here. [Douba–Fléchelles–Weisman–Zhu](https://msp.org/gt/2025/29-9/gt-v29-n9-p04-s.pdf) concerns hyperbolic groups, and the later author-listed [Zariski-closure work](https://www.math.uni-bonn.de/people/douba/ZariskiClosures.pdf) addresses closure, not the requisite quantitative word growth. [Davis–Januszkiewicz](https://people.math.osu.edu/davis.12/jpaa.pdf) supplies the finite-index Artin inclusion, not the integral orbit bound. The new step is the uniform amplitude inequality, not the numbers-game conventions, the two consequences noted by Douba, or those known hyperbolic cases.
