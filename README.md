# Colin Barker's coordination conjectures for the kisrhombille tiling

**Authors:** Haobo Ma, Wenlin Zhang

We prove Colin Barker's generating-function conjecture of 1 April 2020 (OEIS A298040, revision 36, Formula section, entry headed "Conjectures from Colin Barker, Apr 01 2020") by computing the exact distances from an edge midpoint in the kisrhombille tiling. Its shells have size 10n at positive even radii and 8n at odd radii n ≥ 3; the first shell has size 4. Counting separately by the type of simplex and reversing the resulting distance counts also proves Barker's face-centred formula and gives a proof of the vertex-centred law recorded by Charlie Neder.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.24673310](https://doi.org/10.5281/zenodo.24673310)
- Concept DOI: [https://doi.org/10.5281/zenodo.24673308](https://doi.org/10.5281/zenodo.24673308)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [sloane298040](https://mathesis-omega-research.apps.chrono-ai.fun/papers/sloane298040?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Colin Barker's coordination conjectures for the kisrhombille tiling. Mathesis, version 2. https://doi.org/10.5281/zenodo.24673310

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/5f96fce7d1fb35e25954e40160c2be097126744c/D5/S3/StatisticalMechanics/KisrhombilleEdgeCoordination.lean#L937) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/5f96fce7d1fb35e25954e40160c2be097126744c/D5/S3/StatisticalMechanics/KisrhombilleEdgeCoordination.lean#L937) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
