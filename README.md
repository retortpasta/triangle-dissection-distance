# Every triangle has a partner at dissection distance three

**Yusuke Saito** · 3 December 2026 · Research note, not peer reviewed  
[Paper (PDF)](paper/main.pdf) · [日本語で読む](README.ja.md) · [Exact verifier](verify.py)

Given any nondegenerate triangle, we construct a second triangle of the same area such that **three pieces are necessary and sufficient** to turn one into the other. The pieces are two triangles and a quadrilateral. The theorem answers the exact-three question posed in January 2020 by Nandakumar R. [Original question and discussion](https://mathoverflow.net/questions/350735/on-dissecting-a-triangle-into-another-triangle)

![Three assemblies of the same pieces, from the source through a parallelogram to the target.](figures/dissection.png)

## An example in integer coordinates

| | Vertices | Area |
|---|---|---:|
| Source | $(0,0),(8,0),(4,4)$ | 16 |
| Target | $(0,0),(-2,2),(14,2)$ | 16 |

**Three pieces suffice.** In the figure, rotate the upper triangle of the source by a half-turn around $M=(2,2)$ to reach the parallelogram. A half-turn of the lower triangle around $N=(7,1)$ then gives the target. The central quadrilateral stays in place.

**Two pieces cannot suffice.** Every pair of points in the source is at distance at most 8. The three target points $(-2,2),(14,2),(6,1)$ have squared pairwise distances $256,65,65$. All exceed $8^2$. Each rigidly moved piece therefore contains at most one of these target points. This argument allows reflections and makes no assumptions about the shapes of the cuts.

## The general construction

Take one endpoint of a longest side as the origin, write $v$ for the other endpoint and $w$ for the opposite vertex, and set $u=(w-v)/2$. A partner has vertices $0,u,u+2v$. The same two half-turns reassemble the three pieces. The side from $u$ to $u+2v$ is twice as long as the source diameter. Move its midpoint a small distance into the target along the inward normal. This point and the endpoints are pairwise farther apart than the source diameter.

Gerhard Paseman suggested a rectangle with two midpoint cuts in comments on the original question. This paper uses a parallelogram version of that construction and gives a matching lower bound. Tarski's classical diameter bound and the previously noted unboundedness of the minimum are discussed in the references. The question of realizing every prescribed minimum $n\ge4$ is outside the result proved here. [Original discussion](https://mathoverflow.net/questions/350735/on-dissecting-a-triangle-into-another-triangle) · [Historical notes on Tarski](https://www.cs.purdue.edu/homes/gnf/book/Booknews/ch19.html) · [Abbott et al. (2008)](https://erikdemaine.org/papers/HingedDissections_SoCG2008/)

## Reproduce the example

With Python 3.10 or later, run `python3 verify.py`. The verifier uses rational arithmetic to check congruences, containment, intersections, areas and the three-point lower bound. The general proof is given in the paper. To rebuild the PDF, run `pdflatex main.tex` twice in `paper/` with TikZ available. [LaTeX source](paper/main.tex)

The verification code is available under the [MIT License](LICENSE). The text and figures are available under [CC BY 4.0](LICENSE-docs).
