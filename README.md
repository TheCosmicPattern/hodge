# Hodge Conjecture — Dual Frames, Fermat Codimension Laws & Algebraic Cycle Witnesses

> **Navigation:** [`TheCosmicPattern`](https://github.com/TheCosmicPattern/TheCosmicPattern) › [Scene Atlas: Crossing scales](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/ATLAS.md#where-does-the-argument-still-have-to-cross-scales) › **`hodge`** · [`SCENE.md`](SCENE.md) · [Worked Example](examples/worked_run.py) · [Open Statements](OPEN_STATEMENTS.md) · Peers: [`relational-distinction`](https://github.com/TheCosmicPattern/relational-distinction) · [`bsd`](https://github.com/TheCosmicPattern/bsd) · [`exact-residuals`](https://github.com/TheCosmicPattern/exact-residuals)

**A hyperplane reading can miss an actual algebraic cycle: on a smooth cubic fourfold containing a plane, $3[P] - h^2$ pairs to `0` with $h^2$ yet carries self-intersection `24`.** The vanishing pairing excludes a particular contribution, not the cycle itself. Further intersection and integral trace conditions discern what that reading leaves undetermined. This investigation pairs a pure-`Init` Lean 4 kernel, exact rational/exterior-algebra verifiers, and an `amsart` manuscript to develop dual algebraic frames, all-dimension Fermat Noether–Lefschetz codimension laws (`141` quartic types), integral finite-flat trace obstructions, and bounded-degree relative cycle witnesses — keeping the general rational Hodge conjecture explicitly isolated in [`OPEN_STATEMENTS.md`](OPEN_STATEMENTS.md) (a cohomological projector is not by itself an algebraic cycle).

---

[Which classes persist across the family?](SCENE.md#what-does-every-fibre-have-in-common) Even when the represented classes vary, a lower bound on their rank among global flat sections on a nonmeagre locus transfers to the common lattice. The exceptional fibres retain their additional classes.

## Outstanding Findings

[When does the family supply its own bound?](SCENE.md#when-does-the-family-supply-its-own-bound) A nonmeagre or positive-measure locus of signed witnesses forces a common degree bound and denominator. For a lattice basis the witnesses can even start on different such loci. The [geometric argument](arxiv_submission/Hodge_Residual.tex) uses relative Chow varieties. The table identifies the individual Lean lemmas and exact computations. Existence for arbitrary horizontal classes in codimension at least two remains open.

| Finding | Bottom-Line Verified Result | Verification | Source |
|---|---|---|---|
| **Universal All-Dimension Fermat Codimension Law** | Proves the closed-form complementary-box law $[t^{pd-2p-2}]\prod (1-t^{d-1-e_i})/(1-t)$ across arbitrary dimension and degree — specializing to $(n_2^2 - 9n_2 + 30)/2 \in \{15, 11, 8, 6\}$ across **all `141` Fermat quartic types**. | Lean 4 (`fermat_universal_box_all_verified_hypersurfaces`, `fermat_quartic_nl_codimension_closed_form`) + exact $\mathbb{Q}$-RREF `H6` | [`arxiv_submission/Hodge_Residual.tex`](arxiv_submission/Hodge_Residual.tex) · [`lean/HodgeKernel/FrameAndTrace.lean`](lean/HodgeKernel/FrameAndTrace.lean) |
| **Hyperplane-Invisible Cubic-Fourfold Cycle (`Prop 3`)** | On a cubic fourfold containing a plane, $3[P] - h^2$ pairs to **`0`** with $h^2$ yet carries self-intersection **`24`** (lattice $\det = 8$); first-order plane motions span `9` of `10` cubic terms, proving marked plane cubics form a smooth **`54`-dimensional** divisor inside `55`-dimensional cubics. | Lean 4 (`cubic_fourfold_plane_lattice`, `fermat_codim_and_hamming_sections`) + `H1, H2, H4` | [`examples/worked_run.py`](examples/worked_run.py) |
| **Integral Trace Obstruction & Modular Recovery (`Thm 1`)** | On degree-$N$ finite-flat covers, normalized trace $T = q_*/N$ splits rational residuals as $r = q^*(Tr)+\delta$, while integrally a downstairs witness exists iff $N \mid q_*r$ (`integral_trace_obstruction_iff`), towers can fail to split integrally (`integral_trace_tower_nonsplit`), and [modular image counts](SCENE.md#discern-the-trace-obstruction-through-modular-image-counts) recover the entire finite-free obstruction group. | Lean 4 (`normalized_trace_lens_split`, `integral_trace_obstruction_iff`, `integral_trace_tower_nonsplit`) + `H1, H4` | [`SCENE.md`](SCENE.md#retain-the-integral-trace-obstruction-instead-of-dividing-it-away) |
| **Weil Classes on $E^4$, `38/70` Pullback-vs.-Weil Split & Signed-Cycle Dominance (`Thm 2, Prop 4`)** | Constructs explicit divisor-intersection Weil classes in $\bigwedge^4 \mathbb{Z}^8$, proves geometric pullback and the Hodge Weil operator agree on **`38/70`** degree-4 basis products (all `16` Prop. 4 selections) and diverge on **`32/70`** (separated by a primitive `(3,1)` class), proves Zariski-dense bounded signed-cycle witnesses lift to a dominating proper Chow component (recovering Lefschetz `(1,1)`), and separates spaces with equal Betti numbers by cup product. | Exact $\bigwedge^4 \mathbb{Z}^8$ verifier `H3, H5` + Lean 4 (`hodge_e4_degree_four_action_split`) | [`explore/verification/verify_hodge_frames_and_weil.py`](explore/verification/verify_hodge_frames_and_weil.py) · [`OPEN_STATEMENTS.md`](OPEN_STATEMENTS.md) |

```bash
python3 -B examples/worked_run.py    # five exact examples, H1 through H5
./verify_all.sh                      # Lean 4, exact rational & exterior-algebra checks, manifest, PDF & DAG
```

[Work a small example](examples/worked_run.py) · [Paper](arxiv_submission/Hodge_Residual.tex) · [Review, corrections and reports](FOR_REVIEWERS.md) · [Open statements](OPEN_STATEMENTS.md)

---

<a id="1-the-four-unconditional-pillars"></a>

## 1. Formal Constructions & Worked Witnesses

1. **Dual-frame projection & finite-flat descent (`Theorem 1`):** Cycles with an invertible intersection matrix define a projector onto their span. Under $T = q_*/N$ on a degree-$N$ cover, $T\delta = 0$ rationally while integral descent requires $N \mid q_* r$ — and two distinct downstairs witnesses can share the same pair of upstairs summands ([worked criterion](SCENE.md#retain-the-integral-trace-obstruction-instead-of-dividing-it-away)). A cohomological projector is not by itself an algebraic cycle.
2. **Bounded signed-cycle families (`Theorem 2`):** Fixing the denominator and degree bounds for the two effective cycles in a difference forces any Zariski-dense locus of matching fiber witnesses to lift to a proper dominating component of the relative Chow space (over a countable algebraically closed field of definition); in codimension `1`, Lefschetz `(1,1)` supplies those fiberwise witnesses.
3. **First-order plane deformations & K3 projector (`Proposition 3`):** At the marked Fermat plane on a cubic fourfold, moving the plane cancels the cubic term $u_1^2 u_2$, whereas adding $u_1 u_2 u_3$ blocks cancellation to first order; the forgetful differential is injective, so a general cubic in the resulting `54`-dimensional divisor holds finitely many planes. Part (c) constructs the projector onto $h^\perp$ on a polarized K3 surface via $\Delta_Y - o \times Y - Y \times o - h \times h / d$.
4. **Explicit Weil classes on $E^4$ (`Proposition 4`):** Exact integer exterior-algebra verification in $\bigwedge^4 \mathbb{Z}^8$ constructs $\mathrm{Re}(\Omega) = C_{13}C_{24} - B_{13}B_{24}$ and $\mathrm{Im}(\Omega) = B_{13}C_{24} + C_{13}B_{24}$ directly from divisor intersections.

---

## 2. Theorem Ledger & Standing

| Label | Result | Standing | Machine Check |
| :--- | :--- | :--- | :--- |
| `thm:h_frame_trace` | Dual-frame projection, rational trace splitting, exact integral divisibility equivalence, & tower non-splitting | **unconditional** | Lean 4 (`dual_frame_adj_mul_eq_det`, `normalized_trace_lens_split`, `integral_trace_obstruction_iff`, `integral_trace_tower_nonsplit`) and numerical checks H1, H4 |
| `thm:h_dominance` | Bounded signed-cycle dominance, field-generic lift & Lefschetz `(1,1)` corollary | **unconditional** | Properness + Chow parameter space (`Hodge_Residual.tex`) |
| `prop:h_cubic_k3` | Cubic-fourfold plane lattice ($\det=8$, sq. `24`), Fermat rank-9 tangent & K3 diagonal | **unconditional** | Lean 4 (`cubic_fourfold_plane_lattice`, `fermat_codim_and_hamming_sections`) + `H1, H2, H4` |
| `prop:h_weil` | Explicit divisor-intersection Weil classes on $E^4$ | **unconditional** | Exact $\bigwedge^4 \mathbb{Z}^8$ verifier `H3` |
| `thm:h_griffiths_dissolution` | First-order restrictions on Hodge type, and two spaces with equal Betti numbers but different cup products | **unconditional** | H5 computes multiplication ranks and evaluates the cocycles on oriented triangles. Lean checks the numerical identities for the stated matrices. |
| `thm:h_ten_interrogative_eversion` | Weil-involution packing $\mathcal{S}_V$, cycle-span Schur eversion, & all-`141` Fermat quartic law $(n_2^2-9n_2+30)/2 \in \{15,11,8,6\}$ | **unconditional** | Lean 4 (`weil_involution_hodge_riemann_packing`, `fermat_quartic_nl_codimension_closed_form`) + `H6` |
| `thm:h_fermat_all_dim_codim_law` | Universal all-dimension, all-degree Fermat complementary-box law $[t^{pd-2p-2}]\prod (1-t^{d-1-e_i})/(1-t)$ | **unconditional** | Lean 4 (`fermat_complementary_box_degree`, `fermat_universal_box_all_verified_hypersurfaces`) + exact $\mathbb{Q}$-RREF `H6` |
| `open:hodge_endpoint` | Universal bounded-degree / field-generic signed Chow witnesses `H-R4` ($p \ge 2$) | **open** | Explicitly isolated (`LTX-0` enforced) |

---

## 3. Navigation & Peer Repositories

- **Manuscript & Review:** [`arxiv_submission/Hodge_Residual.tex`](arxiv_submission/Hodge_Residual.tex) · [`FOR_REVIEWERS.md`](FOR_REVIEWERS.md) · [`SCENE.md`](SCENE.md) · [`OPEN_STATEMENTS.md`](OPEN_STATEMENTS.md)
- **Lean 4 & Verifier:** [`lean/HodgeKernel/FrameAndTrace.lean`](lean/HodgeKernel/FrameAndTrace.lean) · [`verify_hodge_frames_and_weil.py`](explore/verification/verify_hodge_frames_and_weil.py)
- **Peers across [`TheCosmicPattern`](https://github.com/TheCosmicPattern):** Pins the `190`-theorem bare-`Init` Lean 4 core (`residual_obstruction` via [`lean/lakefile.toml`](lean/lakefile.toml) and verified in [`lean/Main.lean`](lean/Main.lean), including `abelian_order_census_xor_mod4_trichotomy` and `composite_readout_complement_kernel_identity` — the shared evaluation-order principle where dividing by cover degree $N$ over $\mathbb{Q}$ erases integral trace obstructions and makes non-split towers look split just as dropping carries or terminal kernels $K_N$ erases exact arithmetic shifts — mapped in [`CROSS_KERNEL_MAP.md`](https://github.com/TheCosmicPattern/relational-distinction/blob/main/lean/CROSS_KERNEL_MAP.md), [`SceneClosureCommon.lean`](https://github.com/TheCosmicPattern/relational-distinction/blob/main/lean/ResidualObstruction/SceneClosureCommon.lean), [`JointReciprocity.lean`](https://github.com/TheCosmicPattern/relational-distinction/blob/main/lean/ResidualObstruction/JointReciprocity.lean), and [Precipitated Offset Differential Relations](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/ATLAS.md#precipitated-offset-differential-relations-across-the-seven-kernels)) from [`relational-distinction`](https://github.com/TheCosmicPattern/relational-distinction), shares modular-homology torsion recovery with [`bsd`](https://github.com/TheCosmicPattern/bsd), and shares exact $\mathbb{Z}/\mathbb{Q}$ obstruction checks with [`exact-residuals`](https://github.com/TheCosmicPattern/exact-residuals).

[Explore connected scenes](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/ATLAS.md#where-does-the-argument-still-have-to-cross-scales) · [Workshop Root (`TheCosmicPattern`)](https://github.com/TheCosmicPattern/TheCosmicPattern)
