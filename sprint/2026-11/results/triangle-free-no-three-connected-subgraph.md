# DIGRAPHS 2023 Problem 12: a 24-vertex counterexample, even in the stated gluing class

**Exact primary.** Nicolas's [DIGRAPHS Workshop booklet, May 2023, Problem 12, pp. 3–4](https://project.inria.fr/anrdigraphs/files/2023/06/OpenPbl-2.pdf) asks for a 4-chromatic graph in the class generated from \(K_1,K_2\) by gluing graphs along at most two nonadjacent vertices. Its Addendum asks whether every triangle-free graph with no 3-connected subgraph is 3-colorable. The following one 24-vertex graph answers the original question **yes** and the Addendum **no**. The two formulations are resolved by the same witness and should be treated as one bundle.

Exact private source/title and public title, exact phrase, nearby recent research, and tracker searches found no previous resolution; in particular the source's own 4-chromatic example for the corresponding class without the triangle-free condition is not a solution. The construction below was found via a small exact search but its proof is independent of enumeration.

## Step 1. A 12-vertex, triangle-free two-terminal gadget

Start from the 5-cycle \((0,1,2,3,4)\), and add vertices using the following lists of older neighbors, in order:
\[
\begin{array}{c|c}
\text{new vertex}&\text{its two older neighbors}\\\hline
5&0,2\\
6&1,3\\
7&0,3\\
9&5,6\\
10&7,9\\
11&3,10\\
12&4,11
\end{array}
\]
Vertex 8 is not used. The consecutive labels matter only to keep correspondence with the certificate. The terminal pair is \(7,12\), which is nonadjacent. Each neighbor pair is nonadjacent at the time of insertion, so no triangle is introduced. The same operation is gluing a 3-vertex path by its two endpoints; the 5-cycle itself is obtained by gluing a length-2 and a length-3 path on their independent endpoint pairs. Thus the gadget is in the booklet's exact gluing class. It is also 2-degenerate: delete added vertices in reverse order and then the original cycle, all at degree at most 2. In particular it is 3-colorable and has no 3-connected subgraph.

**In every 3-coloring the terminals have different colors.** Suppose instead \(7\) and \(12\) both have color \(a\). The vertices on the 5-vertex path \(0,4,3,11,10\) all neighbor one of these two terminals, so the path alternates the other two colors. Thus \(0,3,10\) all have the same color \(b\). Now \(1,2,6\) all avoid \(b\): \(1\) neighbors \(0\), and \(2,6\) neighbor \(3\). Moreover \(1\) neighbors both \(2\) and \(6\), so \(2,6\) share the other of the two colors not \(b\). Vertex \(5\), adjacent to \(0\) and \(2\), must then have the same color as \(1\). But \(9\) is adjacent to \(5,6,10\), which use all three colors, a contradiction.

## Step 2. Add two copies to a 4-cycle

Start from a 4-cycle \((p,q,r,s)\). Glue the first gadget by its two terminals to \(p,r\), and the second gadget by its terminals to \(q,s\), using distinct interiors and adding no further edge. The resulting graph has \(4+2(12-2)=24\) vertices and \(4+2\cdot19=42\) edges. Both attachment pairs are independent before and after each gluing, and the 4-cycle belongs to the class by gluing two length-2 paths at their endpoints. Therefore the result is in the exact class. It is triangle-free because each piece is triangle-free and no triangle can span a glue along an independent set of size two.

There is no 3-connected subgraph. If a purported 3-connected subgraph meets the interior of either gadget and a vertex outside that gadget, removing whichever gadget terminals it contains disconnects the remaining portions. If it lies wholly in the gadget it is impossible by 2-degeneracy. If it meets neither interior it lies in the base 4-cycle, again impossible.

There is no 3-coloring: cycle edges force the four adjacent pairs to be distinct, and the two gadgets force the two opposite pairs to be distinct. Thus the four base vertices would require four colors. There is a 4-coloring: assign the four base vertices different colors, and independently extend over each gadget by permuting the three colors of a gadget coloring to give its two distinct terminal colors the desired values (the third gadget color can be any remaining color). Hence \(\chi=4\).

This establishes both exact source scopes; finding the minimum order of a counterexample was not asked and is not claimed.
