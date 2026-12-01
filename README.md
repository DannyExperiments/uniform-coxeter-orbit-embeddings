# Uniform right-angled Coxeter orbit embeddings

[![Exact diagnostic](https://github.com/DannyExperiments/uniform-coxeter-orbit-embeddings/actions/workflows/diagnostics.yml/badge.svg)](https://github.com/DannyExperiments/uniform-coxeter-orbit-embeddings/actions/workflows/diagnostics.yml) [![Partial Lean verification](https://github.com/DannyExperiments/uniform-coxeter-orbit-embeddings/actions/workflows/lean.yml/badge.svg)](https://github.com/DannyExperiments/uniform-coxeter-orbit-embeddings/actions/workflows/lean.yml) [![PDF build](https://github.com/DannyExperiments/uniform-coxeter-orbit-embeddings/actions/workflows/pdf.yml/badge.svg)](https://github.com/DannyExperiments/uniform-coxeter-orbit-embeddings/actions/workflows/pdf.yml) [![Repository verification](https://github.com/DannyExperiments/uniform-coxeter-orbit-embeddings/actions/workflows/verify.yml/badge.svg)](https://github.com/DannyExperiments/uniform-coxeter-orbit-embeddings/actions/workflows/verify.yml) [![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24722116-blue)](https://doi.org/10.5281/zenodo.24722116)

For each d>1, the uniform Tits–Vinberg representation of a right-angled Coxeter group has a quasi-isometric orbit map into the general linear symmetric space. A sign invariant in the reflection rule gives exponential operator-norm growth in reduced word length. The same estimate rules out nontrivial unipotents and gives undistorted integral embeddings of virtually compact special groups.

[Paper (PDF)](paper/main.pdf) · [Full proof](proof/PROOF.md) · [Original question](https://www.ihes.fr/~/douba/Thesis.pdf#page=62) · [Literature audit](audits/LITERATURE.md)

## Explore the proof

![Illustrated proof example](figures/guide.gif)

The green curve follows coordinate i and the orange curve follows j. Height is signed logarithmic magnitude. Firing flips the sign at the fired label and sends a larger contribution to its neighbor.

[Open the interactive guide offline](figures/guide.html).

## Prior work and verification

Douba already establishes or cites the hyperbolic case and notes the two companion implications. The extended Coxeter convex-cocompactness theorem has a commuting infinite-subgroup obstruction absent from this argument.

This private candidate has been reviewed internally. The local Lean check covers two integer firing inequalities for restoring a negative neighboring coordinate and growing a repeated firing amplitude. [Reproduction instructions](REPRODUCIBILITY.md) · [Evidence matrix](CLAIMS_EVIDENCE_MATRIX.md)
