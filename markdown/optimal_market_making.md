(optimal_market_making)=
# Optimal Market Making

## Introduction

The market-making problem asks: given that you commit to quote firm bid and ask prices, how should those prices depend on your current inventory, the asset's price dynamics, the arrival rate and price-sensitivity of client orders, your risk preferences, and the liquidity cost of closing your position? Chapter {ref}`market_making_fundamentals` introduced the economic intuitions qualitatively. This chapter provides the mathematical answers.

We proceed in four stages. We begin with the **classic market-microstructure models** ({numref}`Section %s <sec:omm_classic>`), Grossman-Miller {cite:p}`grossman1988liquidity` and Glosten-Milgrom {cite:p}`glosten1985bid`, and derive their key results in full, treating them as static equilibrium benchmarks that characterize inventory risk and information-asymmetry spreads respectively. We then move to the **single-trade model** ({numref}`Section %s <sec:omm_single>`): a dealer receives one RfQ, quotes a spread, and, if she wins, must liquidate the resulting inventory by end of day at market. This minimal dynamic problem captures all three spread components (static trade uncertainty, inventory risk, liquidity cost) in a single closed-form expression and extends cleanly to the multi-asset case via the covariance matrix of instrument prices.

The **Avellaneda-Stoikov (AS) framework** ({numref}`Section %s <sec:omm_as>`) generalises to a continuous stream of orders: the dealer posts live bid and ask prices that attract arrivals from a Poisson process with exponentially decreasing intensity. We derive the Hamilton-Jacobi-Bellman (HJB) equation in the general multi-asset setting, reducing the optimisation to a system of nonlinear ODEs for a scalar indifference function $u(t, \mathbf{q})$, and show how the optimal quotes depend on the first- and second-order discrete derivatives of $u$ with respect to inventory. {numref}`Section %s <sec:omm_asym>` then develops the **Guéant-Lehalle-Fernández-Tapia (GLF) infinite-horizon approximation** {cite:p}`gueant2012dealing`, which linearises the system and yields closed-form expressions for the optimal spread and inventory-skew, making the parameter dependences explicit.

{numref}`Section %s <sec:omm_apps>` discusses the application of the AS framework to both limit order books (the original context) and RfQ dealer markets. {numref}`Section %s <sec:omm_enrich>` collects four extensions that enrich the baseline model: a **liquidity penalty** that closes the loop with the single-trade model; **Ornstein-Uhlenbeck mid-price dynamics** that incorporate relative-value beliefs; **asymmetric order flow** (flow imbalance); and **client segmentation** as treated in the D2C context of chapter {ref}`rfq_models`. Finally, {numref}`Section %s <sec:omm_rl>` closes the chapter with a model-free alternative, reinforcement learning, which learns a quoting policy directly from trading experience rather than from an assumed model of arrivals, prices and risk preferences.

