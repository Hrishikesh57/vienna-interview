"""Independent equation, evolution and spectral checks for docs/model.md."""
import numpy as np
import pytest
from scipy.integrate import solve_ivp
from superradiant_laser.model import LaserParams, SR87_PARAMS
from superradiant_laser.solver import solve_steady_state, compute_linewidth, compute_linewidth_metrics

@pytest.mark.parametrize('N', [1000, 1000000])
@pytest.mark.parametrize('w', [1e-12, 1e-3, .01, 1., 100., 1e5, 1e10])
def test_original_equations(N, w):
    p = SR87_PARAMS
    sol = solve_steady_state(p,w,N)
    y,z,s,n = [sol[k] for k in ('y','s_z','s_s','n_ph')]
    balances = [(-(w+p.gamma)*z, w-p.gamma, -2*p.Omega*y),
                (-(p.Gamma_half(w)+p.kappa/2)*y, p.Omega/2*n*z,
                 p.Omega/4*(z+1), p.Omega/2*(N-1)*s),
                (-p.Gamma(w)*s, p.Omega*z*y),
                (-p.kappa*n, N*p.Omega*y)]
    # Scale by the original equation terms. At extreme pump the tiny inversion
    # depletion cannot be resolved by subtracting two numbers close to one.
    for terms in balances:
        scale=max(sum(abs(term) for term in terms),1.)
        assert abs(sum(terms)) <= 64*np.finfo(float).eps*scale
    assert -1-1e-12 <= z <= 1+1e-12
    assert n >= 0

@pytest.mark.parametrize('w', [.001, 1., 700., 1e5])
def test_regression_matrix(w):
    p=SR87_PARAMS; N=1000000
    z=solve_steady_state(p,w,N)['s_z']
    matrix=np.array([[-p.kappa/2,1j*N*p.Omega/2],[-1j*p.Omega*z/2,-p.Gamma_half(w)]])
    expected=-max(np.linalg.eigvals(matrix).real)
    assert compute_linewidth(p,w,N,z) == pytest.approx(expected, rel=2e-7, abs=1e-10)

def test_hz_conversion():
    p=SR87_PARAMS
    widths=compute_linewidth_metrics(p,10.,0,0.)
    assert widths['fwhm_hz'] == pytest.approx(p.Gamma_half(10.)/np.pi)

def test_peak_power_scaling_at_matched_pump():
    p=SR87_PARAMS
    powers=[solve_steady_state(p,p.w_max(n)/2,n)['power'] for n in (500000,1000000)]
    assert powers[1]/powers[0] == pytest.approx(4,rel=.01)

def test_time_evolution_agrees_with_stationary_elimination():
    # Moderate rates avoid a million-fold stiffness while preserving the equations.
    p=LaserParams(gamma=.1,gamma_T2=.2,Omega=.5,kappa=20,omega_a=1.)
    w=1.; N=100
    def rhs(t,state):
        z,y,s,n=state
        return [-(w+p.gamma)*(z-p.d0(w))-2*p.Omega*y,
                -(p.Gamma_half(w)+p.kappa/2)*y+p.Omega/2*(n*z+(z+1)/2+(N-1)*s),
                -p.Gamma(w)*s+p.Omega*z*y, -p.kappa*n+N*p.Omega*y]
    result=solve_ivp(rhs,(0,200),[-1,0,0,0],method='Radau',rtol=1e-9,atol=1e-11)
    assert result.success
    sol=solve_steady_state(p,w,N)
    np.testing.assert_allclose(result.y[:,-1],[sol[k] for k in ('s_z','y','s_s','n_ph')],rtol=1e-7,atol=1e-9)

@pytest.mark.parametrize('w,N', [(-1,100),(np.nan,100),(1,0),(1,2.5),(1,True)])
def test_invalid_inputs_raise(w,N):
    with pytest.raises(ValueError): solve_steady_state(SR87_PARAMS,w,N)

def test_growing_regression_mode_rejected():
    with pytest.raises(ValueError,match='growing'):
        compute_linewidth(SR87_PARAMS,.001,1000000,1.)


def test_noncollective_high_pump_tail():
    p=SR87_PARAMS; w=1e10
    # With negligible pair gain and unit inversion, the seeded photon response
    # approaches coupling / (pump + cavity loss); see docs/model.md.
    y=solve_steady_state(p,w,1000)['y']
    assert y == pytest.approx(p.Omega/(w+p.kappa),rel=1e-6)
