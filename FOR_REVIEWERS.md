# Which pairing separates two classes?

On a cubic fourfold containing a plane, two opposite classes both have square 24 and degree zero. Pair them with the plane itself. One gives 8, the other −8.

Try $3[P]-h^2$ and $h^2-3[P]$ in [H1 · the cubic plane](arxiv_submission/anc/verify_hodge_frames_and_weil.py). In H6 the missing distinction survives even a zero residual square. Across a family, a Zariski-dense set of fibres with signed cycle witnesses of bounded degree and common denominator suffices for the geometric argument in Theorem 2.

Run `python3 -B tools/check_tex_parity.py --run`. It checks the [manifest](docs/governance/MANIFEST.txt) and runs each manuscript companion alone with the Python standard library. Use `./verify_all.sh` for the worked example, Lean, paper and diagram together.

## What the checks establish

1. **Lean 4 algebraic proofs** (warnings treated as errors)
   - Run `(cd lean && lake build && lake exe check)`. In the integral span of $h^2$ and $[P]$, a class of degree 8 and square 24 is uniquely $3h^2-[P]$. At degree zero the same square allows both signs of $3[P]-h^2$. The executable shows the plane pairings that distinguish them. For the proof in either direction, see `cubic_plane_degree_square_iff` and the calculation after Proposition 3.
   - Inspect [`lean/HodgeKernel/FrameAndTrace.lean`](lean/HodgeKernel/FrameAndTrace.lean): verifies `dual_frame_adj_mul_eq_det`, `dual_frame_idempotent_scaled`, `cubic_fourfold_plane_lattice`, `normalized_trace_lens_split`, `integral_trace_obstruction`, and `fermat_codim_and_hamming_sections`.
2. **Exact arithmetic and exterior algebra**
   - `H1` uses $G=\begin{pmatrix}3&1\\1&3\end{pmatrix}$. Its determinant is 8. Multiplying by $( -1,3)^\top$ gives $(0,8)^\top$, so observing the first pairing alone loses the sign.
   - `H2`: two pencils through the Fermat cubic restrict to zero and to $tu_1u_2u_3$ on the marked plane. To see why a nonzero restriction can still permit first-order motion, try $u_1^2u_2$. Choosing the first linear form $-u_2/3$ cancels it. Adding $u_1u_2u_3$ to that same restriction leaves a term every tangent column misses. The nine columns span the full hyperplane of cubics whose $u_1u_2u_3$ coefficient vanishes.
   - H3 pulls back the area form along $z_j+s z_k$. For $s=i$ the second factor contributes once, and for $s=1+i$ it contributes twice. In the chosen form $\Omega$, each of the four one-forms has eigenvalue $i$. Conjugate the last one and the product changes sign. Conjugate the third as well and the sign returns, now on a form of type $(4,0)$. The verifier checks all 16 choices of one form per factor. The divisor intersections in Proposition 4 explain why the real and imaginary parts of $\Omega$ are algebraic.
   - `H4`: on the same three sheets, $(2,1,0)$ has integral mean 1 and $(1,0,0)$ has mean $1/3$. Both residuals sum to zero. Only the first decomposition is integral. Lean's `three_sheet_integral_trace` proves the divisibility criterion for every integer triple. H4 also exchanges identity and doubling on $\mathbb Z/4$. Both diagrams give two downstairs witnesses for zero. Only one diagram has two distinct upstairs decompositions.
   - For the K3 diagonal in part (c) of `prop:h_cubic_k3`, take $h^2=2$ and $e,f$ perpendicular to $h$. The primitive part of $h+e$ is $e$. In the basis $(h,h+e,f)$ this changes $(0,1,0)$ to $(-1,1,0)$. Exchange the first two basis vectors: now the first vector pairs to zero with $h$, yet the projection still divides by $h^2=2$. The same output $e$ has coordinates $(1,0,0)$. Run `python3 examples/worked_run.py` for all three coordinate checks.

   - `H5`: try imposing both quartic K3 residue conditions. Each has rank one and permits 18 deformation dimensions. The two computed rows are independent and permit 17 dimensions together. The same check evaluates the cup product on fourteen oriented torus triangles. Coordinate displacements give determinant 49, while cocycles with unit periods give determinant 1. On the wedge, both circle cocycles vanish on the sphere and the pairing has rank zero.

## Questions about the proofs

1. **Does this claim to solve the Hodge conjecture in codimension $p \ge 2$?**
   **No.** `open:hodge_endpoint` (`H-R4`) is explicitly typed `open` and enforced by `LTX-0`.
2. **Why does this separate rational Hodge from integral Hodge?**
   Theorem 1(b) divides a pushforward by the degree over the rationals. Integrally, a class admits the stated decomposition exactly when its pushforward is divisible by that degree. H4 checks one failure at degree three. The [integral comparison](SCENE.md#retain-the-integral-trace-obstruction-instead-of-dividing-it-away) gives examples at the same degree with different outcomes.
3. **Why is `Proposition 3(a)` (`G = [[3,1],[1,3]]`) non-circular?**
   Both $z_1 = h^2$ and $z_2 = [P]$ are constructed explicitly as actual algebraic cycles in $\mathrm{CH}^2(X)_{\mathbb{Q}}$ independently of the Hodge conjecture, and the Fermat tangent calculation (`Prop. 3(b)`) proves the incidence family dominates a divisor in the smooth cubic parameter space.

## When zero leaves the class undecided

In [H6 · the Schur test](arxiv_submission/anc/verify_ten_interrogative_eversion.py) on $(\mathbb P^1)^4$, put $Z=D_1D_3+D_2D_4$ and $\gamma=D_1D_2$. Each $D_i^2$ vanishes. Thus $Z^2=2$ and $\gamma Z=\gamma^2=0$. The zero class gives those same last two readings. Intersect with $D_3D_4$ to get 1 for $\gamma$ and 0 for zero. A vanishing Schur residual square proves membership under definiteness on the joint span. Without it, test the residual against a full dual basis.

## Errata

In Theorem 6, the sign of the Weil operator detects odd offsets from middle type. A nonzero even offset has the same sign as the middle type. Averaging over phases of order greater than $p$ isolates the middle type. The scalar Schur test needs the definiteness hypothesis above.

## Questions and verification reports

The project opened [the witness question](https://github.com/TheCosmicPattern/hodge/issues/1) about degree and denominator bounds in families, and [the shared-observation question](https://github.com/TheCosmicPattern/hodge/issues/2) about distinguishing possible obstructions across experiments. For an objection to a proof, identify the claim and the hypothesis that your example satisfies or violates. For a verifier that passes an incorrect result, give the revision, command, input, and expected calculation. In H1, for instance, exchanging the coefficients of the plane and hyperplane classes preserves the square 24 but changes the hyperplane pairing from 0 to 8. Checking the square alone would miss the exchange. [Report a mathematical objection or verifier failure](https://github.com/TheCosmicPattern/hodge/issues/new/choose).
