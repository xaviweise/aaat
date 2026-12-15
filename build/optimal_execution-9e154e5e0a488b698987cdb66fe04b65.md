(optimal_execution)=
# Optimal Execution Theory

## Introduction

Chapter {ref}`execution_fundamentals` built the vocabulary and the economic case for algorithmic execution: why a large order moves the market against the trader who submits it, how that cost is decomposed into market impact and timing risk, and why no execution strategy can minimise both at once, the trader's dilemma that defines the efficient trading frontier. This chapter turns that qualitative picture into a precise mathematical theory. The question it answers is concrete: given an order of size $X$ to be bought or sold over a fixed horizon $[0,T]$, what sequence of child order sizes minimises the cost of execution, for a chosen tolerance to the risk of that cost?

Answering this rigorously means casting execution as a problem of optimal control, in the sense developed in chapter {ref}`stochastic_optimal_control`. The state of the system is the inventory still to be traded, the control is the rate at which the trader releases it to the market, and the cost functional combines the expected market impact paid along the way with the variance of that cost, the mathematical counterpart of the timing risk introduced in the previous chapter. Solving this control problem produces an execution schedule: not a single number but a complete trajectory, specifying how much to trade at every point between arrival and completion, and how that trajectory bends as risk aversion, volatility and liquidity change.

The chapter builds this theory in five stages, each addressing a successively richer version of the problem. {numref}`Section %s <sec:exec_design>` states the scheduling problem precisely and places it within the two-layer decomposition, schedule and placement tactic, already introduced qualitatively in chapter {ref}`execution_fundamentals`. {numref}`Section %s <sec:bertsimas_lo>` solves the simplest case, in discrete time: a risk-neutral trader facing linear impact, whose solution, due to Bertsimas and Lo {cite:p}`BERTSIMAS19981`, turns out to be the TWAP schedule regardless of how large the impact or how volatile the price. {numref}`Section %s <sec:almgren_chriss>` adds risk aversion and moves to continuous time, deriving the Almgren-Chriss trajectory {cite:p}`almgren2000optimal` that bends away from TWAP as the trader's tolerance for timing risk falls, together with the efficient frontier it traces out. {numref}`Section %s <sec:vwap_target>` turns to a different, and in practice extremely common, objective: tracking the market's own Volume Weighted Average Price rather than minimising cost against the arrival price, following the dynamic strategy of {cite:t}`busseti2015vwap`. {numref}`Section %s <sec:portfolio_execution>` extends the Almgren-Chriss machinery from a single instrument to a portfolio, where correlation between assets opens the door to hedging one position's risk with another's, including with instruments, such as an index future, that are not themselves part of the target portfolio. {numref}`Section %s <sec:exec_rl>` closes the chapter with a model-free alternative, reinforcement learning, which learns a schedule directly from execution data rather than from an assumed model of price, impact and volume, for settings in which that assumed model is itself the weakest link.

(sec:exec_design)=
## The optimal execution problem

Stripped of implementation detail, the optimal execution problem is simple to state: a trader must buy or sell a quantity $X$ of a financial instrument, typically trading in a market organised around a limit order book, within a maximum time $T$. The same question can be posed for several instruments traded simultaneously, a portfolio execution problem taken up in {numref}`Section %s <sec:portfolio_execution>`, and the resulting orders can in turn be split across several trading venues, the smart order routing problem treated in chapter {ref}`execution_tactics`. In every case the underlying difficulty is the one introduced in chapter {ref}`execution_fundamentals`: trading the full quantity at once moves the price heavily against the trader, while spreading it out over time exposes the unexecuted remainder to price risk.

As anticipated in that chapter, the standard way to make this problem tractable is to split it into two layers that are solved largely independently, even though the resulting combination is not guaranteed to be globally optimal. The **execution strategy**, or schedule, divides the trading horizon into a sequence of shorter time windows and decides how much of the order, $q_1,\ldots,q_n$, to allocate to each one. The **execution tactic** then takes a single window's allocation as given and decides how to place it in the limit order book, choosing between resting limit orders and aggressive market orders at the price levels available. The appeal of the split is that it lets each layer use the model best suited to its own timescale: the schedule can reason about price dynamics and market impact in terms of simple, aggregate quantities such as daily volatility and volume, abstracting away entirely from the mechanics of the order book, while the tactic can draw on the detailed microstructure models of fill probabilities and order arrivals developed in chapter {ref}`lob_models`, over a window short enough that volatility and volume can reasonably be treated as constant. {numref}`fig:exec_strategy_tactic` illustrates the split: the schedule allocates volume across bins spanning the full trading session, and each bin's allocation is then handed to the tactic to be worked in the order book during that window.

```{figure} figures/exec_strategy_tactic.png
:name: fig:exec_strategy_tactic
:width: 9in
The two-layer decomposition of an execution algorithm. Left: the execution strategy allocates the parent order's volume across time bins spanning the trading session. Right: the execution tactic places one bin's allocation, here $q_3$, in the limit order book during that bin, choosing resting limit orders (green) at specific levels relative to the best bid and offer.
```

This chapter is concerned entirely with the first layer, the scheduling problem, under the simplified, aggregate models of price and impact that make it analytically tractable. Chapter {ref}`execution_tactics` takes up the second layer, order placement, where the limit order book models of chapter {ref}`lob_models` are used directly.

(sec:bertsimas_lo)=
## Optimal execution strategies in discrete time: the Bertsimas and Lo framework

### The acquisition problem

Bertsimas and Lo {cite:p}`BERTSIMAS19981` pose the execution problem in its most elementary form: discrete time, a risk-neutral trader, and the simplest impact model that still captures the essential cost of urgency. Divide the horizon $[0,T]$ into $N$ periods of equal length $\tau=T/N$, indexed $k=1,\ldots,N$, and let $x_k$ denote the inventory still to be sold at the start of period $k$, with $x_1=X$ the full order. The trader chooses how many shares $n_k\geq0$ to sell in each period, so that $x_{k+1}=x_k-n_k$, and the order must be completed within the horizon, $\sum_{k=1}^N n_k=X$.

Prices follow a simple random walk, unaffected by the trader's own activity:

$$S_k = S_{k-1}+\epsilon_k, \qquad \epsilon_k \text{ i.i.d.}, \ \mathbb{E}[\epsilon_k]=0, \ \text{Var}(\epsilon_k)=\sigma^2\tau$$

and the only cost of trading is a linear temporary impact on the price actually obtained: selling $n_k$ shares in period $k$ executes at

$$\tilde{S}_k = S_{k-1} - \eta n_k$$

a price concession proportional to the size of that period's own trade, with no lasting effect on $S_k$ itself. This is deliberately a narrower model than the one used later in this chapter: there is no permanent impact, and the trader has no preference over risk, only over the expected cost of execution. Both restrictions are relaxed in {numref}`Section %s <sec:almgren_chriss>`, where allowing the trader to be risk-averse is precisely what breaks the degeneracy this section is about to uncover.

The objective is to choose $\{n_k\}$ to minimise the expected implementation shortfall, the cost of execution relative to selling the whole order instantly at the arrival price $S_0$:

$$\min_{n_1,\ldots,n_N} \ \mathbb{E}_0\left[XS_0 - \sum_{k=1}^N n_k\tilde S_k\right], \qquad \sum_{k=1}^N n_k = X, \quad n_k\geq0$$

### Why uniform slicing is optimal

Write out the shortfall explicitly. Substituting $\tilde S_k=S_{k-1}-\eta n_k$ and $S_{k-1}-S_0=\sum_{j=1}^{k-1}\epsilon_j$,

$$IS = \sum_{k=1}^N n_k(S_0-S_{k-1}) + \eta\sum_{k=1}^N n_k^2 = -\sum_{k=1}^N n_k\sum_{j=1}^{k-1}\epsilon_j + \eta\sum_{k=1}^N n_k^2$$

Suppose for the moment that the schedule is fixed in advance, at time $0$, rather than adjusted as prices are revealed: each $n_k$ is then a deterministic number, independent of the as yet unrealised shocks $\epsilon_j$. Taking expectations, the first sum vanishes term by term, since each $\epsilon_j$ has zero mean and multiplies a constant, leaving

$$\mathbb{E}_0[IS] = \eta\sum_{k=1}^N n_k^2$$

Minimising this convex quadratic subject only to $\sum_k n_k=X$ is an elementary constrained optimisation, and its answer is a textbook instance of the Cauchy-Schwarz inequality: for any numbers summing to $X$, their sum of squares is minimised when they are all equal. Indeed $X^2=\left(\sum_k n_k\right)^2\leq N\sum_k n_k^2$, with equality if and only if every $n_k$ equals $X/N$. The risk-neutral, impact-minimising schedule is therefore

$$n_k^* = \frac{X}{N}, \qquad k=1,\ldots,N$$

the **TWAP schedule**, equal slices, evenly spaced through the horizon. Notice what this answer does not depend on. It does not depend on the magnitude of the impact coefficient $\eta$, only on the fact that the cost of trading is a strictly convex function of the trade size. It does not depend on the volatility $\sigma$, nor on the distribution of the shocks $\epsilon_k$ beyond their being mean zero: a trader facing fat-tailed, skewed or otherwise exotic noise arrives at exactly the same schedule as one facing Gaussian noise. This is a remarkably robust conclusion to draw from such a stylised model, and it is the reason TWAP remains, decades later, the default benchmark against which every more sophisticated strategy is measured.

The derivation above assumed the schedule is fixed at time $0$ and never revised. It is natural to ask whether a trader who observes realised prices as the execution proceeds, and adapts $n_k$ in response, can do strictly better. Bertsimas and Lo answer this with a dynamic programming argument, and the answer is no: the open-loop schedule derived above is also optimal within the far larger class of feedback policies that condition on the full history of observed prices. The argument guesses that the value function, the minimum expected cost-to-go from period $k$ with inventory $x$ remaining and current price $S$, takes the quadratic form $V_k(x,S)=xS+a_kx^2$, and verifies the guess by backward induction. At the last period the trader is forced to sell all remaining inventory, $V_N(x,S)=x(S-\eta x)=xS-\eta x^2$, matching the ansatz with $a_N=-\eta$. One period earlier, the Bellman equation reads

$$V_k(x,S) = \max_{0\leq n\leq x}\Big\{n(S-\eta n) + \mathbb{E}\big[V_{k+1}(x-n,\,S+\epsilon)\big]\Big\}$$

and substituting the ansatz, the terms in $nS$ cancel exactly between the immediate payoff and the continuation value, before the shock $\epsilon$ is even taken into account:

