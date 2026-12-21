# Hodge classes, cycle witnesses and trace

- **Native Scene:** Smooth projective complex varieties $X$ and smooth projective families $\pi : \mathcal{X} \to S$ over algebraic Hodge loci (Cattani–Deligne–Kaplan), rational Chow groups $\mathrm{CH}^p(X)_{\mathbb{Q}}$, cycle-class maps $\operatorname{cl}_X$, intersection pairings $G$, and finite-flat rational trace lenses $T = N^{-1} q_*$.
- **Retired Carriers:** Abstract finite incidence charts and Fano Hamming sections (`4096`-section obstruction `H9`), blind cohomological projectors lacking Chow lifts, and integral $\mathbb{Z}$-coefficient claims (refuted by Atiyah–Hirzebruch / Kollár).

| Admissible Scene | Reading / Operator | Target | Preserved Offset / Law | Explicit Failing Twin |
| :--- | :--- | :--- | :--- | :--- |
| Algebraic cycles $(Z_i, W_i)$ | Dual-frame $P_Z = \sum(G^{-1})_{ji}[W_i\times Z_j]$ | Exact algebraic projector | $P_Z^2 = P_Z$, fixes $\operatorname{span}(Z_i)$ (`Thm 1(a)`) | Hyperplane-only reading blind to $3[P]-h^2$ (`H1`) |
| Degree-$N$ finite-flat cover $q$ | Rational trace $T = N^{-1} q_*$ | Downstairs cycle descent | $r = q^*(Tr) + \delta$ with $T\delta = 0$ (Theorem 1(b)) | On the three-sheet cover in H4, $(2,1,0)$ admits an integral decomposition and $(1,0,0)$ requires thirds. |
| Smooth projective family $\mathcal{X}\to S$ | Bounded $(m, D)$ signed-cycle test | Dominating Chow component | Finite union of closed images; Lefschetz `(1,1)` (`Thm 2`) | Unbounded countable fiberwise density (`Hodge_Residual.tex`) |
| Cubic fourfold / Fermat plane / $E^4$ | Exact intersection & $\bigwedge^4\mathbb{Z}^8$ | Explicit algebraic cycles | Rank-9 tangent (missing $u_1u_2u_3$); exact Weil classes (`Props. 3–4`) | Obstructed $u_1u_2u_3$ & wrong wedge sign (`H2, H3`) |
| Polarized hypersurface deformations in $R(F)_d$ | Multiplication by each specified residue vector | Which directions preserve all the specified Hodge types to first order? | Three quartic fourfold examples have ranks 6, 8 and 15 in 90 deformation dimensions (Theorem 5). In the quartic K3 example, either of two conditions leaves 18 dimensions and both together leave 17. | Equal ranks alone leave the permitted directions undetermined. A rational polynomial representative also needs a rational Betti class and a geometric witness for a cycle claim. |
| Primitive middle cohomology, the tested cycle span, and Fermat monomials | Weil operator, Schur residual and complementary-box coefficients | Odd Hodge offsets, projection onto a definite span, and rank of multiplication | A cyclic average isolates middle type. The plane has squared distance $8/3$ from the hyperplane span. The quartic fourfold's 141 monomials have ranks 6, 8, 11 or 15 (Theorems 6–7). | An even nonzero offset passes the sign test. On $(\mathbb P^1)^4$ a nonzero class can have zero Schur residual square. H6 checks both cases. |
| Arbitrary $(X, p \ge 2, \alpha)$ | Universal relative Chow lift `H-R4` | Rational Hodge surjectivity | Dominating proper cycle cover | Tracked `open` in `THEOREM_DAG.json` (`LTX-0`) |

## Retain the integral trace obstruction instead of dividing it away

For abelian groups A (upstairs) and B (downstairs) with homomorphisms i:B→A and p:A→B satisfying p i=N id_B, N>0, the rational split is already attained. Before any division, the exact obstruction to writing a as a pulled-back class plus a zero-trace residual is

    A/(i(B)+ker p) ≅ im p / N B.

