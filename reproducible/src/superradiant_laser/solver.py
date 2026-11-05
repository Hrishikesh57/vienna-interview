"""Resonant second-order cumulant solver; see docs/model.md.

The algebraic solution is exact within the moment closure, not for the full
quantum master equation. Rates are inverse seconds; power is in watts.
"""

import numpy as np
from .model import LaserParams, HBAR


def _validate_inputs(w, N, allow_zero_atoms=False):
    """Check pump rate w and integer atom number N before solving."""
    if not np.isfinite(w) or w < 0:
        raise ValueError("Pump rate must be finite and nonnegative.")
    minimum = 0 if allow_zero_atoms else 1
    if isinstance(N, (bool, np.bool_)) or not isinstance(N, (int, np.integer)) or N < minimum:
        raise ValueError(f"Atom number must be an integer >= {minimum}.")


def _build_quadratic_coeffs(p: LaserParams, w: float, N: int):
    """Return constant, linear and quadratic coefficients for coherence y.
    
    Here y is the imaginary atom-field coherence; p stores laser rates, w is
    the pump rate in inverse seconds, and N is atom number. See docs/model.md.
    """
    d0 = p.d0(w)
    Gam = p.Gamma(w)       # w + gamma + 2/T2
    D = p.Gamma_half(w) + p.kappa / 2.0  # (w+gamma)/2 + 1/T2 + kappa/2
    alpha = 2.0 * p.Omega / (w + p.gamma)
    Om = p.Omega
    Om_half = Om / 2.0     # the outer factor in Eq.(3)

    # Constant term (y^0): (Omega/2) * (d0+1)/2
    a0 = Om_half * w / (w + p.gamma)  # algebraic seed; avoids cancellation at small pump

    # Coefficient of y^1 (from RHS minus D*y from LHS)
    a1 = Om_half * (N * Om * d0 / p.kappa - alpha / 2.0 + (N - 1) * Om * d0 / Gam) - D

    # Coefficient of y^2
    a2 = -Om_half * (N * Om * alpha / p.kappa + (N - 1) * Om * alpha / Gam)

    return a0, a1, a2


def solve_steady_state(p: LaserParams, w: float, N: int):
    """Return resonant moments for parameters p, pump w and atom count N.
    
    Pump w is in inverse seconds. Keys y (imaginary atom-field coherence), s_z
    (inversion), s_s (pair coherence), and n_ph (photon number) are dimensionless;
    power is in watts. See docs/model.md, Steady-state equations.
    """
    _validate_inputs(w, N)
    if p.Omega == 0.0 or w == 0.0:
        return dict(y=0.0, s_z=p.d0(w), s_s=0.0, n_ph=0.0, power=0.0)

    a0, a1, a2 = _build_quadratic_coeffs(p, w, N)
    discriminant = a1*a1 - 4.0*a2*a0
    if not np.isfinite(discriminant) or discriminant < 0 or a2 == 0:
        raise ArithmeticError("Quadratic is outside the supported numerical range.")
    # See docs/model.md, Numerical implementation. The two roots have opposite
    # signs. Evaluate the large root first and obtain the other by their product.
    q = -0.5 * (a1 + np.copysign(np.sqrt(discriminant), a1))
    roots = (q/a2, a0/q)
    positive = [root for root in roots if np.isfinite(root) and root > 0]
    if len(positive) != 1:
        raise ArithmeticError("Expected one positive photon-producing root.")
    y = positive[0]

    # Back-substitute to get all observables
    s_z = p.d0(w) - 2.0 * p.Omega * y / (w + p.gamma)
    Gam = p.Gamma(w)
    s_s = p.Omega * s_z * y / Gam
    n_ph = N * p.Omega * y / p.kappa
    power = HBAR * p.omega_a * p.kappa * n_ph

    return dict(y=y, s_z=s_z, s_s=s_s, n_ph=n_ph, power=power)


