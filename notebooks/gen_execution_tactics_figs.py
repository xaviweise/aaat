"""
Generate all figures for the execution_tactics chapter.
Run from the project root: python notebooks/gen_execution_tactics_figs.py
"""

import numpy as np
import matplotlib.pyplot as plt
import warnings
warnings.filterwarnings('ignore')

np.random.seed(42)
FIG_DIR = '/Users/javier/Documents/aaat/markdown/figures'
plt.rcParams.update({'font.size': 11, 'axes.titlesize': 12})


# ── helpers ──────────────────────────────────────────────────────────────────

def compute_hjb(A_list, k_list, b, T, Q_max=20, N_tau=600):
    """
    Backward induction for the (multi-venue) HJB equation.

    Forward ODE in tau = T - t:
        dH/dtau = sum_i  A_i/(e*k_i) * exp(-k_i * DeltaH)
    Optimal depth at venue i:
        delta^i_* = 1/k_i + DeltaH   where DeltaH = H(tau,q) - H(tau,q-1) <= 0

    Returns
    -------
    H_arr     : (N_tau+1, Q_max+1) – value function, tau index 0 = terminal
    delta_arr : (N_tau+1, Q_max+1, n_venues) – optimal depths
    tau_grid  : (N_tau+1,)
    """
    dtau = T / N_tau
    n_venues = len(A_list)
    H = np.array([-b * q for q in range(Q_max + 1)], dtype=np.float64)
    H_arr = np.zeros((N_tau + 1, Q_max + 1))
    delta_arr = np.zeros((N_tau + 1, Q_max + 1, n_venues))
    H_arr[0] = H.copy()

    for step in range(N_tau):
        H_new = np.zeros(Q_max + 1)
        H_new[0] = 0.0
        for q in range(1, Q_max + 1):
            DH = np.clip(H[q] - H[q - 1], -30.0, 5.0)
            rhs = sum(A * np.exp(-k * DH) / (np.e * k)
                      for A, k in zip(A_list, k_list))
            H_new[q] = H[q] + dtau * rhs
            for v, k_v in enumerate(k_list):
                delta_arr[step + 1, q, v] = 1.0 / k_v + DH
        H = H_new.copy()
        H_arr[step + 1] = H.copy()

    return H_arr, delta_arr, np.linspace(0, T, N_tau + 1)


def simulate_tactic(H_arr, delta_arr_v0, A, k, b, Q, T, n_sims=8000, seed=0):
    """
    Single-venue optimal tactic simulation.
    delta^* < 0 is treated as an intra-window market order (proceeds = 0, not -b).
    Terminal residual at T costs b per unit.
    """
    N_tau = H_arr.shape[0] - 1
    rng = np.random.default_rng(seed)
    proceeds = np.zeros(n_sims)
    for s in range(n_sims):
        q, tau, total = Q, T, 0.0
        while q > 0 and tau > 1e-9:
            tau_idx = int(np.clip(tau / T * N_tau, 0, N_tau))
            q_idx = min(q, Q)
            d = float(delta_arr_v0[tau_idx, q_idx, 0])
            if d < 0:
                # intra-window market order: fill 1 unit at no price improvement
                q -= 1
                continue
            lam = A * np.exp(-k * d)
            if lam < 1e-12:
                tau = 0; break
            wait = rng.exponential(1.0 / lam)
            if wait < tau:
                tau -= wait; total += d; q -= 1
            else:
                tau = 0
        if q > 0:
            total -= b * q
        proceeds[s] = total
    return proceeds


def simulate_sor_fixed(A_list, k_list, delta_fixed, b, Q, T, n_sims=8000, seed=0):
    """
    SOR with fixed constant depth delta_fixed posted on every venue simultaneously.
    The total fill rate is the sum of individual venue fill rates.
    Each fill proceeds = delta_fixed ticks. Terminal residual costs b per unit.
    """
    lams = [A * np.exp(-k * delta_fixed) for A, k in zip(A_list, k_list)]
    total_lam = sum(lams)
    rng = np.random.default_rng(seed)
    proceeds = np.zeros(n_sims)
    for s in range(n_sims):
        q, tau, total = Q, T, 0.0
        while q > 0 and tau > 1e-9:
            wait = rng.exponential(1.0 / total_lam) if total_lam > 1e-12 else np.inf
            if wait < tau:
                tau -= wait; total += delta_fixed; q -= 1
            else:
                tau = 0
        if q > 0:
            total -= b * q
        proceeds[s] = total
    return proceeds