$$V_k(x,S) = xS + \max_{0\leq n\leq x}\Big\{-\eta n^2 + a_{k+1}(x-n)^2\Big\}$$

The price $S$ has dropped out of the maximisation altogether. Whatever the optimal $n$ turns out to be, it cannot depend on the currently prevailing price, which is exactly the statement that observing prices along the way carries no decision-relevant information. Carrying out the maximisation and matching coefficients confirms, by induction, that $a_k=-\eta/(N-k+1)$ and that the optimal trade size at every step is

$$n_k^* = \frac{x_k}{N-k+1}$$

an equal fraction of whatever inventory happens to remain. Starting from $x_1=X$ and following this rule mechanically reproduces the flat schedule $n_k^*=X/N$ found above: feedback changes nothing, because in this risk-neutral, linear-quadratic setting the noise enters the objective additively rather than through any term the trader can hedge by adapting. This separation between the optimal policy and the realised price path, often called certainty equivalence in the stochastic control literature, is the single most important qualitative feature of the risk-neutral problem, and it is precisely the feature that fails once risk aversion is introduced in {numref}`Section %s <sec:almgren_chriss>`.

(sec:almgren_chriss)=
## The Almgren-Chriss framework for risk-averse execution

### Setting up the control problem

Almgren and Chriss {cite:p}`almgren2000optimal` generalise the Bertsimas-Lo problem in two directions at once: trading now takes place in continuous time, and the trader is allowed to be risk-averse rather than caring only about the expected cost of execution. Consider an agent who must sell, the buying problem is symmetric, a total of $X>0$ shares over a horizon $[0,T]$. The state of the problem is the remaining inventory $x_t$, with $x_0=X$ and the requirement that the order be fully executed by the deadline, $x_T=0$; the control is the trading rate $v_t\geq0$, related to the inventory by $\dot x_t=-v_t$, so that $x_t=X-\int_0^t v_s\,ds$ and the terminal constraint is equivalent to $\int_0^T v_t\,dt=X$.

As in the discrete problem, we restrict attention to trading rates $v_t$ chosen as deterministic functions of time, fixed once at $t=0$ rather than adapted as prices are revealed. For the risk-neutral problem of the previous section, this restriction was shown to cost nothing: the dynamic-programming argument confirmed that the optimal feedback policy reproduces the open-loop schedule exactly, since prices carry no information a risk-neutral trader can act on. That argument does not automatically extend once a fixed risk-aversion coefficient is introduced, because mean-variance objectives are well known to be dynamically inconsistent under re-optimisation: the conditional variance an agent would compute at some intermediate time generally disagrees with the unconditional variance computed at $t=0$. Almgren and Chriss sidestep this subtlety by posing the problem directly over deterministic trajectories, which has the added virtue of matching how the strategy is actually deployed in practice, as a schedule computed once at the start of execution rather than continuously re-optimised.

Absent any trading, the mid-price $S_t$ would follow an arithmetic Brownian motion. The trader's own selling pressure depresses it further, through a **permanent impact** that persists in the price after the trade and a **temporary impact** that affects only the price obtained on the shares traded in that instant, exactly the two channels introduced qualitatively in chapter {ref}`execution_fundamentals`. Writing $g(v)$ and $h(v)$ for the permanent and temporary impact functions,

$$dS_t = \sigma\,dW_t - g(v_t)\,dt, \qquad P_t^{\text{exec}} = S_t - h(v_t)$$

so that the price $S_t$ is a martingale whenever the trader is not active ($v_t=0$), consistent with market efficiency, and is depressed over time by the accumulated effect of her own trading. The execution price $P_t^{\text{exec}}$ actually received for the shares sold at rate $v_t$ sits below $S_t$ by the additional, instantaneous concession $h(v_t)$.

Both impact functions are taken to be linear, $g(v)=\gamma v$ and $h(v)=\eta v$, with $\gamma,\eta>0$. This is the same simplification already used in the Bertsimas-Lo model, now extended to include a lasting as well as a transient component, and chosen for the same reason: it is less realistic empirically than the square-root model of chapter {ref}`execution_fundamentals`, but it is the specification that keeps the resulting control problem exactly solvable in closed form, which is why it remains the standard against which theoretical execution models are built and compared.

### The mean-variance objective

The total proceeds from the sale are $\Pi=\int_0^T v_tP_t^{\text{exec}}\,dt$, and the **implementation shortfall**, the cost of execution relative to selling the entire order instantly at the arrival price $S_0$, is

$$IS = XS_0 - \Pi = \int_0^T v_t\left[(S_0-S_t) + h(v_t)\right]dt$$

a random variable whose distribution depends on the realised price path. Rather than minimising its expectation alone, as in the risk-neutral Bertsimas-Lo problem, Almgren and Chriss minimise a **mean-variance** combination of expected cost and its variance:

$$\min_{v_t:\,\int_0^T v_t\,dt=X,\ v_t\geq0} \ \mathbb{E}[IS] + \lambda\,\text{Var}[IS]$$

where $\lambda\geq0$ is a risk-aversion parameter. This is not an ad hoc penalty: {cite:t}`almgren2000optimal` show that, under normality of the price shocks, minimising this objective is equivalent to maximising the expected CARA, constant absolute risk aversion, utility of the execution proceeds, with $\lambda$ proportional to the trader's coefficient of absolute risk aversion. The objective is also stated, deliberately, against the Implementation Shortfall benchmark of chapter {ref}`execution_fundamentals`: the arrival price $S_0$ is known and fixed at the moment the trader commits to the schedule, which is what makes it possible to speak unambiguously of the variance of the cost in the first place. Later in the chapter, {numref}`Section %s <sec:vwap_target>` adapts the same mean-variance machinery to a benchmark, the market VWAP, that is itself random and only known in full once the execution window has closed, which changes the variance term in a way worth tracking carefully when it arises.

### Solving for the optimal trajectory

Substituting $S_t-S_0=\sigma W_t-\gamma\int_0^t v_s\,ds$ and the linear impact functions into the shortfall gives

$$IS = \gamma\int_0^T v_t\int_0^t v_s\,ds\,dt - \sigma\int_0^T v_tW_t\,dt + \eta\int_0^T v_t^2\,dt$$

The first term, the cost attributable to permanent impact, turns out not to depend on how the order is scheduled over time at all. To see this, picture the square $[0,T]^2$ with coordinates $(s,t)$, and shade the triangle below the diagonal, where $s<t$. The integral $\int_0^T v_t\int_0^t v_s\,ds\,dt=\iint_{s<t}v_sv_t\,ds\,dt$ is exactly the integral of $v_sv_t$ over that triangle. Swapping the names of the two coordinates reflects the triangle onto its mirror image above the diagonal, where $s>t$, without changing the value of the integral, since $v_sv_t$ is symmetric in $s$ and $t$. The two triangles together tile the full square, save for the zero-measure diagonal itself, so the integral over the triangle is exactly half the integral over the square:

$$\int_0^T v_t\int_0^t v_s\,ds\,dt = \frac{1}{2}\iint_{[0,T]^2} v_sv_t\,ds\,dt = \frac{1}{2}\left(\int_0^T v_t\,dt\right)^2 = \frac{X^2}{2}$$

using the boundary condition $\int_0^T v_t\,dt=X$. However the order is sliced over time, the permanent impact contributes exactly $\gamma X^2/2$ to the shortfall: a sunk cost of having to move $X$ shares at all, which no scheduling decision can reduce.

Because the trading rate $v_t$ is, by the modelling choice made above, a deterministic function of time rather than a stochastic process adapted to the price path, it carries no randomness of its own, and the expectation of the first and third terms is simply their own value; only the middle, stochastic term involves the Brownian shocks. Taking expectations,

$$\mathbb{E}[IS] = \frac{\gamma}{2}X^2 + \eta\int_0^T v_t^2\,dt$$

the permanent-impact constant found above plus the temporary-impact cost, which grows with the square of the trading rate and is therefore minimised, in isolation, by trading as slowly and evenly as possible.

The variance of the shortfall comes entirely from the Brownian term, $\text{Var}[IS]=\sigma^2\,\text{Var}\!\left[\int_0^T v_tW_t\,dt\right]$. To evaluate it, write $W_t=\int_0^t dW_s$ and swap the order of integration, exactly as in the symmetry argument above but now over the triangle $0\leq s\leq t\leq T$ against the Wiener increment rather than against $v$ itself:

$$\int_0^T v_tW_t\,dt = \int_0^T v_t\left(\int_0^t dW_s\right)dt = \int_0^T\left(\int_s^T v_t\,dt\right)dW_s$$

The inner integral $\int_s^T v_t\,dt$ is precisely the inventory remaining at time $s$: since $x_s=X-\int_0^s v_t\,dt$ and $X=\int_0^T v_t\,dt$, it follows that $\int_s^T v_t\,dt=x_s$. No sign is lost in this substitution, even though $v_t=-\dot x_t$ might suggest one should appear: the relation $v_t\,dt=-dx_t$ simply restates that inventory is decreasing, since a positive selling rate corresponds to a negative change in $x_t$, so the swap of integration order reproduces $x_s$ directly, with a plain positive sign. The identity becomes $\int_0^T v_tW_t\,dt=\int_0^T x_s\,dW_s$, and applying the Itô isometry,

$$\text{Var}[IS] = \sigma^2\int_0^T x_t^2\,dt$$

The variance of execution cost is proportional to the integral, over the whole execution window, of the square of the inventory still outstanding at each instant: holding a large unexecuted position for a long time is what exposes the trader to timing risk, and reducing inventory quickly is what cuts that exposure, at the price of the higher impact cost already identified above.

Collecting both pieces, and dropping the constant permanent-impact term, the mean-variance objective reduces to a purely deterministic problem in the trajectory $x_t$:

$$\min_{x:\,x_0=X,\,x_T=0}\ \int_0^T\Big[\eta\dot x_t^2 + \lambda\sigma^2x_t^2\Big]dt$$

Every trace of the original stochastic control problem, the Brownian shocks, the variance, the risk itself, has been absorbed into this single functional of a deterministic path, leaving a classical problem in the calculus of variations: minimise $\int_0^T L(x,\dot x)\,dt$ over trajectories with fixed endpoints, for the Lagrangian $L(x,\dot x)=\eta\dot x^2+\lambda\sigma^2x^2$.

Such problems are solved by the Euler-Lagrange equation, $\partial L/\partial x - \frac{d}{dt}(\partial L/\partial\dot x)=0$, a necessary condition for a stationary path.[^1] Applied to the Lagrangian above,

