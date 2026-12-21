# Hodge Conjecture — Dual Frames, Fermat Codimension Laws & Algebraic Cycle Witnesses

**A closed-form complementary-box polynomial gives the exact Noether–Lefschetz Hodge codimension for every dimension and degree of Fermat hypersurfaces (verified across all `141` Fermat quartic types in Lean 4 and exact $\mathbb{Q}$-RREF), while on a cubic fourfold containing a plane the cycle `3[P] − h²` pairs to `0` with the hyperplane square yet carries self-intersection `24`.** This repository combines a pure-`Init` Lean 4 kernel, exact rational/exterior-algebra verifiers, and an `amsart` manuscript on dual frames, integral trace obstructions, and bounded signed-cycle Chow families — while keeping the general rational Hodge conjecture explicitly isolated in [`OPEN_STATEMENTS.md`](OPEN_STATEMENTS.md).

## Headline Findings

Every theorem below is verified by Lean 4 and exact $\mathbb{Z}/\mathbb{Q}$ computation (`./verify_all.sh`); universal bounded-degree signed Chow witnesses ($p \ge 2$) remain explicitly open.

| Finding | Bottom-Line Result | Verification | Source |
|---|---|---|---|
| **Universal All-Dimension Fermat Codimension Law** | Proves the closed-form complementary-box law $[t^{pd-2p-2}]\prod (1-t^{d-1-e_i})/(1-t)$ across arbitrary dimension and degree — specializing to $(n_2^2 - 9n_2 + 30)/2 \in \{15, 11, 8, 6\}$ across **all `141` Fermat quartic types**. | Lean 4 (`fermat_universal_box_all_verified_hypersurfaces`, `fermat_quartic_nl_codimension_closed_form`) + exact $\mathbb{Q}$-RREF `H6` | [`arxiv_submission/Hodge_Residual.tex`](arxiv_submission/Hodge_Residual.tex) · [`lean/HodgeKernel/FrameAndTrace.lean`](lean/HodgeKernel/FrameAndTrace.lean) |
| **Hyperplane-Invisible Cubic-Fourfold Cycle (`Prop 3`)** | On a cubic fourfold containing a plane, $3[P] - h^2$ pairs to **`0`** with $h^2$ yet has self-intersection **`24`** (lattice $\det = 8$); first-order plane motions span `9` of `10` cubic terms, proving marked plane cubics form a smooth **`54`-dimensional** divisor inside `55`-dimensional cubics. | Lean 4 (`cubic_fourfold_plane_lattice`, `fermat_codim_and_hamming_sections`) + `H1, H2, H4` | [`examples/worked_run.py`](examples/worked_run.py) |
| **Integral Trace Obstruction & Modular Recovery (`Thm 1`)** | On degree-$N$ finite-flat covers, normalized trace $T = q_*/N$ splits rational residuals as $r = q^*(Tr)+\delta$, while integrally a downstairs witness exists iff $N \mid q_*r$ — and modular image counts recover the entire finite-free obstruction group. | Lean 4 (`normalized_trace_lens_split`, `integral_trace_obstruction`) + `H1, H4` | [`SCENE.md`](SCENE.md#retain-the-integral-trace-obstruction-instead-of-dividing-it-away) |
| **Weil Classes on $E^4$ & Signed-Cycle Dominance (`Thm 2, Prop 4`)** | Constructs explicit divisor-intersection Weil classes in $\bigwedge^4 \mathbb{Z}^8$, proves Zariski-dense bounded signed-cycle witnesses lift to a dominating proper Chow component (recovering Lefschetz `(1,1)`), and separates spaces with equal Betti numbers by cup product. | Exact $\bigwedge^4 \mathbb{Z}^8$ verifier `H3, H5` + Lean 4 | [`explore/verification/verify_hodge_frames_and_weil.py`](explore/verification/verify_hodge_frames_and_weil.py) · [`OPEN_STATEMENTS.md`](OPEN_STATEMENTS.md) |

**A hyperplane reading can miss an actual algebraic cycle.** Take three copies of a plane on a smooth cubic fourfold and subtract a section by two general hyperplanes. Both sides have degree three. Their difference pairs to zero with the hyperplane square but has self-intersection 24. The [worked example](examples/worked_run.py) checks the plane's equations and shows which deformation loses that witness.

The investigation develops dual algebraic frames, normalized trace on finite-flat covers, and bounded-degree relative cycle witnesses, alongside explicit cubic, K3 and exterior-algebra examples. A finite-flat trace also has an [exact integral obstruction](SCENE.md#retain-the-integral-trace-obstruction-instead-of-dividing-it-away); in the finite-free downstairs scene its entire group is discernible from [modular image counts](SCENE.md#discern-the-trace-obstruction-through-modular-image-counts). The general rational Hodge conjecture remains open; a cohomological projector is not by itself an algebraic cycle.

[Work a small example](examples/worked_run.py) · [Paper](arxiv_submission/Hodge_Residual.tex) · [Review, corrections and reports](FOR_REVIEWERS.md) · [Open statements](OPEN_STATEMENTS.md)

Verify: `./verify_all.sh` (Lean 4, exact rational and exterior-algebra checks, manifest, PDF and theorem ledger).

<a id="1-the-four-unconditional-pillars"></a>

## 1. Results and examples

1. **Projection and descent (Theorem 1).** Cycles with an invertible intersection matrix define a projector onto their span. On a finite-flat cover of degree $N$, normalized pushforward $T=q_*/N$ splits a rational residual as $r=q^*(Tr)+\delta$ with $T\delta=0$. Integrally, a downstairs witness exists precisely when $q_*r$ is divisible by $N$. Two such witnesses can yield the same pair of upstairs summands. [Criterion and worked example](SCENE.md#retain-the-integral-trace-obstruction-instead-of-dividing-it-away)
2. **Families of signed cycles (Theorem 2).** Fix the denominator and the degree bounds for the two effective cycles in a difference. If matching witnesses occur on a Zariski-dense set of fibers, one proper component of the relative Chow space dominates the base. The field-generic version uses a countable algebraically closed field of definition for the family. In codimension one, Lefschetz $(1,1)$ supplies the fiberwise witnesses.
3. **Which deformations preserve a plane? (Proposition 3).** On a cubic fourfold containing a plane, the intersection matrix has determinant 8 and the class $3[P]-h^2$ has degree zero and square 24. At the marked Fermat plane, moving the plane can cancel the cubic term $u_1^2u_2$. Adding $u_1u_2u_3$ makes cancellation impossible to first order. The nine possible plane motions span nine of the ten cubic terms. Forgetting the marked plane has injective differential at the Fermat example. The space of marked cubics is smooth of dimension 54, so its image has dimension 54 in the 55-dimensional space of cubics. A general cubic in that divisor contains finitely many planes. Part (c) constructs the projector onto $h^\perp$ on a polarized K3 surface using $\Delta_Y-o\times Y-Y\times o-h\times h/d$.
4. **Explicit divisor-intersection Weil classes on $E^4$ (`Proposition 4`):** Exact integer exterior-algebra verification in $\bigwedge^4 \mathbb{Z}^8$ showing $\operatorname{Re}(\Omega) = C_{13}C_{24} - B_{13}B_{24}$ and $\operatorname{Im}(\Omega) = B_{13}C_{24} + C_{13}B_{24}$.

```bash
python3 -B examples/worked_run.py    # five exact examples, H1 through H5
./verify_all.sh                      # full 5-stage verification gate
```

---

## 2. Theorem Ledger & Standing

| Label | Result | Standing | Machine Check |
| :--- | :--- | :--- | :--- |
| `thm:h_frame_trace` | Dual-frame projection, rational trace splitting and integral divisibility | **unconditional** | Lean 4 (`dual_frame_adj_mul_eq_det`, `normalized_trace_lens_split`, `integral_trace_obstruction`) and numerical checks H1, H4 |
| `thm:h_dominance` | Bounded signed-cycle dominance, field-generic lift & Lefschetz `(1,1)` corollary | **unconditional** | Properness + Chow parameter space (`Hodge_Residual.tex`) |
| `prop:h_cubic_k3` | Cubic-fourfold plane lattice ($\det=8$, sq. `24`), Fermat rank-9 tangent & K3 diagonal | **unconditional** | Lean 4 (`cubic_fourfold_plane_lattice`, `fermat_codim_and_hamming_sections`) + `H1, H2, H4` |
| `prop:h_weil` | Explicit divisor-intersection Weil classes on $E^4$ | **unconditional** | Exact $\bigwedge^4 \mathbb{Z}^8$ verifier `H3` |
| `thm:h_griffiths_dissolution` | First-order restrictions on Hodge type, and two spaces with equal Betti numbers but different cup products | **unconditional** | H5 computes multiplication ranks and evaluates the cocycles on oriented triangles. Lean checks the numerical identities for the stated matrices. |
| `thm:h_ten_interrogative_eversion` | Weil-involution packing $\mathcal{S}_V$, cycle-span Schur eversion, & all-`141` Fermat quartic law $(n_2^2-9n_2+30)/2 \in \{15,11,8,6\}$ | **unconditional** | Lean 4 (`weil_involution_hodge_riemann_packing`, `fermat_quartic_nl_codimension_closed_form`) + `H6` |
| `thm:h_fermat_all_dim_codim_law` | Universal all-dimension, all-degree Fermat complementary-box law $[t^{pd-2p-2}]\prod (1-t^{d-1-e_i})/(1-t)$ | **unconditional** | Lean 4 (`fermat_complementary_box_degree`, `fermat_universal_box_all_verified_hypersurfaces`) + exact $\mathbb{Q}$-RREF `H6` |
| `open:hodge_endpoint` | Universal bounded-degree / field-generic signed Chow witnesses `H-R4` ($p \ge 2$) | **open** | Explicitly isolated (`LTX-0` enforced) |

---

## 3. Navigation

- **Manuscript:** [`arxiv_submission/Hodge_Residual.tex`](arxiv_submission/Hodge_Residual.tex)
- **Reviewer Guide:** [`FOR_REVIEWERS.md`](FOR_REVIEWERS.md) · **Scene Audit:** [`SCENE.md`](SCENE.md) · **Open Frontier:** [`OPEN_STATEMENTS.md`](OPEN_STATEMENTS.md)
- **Pure-`Init` Lean 4 Kernel:** [`lean/HodgeKernel/FrameAndTrace.lean`](lean/HodgeKernel/FrameAndTrace.lean)
- **Verifier:** [`explore/verification/verify_hodge_frames_and_weil.py`](explore/verification/verify_hodge_frames_and_weil.py)

[Explore connected scenes](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/ATLAS.md#where-does-the-argument-still-have-to-cross-scales) · [Workshop map](https://github.com/TheCosmicPattern/TheCosmicPattern).