# ─────────────────────────────────────────────────────────────────────────────
# Figure 1 – Fill probability model
# ─────────────────────────────────────────────────────────────────────────────

A_base = 1.0
k_vals = [0.5, 1.0, 2.0]
deltas_plot = np.linspace(0, 6, 200)

fig, axes = plt.subplots(1, 2, figsize=(12, 4.5))
clrs = ['#1565C0', '#2E7D32', '#C62828']

for k, col in zip(k_vals, clrs):
    axes[0].plot(deltas_plot, A_base * np.exp(-k * deltas_plot),
                 lw=2.2, color=col, label=f'$k = {k}$')
axes[0].set_xlabel('Placement depth $\\delta$ (ticks)')
axes[0].set_ylabel('Fill rate $\\lambda(\\delta)$ (fills / min)')
axes[0].set_title('Fill rate vs placement depth')
axes[0].legend(); axes[0].grid(True, alpha=0.3)
axes[0].set_xlim(0, 6); axes[0].set_ylim(0, 1.05)

tau_plot = np.linspace(0, 30, 300)
d_clrs = ['#9C27B0', '#FF6F00', '#00796B']
for delta, col in zip([0, 2, 4], d_clrs):
    lam = A_base * np.exp(-1.0 * delta)
    axes[1].plot(tau_plot, 1 - np.exp(-lam * tau_plot),
                 lw=2.2, color=col, label=f'$\\delta = {delta}$ ticks')
axes[1].set_xlabel('Time window $\\tau$ (min)')
axes[1].set_ylabel('$P(\\mathrm{fill}\\mid\\delta, \\tau)$')
axes[1].set_title('Fill probability vs time window  ($k = 1$, $A = 1$)')
axes[1].legend(); axes[1].grid(True, alpha=0.3)
axes[1].set_xlim(0, 30); axes[1].set_ylim(0, 1.05)

plt.tight_layout()
fig.savefig(f'{FIG_DIR}/tact_fill_probability.png', dpi=150, bbox_inches='tight')
plt.close(fig)
print('Saved tact_fill_probability.png')


# ─────────────────────────────────────────────────────────────────────────────
# Figure 2 – Aggressiveness matrices (three urgency levels)
# ─────────────────────────────────────────────────────────────────────────────

A_mat, k_mat, T_mat, Q_max = 1.0, 1.0, 10.0, 20
b_vals = [0.5, 2.0, 5.0]
titles = ['Low urgency  ($b = 0.5$)', 'Moderate  ($b = 2$)', 'High urgency  ($b = 5$)']

fig, axes = plt.subplots(1, 3, figsize=(16, 5.5))

for ax, b, title in zip(axes, b_vals, titles):
    H_arr, d_arr, _ = compute_hjb([A_mat], [k_mat], b, T_mat,
                                   Q_max=Q_max, N_tau=600)
    # d_arr: (N_tau+1, Q_max+1, 1); tau index 0 = terminal, N_tau = start
    D = d_arr[1:, 1:, 0].T          # (Q_max, N_tau): rows=q, cols=tau ascending
    D_plot = np.flip(D, axis=1)      # flip so col-0 = start (t/T=0), col-end = terminal (t/T=1)

    vmin, vmax = -0.5, min(float(D_plot.max()), 7.0)
    im = ax.imshow(D_plot, aspect='auto', origin='lower',
                   extent=[0, 1, 1 / Q_max, 1],
                   cmap='RdYlGn_r', vmin=vmin, vmax=vmax)

    t_r = np.linspace(0, 1, D_plot.shape[1])
    q_r = np.linspace(1 / Q_max, 1, Q_max)
    Tg, Qg = np.meshgrid(t_r, q_r)
    try:
        ax.contour(Tg, Qg, D_plot, levels=[0.0],
                   colors='black', linewidths=1.8, linestyles='--')
    except Exception:
        pass

    ax.set_xlabel('Time elapsed $t / T$')
    if ax is axes[0]:
        ax.set_ylabel('Remaining fraction $q / Q$')
    ax.set_title(title)
    cb = plt.colorbar(im, ax=ax)
    cb.set_label('$\\delta^*$ (ticks)')

fig.suptitle(
    'Optimal aggressiveness matrices  (dashed = market order boundary)',
    fontsize=12, y=1.02)
plt.tight_layout()
fig.savefig(f'{FIG_DIR}/tact_aggressiveness_matrix.png', dpi=150, bbox_inches='tight')
plt.close(fig)
print('Saved tact_aggressiveness_matrix.png')


