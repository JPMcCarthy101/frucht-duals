# A Frucht theorem for discrete group duals

J. P. McCarthy · Manuscript v7 · 12 December 2026  
Unpublished repository candidate accompanying the working paper.

A discrete group dual is the full quantum automorphism group of a finite ordinary graph precisely when the group has a homogeneous solution-group presentation over a finite cyclic ring. The least order of a finite nonabelian example is 32. The least order of a nontrivial finite perfect example is 3420, attained uniquely by PSL(2,19). Appendix A gives the status of each of the 55 nontrivial perfect groups through order 7560.

The author has checked substantial parts of the manuscript and intends to personally verify all the mathematics. That process is ongoing. The history of the proofs, the role of ChatGPT and the limits of the verification record are documented in [the chronology](provenance/chronology.md).

## Read and build the paper

The file `SHA256SUMS` records the contents of the candidate. On a system with GNU coreutils, run `sha256sum -c SHA256SUMS` from the extracted `frucht-duals/` directory.

The [PDF](paper/fruchtdualsv7.pdf) and [LaTeX source](paper/fruchtdualsv7.tex) are self-contained. Both drawings are in TikZ and the bibliography is inline. With a normal TeX Live installation providing AMS-LaTeX, mathtools, enumitem, geometry, hyperref and PGF/TikZ, run the following from the repository root.

~~~sh
cd paper
pdflatex -halt-on-error fruchtdualsv7.tex
pdflatex -halt-on-error fruchtdualsv7.tex
pdflatex -halt-on-error fruchtdualsv7.tex
~~~

## Reproduce the finite mathematics

From the repository root, run the following command using Python 3, NumPy, SymPy and a C++17 compiler. The checks were tested with Python 3.12.16, NumPy 2.3.5, SymPy 1.14.0 and GNU C++ 14.2.0 on x86-64 Linux. Run Python with assertions enabled. The script writes regenerated presentations and its executable in a temporary directory. Set `CXX` to select another compiler.

~~~sh
python3 computations/verify.py
~~~

The script regenerates every supplied triangle presentation, compares the data byte for byte, performs the coset enumerations, replays the original PSL(2,19) deductions, tests the local characters on all commuting pairs, reconciles the complete catalogue export and checks the five-row odd example at 3. The success message identifies the v6 checks, which also supply the computations for v7. The [verification record](verification/README.md) gives individual commands, expected bounds, catalogue dependencies and the status of the original GAP and ACE runs.

| Location | Contents |
|---|---|
| [paper](paper/) | Manuscript source and compiled PDF |
| [computations](computations/) | Presentation builders, enumerators, independent checks and the upstream GAP scripts for the two alternating-group base cases |
| [data](data/README.md) | Input formats, catalogue identifiers, indexing conventions, group models, original presentations and the deduction trace |
| [complete census](data/catalogue/perfect_census.csv) | One row per isomorphism class, with its decision, reason and source files |
| [verification](verification/README.md) | Fresh runs, replay and archived results |
| [provenance](provenance/chronology.md) | Research chronology, AI contribution and human verification status |

The original authors' scripts in `computations/published/` retain their upstream licence and notices. No project-wide licence or public release decision has been made for this candidate.