$$2\lambda\sigma^2x_t - 2\eta\ddot x_t = 0 \quad\Longrightarrow\quad \ddot x_t = \kappa^2x_t, \qquad \kappa = \sqrt{\lambda\sigma^2/\eta}$$

a second-order linear ODE with general solution $x_t=A\sinh(\kappa t)+B\cosh(\kappa t)$. The boundary conditions $x_0=X$ and $x_T=0$ pin down $B=X$ and $A=-X\cosh(\kappa T)/\sinh(\kappa T)$, and substituting back, using the hyperbolic subtraction identity, gives the closed-form **Almgren-Chriss trajectory**:

$$\boxed{x_t^* = X\,\frac{\sinh(\kappa(T-t))}{\sinh(\kappa T)}}, \qquad v_t^* = -\dot x_t^* = \kappa X\,\frac{\cosh(\kappa(T-t))}{\sinh(\kappa T)}$$

### Reading the optimal trajectory

The shape of this trajectory is governed entirely by the single parameter $\kappa T$, and its two limits recover results already familiar from this chapter. As risk aversion or volatility shrink, or as temporary impact grows, $\kappa\to0$, and using $\sinh(\kappa(T-t))/\sinh(\kappa T)\to(T-t)/T$, the trajectory collapses to the straight line $x_t^*\to X(1-t/T)$, that is, the constant trading rate $v_t^*\to X/T$: precisely the TWAP schedule derived from the discrete Bertsimas-Lo problem in {numref}`Section %s <sec:bertsimas_lo>`. This is a reassuring consistency check rather than a coincidence: a risk-neutral trader cares only about minimising the strictly convex temporary-impact cost, exactly the problem solved there, and the continuous-time answer is the natural limit of the discrete one as the number of bins grows. At the opposite extreme, as risk aversion or volatility grow large, or as temporary impact becomes negligible, $\kappa\to\infty$ and the trajectory collapses the other way: $x_t^*\to0$ for every $t>0$, meaning the entire order is dumped at $t=0$. A trader this averse to timing risk is willing to accept the full market impact of an immediate execution rather than hold any inventory, even briefly, at the mercy of the price process.

Between these two extremes, the trajectory is strictly convex in $t$: it falls away from the TWAP line faster than linearly at the start of the window and flattens out as the deadline approaches, front-loading the execution relative to a risk-neutral trader. {numref}`fig:ac_trajectories` shows this family of trajectories for increasing values of $\kappa T$. The degree of front-loading can be read off directly from the ratio of the initial trading rate to the TWAP rate, $v_0^*/(X/T)=\kappa T\coth(\kappa T)$, which is already $1.31$ at $\kappa T=1$ and $2.07$ at $\kappa T=2$: even moderate risk aversion pushes a substantial share of the order into the earliest part of the window, consistent with the observed behaviour of production IS algorithms, which typically complete 30 to 60 percent of the order within the first third of the schedule.

```{figure} figures/ac_trajectories.png
:name: fig:ac_trajectories
:width: 10in
Almgren-Chriss optimal inventory trajectories for different risk-aversion levels (parametrised by $\kappa T$). The TWAP schedule ($\kappa T=0$) is the straight line; higher $\kappa T$ produces increasingly front-loaded trajectories.
```

Substituting the optimal trajectory back into the cost expressions, using $\int_0^T\sinh^2(\kappa(T-t))\,dt=\sinh(2\kappa T)/(4\kappa)-T/2$ and the analogous identity for $\cosh^2$, gives the expected cost and variance actually attained at each level of risk aversion, in closed form:

$$\mathbb{E}[IS^*] = \frac{\gamma}{2}X^2 + \frac{\eta\kappa X^2}{2}\left[\coth(\kappa T) + \frac{\kappa T}{\sinh^2(\kappa T)}\right], \qquad \text{Var}[IS^*] = \frac{\sigma^2X^2}{2\kappa}\left[\coth(\kappa T) - \frac{\kappa T}{\sinh^2(\kappa T)}\right]$$

Both expressions recover the TWAP limits already found above as $\kappa\to0$, $\mathbb{E}[IS^*]\to\gamma X^2/2+\eta X^2/T$ and $\text{Var}[IS^*]\to\sigma^2X^2T/3$, the bracketed terms each tending to $2/(\kappa T)$ so that the apparent $1/\kappa$ singularities cancel. As $\kappa\to\infty$ they diverge in opposite directions, consistent with immediate execution: $\mathbb{E}[IS^*]$ grows without bound as the whole order is forced through at once, while $\text{Var}[IS^*]\to0$, since there is no time left for the price to move against an inventory that no longer exists. As $\kappa$ sweeps from $0$ to $\infty$, the pair $(\mathbb{E}[IS^*],\text{Var}[IS^*])$ traces out the **Almgren-Chriss efficient frontier**, shown in {numref}`fig:ac_frontier`. Every point on it is the optimal strategy for some level of risk aversion; moving along it from the TWAP end towards the immediate-execution end buys a rapid initial reduction in variance for a relatively small increase in expected cost, but the trade-off worsens quickly as the frontier bends over, a direct consequence of the convexity of the temporary-impact cost in the trading rate: squeezing an already small remaining inventory into an ever shorter window costs disproportionately more impact for ever smaller gains in risk reduction.

```{figure} figures/ac_frontier.png
:name: fig:ac_frontier
:width: 9in
The Almgren-Chriss efficient frontier in the $(\sqrt{\text{Var}[IS]},\mathbb{E}[IS])$ plane. The bottom-right of the frontier corresponds to the risk-neutral TWAP (low expected cost, high variance); the top-left corresponds to aggressive immediate execution (high expected cost, low variance). Each colour marks a different risk-aversion level $\kappa T$.
```

### Discretising the schedule

In production, the schedule actually worked by the tactics layer, chapter {ref}`execution_tactics`, is never the continuous curve itself but a discrete sequence of child orders over $N$ bins of width $\tau=T/N$. Two routes lead to such a discrete schedule, and it is worth being clear that they are not the same calculation, even though they agree closely in practice. The first simply samples the closed-form continuous trajectory on the chosen grid, $x_k=X\sinh(\kappa(T-k\tau))/\sinh(\kappa T)$ and $n_k=x_{k-1}-x_k$. The second re-derives the problem from scratch directly in discrete time, and it is worth setting out in full, both because doing so makes precise exactly what the Almgren-Chriss framework adds to the Bertsimas-Lo problem of {numref}`Section %s <sec:bertsimas_lo>`, and because it explains, rather than merely asserts, why the two routes end up agreeing so closely.

Bertsimas and Lo minimised the purely risk-neutral objective $\eta\sum_k n_k^2$: temporary impact only, no permanent impact, and nothing at all penalising the inventory path itself. Almgren and Chriss add exactly the two ingredients missing from that objective, carried over unchanged from the continuous construction earlier in this section: a permanent-impact cost and a variance penalty on the remaining inventory. Discretising the continuous mean-variance objective bin by bin, with $n_k/\tau$ standing in for the trading rate in bin $k$ so that $\eta v_t^2\,dt\to(\eta/\tau)n_k^2$ and $\lambda\sigma^2x_t^2\,dt\to\lambda\sigma^2\tau x_k^2$, gives the discrete problem

$$\min_{x_1,\ldots,x_{N-1}}\ \sum_{k=1}^N\left[\frac{\eta}{\tau}(x_{k-1}-x_k)^2 + \lambda\sigma^2\tau x_k^2\right], \qquad x_0=X,\ x_N=0$$

the exact discrete analogue of $\int_0^T\big[\eta\dot x_t^2+\lambda\sigma^2x_t^2\big]dt$, with the permanent-impact constant $\gamma X^2/2$ again dropped since, by the same triangle-symmetry argument used in the continuous case applied bin by bin, it contributes the same amount whatever the schedule.

Because the schedule is restricted to be deterministic, fixed once at the start of execution for exactly the reason given earlier in this section, the dynamic inconsistency of a mean-variance objective under re-optimisation, this is a static, finite-dimensional constrained optimisation over the free inventory levels $x_1,\ldots,x_{N-1}$, not a dynamic program: there is no backward induction here, only the discrete-time counterpart of the calculus of variations used above. Each interior $x_k$ appears in exactly two terms of the sum, the one ending at bin $k$ and the one starting from it, and differentiating with respect to it gives

$$\frac{\partial}{\partial x_k}\left[\frac{\eta}{\tau}(x_{k-1}-x_k)^2+\frac{\eta}{\tau}(x_k-x_{k+1})^2+\lambda\sigma^2\tau x_k^2\right]=0 \ \Longrightarrow\ x_{k+1}-2x_k+x_{k-1}=\kappa^2\tau^2x_k, \qquad \kappa^2=\frac{\lambda\sigma^2}{\eta}$$

The left-hand side is exactly the centred second difference that approximates $\ddot x_t$ on a grid of spacing $\tau$, so this first-order condition is nothing but the finite-difference discretisation of the continuous Euler-Lagrange equation $\ddot x_t=\kappa^2x_t$ derived above. This is why the two routes to a discrete schedule agree so closely: they are not merely asymptotically close for large $N$, the discrete optimum literally *is* the standard numerical scheme for integrating the continuous one. Because $n_k=x_{k-1}-x_k$ is a fixed linear combination of a sequence obeying this constant-coefficient recursion, it obeys the identical recursion, giving the three-term relation for the trades themselves,

$$n_{k+1} = \big(2+\kappa^2\tau^2\big)\,n_k - n_{k-1}$$

solvable numerically for any $N$ as a linear two-point boundary value problem, or, since the coefficient does not depend on $k$, in closed form. Substituting $x_k=\mu^k$ turns the recursion for $x$ into the characteristic equation $\mu^2-(2+\kappa^2\tau^2)\mu+1=0$, whose two roots are reciprocals of one another, $e^{\pm\theta}$ for a discrete decay rate $\theta$ satisfying $\cosh\theta=1+\kappa^2\tau^2/2$. Applying the same boundary conditions $x_0=X$, $x_N=0$ used in the continuous problem gives

$$x_k = X\,\frac{\sinh(\theta(N-k))}{\sinh(\theta N)}$$