# ─────────────────────────────────────────────────────────────────────────────
# Figure 3 – Smart Order Routing
# ─────────────────────────────────────────────────────────────────────────────
# SOR benefit: two-venue placement yields higher aggregate fill rate,
# reducing terminal liquidation risk.  We use a fixed strategy (delta=1 tick)
# for clarity; the optimal strategy trades similarly but with fewer market orders.
#
# Venues:  1 = liquid  (A=2.0, k=0.5)
#          2 = illiquid (A=0.5, k=1.5)
# With delta=1:  lambda_1 = 2*exp(-0.5) ≈ 1.21/min,  lambda_2 = 0.5*exp(-1.5) ≈ 0.11/min

A1, k1 = 2.0, 0.5
A2, k2 = 0.5, 1.5
b_sor, Q_sor, T_sor = 2.0, 15, 10.0
delta_sor = 1.0
N_SIM = 10_000

proc_v1 = simulate_sor_fixed([A1], [k1], delta_sor, b_sor, Q_sor, T_sor,
                              n_sims=N_SIM, seed=1)
proc_v2 = simulate_sor_fixed([A2], [k2], delta_sor, b_sor, Q_sor, T_sor,
                              n_sims=N_SIM, seed=2)
proc_sor = simulate_sor_fixed([A1, A2], [k1, k2], delta_sor, b_sor, Q_sor, T_sor,
                               n_sims=N_SIM, seed=3)

fig, axes = plt.subplots(1, 2, figsize=(13, 5))

# Left: fill rate curves for the two venues
d_plt = np.linspace(0, 5, 200)
axes[0].plot(d_plt, A1 * np.exp(-k1 * d_plt), lw=2.5, color='#1565C0',
             label=f'Venue 1 (liquid,  $A={A1}$, $k={k1}$)')
axes[0].plot(d_plt, A2 * np.exp(-k2 * d_plt), lw=2.5, color='#C62828',
             label=f'Venue 2 (illiquid, $A={A2}$, $k={k2}$)')
axes[0].axvline(delta_sor, color='gray', lw=1.5, linestyle=':', label=f'$\\delta = {delta_sor}$ (strategy)')
axes[0].set_xlabel('Placement depth $\\delta$ (ticks)')
axes[0].set_ylabel('Fill rate $\\lambda_k(\\delta)$ (fills / min)')
axes[0].set_title('Venue fill rates')
axes[0].legend(); axes[0].grid(True, alpha=0.3)

# Right: P&L distributions (total proceeds for Q=15 units)
all_proc = [proc_v1, proc_v2, proc_sor]
lo = min(p.min() for p in all_proc) - 1
hi = max(p.max() for p in all_proc) + 1
bins = np.linspace(lo, hi, 60)
dist_labels = ['Venue 1 only', 'Venue 2 only', 'Two-venue SOR']
dist_clrs = ['#1565C0', '#C62828', '#2E7D32']
for proc, lbl, col in zip(all_proc, dist_labels, dist_clrs):
    axes[1].hist(proc, bins=bins, alpha=0.40, color=col, label=lbl, density=True)
    axes[1].axvline(proc.mean(), color=col, lw=2.0, linestyle='--')
axes[1].set_xlabel(f'Total proceeds (ticks, $Q = {Q_sor}$ units, $\\delta = {delta_sor}$)')
axes[1].set_ylabel('Density')
axes[1].set_title(f'Execution P\\&L distributions  ({N_SIM:,} simulations)')
axes[1].legend(); axes[1].grid(True, alpha=0.3)

plt.tight_layout()
fig.savefig(f'{FIG_DIR}/tact_sor.png', dpi=150, bbox_inches='tight')
plt.close(fig)
print('Saved tact_sor.png')
for lbl, proc in zip(dist_labels, all_proc):
    lam_tot = sum(A * np.exp(-k * delta_sor) for A, k in [(A1,k1),(A2,k2)] if lbl != 'Venue 1 only' or (A,k) == (A1,k1))
    print(f'  {lbl}: mean = {proc.mean():.1f},  std = {proc.std():.1f}')


# ─────────────────────────────────────────────────────────────────────────────
# Figure 4 – Reinforcement learning: Q-learning
# ─────────────────────────────────────────────────────────────────────────────

A_rl, k_rl, b_rl, T_rl, Q_rl = 1.0, 1.0, 2.0, 10.0, 10
DT_RL = T_rl / 20          # 0.5-min steps per episode tick
ACTIONS = np.array([-1, 0, 1, 2, 3, 4])  # -1 = market order (proceeds = 0)
N_ACTIONS = len(ACTIONS)
N_T_BINS, N_Q_BINS = 10, Q_rl + 1