Proof: a↦p(a) modulo NB is surjective onto this quotient, and its kernel is exactly i(B)+ker p: if p(a)=Nb then p(a−i(b))=0; the converse is immediate. Hence the whole obstruction is killed by N. A particular a decomposes integrally iff p(a)∈NB. Moreover i(B)∩ker p=i(B[N]), so the two summands need not be disjoint in a torsion-bearing scene. If B is torsion-free the pullback is injective and the decomposition, when possible, is unique. Over Q multiplication by N is invertible, recovering the stated rational trace split.

For i(b)=(b,0), p(x,y)=Nx+y on A=Z²,B=Z, the quotient is Z/N and a=(0,1) does not admit integral decomposition. For i(b)=(b,0), p(x,y)=Nx instead, the obstruction vanishes even at the same degree N. Degree alone is not the full obstruction. This supplies the exact integral residue carried by the trace, useful alongside the [integral homotopy and torsion scene](https://github.com/TheCosmicPattern/bsd/blob/main/SCENE.md); it does not establish a Chow lift for an arbitrary Hodge class. For actual finite-flat cycle maps one must first verify the projection formula in the stated category. The scalar Lean trace identity in [FrameAndTrace](lean/HodgeKernel/FrameAndTrace.lean) proves its scaled elementary algebra; it does not by itself formalize this abelian-group quotient or the geometric cycle maps.

When several genuine traces $p_j:A\to B_j$ concern the **same** upstairs class, retain the joint map $P:A\to\prod_jB_j$, not independently selected trace preimages. If the allowed integral corrections form a subgroup $I\subseteq A$ (for example the sum of actual pullback images), the obstruction to $a=i+k$ with $i\in I$ and every $p_j(k)=0$ is exactly

$$A/(I+\ker P)\simeq \operatorname{im}P/P(I).$$

Apply the first isomorphism theorem to $a\mapsto P(a)+P(I)$. Separate vanishing of each quotient obstruction does not suffice: on $A=\mathbb Z^2$, with coordinate projections and $I=\mathbb Z(1,1)$, every individual trace lies in its own projected image of $I$ yet $(1,0)\notin I+\ker P$. The joint obstruction is the full integral difference of the two readings. This abstract example concerns simultaneous admissibility, not an assertion that arbitrary Chow maps have these coefficients. For geometric use, both the common upstairs class and the actual allowed corrections must be established.

## Where can the integral obstruction accumulate through a tower?

For actual composable degree relations $A\overset{p}{\longrightarrow}B\overset{q}{\longrightarrow}C$ with pullbacks $i:B\to A$, $j:C\to B$, suppose $pi=N\,\mathrm{id}_B$ and $qj=M\,\mathrm{id}_C$ for positive integers $N,M$. The composite has exact obstruction $O=\operatorname{im}(qp)/(NM C)$, with the filtration

$$NM C\ \subseteq\ Nq(B)\ \subseteq\ q(\operatorname{im}p).$$

It follows that $O$ has a subgroup $Nq(B)/(NM C)$ killed by $M$, with quotient $q(\operatorname{im}p)/Nq(B)$ killed by $N$. The first subgroup is the image of $q(B)/MC$ under multiplication by $N$; the quotient is the image of $\operatorname{im}p/NB$ under $q$. These maps follow directly from the displayed inclusions; they need not be injective. Indeed their kernels retain, respectively, torsion in the second trace obstruction and first-trace classes killed upon taking the second trace. Consequently the composite obstruction can retain an integral extension that neither stage's obstruction group determines. For instance on $A=B=C=\mathbb Z^2$ at $N=M=2$, take $p=q=\operatorname{diag}(1,2)$ and $i=j=\operatorname{diag}(2,1)$: the stages both have obstruction $\mathbb Z/2$ and the composite has $\mathbb Z/4$. Keeping $p,i$ and interchanging the diagonal entries of $q,j$ leaves both stage groups unchanged but gives composite $(\mathbb Z/2)^2$. A tower does not automatically split into independently chosen obstructions.

For $A=B=C=\mathbb Z$, $p=q=\mathrm{id}$ and $i=j=2\,\mathrm{id}$, both individual obstructions are $\mathbb Z/2$, whereas the composite obstruction is $\mathbb Z/4$. Contrast the actual maps $p=2\,\mathrm{id},i=\mathrm{id},q=\mathrm{id},j=2\,\mathrm{id}$: the first obstruction is zero and the composite is $\mathbb Z/2$. The relevant relation is the group inclusion filtration, not the degrees considered in isolation. With actual finite-flat maps the projection formulas must hold in the chosen category. This constructs the integral obstruction filtration; it does not assert geometric descent of arbitrary Hodge classes. The [integral homotopy scene](https://github.com/TheCosmicPattern/bsd/blob/main/SCENE.md#which-scalar-annihilators-actually-have-an-integral-homotopy) likewise needs its actual integral groups, not merely the annihilator.

### Discern the trace obstruction through modular image counts

The finite-free downstairs assumption can be removed. Write $G=\operatorname{im}p\subseteq B$, which contains $NB$. For any abelian group $B$, the integral CRT decomposes $B/NB$ as the direct sum of $B/\ell^aB$ over the actual prime powers $\ell^a\parallel N$: the maps are simultaneous reduction, with the inverse given by integer CRT coefficients. The subgroup $O=G/NB$ is closed under these same integer projections. Its $\ell$-primary group is therefore exactly the image $J=\operatorname{im}(G\to B/\ell^aB)$. This holds even with torsion already downstairs.

When these image groups are finite, retain the images of the actual multiplications inside that quotient, not just the successively reduced downstairs groups. Put
$$v_k=\log_\ell|\ell^k J|,\qquad 0\le k\le a.$$
On a cyclic factor of order $\ell^e$ the image at level $k$ has order $\ell^{\max(e-k,0)}$, so $v_{k-1}-v_k$ counts exactly the factors with $e\ge k$. Their successive differences determine every multiplicity (with $v_a=0$). This recovers the full obstruction up to isomorphism and does not require a basis for $B$ or $G$.

The need to retain multiplication of the actual image is visible already at $N=4$, $B=\mathbb Z/4\oplus\mathbb Z/2$. The two subgroups generated by $(1,0)$ and by $(2,0),(0,1)$ respectively have exactly the same image orders modulo $2B$ and $4B$, namely 2 and 4; yet one is cyclic of order 4 and the other has two order-two factors. Their internal doubled images have sizes 2 and 1 respectively. Both satisfy the trace relation abstractly by taking $p$ to be inclusion of the subgroup and $i=0$ (here $4B=0$). Thus the previous free-group modular reading cannot simply be reused on torsion downstairs.

For a finite-free $B$ of rank $d$, the earlier simpler reading is recovered: the Smith factors $s_i$ of $G\subseteq B$ divide $N$, and $O=\bigoplus_i\mathbb Z/(N/s_i)$. Writing $r_k=\log_\ell|\operatorname{im}(G\to B/\ell^kB)|$ gives $r_k=\sum_i\max(0,k-v_\ell(s_i))$; its successive differences determine the same primary factors. For $N=4$, the images $\mathbb Z(1,0)+4\mathbb Z(0,1)$ and $2B$ in $\mathbb Z^2$ have identical obstruction order 4 but first image cardinalities 2 and 1 modulo 2 (logarithms 1 and 0). This distinguishes $\mathbb Z/4$ from $(\mathbb Z/2)^2$.

The [modular-homology reconstruction](https://github.com/TheCosmicPattern/bsd/blob/main/SCENE.md#read-the-torsion-profile-directly-from-modular-homology) reads actual adjacent degrees. Neither calculation asserts that geometric Chow groups have finite image counts, nor that a Chow lift for arbitrary Hodge classes has been attained.
