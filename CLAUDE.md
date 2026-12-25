# Advanced Analytics and Algorithmic Trading — book repository

This repository holds the source of *Advanced Analytics and Algorithmic Trading*, a textbook built
and published with MyST / Jupyter Book. The book is a work in progress, released in periodic
updates (see `markdown/releases.md`), and this file documents the conventions and workflow used to
extend it consistently.

## Purpose and audience

The book integrates the mathematics of algorithmic trading (stochastic calculus, stochastic
optimal control, Bayesian and causal inference, machine learning) with the practical craft of
execution, market making, and systematic investment. It grew out of lecture notes for three
audiences at once, and is written to serve all three without favoring one:

- **Practitioners** who want concrete, implementable models (quant researchers, execution/market
  making desk staff, risk teams).
- **Graduate students** on a quantitative finance / financial data science programme, for whom the
  book can serve as full course material — its parts map onto separate modules that can be taught
  independently (see `markdown/preface.md`, "How to Read This Book").
- **Analytics-focused readers** (pricing, liquidity research, risk modelling) who only need the
  first three parts and can skip the algorithm-specific parts entirely.

The target rigor is "mathematically rigorous without sacrificing the practical intuition that
makes models useful" — derivations are carried out in full, not asserted, and every formula is
tied back to an economic or market-structure intuition before and after the algebra.

## Repository layout

```
myst.yml              MyST project config: table of contents, numbering, bibliography, site
references.bib        Shared BibTeX bibliography for the whole book
welcome.md            Landing page (frontmatter numbering: false)
markdown/             One .md file per chapter/appendix, plus markdown/figures/ for all images
notebooks/            One .ipynb companion per chapter group; generates many of the figures in the text
requirements.txt      Minimal pip requirements (jupyter-book, matplotlib, numpy — see below)
venv/                 Local virtual environment used to build the book (not committed)
_build/               MyST build output (gitignored)
.github/workflows/deploy.yml   Builds and publishes the site, see Build and publish below
```

Chapter files live flat in `markdown/`, one per MyST label. Every chapter file starts
with a page-level label matching its filename (front and back matter can differ, e.g.
`release_notes` in `releases.md`), e.g. `(optimal_execution)=` at the top of
`markdown/optimal_execution.md`, immediately before the `# Title` heading. That label is also the
chapter's citation key for chapter-level `{ref}` links.

## Book structure

The table of contents lives in `myst.yml` under `project.toc` — treat that file, not this one, as
the authoritative current structure. As of now it is organized into these parts:

1. **Introduction** — `releases.md`, `dedication.md`, `preface.md`, `symbollist.md`
2. **Financial Markets Fundamentals** — `intro_financial_markets`, `intro_financial_instruments`,
   `algorithmic_trading`
3. **Mathematical and Computational Foundations** — `intro_bayesian`, `intro_causal`,
   `stochastic_calculus`, `stochastic_optimal_control`, `data_driven_methods`, `generative_ai`
4. **Advanced Analytics for Financial Markets** — `market_microstructure`, `lob_models`,
   `rfq_models`, `fair_price_estimation`, `liquidity_modelling`
5. **Execution Algorithms** — `execution_fundamentals`, `optimal_execution`, `execution_tactics`
6. **Market Making Algorithms** — `market_making_fundamentals`, `optimal_market_making`,
   `optimal_hedging`
7. **Investment Algorithms** — `quant_investment_fundamentals`, `optimal_investment_theory`
8. **Appendices** — `glossary`, `exercise_solutions`, `references`
9. **Notebooks** — one companion notebook per chapter group