def rl_step(tau, q, action_idx, rng):
    d = int(ACTIONS[action_idx])
    if d < 0 or tau <= DT_RL + 1e-9:
        # market order (d<0) or time almost up: fill 1 unit at mid price
        reward = 0.0
        new_q = q - 1
        new_tau = max(tau - DT_RL, 0.0)
        done = new_tau <= 0 or new_q == 0
        if done and new_q > 0:
            reward += -b_rl * new_q
        return new_tau, new_q, reward, done
    lam = A_rl * np.exp(-k_rl * d)
    p_fill = 1.0 - np.exp(-lam * DT_RL)
    filled = rng.random() < p_fill
    new_q = (q - 1) if filled else q
    new_tau = tau - DT_RL
    done = new_tau <= 0 or new_q == 0
    reward = float(d) if filled else 0.0
    if done and new_q > 0:
        reward += -b_rl * new_q
    return new_tau, new_q, reward, done


Q_table = np.zeros((N_T_BINS, N_Q_BINS, N_ACTIONS))
alpha, gamma_rl = 0.12, 0.99
eps_start, eps_end, N_EP = 1.0, 0.05, 5000
eps_decay = (eps_start - eps_end) / N_EP
rng_rl = np.random.default_rng(42)
ep_rewards = []

for ep in range(N_EP):
    eps = max(eps_end, eps_start - ep * eps_decay)
    tau, q, total_r = T_rl, Q_rl, 0.0
    for _ in range(80):
        if q == 0 or tau <= 0:
            break
        tb = min(int(tau / T_rl * N_T_BINS), N_T_BINS - 1)
        qb = min(q, N_Q_BINS - 1)
        a = (rng_rl.integers(N_ACTIONS) if rng_rl.random() < eps
             else int(np.argmax(Q_table[tb, qb])))
        new_tau, new_q, r, done = rl_step(tau, q, a, rng_rl)
        total_r += r
        ntb = min(int(new_tau / T_rl * N_T_BINS), N_T_BINS - 1)
        nqb = min(new_q, N_Q_BINS - 1)
        target = r if done else r + gamma_rl * np.max(Q_table[ntb, nqb])
        Q_table[tb, qb, a] += alpha * (target - Q_table[tb, qb, a])
        tau, q = new_tau, new_q
        if done:
            break
    ep_rewards.append(total_r)

fig, axes = plt.subplots(1, 2, figsize=(13, 5))

# Left: training curve
window = 200
smooth = np.convolve(ep_rewards, np.ones(window) / window, mode='valid')
ep_ax = np.arange(len(smooth)) + window // 2
sub = 5
axes[0].scatter(np.arange(N_EP)[::sub], np.array(ep_rewards)[::sub],
                s=3, alpha=0.20, color='#90CAF9')
axes[0].plot(ep_ax, smooth, lw=2, color='#1565C0', label=f'{window}-ep rolling avg')
axes[0].axhline(smooth[-200:].mean(), color='#C62828', lw=1.5,
                linestyle='--', label=f'Converged ≈ {smooth[-200:].mean():.1f}')
axes[0].set_xlabel('Episode')
axes[0].set_ylabel('Total episodic reward')
axes[0].set_title('Q-learning training curve')
axes[0].legend(); axes[0].grid(True, alpha=0.3)

# Right: learned Q-values for action delta=0 (action index 1 in ACTIONS=[-1,0,1,2,3,4])
# tau_bin 0 = terminal (t/T→1),  tau_bin N_T-1 = start (t/T→0)
# Flip tau axis: left = start, right = end (matches aggressiveness matrix layout)
a_show = 1  # delta=0
Q_slice = Q_table[::-1, 1:, a_show].T   # (N_Q_BINS-1, N_T_BINS): rows=q, cols=t
im = axes[1].imshow(Q_slice, aspect='auto', origin='lower',
                    extent=[0, 1, 1 / N_Q_BINS, 1],
                    cmap='RdYlGn')
plt.colorbar(im, ax=axes[1], label='Q-value')
axes[1].set_xlabel('Time elapsed $t / T$')
axes[1].set_ylabel('Remaining fraction $q / Q$')
axes[1].set_title('Learned Q-values for $\\delta = 0$ (best-ask placement)')

plt.tight_layout()
fig.savefig(f'{FIG_DIR}/tact_rl_convergence.png', dpi=150, bbox_inches='tight')
plt.close(fig)
print('Saved tact_rl_convergence.png')
print('\nDone. All 4 figures saved.')