Mathematical prerequisites are the stochastic calculus of chapter {ref}`stochastic_calculus` (Itô's lemma, Poisson processes) and the stochastic optimal control tools of chapter {ref}`stochastic_optimal_control` (HJB equations, value functions).

(sec:omm_classic)=
## Classic market-making models

### Grossman-Miller: inventory risk

The model of {cite:t}`grossman1988liquidity` isolates inventory risk in a stylised three-period setting. There are $n$ identical market makers (MMs) and two waves of liquidity traders. At $t = 1$, a liquidity trader LT$_1$ needs to sell $i > 0$ units immediately. At $t = 2$, a second liquidity trader LT$_2$ needs to buy the same $i$ units. Time $t = 3$ is the terminal date at which all agents liquidate. MMs start at $t = 1$ with cash $W_0$ and zero inventory. The asset price follows

$$S_1 = \bar{S}, \qquad S_3 = S_2 + \varepsilon, \quad \varepsilon \sim \mathcal{N}(0, \sigma^2)$$

where $S_2$ is to be determined in equilibrium, and $\varepsilon$ is unknown at $t = 1$. All agents have exponential (CARA) utility $U(W) = -e^{-\gamma W}$ with risk-aversion coefficient $\gamma > 0$.

**Equilibrium at $t = 2$.** When LT$_2$ arrives at $t = 2$, each MM holds $i/n$ units purchased at $t = 1$. Each MM's terminal wealth if she sells all her inventory at $S_2$ is deterministic: $W_0 + (S_2 - S_1) \cdot i/n$. If, instead, some inventory were carried to $t = 3$ at the risky price $S_3$, the MM would demand a risk premium. In competitive equilibrium with symmetric MMs, LT$_2$ absorbs the full supply $i$ at price $S_2 = S_1$: MMs sell at the same price they bought, earning zero on the round trip {cite:p}`grossman1988liquidity`.

**Equilibrium at $t = 1$.** The MMs anticipate selling at $S_2 = S_1$ at $t = 2$, but $S_1$ itself is the quantity to be determined. Each MM purchases $q = i/n$ units at price $S_1 = p_{\mathrm{bid}}$. Her wealth at $t = 3$ if she unwinds at $t = 2$ is:

$$W = W_0 + (S_2 - p_{\mathrm{bid}}) \cdot q$$

Since $S_2$ is uncertain from the $t=1$ perspective (it depends on the new information arriving between $t = 1$ and $t = 2$, modelled as $S_2 = \bar{S} + \eta$ with $\eta \sim \mathcal{N}(0, \sigma^2)$), the MM faces price risk over the holding period. For CARA utility, the certainty equivalent of a normally distributed payoff $X \sim \mathcal{N}(\mu, \sigma^2)$ is

$$\mathrm{CE}[X] = \mu - \frac{\gamma}{2}\sigma^2$$

The MM's certainty equivalent of buying $q = i/n$ units at $p_{\mathrm{bid}}$ and selling them at the risky $S_2$ is:

$$\mathrm{CE}[W] = W_0 + \bigl(\bar{S} - p_{\mathrm{bid}}\bigr) \cdot \frac{i}{n} - \frac{\gamma}{2}\sigma^2 \cdot \left(\frac{i}{n}\right)^2$$

For the MM to be willing to absorb LT$_1$'s sale, that is $\mathrm{CE}[W] \geq W_0$, divide the inequality through by the per-MM quantity $i/n$ to isolate the bid, which is legitimate since $i/n>0$:

$$\bar{S} - p_{\mathrm{bid}} - \frac{\gamma\sigma^2}{2}\cdot\frac{i}{n} \geq 0 \quad\Longrightarrow\quad p_{\mathrm{bid}} \leq \bar{S} - \frac{\gamma\sigma^2}{2}\cdot\frac{i}{n}$$

In competitive equilibrium, the bid is as large as possible consistent with MM participation, giving the **Grossman-Miller spread**:

$$\boxed{p_{\mathrm{bid}} = \bar{S} - \frac{i\,\gamma\,\sigma^2}{2n}, \qquad \text{spread}_{\mathrm{GM}} = \frac{i\,\gamma\,\sigma^2}{n}}$$

The spread compensates the $n$ MMs collectively for bearing inventory risk on $i$ units for one period. It increases with volatility $\sigma^2$, trade size $i$, and risk aversion $\gamma$, and decreases with the number of competing MMs $n$: compression to zero as $n \to \infty$ reflects perfect competition eliminating rents. Chapter {ref}`market_making_fundamentals` ({numref}`Section %s <sec:mm_risks>`) presents the economic interpretation; {numref}`fig:mm_gm_sensitivities` illustrates these parameter sensitivities directly.

```{figure} figures/mm_gm_sensitivities.png
:name: fig:mm_gm_sensitivities
:width: 9in
The Grossman-Miller spread's sensitivity to each parameter in turn, holding the other three at their baseline values ($i=100$, $\gamma=10$, $\sigma=2\%$, $n=5$, marked by the dashed line in each panel). The spread falls away sharply as competing market makers enter, confirming that it is a rent competed away by entry rather than a fixed cost of liquidity provision; it grows linearly in trade size $i$ and risk aversion $\gamma$, and convexly in volatility $\sigma$ through the $\sigma^2$ dependence.
```

### Glosten-Milgrom: information asymmetry

The model of {cite:t}`glosten1985bid` isolates adverse selection. A single competitive MM quotes firm bid $b$ and ask $a$. The asset has a binary future value $v$:

$$v = V_H \text{ with probability } p, \qquad v = V_L \text{ with probability } 1-p, \quad V_H > V_L$$

with prior mean $\mu = p V_H + (1-p) V_L$. A fraction $\alpha \in [0,1]$ of all counterparties are **informed traders** who know $v$; the remaining fraction $1-\alpha$ are **uninformed liquidity traders** who buy or sell with probability $\frac{1}{2}$ each, regardless of prices. Informed traders act optimally: they buy if $v = V_H > a$, sell if $v = V_L < b$, and do nothing otherwise.

**Zero-profit ask.** By Bayes' theorem, the probability the counterparty is informed conditional on a buy order is:

$$P(\text{informed} \mid \text{buy}) = \frac{\alpha p}{\alpha p + (1-\alpha)/2}$$

The MM's expected profit on a buy is:

$$\mathbb{E}[\pi \mid \text{buy}] = a - \mathbb{E}[v \mid \text{buy}]$$

$$\mathbb{E}[v \mid \text{buy}] = \frac{\alpha p\, V_H + (1-\alpha)/2\, \cdot \mu}{\alpha p + (1-\alpha)/2}$$

Setting $\mathbb{E}[\pi \mid \text{buy}] = 0$ gives the zero-profit ask. Analogously for the bid. For the symmetric case $p = \frac{1}{2}$, so $\mu = \frac{V_H + V_L}{2}$ and both informed buy/sell flows are equally likely, the expressions simplify:

$$\mathbb{E}[v \mid \text{buy}] = \frac{\alpha/2 \cdot V_H + (1-\alpha)/2 \cdot \mu}{\alpha/2 + (1-\alpha)/2} = \alpha V_H + (1-\alpha)\mu = \mu + \alpha(V_H - \mu)$$

The **Glosten-Milgrom quotes** in the symmetric case are therefore:

$$\boxed{a = \mu + \alpha(V_H - \mu), \qquad b = \mu - \alpha(\mu - V_L), \qquad \text{spread}_{\mathrm{GL}} = \alpha(V_H - V_L)}$$

The spread is strictly proportional to $\alpha$, the fraction of informed flow, and to the magnitude of the informational asymmetry $V_H - V_L$. With $\alpha = 0$ (no informed traders), competitive pressure eliminates the spread entirely. As $\alpha \to 1$, the ask approaches $V_H$ and the bid approaches $V_L$: the MM refuses to quote inside the full range of possible values because any trade would be a loss. {numref}`fig:mm_gl_spread` illustrates both relationships.

```{figure} figures/mm_gl_spread.png
:name: fig:mm_gl_spread
:width: 9in
Glosten-Milgrom bid and ask (left) and spread (right) as functions of the informed fraction $\alpha$, for $V_H=102$, $V_L=98$, $p=\frac12$. The quotes fan out symmetrically around the prior mean $\mu$ and the spread grows linearly in $\alpha$, reaching the full range $V_H-V_L$ only in the limit of an entirely informed order flow.
```

**The general, asymmetric case.** When $p \neq \frac{1}{2}$, the same zero-profit logic applies separately to each side of the book, but the weight placed on informed flow is no longer the same on both sides. A buy order is informative of $v=V_H$ with weight $\alpha p$, the probability of an informed trader who, knowing $v=V_H$, chooses to buy; a sell order is informative of $v=V_L$ with weight $\alpha(1-p)$, the probability of an informed trader who, knowing $v=V_L$, chooses to sell. These two weights coincide only when $p=\frac12$, which is why the symmetric case above could treat $\alpha$ as a single common weight on both sides. Repeating the Bayes'-rule calculation above with this distinction tracked explicitly,

$$a = \frac{\alpha p\,V_H + \frac{1-\alpha}{2}\mu}{\alpha p + \frac{1-\alpha}{2}}, \qquad b = \frac{\alpha(1-p)\,V_L + \frac{1-\alpha}{2}\mu}{\alpha(1-p) + \frac{1-\alpha}{2}}$$

which reduces exactly to the symmetric formulas above when $p=\frac12$, since then $\alpha p=\alpha(1-p)=\alpha/2$. Because the ask is weighted by $\alpha p$ and the bid by $\alpha(1-p)$, a shift in the prior $p$ moves the two quotes by different amounts, and the resulting spread $a-b$ need not simply scale with $\alpha(V_H-V_L)$ the way it does in the symmetric case: moving $p$ away from one half makes one side's order flow relatively more informative and the other relatively less so, and the spread can narrow as readily as it can widen, depending on the direction of that shift.

(sec:omm_single)=
## The single-trade model

Before tackling the full dynamic AS framework, we study the simplest non-trivial problem: a dealer receives one RfQ, quotes a half-spread $\delta$, and, if she wins, must unwind the resulting inventory by the end of the day $T$. This model connects directly to chapter {ref}`rfq_models` but adds the explicit inventory liquidation and its market-impact cost.

### Setup

The dealer holds an existing multi-asset inventory $\mathbf{q}_0 \in \mathbb{R}^d$ at time $t_0$. A client sends an RfQ for instrument $i$ of size $\bar{q}$ (e.g. a buy RfQ: the client wishes to buy $\bar{q}$ units). The multi-asset mid-price vector $\mathbf{S}_{t_0} = \mathbf{s}_0$ evolves as

$$d\mathbf{S}_t = \boldsymbol{\Sigma}\, d\mathbf{W}_t$$

where $\boldsymbol{\Sigma} \in \mathbb{R}^{d \times d}$ and $\mathbf{W}_t$ is a $d$-dimensional Brownian motion, so $\mathbf{S}_T - \mathbf{s}_0 \sim \mathcal{N}(\mathbf{0},\, \boldsymbol{\Gamma}(T-t_0))$ with covariance matrix $\boldsymbol{\Gamma} = \boldsymbol{\Sigma}\boldsymbol{\Sigma}^T \in \mathbb{R}^{d\times d}$.

If the dealer wins the RfQ with half-spread $\delta^i$ (she sells $\bar{q}$ units at $s_0^i + \delta^i$), her new inventory is $\mathbf{q}_1 = \mathbf{q}_0 - \bar{q}\,\mathbf{e}_i$. She then liquidates $\mathbf{q}_1$ by time $T$ at market, incurring a liquidity cost $\ell(\mathbf{q}_1)$ to account for the bid-offer spread and market impact of closing a position of that size. The client's RfQ hit probability is $f(\delta^i) = e^{-k\delta^i}$ (exponential demand, as in chapter {ref}`rfq_models`).

### Optimal spread

The dealer's terminal wealth if she wins is:

$$W_T^{\mathrm{hit}} = \bar{q}(s_0^i + \delta^i) - \bar{q}\,S_T^i + \mathbf{q}_1 \cdot \mathbf{S}_T - \ell(\mathbf{q}_1)$$

The first two terms represent the transaction: she sells at $s_0^i + \delta^i$ and eventually buys back at $S_T^i$ (which equals $s_0^i$ plus the Brownian increment). The third term is the mark-to-market of the residual position. Rearranging:

$$W_T^{\mathrm{hit}} = \bar{q}\,\delta^i + \mathbf{q}_0\cdot\mathbf{s}_0 + \mathbf{q}_1\cdot(\mathbf{S}_T - \mathbf{s}_0) - \ell(\mathbf{q}_1)$$

where $\mathbf{q}_1 \cdot (\mathbf{S}_T - \mathbf{s}_0) \sim \mathcal{N}(0,\, \tau\, \mathbf{q}_1^T \boldsymbol{\Gamma}\mathbf{q}_1)$ with $\tau = T - t_0$. Under CARA utility, the certainty equivalent is:

$$\mathrm{CE}[W_T^{\mathrm{hit}}] = \bar{q}\,\delta^i + \mathbf{q}_0\cdot\mathbf{s}_0 - \ell(\mathbf{q}_1) - \frac{\gamma\tau}{2}\,\mathbf{q}_1^T\boldsymbol{\Gamma}\mathbf{q}_1$$

The incremental gain from hitting the RfQ relative to not hitting (keeping inventory $\mathbf{q}_0$) is:

$$\Delta\mathrm{CE} = \bar{q}\,\delta^i - \underbrace{\bigl[\ell(\mathbf{q}_1) - \ell(\mathbf{q}_0)\bigr]}_{\Delta\ell} - \frac{\gamma\tau}{2}\underbrace{\bigl[\mathbf{q}_1^T\boldsymbol{\Gamma}\mathbf{q}_1 - \mathbf{q}_0^T\boldsymbol{\Gamma}\mathbf{q}_0\bigr]}_{\Delta(\mathbf{q}^T\boldsymbol{\Gamma}\mathbf{q})}$$

Expanding the quadratic difference $\Delta(\mathbf{q}^T\boldsymbol{\Gamma}\mathbf{q})$ with $\mathbf{q}_1 = \mathbf{q}_0 - \bar{q}\mathbf{e}_i$:

$$\Delta(\mathbf{q}^T\boldsymbol{\Gamma}\mathbf{q}) = -2\bar{q}\,(\boldsymbol{\Gamma}\mathbf{q}_0)_i + \bar{q}^2\,\Gamma_{ii}$$

The dealer maximises expected utility: $\max_{\delta^i} f(\delta^i)\,\Delta\mathrm{CE}$. Writing $K := \Delta\ell + \frac{\gamma\tau}{2}\Delta(\mathbf{q}^T\boldsymbol{\Gamma}\mathbf{q})$ for the part of $\Delta\mathrm{CE}=\bar q\delta^i-K$ that does not depend on $\delta^i$, the objective is $e^{-k\delta^i}(\bar q\delta^i-K)$, and differentiating with respect to $\delta^i$ and setting the result to zero gives

$$-k\bigl(\bar q\delta^i-K\bigr)+\bar q=0 \quad\Longrightarrow\quad \delta^{i*} = \frac{1}{k}+\frac{K}{\bar q}$$

Substituting the expansion of $\Delta(\mathbf{q}^T\boldsymbol{\Gamma}\mathbf{q})$ above into $K$ and dividing through by $\bar q$ gives the optimal spread:

$$\boxed{\delta^{i*} = \underbrace{\frac{1}{k}}_{\text{static}} + \underbrace{\frac{\Delta\ell}{\bar{q}}}_{\text{liquidity}} - \underbrace{\gamma\tau(\boldsymbol{\Gamma}\mathbf{q}_0)_i}_{\text{cross-hedge skew}} + \underbrace{\frac{\gamma\tau\,\Gamma_{ii}}{2}\,\bar{q}}_{\text{new risk}}}$$

Notice that the cross-hedge term, unlike the liquidity term, is **not** divided by $\bar q$: it is a price adjustment of fixed size, set by how much the existing book's risk changes per unit move in $S^i$, and is not diluted by the size of the trade that happens to trigger it. The four components have natural interpretations:

1. **Static uncertainty** ($1/k$): even with zero price risk, the dealer incurs an option cost from the trade decision. The inverse of the demand elasticity $k$ is the unit spread needed to achieve the optimal trade frequency. This term is independent of risk or liquidity costs.

2. **Liquidity cost** ($\Delta\ell / \bar{q}$): the per-unit cost of closing the new inventory $\mathbf{q}_1$ at market, over and above the cost of closing the existing inventory $\mathbf{q}_0$. For linear spread costs $\ell(\mathbf{q}) = \sum_j \ell_j |q_j|$, this becomes $\pm\ell_i$ per unit (adding to the position adds cost; reducing it may save cost).

3. **Cross-hedging skew** ($-\gamma\tau(\boldsymbol{\Gamma}\mathbf{q}_0)_i$): when the existing inventory $\mathbf{q}_0$ is positively correlated with instrument $i$, meaning the new trade would add to risk, the dealer demands a wider spread to compensate for incremental risk. If the new trade is a natural hedge against existing inventory, the term is negative and the spread narrows: the dealer offers a better price to reduce her book risk. This is the mathematical foundation for the inventory skew discussed qualitatively in chapter {ref}`market_making_fundamentals`.

4. **New-position risk** ($\gamma\tau\,\Gamma_{ii}\,\bar{q}/2$): the pure inventory risk premium from holding $\bar{q}$ units of instrument $i$ for the remaining horizon $\tau$, proportional to the instrument's variance $\Gamma_{ii}$, trade size $\bar{q}$, and the dealer's risk aversion $\gamma$.

**Single-asset specialisation.** For $d = 1$, $\mathbf{q}_0 = q_0$, $\Gamma_{11} = \sigma^2$:

$$\delta^* = \frac{1}{k} + \frac{\Delta\ell}{\bar{q}} - \gamma\tau\sigma^2\,q_0 + \frac{\gamma\tau\sigma^2}{2}\,\bar{q}$$

When $q_0 = 0$ (clean book), the formula reduces to the three-term result previewed in {numref}`Section %s <sec:omm_classic>` and consistent with case 2 of the RfQ pricing formula in chapter {ref}`rfq_models`. The $q_0$-dependent skew term is the new ingredient: it shifts the entire quoted half-spread by $-\gamma\tau\sigma^2 q_0$, so a long existing inventory reduces the optimal half-spread on an RfQ where the dealer would be selling (the dealer is willing to sell more cheaply to rebalance the book).

(sec:omm_as)=
## Beyond a single trade: the Avellaneda-Stoikov framework

The single-trade model fixes the quoting problem to a single event. In practice, a market maker faces a continuous stream of RfQs or limit-order-book arrivals, and her inventory $\mathbf{q}_t$ changes continuously. The Avellaneda-Stoikov framework {cite:p}`AvellanedaStoikov2008`, extended by {cite:t}`gueant2012dealing`, provides the dynamic stochastic control solution to this problem.

### Model setup

We work in the general $d$-asset setting. The state at time $t$ is the triple $(\mathbf{q}_t, \mathbf{S}_t, X_t)$ where $\mathbf{q}_t \in \mathbb{R}^d$ is the inventory vector, $\mathbf{S}_t \in \mathbb{R}^d$ is the mid-price vector, and $X_t \in \mathbb{R}$ is cash. The mid-price dynamics follow:

$$d\mathbf{S}_t = \boldsymbol{\Sigma}\, d\mathbf{W}_t, \qquad \boldsymbol{\Gamma} = \boldsymbol{\Sigma}\boldsymbol{\Sigma}^T$$

For each instrument $i = 1, \ldots, d$, the market maker posts a bid half-spread $\delta^{b,i}_t \geq 0$ and an ask half-spread $\delta^{a,i}_t \geq 0$:

$$p^{b,i}_t = S^i_t - \delta^{b,i}_t \quad \text{(bid)}, \qquad p^{a,i}_t = S^i_t + \delta^{a,i}_t \quad \text{(ask)}$$

Client orders arrive as independent Poisson processes $N^{b,i}_t$, orders that arrive at the market maker's bid, and $N^{a,i}_t$, orders that arrive at her ask, with intensities:

$$\lambda^{b,i}(\delta^{b,i}) = A\,e^{-k\delta^{b,i}}, \qquad \lambda^{a,i}(\delta^{a,i}) = A\,e^{-k\delta^{a,i}}$$

An order arriving at the bid is a client *sell*, since the bid is the market maker's standing offer to buy; an order arriving at the ask is a client *buy*. The inventory and cash evolve according to:

$$dq^i_t = dN^{b,i}_t - dN^{a,i}_t$$

$$dX_t = \sum_{i=1}^{d}\Bigl[(S^i_t + \delta^{a,i}_t)\,dN^{a,i}_t - (S^i_t - \delta^{b,i}_t)\,dN^{b,i}_t\Bigr]$$

A bid arrival ($N^{b,i}$, a client sell) costs the market maker $S^i_t-\delta^{b,i}_t$ in cash and adds one unit to her inventory; an ask arrival ($N^{a,i}$, a client buy) earns her $S^i_t+\delta^{a,i}_t$ in cash and removes one unit from her inventory.

### Objective and value function

The market maker maximises the expected CARA utility of terminal wealth including a quadratic inventory liquidation penalty $\ell(\mathbf{q}_T) = \frac{A_T}{2}\|\mathbf{q}_T\|^2$ (the cost of closing remaining inventory at market, generalising the single-trade penalty):

$$V(t, \mathbf{x}) = \sup_{\{\delta^{b,i}_s, \delta^{a,i}_s\}_{t \leq s \leq T}} \mathbb{E}\left[-e^{-\gamma\bigl(X_T + \mathbf{q}_T \cdot \mathbf{S}_T - \ell(\mathbf{q}_T)\bigr)}\right]$$

where $\mathbf{x} = (x, \mathbf{q}, \mathbf{s})$ collects the state variables. The terminal mark-to-market $X_T + \mathbf{q}_T\cdot\mathbf{S}_T$ is the total portfolio value; the penalty $\ell(\mathbf{q}_T)$ accounts for the cost of liquidating any remaining inventory.

### Ansatz and dimensionality reduction

The exponential utility and Gaussian mid-price dynamics suggest the **change-of-variable ansatz**:

$$V(t, x, \mathbf{q}, \mathbf{s}) = -e^{-\gamma\bigl(x + \mathbf{q}\cdot\mathbf{s} + u(t, \mathbf{q})\bigr)}$$

where $u(t, \mathbf{q})$ is a scalar function of time and inventory only, independent of cash $x$ (by the CARA structure) and of the mid-price $\mathbf{s}$ (because mid-price changes enter wealth only through $\mathbf{q}_T\cdot\mathbf{S}_T$, which is already accounted for in the $\mathbf{q}\cdot\mathbf{s}$ term of the ansatz). The function $u(t,\mathbf{q})$ is the **indifference value adjustment**: it measures how much the optimal pricing problem is worth relative to the mark-to-market of the current position.

The terminal condition on $u$ follows from $V(T, \cdot) = -e^{-\gamma(\cdot - \ell(\mathbf{q}))}$:

$$u(T, \mathbf{q}) = -\ell(\mathbf{q}) = -\frac{A_T}{2}\|\mathbf{q}\|^2$$

### The HJB equation

Substituting the ansatz into the HJB equation (see chapter {ref}`stochastic_optimal_control`, {numref}`Section %s <sec:hjb>`), the multi-asset diffusion term gives:

$$\frac{1}{2}\mathrm{tr}\bigl(\boldsymbol{\Sigma}\boldsymbol{\Sigma}^T \nabla^2_\mathbf{s} V\bigr) = V\cdot\frac{\gamma^2}{2}\,\mathbf{q}^T\boldsymbol{\Gamma}\mathbf{q}$$

The inventory and cash components of the state jump rather than diffuse, so the remaining terms of the HJB equation come from the jump-process extension derived in that same section: each of the $2d$ order flows (bid and ask, for each of the $d$ instruments) is a separately controlled point process contributing its own $\lambda_i(x,u,t)\bigl(V(t,x+\Delta_i(x,u,t)) - V(t,x,\mathbf{q},\mathbf{s})\bigr)$ term, with the jump $\Delta_i$ itself a function of the quoted depth because it moves both inventory and cash together. For each instrument $i$, a bid arrival (a client sell order hitting the bid) transforms the state by $x \to x - (s^i - \delta^{b,i})$ and $q^i \to q^i + 1$, so the change in $V$ is:

$$V(t, x-(s^i-\delta^{b,i}), \mathbf{q}+\mathbf{e}_i, \mathbf{s}) = V \cdot e^{-\gamma\bigl(\delta^{b,i} + \Delta^+_i u\bigr)}$$

where $\Delta^+_i u = u(t, \mathbf{q}+\mathbf{e}_i) - u(t, \mathbf{q})$ is the forward finite difference of $u$ in dimension $i$. Analogously, an ask arrival (a client buy order hitting the ask) produces:

$$V(t, x+(s^i+\delta^{a,i}), \mathbf{q}-\mathbf{e}_i, \mathbf{s}) = V \cdot e^{-\gamma\bigl(\delta^{a,i} - \Delta^-_i u\bigr)}$$

where $\Delta^-_i u = u(t,\mathbf{q}) - u(t,\mathbf{q}-\mathbf{e}_i)$. Dividing the full HJB equation by $V$ (which is negative), the equation for $u$ is:

$$\partial_t u - \frac{\gamma}{2}\mathbf{q}^T\boldsymbol{\Gamma}\mathbf{q} + \sum_{i=1}^d \Bigl[\max_{\delta^{b,i}}\, A e^{-k\delta^{b,i}}\frac{e^{-\gamma(\delta^{b,i}+\Delta^+_i u)}-1}{\gamma} + \max_{\delta^{a,i}}\, A e^{-k\delta^{a,i}}\frac{e^{-\gamma(\delta^{a,i}-\Delta^-_i u)}-1}{\gamma}\Bigr] = 0$$

### Optimal half-spreads

Each inner maximisation involves only one decision variable. For the bid side, we maximise over $\delta^{b,i}$:

$$\max_{\delta^{b,i}} \; A e^{-k\delta^{b,i}}\bigl[e^{-\gamma(\delta^{b,i}+\Delta^+_i u)}-1\bigr]$$

Taking the derivative and setting to zero yields a single equation. Defining $\Phi^{b,i} = \delta^{b,i} + \Delta^+_i u$, the first-order condition is:

$$(k+\gamma)\,e^{-\gamma \Phi^{b,i}} = k \implies \Phi^{b,i} = \frac{1}{\gamma}\ln\!\left(1+\frac{\gamma}{k}\right)$$

Hence the **optimal bid half-spread**:

$$\boxed{\delta^{b,i*} = \frac{1}{\gamma}\ln\!\left(1+\frac{\gamma}{k}\right) - \Delta^+_i u(t,\mathbf{q})}$$

An identical calculation for the ask side yields $\Phi^{a,i} = \delta^{a,i*} - \Delta^-_i u = \frac{1}{\gamma}\ln(1+\gamma/k)$, so:

$$\boxed{\delta^{a,i*} = \frac{1}{\gamma}\ln\!\left(1+\frac{\gamma}{k}\right) + \Delta^-_i u(t,\mathbf{q})}$$

Defining the constant $\eta_0 := \frac{1}{\gamma}\ln(1+\gamma/k)$, which recurs throughout the rest of this chapter as the inventory-independent component of the spread, the optimal quotes on instrument $i$ are:

$$p^{b,i*} = S^i_t - \delta^{b,i*} = S^i_t - \eta_0 + \Delta^+_i u, \qquad p^{a,i*} = S^i_t + \delta^{a,i*} = S^i_t + \eta_0 + \Delta^-_i u$$

The **reservation price** for instrument $i$ is the mid-point of the optimal bid and ask:

$$r^i_t := \frac{p^{a,i*} + p^{b,i*}}{2} = S^i_t + \frac{\Delta^-_i u + \Delta^+_i u}{2} = S^i_t + \frac{u(t,\mathbf{q}+\mathbf{e}_i) - u(t,\mathbf{q}-\mathbf{e}_i)}{2}$$

The **quoted spread** for instrument $i$:

$$p^{a,i*} - p^{b,i*} = 2\eta_0 + \Delta^-_i u - \Delta^+_i u = 2\eta_0 + \bigl[2u(t,\mathbf{q}) - u(t,\mathbf{q}+\mathbf{e}_i) - u(t,\mathbf{q}-\mathbf{e}_i)\bigr] = 2\eta_0 - \Delta^2_i u$$

where $\Delta^2_i u$ is the second discrete derivative of $u$ in dimension $i$. For a concave $u$ (which is always the case here, since the value function is concave in inventory due to risk aversion), $\Delta^2_i u < 0$ and therefore $2\eta_0 - \Delta^2_i u > 2\eta_0$: the spread exceeds this inventory-independent baseline, with the excess reflecting the curvature of the inventory risk. {numref}`Section %s <sec:omm_asym>` makes this excess explicit as a second constant, $\theta/2$ per side, once a tractable approximation for $u$ is introduced.

### The equation for $u(t,\mathbf{q})$

Substituting the optimal half-spreads back into the HJB, and defining the constant $c = A(1+\gamma/k)^{-k/\gamma}/(k+\gamma)$, the value function satisfies:

$$\partial_t u = \frac{\gamma}{2}\mathbf{q}^T\boldsymbol{\Gamma}\mathbf{q} + c\sum_{i=1}^d \bigl[e^{k\Delta^+_i u} + e^{k\Delta^-_i u}\bigr]$$

with terminal condition $u(T, \mathbf{q}) = -\frac{A_T}{2}\|\mathbf{q}\|^2$. This is a coupled system of nonlinear ODEs in time (one per inventory state $\mathbf{q} \in \mathbb{Z}^d$), where the coupling arises through the discrete differences in $u$. The system can be solved numerically by backward integration from $T$ to $t_0$, typically by truncating $\mathbf{q}$ to a bounded grid $|q^i| \leq Q_{\max}$.

For the **single-asset case** ($d = 1$), the equation for $u(t, q)$ is:

$$\partial_t u(t,q) = \frac{\gamma\sigma^2 q^2}{2} + c\bigl[e^{k(u(t,q+1)-u(t,q))} + e^{k(u(t,q)-u(t,q-1))}\bigr]$$

The right-hand side drives the concavity: for large $|q|$, the $\gamma\sigma^2 q^2/2$ term creates strong curvature in $u$ that translates into wide spreads and aggressive skewing.

(sec:omm_asym)=
## Asymptotic approximations

The nonlinear ODE system for $u$ has no closed-form solution in general. {cite:t}`gueant2012dealing` derive a tractable approximation valid for the **infinite-horizon (stationary) problem**, in which the horizon $T \to \infty$ and $u(t,\mathbf{q})$ converges to a time-independent function $u^\infty(\mathbf{q})$.

### The quadratic approximation

In the single-asset stationary problem, symmetry around $q = 0$ and the convexity structure of the ODE suggest the **quadratic ansatz**:

$$u^\infty(q) \approx u_0 - \frac{\theta}{2}q^2$$

for constants $u_0$ and $\theta > 0$. The discrete differences under this ansatz are exact, since $u^\infty$ is itself an exact quadratic:

$$\Delta^+u = u^\infty(q+1) - u^\infty(q) = -\theta\left(q+\frac12\right), \qquad \Delta^-u = u^\infty(q) - u^\infty(q-1) = -\theta\left(q-\frac12\right)$$

**Reservation price and realised spread.** Substituting these into the optimal half-spreads already derived, $\delta^{b*}=\eta_0-\Delta^+u$ and $\delta^{a*}=\eta_0+\Delta^-u$,

$$\delta^{b*} = \eta_0+\theta\left(q+\frac12\right) = \underbrace{\left(\eta_0+\frac\theta2\right)}_{=:\,\eta}+\theta q, \qquad \delta^{a*} = \eta_0-\theta\left(q-\frac12\right) = \eta-\theta q$$

so that the bid and ask quotes are $p^{b*}=S-\delta^{b*}=S-\eta-\theta q$ and $p^{a*}=S+\delta^{a*}=S+\eta-\theta q$. Averaging the two recovers the **reservation price**, in which the $\theta/2$ correction cancels:

$$\boxed{r^\infty = \frac{p^{a*}+p^{b*}}{2} = S-\theta q, \qquad \psi^\infty=-\theta q}$$

while differencing them shows that the quoted bid and ask remain symmetric around $r^\infty$, $p^{a*}=r^\infty+\eta$ and $p^{b*}=r^\infty-\eta$, but with half-width $\eta=\eta_0+\theta/2$, not $\eta_0$ alone. The curvature of $u$ that produces the skew also adds a constant to the *level* of the spread: a market maker who expects to widen one side and narrow the other as inventory accumulates must already quote somewhat wider than the purely static $\eta_0$ at $q=0$, to be compensated for the average cost of that future skewing. The **realised spread** is therefore

$$\boxed{\text{spread}^* = 2\eta = 2\eta_0+\theta = \frac2\gamma\ln\!\left(1+\frac\gamma k\right)+\theta}$$

constant in $q$ (the inventory effect of the model lives entirely in the location of the band, through $r^\infty$, not in its width), but, through $\theta$, no longer a function of $\gamma$ and $k$ alone.

### Determining $\theta$: the Guéant-Lehalle-Fernández-Tapia result

It remains to pin down $\theta$ itself, and here the quadratic ansatz runs into a genuine limitation. Substituting it into the stationary HJB, $\partial_t u=0$ is not quite the right condition to impose: because the problem has no discounting, the long-horizon solution does not converge to a literally time-independent $u^\infty(q)$, but to $u(t,q)\approx u^\infty(q)+\rho\,(T-t)$ for some constant ergodic growth rate $\rho$, the steady value per unit time the market maker extracts once her inventory has settled into its stationary regime. Writing $\partial_t u=\rho$ and substituting the ansatz, using $e^{k\Delta^+u}+e^{k\Delta^-u} = e^{-kq\theta}\bigl[e^{-k\theta/2}+e^{k\theta/2}\bigr] = 2\cosh(k\theta/2)\,e^{-kq\theta}$,

$$\rho = \frac{\gamma\sigma^2}{2}q^2 + 2c\cosh\!\left(\frac{k\theta}{2}\right)e^{-kq\theta}$$

A single quadratic $u^\infty$ cannot make the right-hand side constant for every $q$ at once: the first term grows without bound while the second decays exponentially, so the ansatz can at best match the true solution's local behaviour near $q=0$, which is also the regime of actual practical interest, rather than solve the equation exactly everywhere. {cite:t}`gueant2012dealing` make this matching precise by returning to the equation *before* the controls are optimised and applying an exact linear change of variables there: the resulting system is linear and tridiagonal, a discrete analogue of the quantum harmonic oscillator, with the $q^2$ risk term playing the role of a confining potential and the order-flow terms playing the role of nearest-neighbour coupling. The long-run behaviour of this linear system is governed by its slowest-decaying eigenmode, which in the continuum approximation is Gaussian, precisely the curvature the quadratic ansatz for $u^\infty$ anticipates, and reading off that mode's width gives the closed form

$$\boxed{\theta = \sqrt{\frac{\gamma\sigma^2}{2Ak}\left(1+\frac\gamma k\right)^{1+k/\gamma}}}$$

({cite:p}`gueant2012dealing`, Theorem 2 and Proposition 3). As a partial, independent check of the approximation, substituting this $\theta$ back into the right-hand side of the boxed equation above and evaluating it at a sequence of $q$ values, rather than only at $q=0$, shows it staying within a comparatively narrow range for moderate inventory, in the baseline parameters used throughout this section roughly between 48 and 66 for $|q|$ up to about $8$ or $10$, before growing again at larger $|q|$. The quadratic ansatz is a good local approximation around $q=0$, exactly as advertised, but it is not, and by construction cannot be, exact at every inventory level, which is precisely why it is billed as valid for moderate inventory rather than universally.

The full optimal GLF quotes in the single-asset stationary case are therefore:

$$\boxed{p^{a*} = S+\eta-\theta q, \qquad p^{b*} = S-\eta-\theta q}, \qquad \eta = \frac1\gamma\ln\!\left(1+\frac\gamma k\right)+\frac\theta2$$

with $\theta$ given above.

### Parameter dependences

The corrected formulas make the parameter dependences explicit and confirm the qualitative corrections introduced in chapter {ref}`market_making_fundamentals`:

| Component | Formula | Depends on |
|-----------|---------|------------|
| Inventory-independent component | $2\eta_0 = \frac{2}{\gamma}\ln(1+\gamma/k)$ | $\gamma$, $k$ |
| Skew per unit inventory | $\theta = \sqrt{\dfrac{\gamma\sigma^2}{2Ak}\left(1+\dfrac\gamma k\right)^{1+k/\gamma}}$ | $\gamma$, $\sigma$, $A$, $k$ |

and the realised spread is their combination, $2\eta=2\eta_0+\theta$. $2\eta_0$ shrinks with the demand elasticity $k$, mirroring the competitive-rent logic already seen in the Grossman-Miller model: the more price-sensitive the clients, the less of a static markup competition for their business will bear. The skew coefficient $\theta$ is **not** simply proportional to $\gamma\sigma^2$: it grows with volatility, linearly rather than quadratically, since $\sigma$ enters only as $\sigma^2$ under a square root, and with risk aversion, but it *falls* with both the arrival rate $A$ and the demand elasticity $k$. Higher order flow lets a busy market maker rebalance inventory quickly through ordinary trading, so she need not skew as aggressively for a given imbalance; higher demand elasticity means clients react more strongly to any given skew, so less of it is needed to produce the same rebalancing pull. Because both $2\eta_0$ and $\theta$ fall with $k$, so does the realised spread: a more price-elastic client base narrows the market maker's quotes through both the static and the inventory-driven component, not only the static one. {numref}`fig:mm_as_sensitivities` plots both quantities against each parameter in turn.

```{figure} figures/mm_as_sensitivities.png
:name: fig:mm_as_sensitivities
:width: 9in

**AS/GLF parameter sensitivities.** Top row: the inventory-independent component $2\eta_0 = \frac{2}{\gamma}\ln(1+\gamma/k)$ as a function of risk aversion $\gamma$ (left) and demand elasticity $k$ (centre), both decreasing in $k$; the third panel shows the optimal bid, ask and reservation price against inventory $q$ at baseline parameters ($\sigma=2$, $A=140$, $k=1.5$, $\gamma=0.1$), a band of constant width $2\eta=2\eta_0+\theta$ sliding linearly with $q$. Bottom row: the skew coefficient $\theta$ as a function of volatility $\sigma$ (left), arrival rate $A$ (centre), and demand elasticity $k$ (right), growing linearly in $\sigma$ and falling with both $A$ and $k$. The dashed vertical line marks the baseline parameter value in each panel.
```

### Multi-asset generalisation

In the multi-asset stationary problem, the quadratic approximation takes the form $u^\infty(\mathbf{q}) = u_0 - \frac{1}{2}\mathbf{q}^T\boldsymbol{\Theta}\mathbf{q}$ for a positive semi-definite matrix $\boldsymbol{\Theta} \in \mathbb{R}^{d\times d}$. The reservation price vector is:

$$\mathbf{r}^\infty = \mathbf{S} - \boldsymbol{\Theta}\mathbf{q}$$

so the skew in instrument $i$ depends on the **full inventory vector** through the off-diagonal elements of $\boldsymbol{\Theta}$:

$$r^{i,\infty} = S^i - \sum_j \Theta_{ij}\,q^j$$

The matrix $\boldsymbol{\Theta}$ is determined by the multi-asset analogue of the GLF equation, and its entries depend on $\boldsymbol{\Gamma}$, $A$, $k$, and $\gamma$. The key economic message is that correlated instruments share their inventory skew: being long in one instrument shifts the reservation price downward not only for that instrument but also for all positively correlated ones, reflecting the cross-hedging structure of the multi-asset covariance, the same mechanism already encountered in the portfolio-execution problem of chapter {ref}`optimal_execution` ({numref}`Section %s <sec:portfolio_execution>`).

(sec:omm_apps)=
## Applications to LOBs and RfQs

### Limit order books

The AS framework was originally formulated for a market maker posting limit orders in a continuous limit order book {cite:p}`AvellanedaStoikov2008`. The original setting is the single-asset case ($d=1$) with the quoted mid-price following a zero-drift Brownian motion. The market maker maintains a bid and ask limit order and earns the spread whenever a market order arrives. The key assumption of exponential order arrival intensity $\lambda(\delta) = Ae^{-k\delta}$ approximates the empirical observation that the book thins out exponentially as orders are placed farther from the best bid and offer.

In the LOB context, the "hold-to-horizon" framework with a terminal liquidation penalty is appropriate when the market maker takes a position at the start of the day and manages it until a hard close. Intraday, the inventory $q_t$ fluctuates with each fill; the optimal quotes respond continuously via the finite-difference terms in $u$.

The GLF approximation is practically useful because it produces a simple real-time quoting formula: at any time $t$, compute the reservation price $r_t = S_t - \theta q_t$ (shifting the mid by the GLF skew) and quote bid $r_t - \eta$ and ask $r_t + \eta$, using the corrected half-spread $\eta=\eta_0+\theta/2$ derived above. The formula depends only on the current mid price, the current inventory, and the two pre-computed constants $\eta$ and $\theta$.

### RfQ dealer markets

In dealer-to-client RfQ markets (chapter {ref}`rfq_models`), the single-trade model of {numref}`Section %s <sec:omm_single>` is directly applicable as the unit decision. The stream of RfQs maps to repeated single-trade problems, where between RfQs the inventory evolves (from hedges and prior trades) and the remaining horizon $\tau = T - t$ shrinks.

The connection between the single-trade formula and the AS framework is clearest in the **serial approximation**: treat each new RfQ as a fresh single-trade problem with the current inventory $q_t$ and remaining horizon $\tau_t = T - t$. The optimal spread is then:

$$\delta^*(t, q_t) = \frac{1}{k} + \frac{\Delta\ell}{\bar{q}} - \gamma\tau_t\sigma^2 q_t + \frac{\gamma\tau_t\sigma^2\bar{q}}{2}$$

The third term $-\gamma\tau_t\sigma^2 q_t$ is the skew: it grows with the remaining horizon $\tau_t$ (as in the AS finite-horizon formula) and shrinks toward zero at the end of the day as the urgency to rebalance the book increases. This formula can be used directly in a market-making system without solving the full HJB, at the cost of ignoring the interaction between the current RfQ and future arrivals.

### Backtesting and performance comparison

Theoretical optimality guarantees are derived under the model's own assumptions (Brownian mid-price, Poisson arrivals, CARA utility). To assess practical performance, {cite:t}`AvellanedaStoikov2008` propose a Monte Carlo back-test: simulate many independent trading days, record the terminal P&L after end-of-day liquidation, and compare strategies by the distribution of daily outcomes rather than by a single expected-utility number.

We implement three strategies under the baseline parameters ($\sigma = 2$, $A = 140$, $k = 1.5$, $\gamma = 0.1$, $T = 1$, $S_0 = 100$):

1. **GLF stationary**: quotes at $r_t = S_t - \theta q_t$ with constant half-spread $\eta=\eta_0+\theta/2$, the closed-form approximation derived above.
2. **Single-trade (EOD)**: at each step uses the finite-horizon formula derived in {numref}`Section %s <sec:omm_single>`, with the current inventory and remaining horizon $\tau_t$. The spread widens early in the day (large inventory-risk premium) and narrows to $2/k$ at close.
3. **Symmetric benchmark**: fixed spread $2\eta$ around mid with no inventory management, a naive strategy that ignores the $u$-adjustment entirely.

A quadratic EOD liquidation penalty $A_{\mathrm{liq}}q_T^2$ (with $A_{\mathrm{liq}} = 1/(2k)$) accounts for the residual cost of crossing the market with any inventory remaining at close.

```{figure} figures/mm_as_simulation.png
:name: fig:mm_as_simulation
:width: 9in

**Single simulated trading day.** Left column: GLF stationary strategy. Right column: single-trade (EOD liquidation) strategy. Top row: mid-price trajectory (black) with shaded bid-ask band; the GLF band translates rigidly as inventory changes (constant width $2\eta$), while the single-trade band widens in the morning and narrows toward close. Middle row: inventory $q_t$, which both strategies keep within a handful of units throughout the day by continuous skewing. Bottom row: mark-to-market P&L.
```

```{figure} figures/mm_pnl_distribution.png
:name: fig:mm_pnl_distribution
:width: 9in

**Daily P&L distributions across 500 simulated trading days.** Left: kernel density estimates of terminal P&L for all three strategies (dashed vertical lines mark the mean). Right: box plots showing IQR and 5/95th percentiles. Both inventory-managing strategies (GLF and single-trade) substantially outperform the symmetric benchmark in both mean and tail risk: the symmetric strategy incurs large liquidation penalties from unchecked inventory drift. The GLF and single-trade strategies are comparable in mean P&L but differ in tail behaviour: the single-trade strategy controls inventory more conservatively (its wider early-day spread attracts fewer trades) and has slightly lighter tails; the GLF strategy fills more aggressively and achieves a higher mean at the cost of occasional larger left-tail outcomes.
```

The notebook `notebooks/market_making.ipynb` also produces the intraday spread schedule shown in {numref}`fig:mm_spread_dynamics`.

```{figure} figures/mm_spread_dynamics.png
:name: fig:mm_spread_dynamics
:width: 9in

**Intraday spread dynamics, GLF versus single-trade.** Left: total spread $\delta^a+\delta^b$ against remaining horizon $\tau$ for three inventory levels; the GLF spread is constant at $2\eta$ while the single-trade spread narrows monotonically from wide in the morning to $2/k$ at close. Right: quote skew $\delta^a-\delta^b$ against inventory at three different horizons; both strategies skew linearly in $q$, but the single-trade skew's slope flattens to zero as the close approaches, while the GLF skew's slope $-2\theta$ is constant throughout the day.
```

(sec:omm_enrich)=
## Enriching Avellaneda-Stoikov

### Liquidity: closing the position at market

The baseline AS framework with $\ell(\mathbf{q}_T) = \frac{A_T}{2}\|\mathbf{q}_T\|^2$ already introduces a liquidation cost at the terminal time. A natural extension for the dealer market is to allow partial liquidation throughout the day by trading at market with a spread cost.

Let $\delta^{\mathrm{mkt}}$ be the half-spread the dealer pays to cross the market (hedge in the inter-dealer book). Then the dealer has a continuous control: in addition to choosing the customer half-spreads $\delta^{b,i}$ and $\delta^{a,i}$, she can also execute a hedge of size $v^i_t$ at a cost of $\delta^{\mathrm{mkt}}|v^i_t|$ per unit. The cash and inventory dynamics gain the hedging terms:

$$dX_t^{\mathrm{hedge}} = -\sum_i (S^i_t \pm \delta^{\mathrm{mkt}}) v^i_t \, dt, \qquad dq^i_t \mathrel{+}= v^i_t \, dt$$

In the HJB, the hedging control $\mathbf{v}_t$ contributes an additional maximisation. For the quadratic penalty, the optimal hedge is:

$$v^{i*}_t = -\frac{1}{\delta^{\mathrm{mkt}}} \cdot \partial_{q^i} u(t, \mathbf{q}_t)$$

which drives inventory toward zero at a rate proportional to the indifference gradient divided by the hedging cost. When $\delta^{\mathrm{mkt}}$ is small (liquid inter-dealer market), the dealer hedges aggressively; when it is large (illiquid hedge), she relies more on skewing client quotes.

The unified model, optimising jointly over client quotes $\boldsymbol{\delta}$ and hedge trades $\mathbf{v}$, is the framework of {cite:t}`gueant2017optimal` and of chapter 10 of {cite:t}`cartea2015algorithmic`. The single-trade formula of {numref}`Section %s <sec:omm_single>` corresponds to the limiting case $v = 0$ (no intraday hedging) with a one-shot terminal liquidation, i.e., $A_T = k\delta^{\mathrm{mkt}}/2$.

### Relative value: Ornstein-Uhlenbeck mid-price

The AS baseline assumes $d\mathbf{S}_t = \boldsymbol{\Sigma}d\mathbf{W}_t$, mid prices that are martingales with no drift. In spread products, pairs trading, or relative value strategies, the market maker may hold a mean-reverting view on the price. The natural model replaces the Brownian motion with a vector **Ornstein-Uhlenbeck (OU) process**:

$$d\mathbf{S}_t = \boldsymbol{\kappa}(\boldsymbol{\mu} - \mathbf{S}_t)\,dt + \boldsymbol{\Sigma}\,d\mathbf{W}_t$$

where $\boldsymbol{\kappa} \in \mathbb{R}^{d\times d}$ is the mean-reversion matrix and $\boldsymbol{\mu} \in \mathbb{R}^d$ is the long-run mean.

The HJB equation acquires a drift term. With the same CARA ansatz $V = -e^{-\gamma(x + \mathbf{q}\cdot\mathbf{s} + u(t,\mathbf{q},\mathbf{s}))}$, the reservation price becomes state-dependent:

$$r^i(t, \mathbf{q}, \mathbf{s}) = S^i + \partial_{q^i} u(t, \mathbf{q}, \mathbf{s})$$

The indifference function $u$ now satisfies a PDE in both $(t, \mathbf{q}, \mathbf{s})$ rather than just $(t, \mathbf{q})$. In the single-asset OU case, the solution has the form {cite:p}`cartea2015algorithmic`:

$$u(t, q, s) = A(t) s q + B(t) q^2 + C(t)$$

where $A$, $B$, $C$ satisfy a system of Riccati-type ODEs (see chapter {ref}`stochastic_optimal_control`, {numref}`Section %s <sec:lqsc>`). Differentiating directly, $\partial_q u = A(t)s + 2B(t)q$, so the reservation price becomes:

$$r(t, q, s) = s + A(t)s + 2B(t)q$$

and includes a directional component $A(t) s$: when $S_t > \mu$ (price above its mean), $A(t) < 0$ (for a mean-reverting process), so the reservation price shifts downward, the market maker expects the price to fall and quotes more aggressively on the sell side. This embeds a relative-value directional view into the quoting strategy without abandoning the optimal control framework.

### Flow imbalance

In the baseline AS model, the arrival rates at the bid and at the ask are symmetric: $\lambda^b(\delta^b) = \lambda^a(\delta^a) = Ae^{-k\delta}$. In practice, order flow is often **imbalanced**: the rate of orders arriving at the bid, $A^b$, client sells, differs from the rate arriving at the ask, $A^a$, client buys. This asymmetry may be persistent (a client base that predominantly sells, e.g., a corporate issuer hedging, giving a large $A^b$) or transient (intraday momentum in order flow).

Incorporating asymmetric intensities $\lambda^{b,i}(\delta^b) = A^b_i e^{-k\delta^b}$ and $\lambda^{a,i}(\delta^a) = A^a_i e^{-k\delta^a}$ modifies the HJB. After the same ansatz, the optimal half-spreads become:

$$\delta^{b,i*} = \eta_0 - \Delta^+_i u, \qquad \delta^{a,i*} = \eta_0 + \Delta^-_i u$$

unchanged in form from the symmetric case, since $\eta_0$ depends only on $k$ and $\gamma$, not on $A$. What changes is the equation for $u$ itself, which now picks up the asymmetry:

$$\partial_t u = \frac{\gamma}{2}\mathbf{q}^T\boldsymbol{\Gamma}\mathbf{q} + \sum_i\bigl[c^b_i\,e^{k\Delta^+_i u} + c^a_i\,e^{k\Delta^-_i u}\bigr]$$

where $c^b_i = A^b_i(1+\gamma/k)^{-k/\gamma}/(k+\gamma)$ and $c^a_i = A^a_i(1+\gamma/k)^{-k/\gamma}/(k+\gamma)$. When $A^b_i \neq A^a_i$, the stationary $u^\infty(q)$ is no longer symmetric around $q = 0$, and the optimal reservation price shifts in the direction of the dominant flow even at zero inventory.

Concretely, if $A^b_i > A^a_i$ (sell flow dominates, clients sell to the dealer more often than they buy from her), the market maker expects her inventory to drift positive, since she buys more often than she sells. The optimal response is to quote a slightly tighter ask, to attract the relatively scarce buyers and work off the accumulating long position, and to widen the bid, since sellers are already plentiful and need no further encouragement. The flow imbalance thus introduces a **flow-driven skew** on top of the inventory-driven skew of the baseline model {cite:p}`cartea2015algorithmic`.

### Client segmentation in dealer-to-client markets

In dealer-to-client markets, unlike anonymous LOBs, the identity of each counterparty is known at the time of quoting. This information is economically valuable: different clients have different price sensitivities $k_c$, different flow toxicities $\alpha_c$ (the probability their trade is informationally motivated), and different average trade sizes $\bar{q}_c$. The AS framework can be extended to exploit this structure {cite:p}`gueant2019market`.

The key extension replaces the single arrival process with a superposition of $C$ client-class processes:

$$\lambda^{b,i}_c(\delta^b) = A_c\,e^{-k_c\delta^b}, \qquad c = 1, \ldots, C$$

Each client class $c$ has its own parameters $(A_c, k_c)$; the market maker observes the client identity before quoting and can therefore select a different spread $\delta^i_c$ for each client. The optimal quote for client $c$ is:

$$\delta^{i*}_c = \frac{1}{\gamma_c}\ln\!\left(1+\frac{\gamma_c}{k_c}\right) + \Delta^\pm_i u$$

where $\gamma_c$ is an effective risk-aversion coefficient that accounts for client toxicity: $\gamma_c = \gamma + \alpha_c \cdot k_c$ (the more toxic the client, the higher the effective risk aversion of the market maker toward that client's flow). The function $u$ itself remains common across clients, since it reflects the total inventory risk rather than the risk from any single client, but the optimal static component of the spread is client-specific.

The practical implications are significant. A market maker dealing with a highly informed institutional client should quote wider spreads ($\gamma_c$ large, so $\eta_c = \frac{1}{\gamma_c}\ln(1+\gamma_c/k_c)$ is wider) even when her current inventory is comfortable. Conversely, uninformed retail or corporate clients ($\alpha_c \approx 0$) receive tighter spreads, and the market maker can be more aggressive in winning their business to rebalance the book. This framework provides the mathematical foundation for the client analytics component of the market-making system described in chapter {ref}`market_making_fundamentals` ({numref}`Section %s <sec:mm_system>`).

In the multi-asset, multi-client setting, the full model becomes computationally challenging. {cite:t}`gueant2019market` develop a deep reinforcement learning approach that parametrises the value function with a neural network and optimises over client quotes directly, enabling solution of market-making problems with dozens of instruments and hundreds of clients, a foreshadowing of the fully model-free approaches taken up next.

(sec:omm_rl)=
## Optimal market-making using reinforcement learning

### Why reinforcement learning for market making

Every strategy derived so far in this chapter rests on a specific, assumed structure: CARA utility over terminal wealth, Poisson order arrivals with a particular exponential intensity $\lambda(\delta)=Ae^{-k\delta}$, Brownian or Ornstein-Uhlenbeck mid-price dynamics, and a quadratic or linear penalty on terminal inventory. Each assumption buys the analytical tractability that produces the closed-form AS/GLF quotes of {numref}`Section %s <sec:omm_as>` and {numref}`Section %s <sec:omm_asym>`, but each is also a place where the model can depart from the market it is meant to describe: real order flow is neither exactly Poisson nor exactly exponential in the quoted depth, real counterparties are not exactly CARA, and a market maker's true risk tolerance is rarely known with the precision a single number $\gamma$ implies. Reinforcement learning offers a model-free alternative, in the same spirit as {numref}`Section %s <sec:exec_rl>` of chapter {ref}`optimal_execution`: rather than deriving the optimal quotes analytically from an assumed model of arrivals, prices and preferences, the quoting policy is learned directly from historical or simulated trading experience.

{cite:t}`chanshelton2001` give the earliest attempt at this, training an agent to quote bid and ask prices directly from simulated market experience, with no assumed model of order arrivals or price dynamics at all. Their results were modest by modern standards, but the paper established the basic premise the rest of this section develops: that a market-making policy can be *learned* rather than *derived*, and that doing so need not require knowing the arrival process or the price process in closed form to begin with.

### Formulating market making as a Markov decision process

The ingredients already assembled for the AS/GLF model carry over directly into a Markov decision process, in the generic notation of chapter {ref}`data_driven_methods` ({numref}`Section %s <sec:ddm_rl>`). The **state** augments the inventory $q_t$ that the closed-form solution conditions on with additional market features $z_t$ that the AS model does not see: the current bid-ask spread, recent realised volatility, order-book imbalance, or the time remaining in the trading session. The **action** is the pair of quoted half-spreads $(\delta^b_t,\delta^a_t)$, or, mirroring the residual-policy design of {numref}`Section %s <sec:exec_rl>`, a bounded correction applied to the GLF baseline quotes. The **reward** is the realised trading P&L over the next short interval, cash earned from any fill minus the change in mark-to-market value of the inventory, typically combined with an explicit inventory penalty so the agent is not rewarded for accumulating a large unhedged position merely because doing so happened to be profitable in a given training episode.

This last point is the key conceptual difference from the AS/GLF route. There, risk aversion enters through the CARA utility function and the single parameter $\gamma$, an assumption made once, up front, about the market maker's preferences. In the reinforcement-learning formulation, risk aversion can instead be built directly into the reward signal, for instance by penalising the variance of P&L realised over a trailing window or by asymmetrically dampening large gains relative to large losses, so that the agent learns a risk-averse policy without the modeller ever having to commit to a specific utility function or a specific value of $\gamma$.

### Learning risk aversion from the reward: Spooner, Fearnley, Savani and Koukorinis

{cite:t}`spooner2018marketmaking` develop this reward-shaping idea in full on real high-frequency limit order book data. Their agent observes a state built from order-book features, bid-ask spread, inventory, and recent trade imbalance, represented through a linear combination of tile codings, a standard function approximator for online reinforcement learning that covers continuous feature space with overlapping, offset grids. The agent is trained with on-policy temporal-difference learning, SARSA with eligibility traces, choosing among a small discrete set of quoting actions at each step. The reward is not the realised P&L itself but an *asymmetrically dampened* version of it: positive P&L increments are compressed relative to negative ones, which penalises exactly the kind of large, lucky, inventory-driven gain that a purely P&L-maximising agent would happily court, directly discouraging the accumulation of risky inventory without needing a CARA utility function or an explicit terminal liquidation penalty to do so. {cite:t}`spooner2018marketmaking` report, on real equity order book data, that this agent controls inventory and realises risk-adjusted returns competitive with benchmark market-making heuristics, while requiring none of the AS/GLF model's distributional assumptions about order arrivals.

### Robustness to adversarial flow and competition among market makers

Two natural concerns about the approach above are addressed by two follow-on papers. The first is generalisation: a policy trained by replaying a fixed window of historical or simulated order flow can overfit to the particular statistical quirks of that window, the same caveat already raised about learned execution policies in {numref}`Section %s <sec:exec_rl>`, that "nothing guarantees it generalises to a change in market regime." {cite:t}`spoonersavani2020robust` address this directly for market making by training the quoting agent as one player in a zero-sum game against an adversary that is free to perturb the order flow the agent sees, within a bounded budget, so as to make the agent's realised P&L as bad as possible. A policy that performs well against the worst case the adversary can construct, rather than merely well on average against one fixed historical distribution, is correspondingly more robust to the market regimes it was not explicitly trained on, trading some average-case performance for protection against exactly the generalisation failure that an unconstrained, single-distribution training process cannot rule out.

The second concern is specific to market making in a way execution scheduling is not: a market maker rarely quotes in isolation, and her optimal quote depends on what competing market makers are quoting for the same client flow, a strategic dependency entirely absent from the single-agent AS/GLF framework. {cite:t}`ganesh2019marketmaking` train competing reinforcement-learning market makers directly against one another in a simulated dealer market, rather than against a fixed, exogenous order-flow process. They find that each agent's learned optimal pricing policy depends materially on its competitors' pricing distributions, and that sensible inventory-skewing behaviour of the kind derived analytically in {numref}`Section %s <sec:omm_asym>` emerges endogenously from the competitive training process itself, without ever being specified as an objective. This connects naturally to the client-segmentation theme of {numref}`Section %s <sec:omm_enrich>`: just as a dealer's optimal quote to one client class depends on that class's toxicity and elasticity, her optimal quote in a competitive dealer market depends on the pricing behaviour of the dealers she is competing against for the same flow, a dependency a multi-agent training process can capture directly and a single-agent closed-form model cannot.

### Evaluating learned policies against the GLF benchmark

As in {numref}`Section %s <sec:exec_rl>`, the closed-form GLF solution of {numref}`Section %s <sec:omm_asym>` gives a natural, theory-grounded benchmark against which to evaluate any of the learned policies above. Running a trained quoting agent in simulation or backtest and comparing its realised distribution of terminal P&L, mean, variance, and tail behaviour, against the GLF strategy's own backtested distribution, of the kind produced in {numref}`fig:mm_pnl_distribution`, answers the same question posed at the end of the execution chapter. If the learned policy merely recovers the GLF quotes, a correctly calibrated closed-form model would have reached the same point without the cost of training; if it dominates the GLF distribution, lower variance at comparable mean, or higher mean at comparable variance, that is evidence the learned policy is exploiting structure, such as order-flow imbalance, competitor behaviour, or departures from the exponential arrival-intensity assumption, that the closed-form model cannot see by construction. As with the execution-scheduling case, an implausibly large apparent improvement is itself grounds for suspicion of overfitting before it is grounds for celebration, and in practice the GLF quotes remain the monitored fallback against which any learned policy's live performance continues to be measured.

## Exercises

1. **Grossman-Miller derivation.** Suppose $p = 1/2$ in the GM model and the price uncertainty between $t=1$ and $t=2$ is $\sigma^2_\text{intra}$ (not the full day volatility). The MM faces $n = 3$ competitors and the LT sells $i = 200$ units with $\gamma = 5$ and $\sigma_\text{intra} = 0.015$. Compute the equilibrium bid price and the bid-ask spread. How does the spread change if a fourth MM enters the market? What happens in the limit $n \to \infty$?

2. **Glosten-Milgrom full derivation.** Consider the asymmetric case with $p = 0.7$, $V_H = 105$, $V_L = 95$, and $\alpha = 0.3$. (a) Compute the prior $\mu$. (b) Derive the zero-profit ask and bid without the $p = 1/2$ simplification. (c) Compare the resulting spread to the symmetric-case formula. Does the spread depend on $p$ in the general case, and does it necessarily widen relative to the symmetric case?

3. **Single-trade model: multi-asset skew.** A dealer has existing inventory $q_0^1 = 10$ (DV01 in EUR bonds) and $q_0^2 = -5$ (DV01 in USD bonds). The covariance matrix of daily returns is $\boldsymbol{\Gamma} = \begin{pmatrix} 4 & 2 \\ 2 & 3 \end{pmatrix} \times 10^{-4}$. She receives a buy RfQ for $\bar{q} = 8$ EUR bond DV01 with $\tau = 0.5$ (half-day remaining), $\gamma = 10$, $k = 20$, and liquidity penalty $\Delta\ell/\bar{q} = 0.002$. Compute the optimal spread $\delta^{1*}$. How does the cross-hedging from the USD inventory affect the spread relative to the clean-book case?

4. **Avellaneda-Stoikov/GLF optimal spreads.** In the single-asset stationary model with $\sigma = 0.01$, $A = 2$ (arrivals per second), $k = 1.5$ (per unit spread), and $\gamma = 0.1$: (a) Compute the inventory-independent component $2\eta_0 = \frac{2}{\gamma}\ln(1+\gamma/k)$. (b) Compute the GLF skew coefficient $\theta = \sqrt{\frac{\gamma\sigma^2}{2Ak}(1+\gamma/k)^{1+k/\gamma}}$ and the realised spread $2\eta = 2\eta_0+\theta$. (c) For inventory $q = 5$, compute the optimal bid and ask, $p^{b*}=S-\eta-\theta q$ and $p^{a*}=S+\eta-\theta q$, and confirm the skew direction is consistent with a long inventory.

5. **GLF parameter sensitivities.** A market maker uses the GLF approximation with $\gamma = 0.2$, $k = 1.0$, $\sigma = 0.012$, $A = 1.5$.
   (a) Compute $2\eta_0$, $\theta$, and the realised spread $2\eta_0+\theta$.
   (b) Suppose volatility doubles to $\sigma = 0.024$. How does $\theta$ change? (c) Suppose the arrival rate $A$ doubles. How does $\theta$ change? Interpret both results economically.

6. **Client segmentation.** A dealer serves two client classes: (A) uninformed retail clients with $k_A = 3$, $\alpha_A = 0.05$; (B) sophisticated fund managers with $k_B = 1$, $\alpha_B = 0.4$. The dealer's risk aversion is $\gamma = 0.1$ and her inventory is currently flat.
   (a) Compute the effective risk aversion $\gamma_c = \gamma + \alpha_c k_c$ for each client class.
   (b) Compute the static half-spread $\eta_c$ for each class.
   (c) Explain how the optimal quotes would differ if the dealer has a large long position versus a flat book. Which client is more useful for rebalancing the book?
</content>