a discrete hyperbolic-sine trajectory exactly analogous to the continuous Almgren-Chriss one, with $\kappa$ replaced by the discrete rate $\theta/\tau$. As $\tau\to0$ at fixed $T=N\tau$, $\cosh\theta\to1+(\kappa\tau)^2/2$ forces $\theta\to\kappa\tau$, so $\theta/\tau\to\kappa$ and the discrete trajectory converges, bin by bin, to the continuous one, confirming directly why the two routes coincide in the fine-partition limit rather than merely asserting that they do. For the coarse grids actually used in practice, typically a few dozen bins across a trading session, the discrepancy between $\theta/\tau$ and $\kappa$ is immaterial relative to the other sources of model uncertainty, the calibrated $\eta$, $\sigma$ and $\lambda$ themselves. Production systems therefore tend to take whichever route is more convenient given their existing infrastructure, solving the discrete recursion directly if the execution engine is already organised around a bin-by-bin schedule, or sampling the closed-form continuous trajectory if that is what the pricing and risk tools already expose. The real value of the closed-form continuous solution is less computational than analytical: it is what makes the comparative statics of the previous paragraphs, how front-loading depends on $\kappa T$, and the shape of the efficient frontier itself, available in closed form rather than only observable numerically, one parameter combination at a time.

(sec:is_target)=
### Putting the Implementation Shortfall algorithm into practice

Deploying this schedule requires estimating three quantities, each with its own practical subtleties. The **volatility** $\sigma$ is estimated from recent realised or implied volatility, measured at the intraday timescale relevant to the execution window rather than annualised. The **temporary impact coefficient** $\eta$ is rarely estimated directly from the linear model; more commonly it is backed out from the square-root model of chapter {ref}`execution_fundamentals`, calibrated at the trade size actually intended, as $\eta\approx\psi\sigma/\sqrt{V}$ for average daily volume $V$ and a market-specific constant $\psi$. The **risk-aversion parameter** $\lambda$ is set by the institution's own risk tolerance, and in practice is more often specified indirectly, through a target execution horizon $T$ corresponding to a chosen participation rate, a target fraction of predicted market volume, than quoted as a number with direct economic meaning of its own.

The resulting schedule is, by construction, **static**: it is computed once, from the parameter estimates available when the order arrives, and then worked mechanically by the tactics layer. Dynamic variants, which re-solve the schedule at each time step as updated estimates of volatility, impact or the remaining horizon become available, are a natural extension, though one that departs from the clean mean-variance formulation above and inherits the same time-inconsistency caveat already flagged when the problem was restricted to deterministic trajectories.

(sec:vwap_target)=
## Tracking the Volume Weighted Average Price: the Busseti and Boyd framework

### Setting up the VWAP tracking problem

Not every execution mandate is best expressed as minimising cost against the arrival price. A trader who is marked, or paid, against the market's Volume Weighted Average Price, introduced as a benchmark in chapter {ref}`execution_fundamentals`, faces a conceptually different problem from the Implementation Shortfall minimisation of the previous section: the target is no longer a fixed number known at $t=0$, but a quantity computed from the market's own realised trades over the execution window, and therefore itself random and only fully known once that window has closed. {cite:t}`busseti2015vwap` formalise this tracking problem and derive the strategy that solves it, a result both of direct practical importance, since VWAP-tracking algorithms are among the most widely used in agency execution, and a useful complement to the Almgren-Chriss machinery just developed, since the two share the same linear-quadratic structure but differ in exactly where the randomness enters the objective.

Divide the execution window into $M$ bins, indexed $n=0,\ldots,M-1$, and let $q_n$ denote the shares executed in bin $n$, $v_n$ the random market volume traded in that same bin, $V_M=\sum_{n=0}^{M-1}v_n$ the total market volume over the window, and $p_n$ the price prevailing in bin $n$, used both for the market's own trades entering the VWAP benchmark and, since the trader's own volume is assumed small enough to neglect its impact, for the trader's own executions as well. For a total order of size $\Pi$, fully executed so that $\sum_{n=0}^{M-1}q_n=\Pi$, the trader's slippage relative to the market VWAP, $p_{\text{vwap}}=\sum_n v_np_n/V_M$, is

$$S = \frac{\sum_{n=0}^{M-1}q_np_n - \Pi\,p_{\text{vwap}}}{\Pi\,p_{\text{vwap}}}$$

The derivation that follows, and the solution it leads to, rest on a specific set of conditions that {cite:t}`busseti2015vwap` impose on the price and volume processes. It is worth stating them together up front, since each one does a distinct, identifiable piece of work later on:

- **Small own volume.** The trader's order is small relative to market volume, so her own trades can be excluded from the volumes $v_n$ and $V_M$ entering the benchmark: these are treated throughout as exogenous, unaffected by the schedule.
- **Negligible market impact.** A consequence of the order being small: trading it leaves no mark on the price, so the trader's own executions occur at the same price $p_n$ used for the market's trades, and nothing in the objective penalises the control itself.
- **Driftless prices.** The price process carries no systematic drift over the execution window, so the expected slippage $\mathbb{E}_0[S]$ is zero whatever the schedule, and the objective collapses to minimising the variance of $S$ alone.
- **Price/volume independence.** Price shocks are independent of market volumes, and of one another across bins, so that no covariance between the price-driven and volume-driven parts of $S$ survives when the variance is computed.
- **Local/total volume independence.** The volume traded in a single bin is approximately independent of the total volume traded over the whole window, $\mathbb{E}_n[v_n/V_M]\approx\mathbb{E}_n[v_n]\,\mathbb{E}_n[1/V_M]$.
- **No convexity adjustment.** The convexity of $1/V_M$ is neglected, $\mathbb{E}_n[1/V_M]\approx1/\mathbb{E}_n[V_M]$, so a ratio of expectations can stand in for the expectation of a ratio.

The first three conditions are what let the problem be posed as a pure variance-minimisation at all; the last two are invoked only later, when that variance is actually minimised. The objective is therefore $\min_{\{q_n\}}\text{Var}[S]$, and the next two subsections derive this variance explicitly and then solve for the schedule that minimises it, in the same two steps used for the Almgren-Chriss problem of {numref}`Section %s <sec:almgren_chriss>`: first reduce the stochastic objective to a closed-form expression in the schedule, then optimise over the schedule.

### Deriving the tracking variance

Write the cumulative market and executed volumes through the start of bin $n$ as $V_n=\sum_{j<n}v_j$ and $Q_n=\sum_{j<n}q_j$, and define the bin-level deviation between the trader's own trade and a perfectly proportional one, $\delta_n:=q_n-\Pi v_n/V_M$. Summing over the whole window, $\sum_{n=0}^{M-1}\delta_n=\Pi-\Pi\,V_M/V_M=0$: whatever the schedule, the bin-level deviations always net exactly to zero, since both the trader and the market end the day having traded their full respective totals. Substituting $\delta_n$ into the numerator of $S$,

$$\sum_{n=0}^{M-1}q_np_n - \Pi p_{\text{vwap}} = \sum_{n=0}^{M-1}p_n\left(q_n-\Pi\frac{v_n}{V_M}\right) = \sum_{n=0}^{M-1}p_n\delta_n$$

Over a single trading session, cumulative price moves are small relative to the price level, so it is accurate to linearise: $p_n=p_0(1+R_n)$, where $R_n=\sum_{j<n}\epsilon_j$ is the cumulative return through bin $n$, and the bin-level shocks $\epsilon_j$ are mean zero and independent of one another and of volume, as assumed above, with $\text{Var}(\epsilon_j)=:\sigma_{j+1}^2$. Substituting,

$$\sum_{n=0}^{M-1}p_n\delta_n = p_0\sum_{n=0}^{M-1}\delta_n + p_0\sum_{n=0}^{M-1}R_n\delta_n = p_0\sum_{n=0}^{M-1}R_n\delta_n$$

since the first sum vanishes by the telescoping identity above, and to the same order of approximation $p_{\text{vwap}}\approx p_0$ in the denominator of $S$, since the VWAP itself differs from the arrival price only by the same small cumulative returns. The remaining sum has exactly the structure already encountered when computing the variance of implementation shortfall in {numref}`Section %s <sec:almgren_chriss>`: a sum, over bins $n$, of a cumulative quantity $R_n$, itself a sum over earlier shocks $\epsilon_j$, $j<n$, multiplying $\delta_n$. Swapping the order of summation, exactly as the order of integration was swapped there,

$$\sum_{n=0}^{M-1}R_n\delta_n = \sum_{n=0}^{M-1}\delta_n\sum_{j<n}\epsilon_j = \sum_{j=0}^{M-2}\epsilon_j\sum_{n>j}\delta_n = -\sum_{j=0}^{M-2}\epsilon_j\sum_{n\leq j}\delta_n$$

using the telescoping identity once more to replace $\sum_{n>j}\delta_n$ by $-\sum_{n\leq j}\delta_n$. The remaining inner sum is itself a deviation, now cumulated through bin $j$: $\sum_{n\leq j}\delta_n=Q_{j+1}-\Pi V_{j+1}/V_M$. Relabelling $n:=j+1$,

$$S \approx \frac{1}{\Pi}\sum_{n=0}^{M-1}R_n\delta_n = -\sum_{n=1}^{M-1}\epsilon_{n-1}\left(\frac{Q_n}{\Pi}-\frac{V_n}{V_M}\right)$$

Since the return shocks $\epsilon_{n-1}$ are independent of one another and of the volume-driven deviations $Q_n/\Pi-V_n/V_M$, which depend only on the schedule and on market volumes, not on prices, the cross terms in $\text{Var}[S]$ vanish and the variance is simply the sum of each term's own contribution:

$$\boxed{\text{Var}[S] = \sum_{n=1}^{M-1}\sigma_n^2\,\mathbb{E}_0\!\left[\left(\frac{V_n}{V_M}-\frac{Q_n}{\Pi}\right)^2\right]}$$

using $\sigma_n^2=\text{Var}(\epsilon_{n-1})$ as just defined. Written this way, the objective has an immediate interpretation: the cost of VWAP tracking is the expected squared deviation, weighted by volatility, between the trader's own cumulative participation $Q_n/\Pi$ and the market's cumulative participation $V_n/V_M$, summed across the window.

### Solving for the optimal schedule

Minimising $\text{Var}[S]$ is a Linear-Quadratic Stochastic Control problem in the sense of chapter {ref}`stochastic_optimal_control` ({numref}`Section %s <sec:lqsc>`): the state is the pair $x_n=(Q_n,V_n)$, the control is $q_n$, the dynamics $Q_{n+1}=Q_n+q_n$ and $V_{n+1}=V_n+v_n$ are linear, and the cost is quadratic in the state. Unlike the Almgren-Chriss problem, though, there is no term penalising the control itself, since market impact has been assumed away: nothing in the objective makes trading more in one bin costly relative to another, beyond its effect on the state entering future terms. This absence of a control cost is what makes the solution unusually transparent, and it is worth solving the static and dynamic versions of the problem in turn to see exactly why.

