# Hodge classes, cycle witnesses and trace

> **Navigation:** [`TheCosmicPattern`](https://github.com/TheCosmicPattern/TheCosmicPattern) › [`hodge`](README.md) › **`SCENE.md`** · [Worked Example](examples/worked_run.py) · [Reviewer Guide](FOR_REVIEWERS.md) · [Open Statements](OPEN_STATEMENTS.md)

- **Native Scene:** Smooth projective complex varieties $X$ and smooth projective families $\pi : \mathcal{X} \to S$ over algebraic Hodge loci (Cattani–Deligne–Kaplan), rational Chow groups $\mathrm{CH}^p(X)_{\mathbb{Q}}$, cycle-class maps $\mathrm{cl}_X$, intersection pairings $G$, and finite-flat rational trace lenses $T = N^{-1} q_*$.
- **Retired Carriers:** Abstract finite incidence charts and Fano Hamming sections (`4096`-section obstruction `H9`), blind cohomological projectors lacking Chow lifts, and integral $\mathbb{Z}$-coefficient claims (refuted by Atiyah–Hirzebruch / Kollár).

| Admissible Scene | Reading / Operator | Target | Preserved Offset / Law | Explicit Failing Twin |
| :--- | :--- | :--- | :--- | :--- |
| Algebraic cycles $(Z_i, W_i)$ | Dual-frame $P_Z = \sum(G^{-1})_{ji}[W_i\times Z_j]$ | Exact algebraic projector | $P_Z^2 = P_Z$, fixes $\mathrm{span}(Z_i)$ (`Thm 1(a)`) | Hyperplane-only reading blind to $3[P]-h^2$ (`H1`) |
| Degree-$N$ finite-flat cover $q$ | Rational trace $T = N^{-1} q_*$ | Downstairs cycle descent | $r = q^*(Tr) + \delta$ with $T\delta = 0$ (Theorem 1(b)) | On the three-sheet cover in H4, $(2,1,0)$ admits an integral decomposition and $(1,0,0)$ requires thirds. |
| Smooth projective family $\mathcal{X}\to S$ | Bounded $(m, D)$ signed-cycle test | Dominating Chow component | Finite union of closed images; Lefschetz `(1,1)` (`Thm 2`) | Unbounded countable fiberwise density (`Hodge_Residual.tex`) |
| Fermat cubic with a marked plane | Restrict a cubic deformation to the plane | Can an infinitesimal motion of the plane cancel the restriction? | The tangent map spans nine of the ten cubic monomial directions (Proposition 3). | It cancels $u_1^2u_2$. Adding $u_1u_2u_3$ leaves an obstruction (H2). |
| Product of four elliptic curves with action $(i,i,-i,-i)$ | Pullback on one-forms and products of divisor classes | Algebraic representatives of the real and imaginary parts of $\Omega$ | Proposition 4 constructs both representatives by divisor intersections. | Conjugating the last two factors of $\Omega$ together preserves its eigenvalue and changes its type to $(4,0)$. Reversing the wedge sign changes the represented class (H3). |
| Polarized hypersurface deformations in $R(F)_d$ | Multiplication by each specified residue vector | Which directions preserve all the specified Hodge types to first order? | Three quartic fourfold examples have ranks 6, 8 and 15 in 90 deformation dimensions (Theorem 5). In the quartic K3 example, either of two conditions leaves 18 dimensions and both together leave 17. | Equal ranks alone leave the permitted directions undetermined. A rational polynomial representative also needs a rational Betti class and a geometric witness for a cycle claim. |
| Primitive middle cohomology, the tested cycle span, and Fermat monomials | Weil operator, Schur residual and complementary-box coefficients | Odd Hodge offsets, projection onto a definite span, and rank of multiplication | A cyclic average isolates middle type. The plane has squared distance $8/3$ from the hyperplane span. The quartic fourfold's 141 monomials have ranks 6, 8, 11 or 15 (Theorems 6–7). | An even nonzero offset passes the sign test. On $(\mathbb P^1)^4$ a nonzero class can have zero Schur residual square. H6 checks both cases. |
| Arbitrary $(X, p \ge 2, \alpha)$ | Universal relative Chow lift `H-R4` | Rational Hodge surjectivity | Dominating proper cycle cover | Tracked `open` in `THEOREM_DAG.json` (`LTX-0`) |

## When does the family supply its own bound?

Use the hypotheses of [Theorem 2(a)](arxiv_submission/Hodge_Residual.tex). Fix a relative projective embedding of a smooth projective family over a smooth irreducible complex quasi-projective base $S$. Let $W$ be the locus where a single-valued flat rational $(p,p)$ section has a signed algebraic representative after clearing denominators. Allow both degree and denominator to vary freely at every point.

**Dichotomy.** Either one proper relative Chow component of signed pairs dominates $S$ with one denominator and one degree bound, or $W$ is meagre and has measure zero for every smooth volume density. In particular, positive measure or nonmeagreness alone supplies both bounds.

**Proof.** Group witnesses by positive integer denominator and the two nonnegative integer degrees. Each group has finitely many closed algebraic images by the component argument of Theorem 2(a). If none dominates, each image is nowhere dense in the complex topology and has measure zero by stratification into smooth pieces of lower real dimension. There are only countably many images. Conversely a dominating proper component covers every point. This also proves that avoiding containment in a countable union of proper closed subvarieties suffices. Zariski density alone cannot justify the countable step, as the integers in the complex line illustrate.

**Simultaneous consequence.** Take the integral lattice of global flat sections of type $(p,p)$ modulo torsion. Evaluation at one point embeds it in a finite-rank free group, so choose a basis $a_i$. Suppose each basis section separately has a nonmeagre witness locus, possibly on different sets. Choose dominating components with denominators $m_i$ and degree bounds $D_i$ by the dichotomy. Their fibre product over $S$ is proper and surjective. Finitely many closed images cover the irreducible base, so one irreducible component still dominates. On this common parameter space, put $m=\mathrm{lcm}_i m_i$. For every integral combination,

$$
m\sum_i n_i a_i\quad\text{has signed representatives of degrees at most}\quad
\sum_i |n_i|(m/m_i)D_i .
$$

Repeat each pair with the indicated multiplicity and exchange its two sides for negative coefficients. The zero lattice uses the empty cycle and $m=1$. The linear growth is necessary in any direction of nonzero hyperplane degree, since the absolute difference of the two degrees is then linear in the multiple. A dominating parameter space supplies simultaneous fibrewise choices. A global section of that space and the initial abundance of witnesses in higher codimension remain separate questions.

### What does every fibre have in common?

Let $\Lambda$ be the whole lattice of global flat sections just considered. For each $s$, let $A_s\subseteq\Lambda$ consist of sections represented at $s$ after clearing denominators, and put $A=\bigcap_s A_s$. Each $A_s$ is a saturated subgroup. Add signed representatives after clearing a common denominator, exchange signs for negatives, and absorb any nonzero integer multiple into the denominator. Thus $A$ is saturated as well.

**Without any abundance assumption**, one countable union $E$ of proper closed algebraic subsets suffices for

$$
A_s=A\quad(s\notin E),\qquad A\subseteq A_s\quad(s\in E).
$$

Indeed for every $a\in\Lambda\setminus A$, the first alternative of the dichotomy is impossible. Collect the closed witness images for all such $a$. There are countably many because $\Lambda$ has finite rank. Their union is exactly the locus where $A_s$ increases. Every basis element of $A$ has witnesses everywhere, so the simultaneous construction above supplies one parameter space and denominator for the entire common lattice.

One further consequence uses the whole family. If $\operatorname{rank} A_s\ge r$ on any nonmeagre subset, then $\operatorname{rank} A\ge r$ by choosing one point outside $E$. No choice of the same $r$ classes across that subset is required. This concerns the global flat sections. Extra classes confined to a special fibre remain there.

## Retain the integral trace obstruction instead of dividing it away

For abelian groups $A$ (upstairs) and $B$ (downstairs) with homomorphisms $i : B \to A$ and $p : A \to B$ satisfying $p \circ i = N\,\mathrm{id}_B$, $N > 0$, the rational split is already attained. Before any division, the exact obstruction to writing $a$ as a pulled-back class plus a zero-trace residual is

$$A / (i(B) + \ker p) \;\cong\; \mathrm{im} p / N B.$$

The map $a\mapsto p(a)\bmod NB$ has image $\mathrm{im}p/NB$. Its kernel consists exactly of $i(B)+\ker p$, since $p(a)=Nb$ implies $p(a-i(b))=0$ and conversely. Multiplication by $N$ kills the quotient. Over the rationals division by $N$ gives the stated splitting.

**When is the decomposition unique?** Once $p(a)=Nb$ has one solution, all downstairs witnesses are $b+t$ with $Nt=0$. The upstairs summands then change by $+i(t)$ and $-i(t)$. Thus the witness is unique when $B[N]=0$, and the upstairs decomposition is unique when $i(B[N])=0$. For an algebraic example take $A=B=\mathbb Z/4$, $a=0$ and $N=2$. With $i$ the identity and $p$ doubling, the upstairs decompositions are $(0,0)$ and $(2,2)$. Exchange the maps and only $(0,0)$ remains. In both cases the downstairs witnesses are 0 and 2. H4 enumerates both summands and their preimages. This example uses abelian groups with $p\circ i=2\,\mathrm{id}$. A geometric realization of either diagram would require a separate construction.

For i(b)=(b,0), p(x,y)=Nx+y on A=Z²,B=Z, the quotient is Z/N and a=(0,1) does not admit integral decomposition. For i(b)=(b,0), p(x,y)=Nx instead, the obstruction vanishes even at the same degree N. Degree alone is not the full obstruction. This supplies the exact integral residue carried by the trace, useful alongside the [integral homotopy and torsion scene](https://github.com/TheCosmicPattern/bsd/blob/main/SCENE.md); it does not establish a Chow lift for an arbitrary Hodge class. For actual finite-flat cycle maps one must first verify the projection formula in the stated category. The scalar Lean trace identity in [FrameAndTrace](lean/HodgeKernel/FrameAndTrace.lean) proves its scaled elementary algebra; it does not by itself formalize this abelian-group quotient or the geometric cycle maps.

When several genuine traces $p_j:A\to B_j$ concern the **same** upstairs class, retain the joint map $P:A\to\prod_jB_j$, not independently selected trace preimages. If the allowed integral corrections form a subgroup $I\subseteq A$ (for example the sum of actual pullback images), the obstruction to $a=i+k$ with $i\in I$ and every $p_j(k)=0$ is exactly

$$A/(I+\ker P)\simeq \mathrm{im}P/P(I).$$

Apply the first isomorphism theorem to $a\mapsto P(a)+P(I)$. Separate vanishing of each quotient obstruction does not suffice: on $A=\mathbb Z^2$, with coordinate projections and $I=\mathbb Z(1,1)$, every individual trace lies in its own projected image of $I$ yet $(1,0)\notin I+\ker P$. The joint obstruction is the full integral difference of the two readings. This abstract example concerns simultaneous admissibility, not an assertion that arbitrary Chow maps have these coefficients. For geometric use, both the common upstairs class and the actual allowed corrections must be established.

## Where can the integral obstruction accumulate through a tower?

For actual composable degree relations $A\overset{p}{\longrightarrow}B\overset{q}{\longrightarrow}C$ with pullbacks $i:B\to A$, $j:C\to B$, suppose $pi=N\,\mathrm{id}_B$ and $qj=M\,\mathrm{id}_C$ for positive integers $N,M$. The composite has exact obstruction $O=\mathrm{im}(qp)/(NM C)$, with the filtration

$$NM C\ \subseteq\ Nq(B)\ \subseteq\ q(\mathrm{im}p).$$

It follows that $O$ has a subgroup $Nq(B)/(NM C)$ killed by $M$, with quotient $q(\mathrm{im}p)/Nq(B)$ killed by $N$. The first subgroup is the image of $q(B)/MC$ under multiplication by $N$; the quotient is the image of $\mathrm{im}p/NB$ under $q$. These maps follow directly from the displayed inclusions; they need not be injective. Indeed their kernels retain, respectively, torsion in the second trace obstruction and first-trace classes killed upon taking the second trace. Consequently the composite obstruction can retain an integral extension that neither stage's obstruction group determines. For instance on $A=B=C=\mathbb Z^2$ at $N=M=2$, take $p=q=\mathrm{diag}(1,2)$ and $i=j=\mathrm{diag}(2,1)$: the stages both have obstruction $\mathbb Z/2$ and the composite has $\mathbb Z/4$. Keeping $p,i$ and interchanging the diagonal entries of $q,j$ leaves both stage groups unchanged but gives composite $(\mathbb Z/2)^2$. A tower does not automatically split into independently chosen obstructions.

For $A=B=C=\mathbb Z$, $p=q=\mathrm{id}$ and $i=j=2\,\mathrm{id}$, both individual obstructions are $\mathbb Z/2$, whereas the composite obstruction is $\mathbb Z/4$. Contrast the actual maps $p=2\,\mathrm{id},i=\mathrm{id},q=\mathrm{id},j=2\,\mathrm{id}$: the first obstruction is zero and the composite is $\mathbb Z/2$. The relevant relation is the group inclusion filtration, not the degrees considered in isolation. With actual finite-flat maps the projection formulas must hold in the chosen category. This constructs the integral obstruction filtration; it does not assert geometric descent of arbitrary Hodge classes. The [integral homotopy scene](https://github.com/TheCosmicPattern/bsd/blob/main/SCENE.md#which-scalar-annihilators-actually-have-an-integral-homotopy) likewise needs its actual integral groups, not merely the annihilator.

### Which aspects of a transformation does the integral reading distinguish?

The two preceding tower examples can be generated from one diagonal operator, not two unrelated operators. Put $D=\operatorname{diag}(a,b)$, with positive integers $a,b$, and let $Q$ be the integral quarter-turn $(x,y)\mapsto(-y,x)$, while $J$ exchanges the coordinates. Both give $QDQ^{-1}=JDJ^{-1}=\operatorname{diag}(b,a)$, although their determinants are respectively $+1$ and $-1$. The conjugated operator therefore does not discern the chirality of the transformation.

The aligned and exchanged compositions have the same determinant but differ by
$D^2-DQDQ^{-1}=(a-b)\operatorname{diag}(a,-b).$
For $a=1,b=2$ this is $\operatorname{diag}(-1,2)$; the composite cokernels are respectively $\mathbb Z/4$ and $(\mathbb Z/2)^2$. The [BSD torsion profile](https://github.com/TheCosmicPattern/bsd/blob/main/SCENE.md#how-can-an-attained-annihilator-reveal-the-entire-finite-torsion-profile) distinguishes them by their multiplication-by-two kernels, of sizes two and four.

Retain the containing affine frame as well: for a translation $\tau_t(x)=x+t$, the order differential $Q\tau_t(x)-\tau_tQ(x)=(Q-I)t$ is independent of $x$. At a half-turn it is $-2t$; at a quarter-turn it is $(-t_x-t_y,t_x-t_y)$. This differential is a reading of the interaction, not the relation itself. The idealized glyph aspects b, d, p, q provide a spatial witness: half-turns preserve oriented chirality, reflections reverse it, and translations change frame-relative offsets without changing internal chirality. No historical glyph semantics or geometric Hodge realization is inferred from this affine calculation.

### Discern the trace obstruction through modular image counts

Write $G=\mathrm{im}p\subseteq B$, which contains $NB$. For any abelian group $B$ (without requiring $B$ to be finite-free), the integral CRT decomposes $B/NB$ as the direct sum of $B/\ell^aB$ over the actual prime powers $\ell^a\parallel N$: the maps are simultaneous reduction, with the inverse given by integer CRT coefficients. The subgroup $O=G/NB$ is closed under these same integer projections. Its $\ell$-primary group is therefore exactly the image $J=\mathrm{im}(G\to B/\ell^aB)$. This holds even with torsion already downstairs.

When these image groups are finite, retain the images of the actual multiplications inside that quotient, not just the successively reduced downstairs groups. Put
$$v_k=\log_\ell|\ell^k J|,\qquad 0\le k\le a.$$
On a cyclic factor of order $\ell^e$ the image at level $k$ has order $\ell^{\max(e-k,0)}$, so $v_{k-1}-v_k$ counts exactly the factors with $e\ge k$. Their successive differences determine every multiplicity (with $v_a=0$). This recovers the full obstruction up to isomorphism and does not require a basis for $B$ or $G$.

The need to retain multiplication of the actual image is visible already at $N=4$, $B=\mathbb Z/4\oplus\mathbb Z/2$. The two subgroups generated by $(1,0)$ and by $(2,0),(0,1)$ respectively have exactly the same image orders modulo $2B$ and $4B$, namely 2 and 4; yet one is cyclic of order 4 and the other has two order-two factors. Their internal doubled images have sizes 2 and 1 respectively. Both satisfy the trace relation abstractly by taking $p$ to be inclusion of the subgroup and $i=0$ (here $4B=0$). Thus the finite-free modular reading does not apply directly when torsion is present downstairs.

For a finite-free $B$ of rank $d$, the simpler reading applies directly: the Smith factors $s_i$ of $G\subseteq B$ divide $N$, and $O=\bigoplus_i\mathbb Z/(N/s_i)$. Writing $r_k=\log_\ell|\mathrm{im}(G\to B/\ell^kB)|$ gives $r_k=\sum_i\max(0,k-v_\ell(s_i))$; its successive differences determine the same primary factors. For $N=4$, the images $\mathbb Z(1,0)+4\mathbb Z(0,1)$ and $2B$ in $\mathbb Z^2$ have identical obstruction order 4 but first image cardinalities 2 and 1 modulo 2 (logarithms 1 and 0). This distinguishes $\mathbb Z/4$ from $(\mathbb Z/2)^2$.

The [modular-homology reconstruction](https://github.com/TheCosmicPattern/bsd/blob/main/SCENE.md#read-the-torsion-profile-directly-from-modular-homology) reads actual adjacent degrees. Neither calculation asserts that geometric Chow groups have finite image counts, nor that a Chow lift for arbitrary Hodge classes has been attained. For how dividing away $N$ over $\mathbb{Q}$ aligns with the other integral seams and summary boundaries across the workshop, see the [Atlas primordial-cleave compass](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/ATLAS.md#navigating-across-charts-chains-and-primordial-cleaves).


## How much lift is lost in a tower?

Let $G\to H\to J$ be maps of finite primary obstruction groups with kernel exponents dividing $p^a,p^b$. The composite kernel has exponent dividing $p^{a+b}$. Its elements land in the second kernel, then multiplying by $p^b$ puts them in the first. Thus every realized final class killed by $p^k$ has every initial lift killed by $p^{k+a+b}$. The bound is attained in successive cyclic reductions of orders $p^{k+a+b},p^{k+b},p^k$ for $k>0$. A split projection can instead admit a lift killed by $p^k$ itself.

The exact depth of the **least** lift of $z$ is the first $j$ for which $z$ belongs to the composite image of $G[p^j]$. Retaining these nested images distinguishes a chosen target from an abstract isomorphism type. For example the two coordinate embeddings of $\mathbb Z/2$ into its square have identical image profiles, but only the first reaches $(1,0)$. Compare [image profiles recovered by preimages](https://github.com/TheCosmicPattern/bsd/blob/main/SCENE.md#what-does-a-map-carry-between-two-known-torsion-profiles). These statements apply when the comparison maps on obstruction groups have been constructed. They supply no algebraic cycle by themselves.


**Which losses occur together?** For a composite $f$ write $D_{jk}=|f(G[p^j])\cap H[p^k]|$. Among nonzero attained targets exactly $D_{jk}-D_{j-1,k}-D_{j,k-1}+D_{j-1,k-1}$ have order $p^k$ and least lift order $p^j$ for $j,k>0$. Remove the two smaller sets and restore their intersection. Keeping the counts gives numbers of targets. [Taking the same difference after logarithms](https://github.com/TheCosmicPattern/bsd/blob/main/SCENE.md#what-disappears-between-the-two-filtrations) measures dimensions of the successive quotients. For reduction modulo four from order eight, the cell $(3,2)$ holds two targets, 1 and 3, but one new dimension. This distinguishes multiplicity from independent directions without assuming the lift splits.