Part 3 (Foundations) is deliberately written to be application-agnostic — e.g. `intro_bayesian`
and `intro_causal` do not assume the reader cares about trading — so that later parts can cite it
without duplicating any mathematics. `stochastic_optimal_control` in particular is scoped as a
*general* SOC toolkit (discrete-time DP/Bellman, the action-value/$Q$-function, continuous-time
HJB including jump-diffusion, LQSC/Riccati); techniques specific to one downstream application
(e.g. calculus-of-variations/Euler-Lagrange, which is only used by the Almgren-Chriss reduction in
`optimal_execution.md`) belong in the application chapter, not here. Before adding new general SOC
machinery (Pontryagin's maximum principle, LQG, a verification theorem), it belongs in
`stochastic_optimal_control.md`; before extending a technique that only one chapter uses, it
belongs in that chapter.

Known cross-chapter dependency chains (non-exhaustive — check each chapter's intro for its own
explicit prerequisites):
- `stochastic_calculus` → `stochastic_optimal_control` → `optimal_execution`, `optimal_market_making`
- `intro_causal` → `rfq_models` (back-door criterion → hit-probability identification; do-operator →
  pricing as intervention; counterfactuals → revenue attribution)
- `intro_bayesian` → `rfq_models` (Bayesian linear regression, Thompson sampling),
  `optimal_investment_theory` (Black-Litterman), `generative_ai` (temperature sampling, RAG)
- `data_driven_methods` → `generative_ai`, and its RL section grounds the RL sections in
  `execution_tactics`, `optimal_execution`, `optimal_market_making`

A chapter file named `almgren_chriss.md` no longer exists; that content was merged into
`optimal_execution.md`'s `sec:almgren_chriss` section. If an old reference to it ever resurfaces,
point it there.

## Notation conventions

Keep notation consistent across chapters rather than re-deriving a local convention:

- Wiener process $W_t$, filtration $\mathcal F_t$, generic SDE $dX_t = \mu\,dt + \sigma\,dW_t$.
- Stochastic optimal control value function: $J(t,x)$ in continuous time, $V_k(x)$ in discrete
  time.
- Almgren-Chriss: $x_t$ = remaining inventory, $v_t = -\dot x_t$ = trading rate, $\eta$ = temporary
  impact, $\gamma$ = permanent impact, $\lambda$ = risk aversion, $\kappa=\sqrt{\lambda\sigma^2/\eta}$.
- LQSC (linear-quadratic stochastic control): affine policy $K_k$ (gain matrix), $\ell_k$ (affine
  offset), Riccati matrix $P_k$.
- Market making bid/ask convention: the superscripts "b"/"a" on arrival counts and spreads always
  mean *which of the dealer's own quotes is hit* — a bid arrival is a client sell (`q → q+1`), an
  ask arrival is a client buy (`q → q-1`). Do not reuse "b"/"a" to mean "client buy/sell" — that
  reading is backwards and was a real bug once (see `optimal_market_making.md`).
- RfQ models: $\delta$ = half-spread, $\delta_\text{res}$ = client reservation spread,
  $\delta_\text{dealer}$ = competitor spread, $f(\delta) = P(\text{hit}\mid \text{do}(\delta))$.
- The symbol list in `markdown/symbollist.md` is the canonical reference if a chapter's own
  notation seems to conflict with another chapter's.

When a control variable is defined as minus the derivative of a monotonically moving state (e.g.
$v_t = -\dot x_t$ with $x_t$ decreasing), double-check sign bookkeeping explicitly — it is easy for
two minus signs to cancel in a final (often squared/variance) result while an intermediate step is
still wrong.

## Writing style

- Write narrative, pedagogical prose in full sentences. Avoid overusing em dashes ("—"): the
  author's own style is separate sentences or parentheses, with a comma where it reads naturally.
  This is a strong preference rather than a ban, so an occasional dash can stay where it is clearly
  the best option. Do not string together short, semicolon-chained clauses either. Before finishing
  any prose edit, grep the touched file for "—" and rewrite the hits that are not needed.
- Avoid stacking many short "epigraph-style" bolded run-in labels in a paragraph (e.g. **Setup:**,
  **State space:**, **Riccati solution:** each starting its own mini-paragraph). A short list of
  genuinely parallel, enumerable items inside one paragraph (e.g. "On safety: ... On sample
  efficiency: ...") is fine; a sequence of one-line stub subsections is not — write connected
  narrative instead.
- Reserve bullet lists for genuinely enumerable, parallel items (a list of cost components, a set
  of assumptions), not for walking through a derivation or an argument step by step.
- Some chapters use inline `**NOTE**` / `**Note**` comments in the markdown as the author's own
  review/revision mechanism. Check for this pattern before assuming a chapter is finished, and
  treat any "complete" status as provisional until confirmed with the author.
- Before writing any non-trivial formula into prose, verify it independently first (hand algebra,
  a symbolic check with `sympy`, a Monte Carlo simulation, or literature cross-checking against the
  cited primary source). If a formula is changed, also re-run the corresponding notebook cell and
  sanity-check that the qualitative story in the text still holds — a formula fix that looks
  cosmetic can silently invalidate a backtest or simulation figure.

## MyST conventions (numbering, cross-references, citations)

This book is built with **Jupyter Book 2.1.0**, a thin wrapper around **mystmd**. All project
configuration lives in `myst.yml` (there is no `_config.yml`/`_toc.yml`; stray `._config.yml.bak`
/ `._toc.yml.bak` files at the repo root are leftover AppleDouble shadow files from an old
classic-Jupyter-Book setup and can be ignored/removed).

Numbering is configured in `myst.yml` under `project.numbering`: `heading_1` is disabled (a
`{title: ..., children: [...]}` part grouping shifts the heading-depth offset for nested pages, and
enabling `heading_1` would add a spurious leading "0." to every section number), while `heading_3`,
`heading_4`, and `heading_5` govern `##`, `###`, and `####` respectively for chapter pages.

Cross-reference rules, found empirically and not fully documented by mystmd itself:
- A bare `{ref}`label`` or `{numref}`label`` to a **heading** (depth ≥ 2, e.g. a `##`/`###` section)
  always renders the heading's *title text*, never its number, no matter how numbering is
  configured. To show a number, use explicit custom text with the `%s` placeholder on every single
  occurrence: `` {numref}`Section %s <label>` ``. Always do this for section/subsection
  cross-references; never use a bare `{ref}`/`{numref}`` for one.
- **Page-level** labels (the `(label)=` line right before a chapter's `# Title`) resolve as a plain
  navigational link and do not support `%s` numbered substitution at all — this is a hard mystmd
  limitation, not a config gap. Chapter-level `{ref}`label`` links intentionally keep showing the
  full chapter title (e.g. "developed in chapter Stochastic Optimal Control"); don't try to force
  these to show a number.
- Figure/table labels (prefixed `fig:`/`table:`) are different: a bare `{numref}`fig:label`` does
  show "Figure N" by default, because figures have no title text to fall back to.
- Citations use `{cite:p}`key`` (parenthetical) or `{cite:t}`key`` (textual, "Author (year) show
  that...") against `references.bib`.
- A label only gets a number if it is immediately followed, across blank lines, by a real
  `#`-prefixed heading line on the very next non-blank line — bold text or a paragraph in between
  breaks the association and the label resolves as an unnumbered page-kind target instead.
- Every non-chapter page (front/back matter, `welcome.md`, and every notebook in `notebooks/`) sets
  `numbering: false` in its frontmatter, so it doesn't consume a chapter-number slot. For a
  `.ipynb` file this frontmatter must be the **very first cell**, of markdown type (a `raw` cell or
  notebook-level metadata key is silently ignored by mystmd). When adding a new appendix or
  notebook, remember to set this or every later chapter's number will shift.

## Figures and notebooks

- All figures live in `markdown/figures/`, referenced from chapter markdown via
  ```` ```{figure} figures/<name>.png ```` blocks with a `name: fig:<label>` and caption, then cited
  in prose with `` {numref}`fig:<label>` ``.
- Figure filenames loosely follow a chapter-group prefix (e.g. `ac_*` for Almgren-Chriss,
  `mm_*` for market making, `qi_*` for quant investment, `gai_*` for generative AI, `BLR_*`/`BML_*`/
  `PGM_*` for Bayesian/causal chapters) — follow the existing prefix for a chapter group rather than
  inventing a new naming scheme.
- Each chapter group has one companion notebook in `notebooks/` (e.g.
  `notebooks/execution_algorithms.ipynb` for `execution_fundamentals.md` + `optimal_execution.md`,
  `notebooks/market_making.ipynb` for the market-making chapters). When a
  notebook produces a figure, change the cell that generates it, not just the PNG, and re-run it so
  the two stay in sync. Not every figure has a generator: some are diagrams or external images, and
  about half of the figures are not saved by name from any notebook or script.
- Figure file names are case-sensitive in the published build (Linux) even though they are not on
  macOS. Match the exact case, e.g. `Poisson_process.png`.
- A few one-off figure-generation scripts also exist directly in `notebooks/`
  (e.g. `gen_execution_tactics_figs.py`, `gen_hedging_figs.py`) for figures not worth a full
  notebook section.

## Exercises and solutions

Every chapter ends with an `## Exercises` section, except `intro_financial_markets` and
`algorithmic_trading`, which do not have one yet. Worked solutions are
collected centrally in `markdown/exercise_solutions.md`, organized by chapter under its own
heading, numbered sequentially within each chapter. When exercises are added, removed, or
reordered in a chapter, renumber both the chapter's own `## Exercises` list and the matching block
in `exercise_solutions.md` together — they must stay in lockstep.

## Build and publish

Publishing is automatic. Every push to `main`, including a merged pull request, runs
`.github/workflows/deploy.yml`, which builds the book, pushes the result to the `gh-pages` branch and
asks GitHub Pages to rebuild. Pull requests run the same build as a check, without publishing.

To preview locally, from the repo root:

```bash
source venv/bin/activate
jupyter-book start          # live preview
jupyter-book build --html   # full static build, as in CI
```

Key points:
- The build output in `_build/` is gitignored and never committed to `main`.
- GitHub Pages must stay configured as **"Deploy from a branch" → `gh-pages`**. The workflow does not
  use GitHub's own Pages deployment actions.
- The site lives at the root of its domain, so `BASE_URL` must stay unset.
- The Jupyter Book version (in the workflow) and the theme version (in `myst.yml`) are pinned.
  Upgrade them deliberately, and check the rendered site when you do.
- The workflow replaces the `localhost` address that the build writes into `sitemap.xml` and
  `robots.txt` with the real domain. A manual publish does not.
- A build warning like "Unknown width Xin in getImageWidth" is harmless (the theme doesn't parse
  inch-specified widths but still renders the figure correctly).

Manual fallback, only if the workflow is unavailable:

```bash
jupyter-book build --html
ghp-import -n -p -f -c www.datasciencealgotrading.com _build/html
```

Always rebuild first, because `ghp-import` publishes a stale `_build/html` without complaint. The
`-c` flag is mandatory: without it, the `CNAME` file disappears from `gh-pages` and the custom domain
can be dropped.

Troubleshooting:
- Site not updating → check the latest "Build and publish book" run in the repository's Actions tab.
- Custom domain broken → check `git show origin/gh-pages:CNAME`, and confirm the custom domain is
  still set under Settings → Pages.
- `dig www.datasciencealgotrading.com CNAME +short` should resolve to the GitHub Pages host.

## Working conventions for future edits

- Treat `markdown/releases.md` as the authoritative, up-to-date record of what has shipped and
  what the most recent focus was; treat any chapter-status claim elsewhere (including this file)
  as a point-in-time snapshot that can drift, and re-read the chapter itself before relying on it.
- When rewriting or deepening a chapter's derivations, reuse proof techniques already established
  elsewhere in the book (e.g. a particular order-of-integration swap, a particular DP/certainty
  equivalence argument) rather than inventing a new one, and make the connection explicit in the
  prose so the specific derivation visibly instantiates the general framework (e.g. tie a result
  back to LQSC's own $K_k,\ell_k$ notation) instead of floating free of it.
- The book targets both PDF export (`exports/aaat.pdf`, `plain_latex_book` template) and the MyST
  web build, configured together in `myst.yml` — check that new content (figures, directives) is
  compatible with both outputs.