**The static schedule.** Suppose the whole schedule is committed at $t=0$ and never revised, so every $Q_n$ must be chosen using only information available at the start. Each term in $\text{Var}[S]$ depends on a different $Q_n$, and any sequence of values $Q_1,\ldots,Q_{M-1}$ is reachable by an appropriate choice of $q_0,\ldots,q_{M-2}$, so the $M-1$ terms can be minimised independently of one another. Choosing

$$\frac{Q_n}{\Pi} = \frac{\mathbb{E}_0[V_n]}{\mathbb{E}_0[V_M]}, \qquad n=1,\ldots,M-1$$

drives the *expectation* of every bracketed deviation to zero, leaving only the irreducible variance of $V_n/V_M$ itself, which no choice of schedule can remove. This choice is also automatically consistent with full execution: at $n=M$, $Q_M/\Pi=\mathbb{E}_0[V_M]/\mathbb{E}_0[V_M]=1$, exactly $Q_M=\Pi$, with no need for a separate constraint or Lagrange multiplier, unlike the constrained optimisations of {numref}`Section %s <sec:bertsimas_lo>` and {numref}`Section %s <sec:almgren_chriss>`. Differencing consecutive targets recovers the schedule itself,

$$q_n^{\text{static}} = Q_{n+1}-Q_n = \Pi\,\frac{\mathbb{E}_0[v_n]}{\mathbb{E}_0[V_M]}$$

allocating to each bin exactly its predicted share of the day's total volume.

**The dynamic schedule.** A trader who observes realised volume as the day unfolds can do better by re-targeting $Q_{n+1}$ at the start of every bin $n$, using the information available then rather than the stale forecast from $t=0$. Fix a bin $n$ and condition on everything known through the end of bin $n-1$, written $\mathbb{E}_n[\cdot]$ as before; the quantity to be minimised, by choice of $q_n$, is the one-step-ahead expected squared deviation

$$\mathbb{E}_n\!\left[\left(\frac{V_n+v_n}{V_M}-\frac{Q_n+q_n}{\Pi}\right)^2\right]$$

Since $Q_n+q_n=Q_{n+1}$ is a deterministic constant once $q_n$ is chosen, this is an instance of the elementary decomposition $\mathbb{E}[(X-c)^2]=(\mathbb{E}[X]-c)^2+\text{Var}[X]$, with $X=(V_n+v_n)/V_M$ and $c=Q_{n+1}/\Pi$. Invoking the local/total volume independence and no-convexity-adjustment conditions stated above, so that $\mathbb{E}_n[v_n/V_M]\approx\mathbb{E}_n[v_n]/\mathbb{E}_n[V_M]$, the bias term becomes

$$\mathbb{E}_n\!\left[\frac{V_n+v_n}{V_M}\right] - \frac{Q_{n+1}}{\Pi} \approx \frac{V_n+\mathbb{E}_n[v_n]}{\mathbb{E}_n[V_M]} - \frac{Q_{n+1}}{\Pi}$$

while the variance term is a fixed floor that does not depend on $q_n$ at all. The bias term is a perfect square and is driven to exactly zero, the global minimum of the whole expression, by setting

$$\frac{Q_n+q_n}{\Pi} = \frac{V_n+\mathbb{E}_n[v_n]}{\mathbb{E}_n[V_M]} \quad\Longrightarrow\quad \boxed{q_n^* = \Pi\,\frac{V_n+\mathbb{E}_n[v_n]}{\mathbb{E}_n[V_M]} - Q_n}$$

recovering the dynamic strategy. In the notation of the LQSC backward recursion, $q_n^*=K_nx_n+\ell_n$ with $x_n=(Q_n,V_n)$, this is the affine control

$$K_n = \left(-1,\ \frac{\Pi}{\mathbb{E}_n[V_M]}\right), \qquad \ell_n = \Pi\,\frac{\mathbb{E}_n[v_n]}{\mathbb{E}_n[V_M]}$$

a feedback on execution shortfall, $-1$ on $Q_n$, pulling back one-for-one against whatever has already been traded, and an adaptation to observed volume, $\Pi/\mathbb{E}_n[V_M]$ on $V_n$, scaling up with however much of the day's volume has already been revealed.

It remains to justify why solving the problem one bin at a time, rather than jointly over the whole remaining horizon, costs nothing. In the Almgren-Chriss problem, trading faster today raises today's impact cost and must be weighed against the timing risk saved for tomorrow, which is exactly why that problem required the full machinery of the calculus of variations. Here there is no such trade-off: zeroing out bin $n$'s bias does not use up any resource that a later bin needs, since $q_{n+1}$ can still drive $Q_{n+2}$ to whatever target is optimal at its own time, regardless of what $Q_{n+1}$ turned out to be. In the language of the Riccati recursion of {numref}`Section %s <sec:lqsc>`, this is the degenerate case $R_n=0$, no cost on the control itself, and the certainty-equivalence property already noted there takes its simplest possible form: the optimal gain does not merely fail to depend on the noise level, it collapses to a rule that exactly cancels the best current forecast of the next period's deviation, at every single step.

Seen this way, the VWAP-tracking problem is in fact a closer cousin of the Bertsimas-Lo problem of {numref}`Section %s <sec:bertsimas_lo>` than of Almgren-Chriss: both are discrete-time problems in which nothing penalises the control itself, which is exactly why both admit direct, elementary solutions, a convexity argument and a backward induction there, a bias-variance decomposition here, rather than the variational calculus that a genuine cost of trading demands. The two problems are not identical, though, and the difference is informative. In Bertsimas-Lo, feedback turned out to be worthless: the optimal policy reproduces the open-loop schedule exactly, because there is nothing in the price process a risk-neutral trader can usefully react to. Here, feedback is not worthless at all, the dynamic strategy strictly improves on the static one, because the trader is chasing a genuinely uncertain, moving target, the evolving ratio $V_n/V_M$, rather than merely enduring noise around a fixed one. What the two problems share is only that chasing the target, whatever form it takes, never costs anything extra: it is the absence of a control cost that makes both problems solvable without calculus of variations, not any claim that information is useless.

### Reading the dynamic strategy

Read from the inside out, the boxed formula says: using everything known through the end of bin $n-1$, forecast how much market volume will have traded by the end of bin $n$, $V_n+\mathbb{E}_n[v_n]$, and what fraction of the total expected volume $\mathbb{E}_n[V_M]$ that represents; multiply by the total order size $\Pi$ to get the cumulative quantity the trader should have executed by then to stay on pace with the market; and trade the difference between that updated target and what has actually been executed so far, $Q_n$. The strategy therefore corrects, one bin at a time, for however realised volume has diverged from what was predicted at the start, catching up or slowing down immediately rather than waiting to see whether the deviation persists.

A useful consistency check is to ask what the strategy delivers when there is nothing left to forecast. Suppose the volume predictions are perfect, $\mathbb{E}_n[v_n]=v_n$ and $\mathbb{E}_n[V_M]=V_M$ at every bin, matching the true, realised values rather than estimates of them. Then $q_n^*=\Pi(V_n+v_n)/V_M-Q_n=\Pi V_{n+1}/V_M-Q_n$, and by induction on $n$, with the base case $Q_0=0=\Pi V_0/V_M$ holding trivially since $V_0=0$, it follows that $Q_n=\Pi V_n/V_M$ exactly at every bin, so that

$$q_n^* = Q_{n+1}-Q_n = \Pi\,\frac{v_n}{V_M}$$

the trader participates in exact proportion to the realised volume of every single bin, not merely its forecast. If, further, the trader's own execution price in each bin coincides with the market's own volume-weighted price in that bin, consistent with the negligible-market-impact condition stated earlier, the trader's realised average execution price is

$$p_{\text{avg}} = \frac{1}{\Pi}\sum_{n=0}^{M-1}q_n^*p_n = \frac{1}{\Pi}\sum_{n=0}^{M-1}\Pi\,\frac{v_n}{V_M}p_n = \frac{1}{V_M}\sum_{n=0}^{M-1}v_np_n = p_{\text{vwap}}$$

exactly the market VWAP. This confirms that the dynamic strategy is doing what it is meant to do: strip away the two genuine sources of tracking error, imperfect volume forecasts and the execution tactic's own slippage within a bin, and what remains reproduces the benchmark exactly, with no residual error at all.

In practice, of course, volume predictions are never perfect, and the quality of the correction above is only as good as the forecast feeding it, which is genuinely difficult: intraday volume is strongly seasonal, following the well-known U-shape or J-shape of heavier trading at the open and close and thinner trading around midday, but that average shape is itself noisy on any given day, and two distinct sources of error compound. One is the **intraday distribution**, the relative shape of the curve, which can shift on index rebalancing days, around scheduled macro releases, or close to option and futures expirations, all of which concentrate volume into windows the historical average does not anticipate. The other, and the harder of the two to manage, is the **total daily volume** itself, which can deviate sharply from its historical average on days driven by unscheduled news. A static schedule calibrated to yesterday's volume curve tracks the market well when today looks like a typical day, and drifts away from VWAP precisely on the days when it matters most, which is exactly the gap the dynamic strategy closes by revising the forecast, and the schedule, as the day's actual volume is observed. {numref}`fig:vwap_tracking` makes this concrete with a single simulated example of each kind of day, plotting cumulative participation $Q_n/\Pi$ against realised cumulative market volume $V_n/V_M$: on a typical day the static and dynamic schedules are indistinguishable from one another and from the market itself, but once an unexpected volume spike hits, the static schedule keeps walking its pre-committed path while the dynamic schedule bends to follow the realised curve, and the resulting tracking error, a couple of basis points on the static side, collapses to a few hundredths of a basis point once the schedule is allowed to adapt.

```{figure} figures/vwap_tracking.png
:name: fig:vwap_tracking
:width: 9in
Static versus dynamic VWAP tracking, simulated against a realised market volume curve. Left: on a typical day, matching the historical seasonal shape used to forecast it, both schedules track the market almost exactly. Right: on a day with an unexpected mid-morning volume spike, the static schedule continues along its pre-committed path and drifts away from the market's realised cumulative volume, while the dynamic schedule corrects towards it as the spike is observed, cutting tracking error from a couple of basis points to a few hundredths of one.
```

### Volume modelling

