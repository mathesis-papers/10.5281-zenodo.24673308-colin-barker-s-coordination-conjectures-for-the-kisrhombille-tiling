# Colin Barker’s coordination conjectures for the kisrhombille tiling

The note gives all-radius coordination sequences for the edge, vertex and face roots in the barycentric subdivision of the triangular lattice.

Build the PDF with Tectonic 0.17.0 (`tectonic note.tex`) or run `pdflatex note.tex` twice. The bibliography is in `note.tex`. Run `python3 verify.py` for breadth-first checks of the counts by simplex type at radii 0–40 for each root.

The written proofs give the distances and shell counts. [`KisrhombilleEdgeCoordination.result`](https://github.com/the-omega-institute/trureturing/blob/5f96fce7d1fb35e25954e40160c2be097126744c/D5/S3/StatisticalMechanics/KisrhombilleEdgeCoordination.lean#L937) and [`KisrhombilleFaceCoordination.result`](https://github.com/the-omega-institute/trureturing/blob/5f96fce7d1fb35e25954e40160c2be097126744c/D5/S3/StatisticalMechanics/KisrhombilleFaceCoordination.lean#L968) prove the denominator-cleared generating functions in integer formal power series for the edge and face roots, respectively.

Haobo Ma and Wenlin Zhang. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