def solve_steady_state_approx(p: LaserParams, w: float, N: int):
    """Solve the collective-only approximation described in docs/model.md.
    
    Parameters p, pump w and atom count N have the same meaning as in
    solve_steady_state; the returned keys and units are identical.
    """
    _validate_inputs(w, N)
    d0 = p.d0(w)
    Gam = p.Gamma(w)
    NgC = N * p.gamma * p.C  # = N * Omega^2 / kappa

    # Gain condition: d0 * NgC > Gamma
    gain = d0 * NgC - Gam

    if gain <= 0 or w <= 0:
        # Non-lasing branch
        return dict(y=0.0, s_z=d0 if w > 0 else -1.0, s_s=0.0, n_ph=0.0, power=0.0)

    # Non-trivial branch from Eq.(6)
    s_s = (w + p.gamma) * gain / (2.0 * NgC**2)

    # Back-substitute: s_z from Eq.(2)
    s_z = d0 - 2.0 * NgC * s_s / (w + p.gamma)

    # y from the adiabatic elimination: a_sigma = i*N*Omega*s_s/kappa, so y = N*Omega*s_s/kappa
    y = N * p.Omega * s_s / p.kappa

    # n_ph from Eq.(5)
    n_ph = N * p.Omega * y / p.kappa

    # Power
    power = HBAR * p.omega_a * p.kappa * n_ph

    return dict(y=y, s_z=s_z, s_s=s_s, n_ph=n_ph, power=power)


def compute_linewidth(p: LaserParams, w: float, N: int, s_z: float):
    """Return the slow regression decay rate in inverse seconds.
    
    Parameters p are laser rates, w is pump rate in inverse seconds, N is atom
    count, and s_z is dimensionless inversion. This is angular-frequency HWHM
    for a single decaying pole, not a width in Hz. See docs/model.md, Spectrum.
    """
    _validate_inputs(w, N, allow_zero_atoms=True)
    if not np.isfinite(s_z) or abs(s_z) > 1 + 1e-10:
        raise ValueError("Inversion must be finite and between -1 and 1.")
    atomic_decay = p.Gamma_half(w)
    trace = -(p.kappa/2 + atomic_decay)
    determinant = p.kappa*atomic_decay/2 - N*p.Omega**2*s_z/4
    if determinant < 0:
        raise ValueError("Regression matrix has a growing mode; no stationary linewidth.")
    discriminant = trace*trace - 4*determinant
    if discriminant < 0:
        return -trace/2
    # Avoid subtracting nearly equal rates for the long-lived collective mode.
    fast = 0.5*(trace - np.sqrt(discriminant))
    slow = determinant/fast
    return float(-slow)


def compute_linewidth_metrics(p: LaserParams, w: float, N: int, s_z: float):
    """Return HWHM/FWHM in inverse seconds and explicitly converted Hz.
    
    Inputs match compute_linewidth. HWHM and FWHM mean half/full width at half
    maximum; the Hz conversion is derived in docs/model.md, Spectrum.
    """
    hwhm = compute_linewidth(p, w, N, s_z)
    return dict(linewidth=hwhm, hwhm=hwhm, fwhm=2.0*hwhm,
                hwhm_hz=hwhm/(2*np.pi), fwhm_hz=hwhm/np.pi)


def scan_w(p: LaserParams, N: int, w_array, exact=True):
    """
    Scan the pump rate w and return steady-state observables.

    Returns dict of arrays: y, s_z, s_s, n_ph, power, linewidth.
    """
    solver = solve_steady_state if exact else solve_steady_state_approx

    results = dict(y=[], s_z=[], s_s=[], n_ph=[], power=[], linewidth=[])

    for w in w_array:
        sol = solver(p, float(w), N)
        for key in ['y', 's_z', 's_s', 'n_ph', 'power']:
            results[key].append(sol[key])
        lw = compute_linewidth(p, float(w), N, sol['s_z'])
        results['linewidth'].append(lw)

    return {k: np.array(v) for k, v in results.items()}


def scan_wN(p: LaserParams, w_array, N_array, exact=True):
    """
    2D scan over pump rate w and atom number N.

    Returns dict of 2D arrays (shape [len(N_array), len(w_array)]):
        power, linewidth, s_s, s_z, n_ph.
    """
    nN = len(N_array)
    nw = len(w_array)
    solver = solve_steady_state if exact else solve_steady_state_approx

    power = np.zeros((nN, nw))
    linewidth = np.zeros((nN, nw))
    s_s = np.zeros((nN, nw))
    s_z = np.zeros((nN, nw))
    n_ph = np.zeros((nN, nw))

    for i, N in enumerate(N_array):
        for j, w in enumerate(w_array):
            sol = solver(p, float(w), int(N))
            power[i, j] = sol['power']
            s_s[i, j] = sol['s_s']
            s_z[i, j] = sol['s_z']
            n_ph[i, j] = sol['n_ph']
            linewidth[i, j] = compute_linewidth(p, float(w), int(N), sol['s_z'])

    return dict(power=power, linewidth=linewidth, s_s=s_s, s_z=s_z, n_ph=n_ph)