The quality of both the dynamic and the static strategy rests entirely on the quality of the volume forecasts $\mathbb{E}_n[v_n]$ and $\mathbb{E}_n[V_M]$ that feed them, which makes volume prediction a research problem in its own right rather than a mere input to be assumed away. {cite:t}`busseti2015vwap` model the intraday volume profile as a multivariate log-normal distribution, with three components layered on top of each other: an average intraday seasonal shape, the U-shaped curve already described; a stock-specific scale factor capturing how liquid a given name typically is; and a covariance structure across bins, since volume in one bin is informative about volume in the next, captured with a low-rank-plus-banded covariance matrix that is tractable to update as the day unfolds. Conditioning this log-normal model on the volume observed through bin $n-1$ is a standard Gaussian conditioning, Schur complement, calculation, and the resulting conditional moments are exactly the $\mathbb{E}_n[v_n]$ and $\mathbb{E}_n[V_M]$ the dynamic strategy requires.

Two further strands of work tackle the same forecasting problem with different tools. {cite:t}`chen2016forecasting` cast intraday volume prediction as a state-space model and estimate it with a Kalman filter, which, much like the dynamic VWAP strategy itself, updates its volume forecast recursively as each new bin is observed rather than re-estimating the whole model from scratch; this makes it a natural, low-latency companion to the Busseti-Boyd strategy, since the filter's updating step and the strategy's correction step run on the same cadence. More recently, {cite:t}`cucuringu2025forecasting` revisit the problem with machine-learning models trained on a wide set of high-frequency predictors, and find that intraday volume is considerably more predictable than the simple seasonal-plus-noise picture suggests, once cross-sectional information, the fact that volume co-moves across related stocks on the same day, is exploited alongside each stock's own history.

A practical caution applies regardless of which model is used: outliers deserve particular care, since a handful of abnormal days, crashes, outages, erroneous prints, can distort an average-based estimate of the seasonal curve disproportionately, and medians or other robust estimators are generally preferable to means when building the historical baseline a forecasting model is trained against. In practice, most data vendors and brokers do not expect every desk to build this machinery from scratch, and instead supply a pre-computed static volume curve per instrument each day, leaving the choice between the static and dynamic strategies, and whichever volume model underlies the dynamic one, to the user.

### VWAP and Implementation Shortfall: a surprising coincidence

It is worth closing this section by noting a connection between the VWAP-tracking strategy just derived and the Implementation-Shortfall-minimising strategy of {numref}`Section %s <sec:almgren_chriss>`, even though the two were motivated by entirely different objectives. {cite:t}`kato2017vwap` shows that, under a particular choice of market impact function, the IS-minimising strategy for a risk-neutral trader *is* the static VWAP schedule derived above: if temporary impact scales with the trader's rate of participation rather than with her raw trading rate, $p_t^{\text{exec}}=p_t+k\,q_t/v_t$ rather than the constant-coefficient linear impact used throughout this chapter, then the expected shortfall of any deterministic, static schedule satisfies

$$\mathbb{E}_0\big[IS(q_t^{\text{stat}})\big] \geq \mathbb{E}_0\big[IS(q_t^{\text{vwap}})\big]$$

for every static schedule $q_t^{\text{stat}}$, with equality at the static VWAP schedule derived above. The proof rewrites the expected shortfall, after integrating by parts and changing the variable of integration from calendar time to cumulated market volume, as a convex functional of the schedule, to which Jensen's inequality applies directly. The result is a reminder that the apparent variety of execution benchmarks catalogued in chapter {ref}`execution_fundamentals`, Implementation Shortfall, TWAP, VWAP, is not evidence of several unrelated problems: each is the optimal answer to the same underlying mean-variance scheduling problem, for a particular, economically motivated choice of how market impact scales with the trading rate.

(sec:portfolio_execution)=
## Portfolio execution

### Setting up multi-asset execution

Every result so far in this chapter has concerned a single instrument traded in isolation. In practice, though, a desk rarely liquidates one position at a time: a portfolio manager rebalancing a book, or a bank hedging a basket of correlated exposures, must execute several orders over the same horizon, and these orders interact through the correlation of the underlying prices in a way that a sequence of independent single-asset executions cannot exploit. This section extends the Almgren-Chriss framework of {numref}`Section %s <sec:almgren_chriss>` from one asset to $d$ assets, keeping the same notation and the same linear-quadratic structure, with the covariance between assets entering as the one genuinely new ingredient.

Let $\mathbf{x}_t=(x_t^{(1)},\ldots,x_t^{(d)})^T$ collect the remaining inventory in each asset, with target sizes $\mathbf{X}=(X^{(1)},\ldots,X^{(d)})^T$ to be liquidated by $T$, and let $\mathbf{v}_t=(v_t^{(1)},\ldots,v_t^{(d)})^T$ be the corresponding vector of trading rates, $\dot{\mathbf{x}}_t=-\mathbf{v}_t$. Prices now evolve as a correlated multivariate Brownian motion, with each asset's permanent impact depending, in general, on every asset's trading rate:

$$dS_t^{(i)} = \sigma^{(i)}dW_t^{(i)} - \sum_j g_{ij}v_t^{(j)}\,dt$$

where $G=(g_{ij})$ is a **cross-permanent-impact matrix**, capturing the possibility that selling asset $j$ moves the price of a related asset $i$ as well as its own, and the Wiener processes are correlated with $\text{Corr}(W^{(i)},W^{(j)})=\rho_{ij}$, giving a price covariance matrix $\Sigma$ with $\Sigma_{ij}=\rho_{ij}\sigma^{(i)}\sigma^{(j)}$. Temporary impact, by contrast, is assumed diagonal, $P_t^{(i),\text{exec}}=S_t^{(i)}-\eta^{(i)}v_t^{(i)}$: cross-asset effects on the instantaneous execution price are typically negligible at the order sizes handled in practice, even when the lasting, informational effect captured by $G$ is not.

### Solving the coupled control problem

The multi-asset mean-variance objective mirrors the single-asset one exactly,

$$\min_{\mathbf{v}_t}\ \mathbb{E}[IS_{\text{portfolio}}] + \lambda\,\text{Var}[IS_{\text{portfolio}}], \qquad IS_{\text{portfolio}} = \sum_{i=1}^d\left(X^{(i)}S_0^{(i)} - \int_0^T v_t^{(i)}P_t^{(i),\text{exec}}\,dt\right)$$

and the same two calculations that isolated the single-asset Lagrangian carry over almost unchanged. The expected cost separates into each asset's own temporary-impact cost plus a path-independent permanent-impact term $\frac{1}{2}\mathbf{X}^TG\mathbf{X}$, by the identical symmetry argument used in {numref}`Section %s <sec:almgren_chriss>`, now applied asset pair by asset pair. The variance, by the same swap-of-integration-order argument, becomes

$$\text{Var}[IS_{\text{portfolio}}] = \int_0^T \mathbf{x}_t^T\Sigma\,\mathbf{x}_t\,dt$$

the one place where the assets are genuinely coupled: the variance of the portfolio's execution cost depends on the *joint* inventory trajectory through the full covariance matrix $\Sigma$, not merely on each asset's own variance. Discarding the constant permanent-impact term, the objective reduces to the vector analogue of the single-asset variational problem,

$$\min_{\mathbf{x}_t:\,\mathbf{x}_0=\mathbf{X},\,\mathbf{x}_T=\mathbf{0}}\ \int_0^T\Big[\dot{\mathbf{x}}_t^TH\dot{\mathbf{x}}_t + \lambda\,\mathbf{x}_t^T\Sigma\mathbf{x}_t\Big]dt, \qquad H = \text{diag}(\eta^{(1)},\ldots,\eta^{(d)})$$

and the vector Euler-Lagrange equation for this Lagrangian gives the matrix ODE

$$\ddot{\mathbf{x}}_t = K^2\mathbf{x}_t, \qquad K^2 = \lambda H^{-1}\Sigma$$

the direct generalisation of the scalar $\ddot x_t=\kappa^2x_t$ found earlier, now with the scalar $\kappa^2$ replaced by a matrix that couples the trajectories of every asset through $\Sigma$ and $H^{-1}$. Its solution follows the same hyperbolic form as the scalar case, with $\sinh$ and $\cosh$ now understood as matrix functions, defined through the eigendecomposition of $K^2$:

$$\mathbf{x}_t^* = \sinh\!\big(K(T-t)\big)\,[\sinh(KT)]^{-1}\,\mathbf{X}, \qquad K = \sqrt{\lambda H^{-1}\Sigma}$$

### Reading the coupled solution

The matrix $K$ is most transparent in the case of two assets with equal temporary impact, $H=\eta I$, and correlation $\rho$, where $\Sigma=\sigma^2\begin{pmatrix}1&\rho\\\rho&1\end{pmatrix}$ and $K^2=(\lambda\sigma^2/\eta)\begin{pmatrix}1&\rho\\\rho&1\end{pmatrix}$ can be diagonalised by hand. Its eigenvectors are the **sum mode** $(1,1)/\sqrt2$, with eigenvalue $\kappa_+^2=(\lambda\sigma^2/\eta)(1+\rho)$, and the **difference mode** $(1,-1)/\sqrt2$, with eigenvalue $\kappa_-^2=(\lambda\sigma^2/\eta)(1-\rho)$. Decomposing the target vector along these two directions, $\mathbf{X}=\frac{X^{(1)}+X^{(2)}}{2}(1,1)+\frac{X^{(1)}-X^{(2)}}{2}(1,-1)$, gives the trajectory of each asset as a blend of two scalar Almgren-Chriss trajectories, one running at rate $\kappa_+$ and the other at $\kappa_-$:

$$x_t^{(1)} = \frac{X^{(1)}+X^{(2)}}{2}f(t;\kappa_+) + \frac{X^{(1)}-X^{(2)}}{2}f(t;\kappa_-), \qquad x_t^{(2)} = \frac{X^{(1)}+X^{(2)}}{2}f(t;\kappa_+) - \frac{X^{(1)}-X^{(2)}}{2}f(t;\kappa_-)$$

where $f(t;\kappa)=\sinh(\kappa(T-t))/\sinh(\kappa T)$. For positively correlated assets, $\kappa_+>\kappa_-$: the sum of the two positions carries the correlated, undiversifiable risk and is liquidated urgently, at the fast rate $\kappa_+$, while the difference between them carries comparatively little risk, since a residual long position in one asset part-hedges a residual long position in the other when the two move together, and is wound down far more slowly, at the gentle rate $\kappa_-$. This is the formal content of the earlier qualitative claim that **correlated assets should be liquidated jointly**.

{numref}`fig:portfolio_execution_trajectories` makes the resulting asymmetry concrete for two assets of different size, $X^{(2)}=X^{(1)}/2$. When the two are uncorrelated, $\kappa_+=\kappa_-$ and the blend above collapses back to two independent, identically-shaped single-asset trajectories, each simply scaled by its own order size: correlation buys nothing, so each asset is executed exactly as if the other did not exist. Once the assets are highly correlated, the two trajectories separate visibly, and not in the direction intuition might first suggest: it is the *smaller* position, asset 2, that is drained away faster, not the larger one. The reason is that the smaller position is, in relative terms, mostly common exposure, nearly fully captured by the fast-decaying sum mode, while the larger position retains, on top of that same common component, an extra slice of exposure that the decomposition assigns entirely to the slow, low-risk difference mode. That residual slice is what remains outstanding well after the smaller position has been fully executed.

