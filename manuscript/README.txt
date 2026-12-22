Cayley pattern multiplicities
Haobo Ma and Wenlin Zhang, CC BY 4.0
Build with Tectonic 0.17.0 using tectonic --untrusted note.tex
or run pdflatex note.tex twice. The bibliography is inline.
Run python3 verify.py with Python 3.9 or later and compare with verify.txt.
It enumerates surjective hosts, packs every one-position deletion and checks
all positive multiplicities for every pattern of lengths 1 through 6.
For multiplicities above one it also counts maximal blocks directly.
Theorem 1 and Corollary 2 have written proofs. The Lean source linked
in the PDF establishes the two failures in Corollary 3.