```{figure} figures/portfolio_execution_trajectories.png
:name: fig:portfolio_execution_trajectories
:width: 9in
Joint liquidation trajectories for two assets with $X^{(2)}=X^{(1)}/2$, uncorrelated (left) and highly correlated (right). Uncorrelated assets are liquidated independently, at the same normalised pace. Correlated assets are not: the smaller position is drained disproportionately faster, since it is almost entirely absorbed into the fast-decaying, jointly-liquidated common component, leaving the larger position's excess to be wound down later, at the slower pace that low, idiosyncratic risk allows.
```

### Proxy instruments

The same coupling can be turned to active use even when an instrument is not itself part of the portfolio being liquidated, provided it is correlated with assets that are. A **proxy instrument**, such as an index future traded against a basket of its constituent equities, is typically far more liquid than the positions it is used to hedge, and can therefore absorb price risk far more cheaply than those positions could absorb it themselves.

Formally, a proxy enters the optimisation above as just another asset, with a target size of zero at both ends of the window, $x_0^{(\text{proxy})}=x_T^{(\text{proxy})}=0$: it must be fully unwound by the deadline, exactly as if it were a genuine position, but it carries no net target of its own. The matrix solution derived above already accommodates this case directly, since nothing in its derivation required every entry of $\mathbf{X}$ to be non-zero. Setting the proxy's target to zero does not force its trajectory to stay at zero throughout the window; it only pins down its value at the two endpoints, leaving the optimiser free to depart from zero in between, whenever doing so reduces the portfolio's overall variance enough to be worth the extra temporary-impact cost of trading the proxy itself.

{numref}`fig:portfolio_proxy_trajectory` shows exactly this behaviour for a primary asset being liquidated alongside a correlated proxy with zero net target. The proxy's inventory leaves zero, dips negative, meaning the optimiser briefly sells the proxy short, and returns to zero precisely at $T$. The economic logic is the mirror image of the hedging argument above: the primary position, not yet sold, is exposed to a price decline for as long as it remains outstanding, and a short position in a correlated proxy gains exactly when that decline occurs, offsetting the loss on the unsold primary inventory. The hedge is largest around the middle of the window, where the unsold primary inventory is still substantial and the time remaining to unwind the proxy position safely is also still ample, and it is unwound, bought back, by the deadline precisely because the proxy carries no investment rationale of its own once the primary liquidation is complete.

```{figure} figures/portfolio_proxy_trajectory.png
:name: fig:portfolio_proxy_trajectory
:width: 7in
A primary asset liquidation hedged with a correlated proxy instrument that carries a zero net target. The proxy is sold short as a temporary hedge against the still-unsold primary inventory's price risk, and the short position is unwound by the end of the execution window.
```

(sec:exec_rl)=
## Optimal execution using Reinforcement Learning

### Why reinforcement learning for execution scheduling

Every strategy derived so far in this chapter is model-based. The Bertsimas-Lo and Almgren-Chriss schedules of {numref}`Section %s <sec:bertsimas_lo>` and {numref}`Section %s <sec:almgren_chriss>` need an assumed price process, arithmetic Brownian motion, and impact functions that are exactly linear. The dynamic VWAP strategy of {numref}`Section %s <sec:vwap_target>` additionally needs a model of the intraday volume profile. Each of these models is a deliberate simplification, chosen because it keeps the resulting control problem solvable in closed form, whether by the calculus of variations used in {numref}`Section %s <sec:almgren_chriss>` or by the LQSC Riccati recursion used in {numref}`Section %s <sec:vwap_target>`. Real markets depart from these models in ways documented elsewhere in this book: market impact is closer to the square-root law of chapter {ref}`execution_fundamentals` than to the linear form assumed throughout this chapter, and order flow and volume are autocorrelated and regime-dependent in ways the log-normal volume model of {numref}`Section %s <sec:vwap_target>` only partially captures. It is not obvious how to extend the closed-form machinery to accommodate every such deviation while keeping the problem analytically solvable.

Reinforcement learning offers a model-free alternative: rather than deriving the optimal schedule analytically from an assumed model of prices, impact and volume, the schedule is learned directly from historical or simulated execution experience. This is the same idea developed in general in chapter {ref}`data_driven_methods` ({numref}`Section %s <sec:ddm_rl>`), and derived from first principles, as a direct consequence of the Bellman equation, in chapter {ref}`stochastic_optimal_control` ({numref}`Section %s <sec:soc_dp>`, "The action-value function and model-free control"). What follows specialises that general machinery to the execution-scheduling problem of this chapter. It is worth being precise about what scheduling means here, since chapter {ref}`execution_tactics` ({numref}`Section %s <sec:tact_rl>`) also applies reinforcement learning to execution, but to a different layer of the problem, the one introduced in {numref}`Section %s <sec:exec_design>`: that chapter's agent decides where, within a short time window, to place a single child order, the placement depth $\delta_t$, taking the size of that child order as given. The methods below instead decide how large each child order should be, over the full horizon $[0,T]$, the same decision that the Almgren-Chriss trajectory, the Bertsimas-Lo recursion, and the dynamic VWAP strategy earlier in this chapter all make analytically. In a production system the two layers compose: a scheduling policy, model-based or learned, produces a sequence of child order sizes, each of which is then worked by a placement tactic.

### Formulating execution scheduling as a Markov decision process

The discrete-time formulation already developed in {numref}`Section %s <sec:almgren_chriss>` has almost all the pieces of a Markov decision process in place. Recall the notation: $x_k$ is the remaining inventory entering period $k$, $n_k$ is the number of shares traded in period $k$, and $N$ is the number of periods. Augmenting the state used by the closed-form solution, which conditions only on $(k,x_k)$, with additional market features $z_k$ that the Almgren-Chriss and VWAP models do not see, the bid-ask spread, recent realised volume, order-book imbalance, or a short-horizon return predictor, gives, in the generic notation of chapter {ref}`data_driven_methods` ({numref}`Section %s <sec:ddm_rl>`):

- **State** $s_k=(N-k,x_k,z_k)$: remaining time, remaining inventory, and the additional market features.
- **Action** $a_k$: the number of shares to trade in period $k$, or, as developed below, a correction applied to a model-based baseline trade size.
- **Reward** $r_k$: the negative of the realised trading cost incurred in period $k$, for example $r_k=-\big(\frac{\eta}{\tau}n_k^2+\lambda\sigma^2\tau x_k^2\big)$ to match the discrete mean-variance objective of {numref}`Section %s <sec:almgren_chriss>` exactly, or, as in the empirical work discussed below, the realised implementation-shortfall increment computed directly from order-book data rather than from an assumed impact model.

No discount factor is needed beyond $N$ itself: the horizon is short and fixed, so the undiscounted finite sum used throughout this chapter already keeps the objective well defined, and there is no risk of confusion with the permanent-impact coefficient $\gamma$ of this chapter, which would otherwise clash with the discount factor $\gamma$ of chapter {ref}`data_driven_methods`. The resulting action-value function $Q_k(s_k,a_k)$ is exactly the one introduced in chapter {ref}`stochastic_optimal_control` ({numref}`Section %s <sec:soc_dp>`): the expected cost of trading $a_k$ shares given the current state, followed by the optimal policy thereafter. When the transition dynamics of $z_k$, how the spread, volume or signal evolve, are not modelled explicitly, $Q_k$ can still be estimated from observed transitions $(s_k,a_k,r_k,s_{k+1})$ using the same sample-based Q-learning update derived there, without ever specifying how $z_k$ evolves.

### Learning a correction to the Almgren-Chriss baseline

Learning $Q_k(s_k,a_k)$ with $a_k$ ranging freely over $\{0,1,\ldots,x_k\}$ is a large learning problem. The action space grows with the remaining inventory, and an untrained policy can produce arbitrarily bad schedules, dumping the whole position immediately, or never trading at all, before enough experience has accumulated to rule those out. {cite:t}`hendrickswilcox2014` sidestep this by learning a **correction to the Almgren-Chriss baseline** rather than the schedule from scratch, letting the closed-form trajectory $n_k^{\text{AC}}$ of {numref}`Section %s <sec:almgren_chriss>` do most of the work and learning only a small, bounded adjustment to it, conditioned on market conditions the AC model does not see.

The state is discretised into a small number of buckets per coordinate: remaining time, remaining inventory, a bid-ask spread percentile computed from the recent empirical distribution of the spread, and a market-volume percentile, similarly discretised. Rather than choosing $n_k$ directly, the agent chooses a multiplier $\beta_k$ on a small discrete grid, for instance $\beta_k\in\{0,0.25,0.5,\ldots,2.0\}$, and trades $n_k=\beta_k\cdot n_k^{\text{AC}}$, anywhere from not trading at all up to twice the AC-prescribed size for that period, in fixed increments. The action space has as many elements as the grid, regardless of how large $x_k$ is. The reward for period $k$ is the realised execution price improvement relative to the price prevailing at the start of the period, computed directly from order-book data rather than from an assumed impact function, a direct, model-free measure of implementation shortfall at each step.

$Q(s_k,\beta_k)$ is then estimated by tabular Q-learning, using exactly the sample-based update derived in chapter {ref}`stochastic_optimal_control` ({numref}`Section %s <sec:soc_dp>`),

$$Q(s_k,\beta_k) \leftarrow Q(s_k,\beta_k) + \alpha\Big[r_k + \max_{\beta'}Q(s_{k+1},\beta') - Q(s_k,\beta_k)\Big]$$

trained by replaying historical, or simulated, order-book episodes. The learned policy reads, qualitatively, as a set of conditional corrections to AC: trade faster than AC prescribes when the spread is unusually tight or volume unusually high, since temporary impact is cheap and liquidity plentiful, and hold back when conditions are unfavourable. {cite:t}`hendrickswilcox2014` report, on tick-level limit order book data for large-cap stocks on the Johannesburg Stock Exchange, that the learned correction reduces realised implementation shortfall by several percent relative to the static Almgren-Chriss trajectory alone.

This residual-policy design, a bounded, discrete correction anchored to a known-good model-based baseline, is a recurring pattern in applying reinforcement learning to problems that already have a credible analytical solution, and it is worth stating plainly why it works well here. On safety: even with no training at all, $\beta_k\equiv1$ everywhere, the policy exactly reproduces the AC trajectory, so the worst case during learning is as good as the closed-form solution, never catastrophically bad. On sample efficiency: the agent only has to learn a small correction on a small grid, not the overall shape of the schedule, the front-loading under risk aversion, the decay of remaining inventory, all of which the AC baseline already encodes correctly. On interpretability: the learned $\beta_k$ can always be compared against $1$ to see exactly when and how the learned policy departs from the theoretical prescription, which is valuable both for validating the policy and for building trust with the traders who will use it.

### End-to-end deep reinforcement learning

A more recent strand of work dispenses with the model-based baseline, and the hand-chosen state discretisation, altogether, learning the execution policy end to end from raw market data using function approximation. {cite:t}`linbeling2020` train a policy with Proximal Policy Optimisation, the policy-gradient method introduced in chapter {ref}`data_driven_methods` ({numref}`Section %s <sec:ddm_rl>`), using a stack of recent limit order book snapshots, processed by either a recurrent (LSTM) network or a feed-forward network applied to the stacked snapshots, as the state representation. No impact model, volume model, or AC baseline enters the construction at all: the network is left to discover whatever features of the order book are predictive of execution cost. A further departure from the formulation above concerns the reward: rather than shaping it around implementation shortfall at every step, as in the residual-policy design, {cite:t}`linbeling2020` use a single sparse reward delivered at the end of the execution episode, and report that this produces more robust learned behaviour than per-step shaped rewards, a reminder that how the reward is shaped is itself a design choice with a real effect on what the agent learns, not merely a bookkeeping detail.

The two approaches sit at opposite ends of a trade-off that recurs throughout applied reinforcement learning. The residual-policy design of {cite:t}`hendrickswilcox2014` trades expressiveness for safety and sample efficiency: a small, interpretable action space anchored to a trusted baseline, learnable with simple tabular methods from a moderate amount of data. The end-to-end design of {cite:t}`linbeling2020` trades safety and sample efficiency for expressiveness: a much richer function class, capable in principle of discovering execution policies no closed-form model could represent, at the cost of requiring substantially more training data and offering none of the baseline's built-in guarantees against catastrophically bad behaviour during learning. Between these two, {cite:t}`nevmyvaka2006reinforcement`, the earliest large-scale application of reinforcement learning to trade execution, discussed at the order-placement level in chapter {ref}`execution_tactics` ({numref}`Section %s <sec:tact_rl>`), and the double-DQN approach of {cite:t}`ning2021double`, also covered there, illustrate the same spectrum one level down, at the placement-tactic layer rather than the scheduling layer treated here.

### Evaluating learned policies against the theoretical frontier

Whichever design is used, the Almgren-Chriss efficient frontier derived in {numref}`Section %s <sec:almgren_chriss>` ({ref}`fig:ac_frontier`) gives a natural, theory-grounded benchmark for evaluating a learned execution policy. Running the trained policy, in simulation or in a backtest, and plotting its realised pair $(\mathbb{E}[IS],\sqrt{\text{Var}[IS]})$ alongside the closed-form frontier answers a concrete question. If the learned policy merely recovers a point already on the frontier, one a correctly calibrated closed-form model would also have reached, the main benefit of learning it was avoiding the work of calibrating that model. If instead it sits strictly inside the frontier, lower cost at the same variance, or lower variance at the same cost, that is evidence it is genuinely exploiting structure in the data, such as the spread and volume dependence learned by {cite:t}`hendrickswilcox2014`, that the closed-form model cannot see by construction. A learned policy that appears to dominate the frontier by an implausibly large margin is itself a warning sign worth investigating before trusting the result, since an overfit policy that has simply memorised features of the backtest data would show exactly the same signature.

The comparison also clarifies what is lost relative to the closed-form solutions of this chapter. The LQSC and HJB machinery of chapter {ref}`stochastic_optimal_control` guarantees that, under its stated assumptions, the trajectory it produces is optimal, and the certainty-equivalence property, encountered already in the risk-neutral Bertsimas-Lo problem of {numref}`Section %s <sec:bertsimas_lo>`, guarantees in the linear-quadratic case that feedback gains do not need to be re-estimated as the noise level changes. None of this carries over to a learned policy: its quality is only as good as the data and simulator it was trained on, nothing guarantees it generalises to a change in market regime, and in practice such policies are typically deployed with the closed-form schedules of this chapter kept as a monitored fallback and a sanity-check benchmark, rather than trusted unconditionally in their place.

## Exercises

1. Consider the discrete-time Bertsimas-Lo problem of {numref}`Section %s <sec:bertsimas_lo>`, with pure random-walk prices and linear temporary impact only (no permanent impact). Show directly, using the Cauchy-Schwarz inequality, that among schedules $n_1,\ldots,n_N$ fixed at time $0$ and satisfying $\sum_k n_k=X$, the expected cost $\eta\sum_k n_k^2$ is minimised by the uniform schedule $n_k=X/N$. Then verify, by backward induction on the Bellman equation $V_k(x,S)=\max_{0\leq n\leq x}\{n(S-\eta n)+\mathbb{E}[V_{k+1}(x-n,S+\epsilon)]\}$ with ansatz $V_k(x,S)=xS+a_kx^2$, that the same schedule is optimal even among policies that observe the price path and adapt $n_k$ accordingly.

2. Derive the formula $\mathbb{E}[IS] = \eta \int_0^T v_t^2 \, dt + \frac{\gamma}{2} X^2$ from the definition of implementation shortfall and the price model $dS_t = \sigma \, dW_t - \gamma v_t \, dt$ with execution price $P_t^{\text{exec}} = S_t - \eta v_t$. Confirm that the permanent impact term $\frac{\gamma}{2}X^2$ is path-independent by computing $\int_0^T v_t \gamma \int_0^t v_s \, ds \, dt$ using the square-symmetry argument of {numref}`Section %s <sec:almgren_chriss>`.

3. Verify that the variance of implementation shortfall is $\text{Var}[IS] = \sigma^2 \int_0^T x_t^2 \, dt$ by computing the variance of $-\sigma \int_0^T v_t W_t \, dt$ using the stochastic integral formula $\text{Var}[\int_0^T f(t) W_t \, dt] = \int_0^T (\int_t^T f(s) \, ds)^2 dt$.

4. Solve the Euler–Lagrange equation $\ddot{x} = \kappa^2 x$ with boundary conditions $x(0) = X$ and $x(T) = 0$ to obtain the Almgren–Chriss trajectory $x_t^* = X \sinh(\kappa(T-t))/\sinh(\kappa T)$. Verify that $x_0^* = X$ and $x_T^* = 0$.

5. Derive the Euler–Lagrange equation for the Lagrangian $L(x, \dot{x}) = \frac{\dot{x}^2}{f(t)} + \lambda g(t) x^2$, where $f(t)$ and $g(t)$ are positive functions of time (representing a time-varying temporary impact coefficient and a time-varying volatility, respectively). Show that the resulting ODE reduces to the Almgren–Chriss equation $\ddot{x} = \kappa^2 x$ when $f(t) = \eta$ and $g(t) = \sigma^2$ are constant.

6. Consider an Almgren–Chriss execution with $\sigma = 0.02$ (daily volatility), $\eta = 10^{-5}$ ($/\text{share}^2 \cdot \text{day}$), $\lambda = 10^{-4}$ ($\text{day}^{-1}$), $T = 1$ day, and $X = 10^6$ shares. Compute $\kappa$, $\kappa T$, and the ratio of the initial trading rate to the TWAP rate. What fraction of the order is executed in the first quarter of the horizon?

7. Show that the IS cost at the TWAP limit ($\kappa \to 0$) is $\mathbb{E}[IS^*] \to \frac{\gamma X^2}{2} + \frac{\eta X^2}{T}$ and $\text{Var}[IS^*] \to \frac{\sigma^2 X^2 T}{3}$. Interpret each term: why does variance grow with $T$ while expected impact shrinks with $T$?

8. In the dynamic VWAP strategy (Busseti–Boyd), show that the formula $q_n^* = \Pi (V_n + \mathbb{E}_n[v_n])/\mathbb{E}_n[V_M] - Q_n$ reduces to the static schedule $q_n^{\text{static}} = \Pi \cdot \mathbb{E}_0[v_n]/\mathbb{E}_0[V_M]$ when no intraday volume information is available (i.e. $V_n = 0$, $Q_n = 0$, and $\mathbb{E}_n[\cdot] = \mathbb{E}_0[\cdot]$ for all $n$).

9. Consider a two-asset portfolio execution problem with $X^{(1)} = X^{(2)} = X$, $\sigma^{(1)} = \sigma^{(2)} = \sigma$, $\eta^{(1)} = \eta^{(2)} = \eta$, and correlation $\rho$. Write the matrix $K^2 = \lambda H^{-1} \Sigma$ explicitly and compute its eigenvalues. Show that the eigenmodes correspond to the sum and difference of the two inventory trajectories, and identify which mode is more aggressive and why.

10. In the residual-policy design of {numref}`Section %s <sec:exec_rl>`, let the baseline be the discrete Almgren–Chriss trade size $n_k^{\text{AC}}$ from the recursion of {numref}`Section %s <sec:almgren_chriss>`, and let the action be a multiplier $\beta \in \{0, 0.5, 1, 1.5, 2\}$ applied to it, so that $n_k = \beta_k \cdot n_k^{\text{AC}}$. Write out the Q-learning update for a single observed transition $(s_k, \beta_k, r_k, s_{k+1})$ explicitly, using the sample-based update of chapter {ref}`stochastic_optimal_control` ({numref}`Section %s <sec:soc_dp>`). Then explain, in terms of sample efficiency and safety during training, why constraining the action to a small multiplier grid around a known-good baseline is preferable to letting the agent choose $n_k$ directly from $\{0, 1, \ldots, x_k\}$ at every step.

[^1]: Informally: if $x_t^*$ minimises the functional, then for any smooth perturbation $\xi_t$ vanishing at $t=0,T$, the function $\phi(\epsilon)=\int_0^T L(x_t^*+\epsilon\xi_t,\dot x_t^*+\epsilon\dot\xi_t)\,dt$ must be stationary at $\epsilon=0$. Differentiating under the integral and integrating the $\dot\xi_t$ term by parts, using $\xi_T=\xi_0=0$ to discard the boundary term, gives $\phi'(0)=\int_0^T\xi_t\big[\partial_xL-\frac{d}{dt}\partial_{\dot x}L\big]dt=0$ for every admissible $\xi_t$, which forces the bracketed term to vanish identically.
