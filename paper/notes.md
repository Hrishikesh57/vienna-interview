# Paper Notes — Meiser et al., "Prospects for a mHz-linewidth laser"


## 1. Notation Map: Paper -> Code

| Paper symbol | Meaning | Code name | Units |
|---|---|---|---|
| $\omega_a$ | Atomic transition frequency | `omega_a` | rad/s |
| $\omega_c$ | Cavity resonance frequency | `omega_c` | rad/s |
| $\delta = \omega_c - \omega_a$ | Atom-cavity detuning | `delta` | rad/s |
| $\Omega$ | Single-atom vacuum Rabi frequency | `Omega` | s$^{-1}$ |
| $\gamma$ | Spontaneous decay rate ($\lvert e\rangle \to \lvert g\rangle$) | `gamma` | s$^{-1}$ |
| $\kappa$ | Cavity linewidth (FWHM photon loss rate) | `kappa` | s$^{-1}$ |
| $T_2$ | Inhomogeneous coherence time | `T2` | s |
| $1/T_2$ | Inhomogeneous dephasing rate | `gamma_T2` or `1/T2` | s$^{-1}$ |
| $w$ | Effective repump (inversion) rate | `w` | s$^{-1}$ |
| $C = \Omega^2/(\kappa\gamma)$ | Single-atom cooperativity | `C` | dimensionless |
| $N$ | Number of atoms | `N` | integer |
| $d_0 = (w-\gamma)/(w+\gamma)$ | Free-atom equilibrium inversion | `d0` | dimensionless |
| $\Gamma = w + \gamma + 2/T_2$ | Total atomic dipole relaxation rate | `Gamma` | s$^{-1}$ |
| $\langle \hat{\sigma}_1^z \rangle_c$ | Mean inversion per atom | `sz` | dimensionless, $\in [-1,1]$ |
| $\langle \hat{a}^\dagger \hat{\sigma}_1^- \rangle_c$ | Atom-field coherence (per atom) | `a_sigma` | dimensionless (complex) |
| $\langle \hat{\sigma}_1^+ \hat{\sigma}_2^- \rangle_c$ | Inter-atom spin-spin correlation (cumulant) | `ss` | dimensionless |
| $\langle \hat{a}^\dagger \hat{a} \rangle_c$ | Mean cavity photon number | `n_ph` | dimensionless |
| $P$ | Outcoupled power | `P` | W |
| $\Delta\nu$ | Laser linewidth (spectrum HWHM) | `delta_nu` | s$^{-1}$ |

### Sign and phase conventions

- $\hat{\sigma}^z = |e\rangle\langle e| - |g\rangle\langle g|$: fully inverted $= +1$, ground state $= -1$.
- $\hat{\sigma}^- = |g\rangle\langle e|$, $\hat{\sigma}^+ = |e\rangle\langle g|$.
- The rotating-wave interaction contains only $\hat{a}^\dagger \hat{\sigma}^- + \hat{a}\hat{\sigma}^+$.
- $\delta = \omega_c - \omega_a$: positive detuning means the cavity is blue-detuned from the atom.


## 2. Roadmap

### Overall aim

We want a tractable open-system description that starts from the atom-cavity master equation and ends with a small set of observables sufficient to predict steady-state collective emission, output power, and linewidth. The key point is not to manipulate equations mechanically, but to identify the smallest physically meaningful correlation sector that still captures inversion, atom-field coherence, interatomic phase locking, and intracavity photon number.


## 3. From the microscopic model to an open-system description

### 3.1 Tavis-Cummings Hamiltonian
The Tavis-Cumming Hamiltonian is used to describe an ensemble of identical two level system coupled to a bosonic field. It is an extension of the Jaynes-Cummings model by inclusion of spin numbers that represent collections of multiple atoms as well as the Rotating wave approximation(RWA)

The dynamical degrees of freedom kept explicitly are one cavity mode and $N$ identical two-level atoms. The corresponding system Hilbert space is

$$
\mathcal{H}_{\mathrm{sys}} = \mathcal{H}_{\mathrm{cav}} \otimes \left(\mathbb{C}^2\right)^{\otimes N}.
$$

This is the reduced Hilbert space after the external baths have been traced out. It contains exactly the cavity photons and the internal atomic clock states that participate directly in the collective emission process.

The coherent part of the model is the Tavis-Cummings Hamiltonian,

$$
\hat{H} = \frac{\hbar\omega_a}{2}\sum_{j=1}^{N}\hat{\sigma}_j^z + \hbar\omega_c\,\hat{a}^\dagger\hat{a} + \frac{\hbar\Omega}{2}\sum_{j=1}^{N}\left(\hat{a}^\dagger\hat{\sigma}_j^- + \hat{a}\,\hat{\sigma}_j^+\right).
$$

The first term is the bare atomic energy, the second is the cavity energy, and the third is coherent exchange of excitations between atoms and cavity. This Hamiltonian is the natural starting point because the paper studies how atomic excitation is converted into cavity photons through coherent atom-cavity coupling.

**Physical role**

This Hamiltonian describes only reversible atom-cavity exchange. It can tell us how excitations are shuffled between atoms and the mode, but not how photons leave the cavity, how atoms decay into free space, or how pumping maintains inversion.

**What this teaches us**

The Hamiltonian alone would only describe coherent exchange between the collective atomic dipole and the cavity field. That is necessary, but not sufficient, for a laser. The experimentally relevant device is open, driven, and lossy, so the derivation must move immediately to a master equation.

### 3.2 Reduced density operator and Liouvillian pieces

The full laboratory system includes the atoms, the cavity mode, free-space electromagnetic modes, the repump reservoir, and environmental noise sources. The paper does not keep those bath degrees of freedom explicitly. Instead it traces them out under the Born-Markov approximation where small system interacts with a much larger environment, and you want an effective equation for the system alone. This works with the reduced density operator $\hat{\rho}$ of the atoms plus cavity mode.

The master equation is

$$
\frac{d\hat{\rho}}{dt} = \frac{1}{i\hbar}[\hat{H},\hat{\rho}] + \mathcal{L}_{\mathrm{cavity}}[\hat{\rho}] + \mathcal{L}_{\mathrm{spont}}[\hat{\rho}] + \mathcal{L}_{\mathrm{inhom}}[\hat{\rho}] + \mathcal{L}_{\mathrm{repump}}[\hat{\rho}].
$$

The individual Liouvillians are

$$
\mathcal{L}_{\mathrm{cavity}}[\hat{\rho}] = -\frac{\kappa}{2}\left(\hat{a}^\dagger \hat{a}\,\hat{\rho} + \hat{\rho}\,\hat{a}^\dagger \hat{a} - 2\hat{a}\,\hat{\rho}\,\hat{a}^\dagger\right),
$$

$$
\mathcal{L}_{\mathrm{spont}}[\hat{\rho}] = -\frac{\gamma}{2} \sum_{j=1}^{N} \left(\hat{\sigma}_j^+ \hat{\sigma}_j^-\,\hat{\rho} + \hat{\rho}\,\hat{\sigma}_j^+ \hat{\sigma}_j^- - 2\hat{\sigma}_j^-\,\hat{\rho}\,\hat{\sigma}_j^+\right),
$$

$$
\mathcal{L}_{\mathrm{inhom}}[\hat{\rho}] = \frac{1}{2T_2} \sum_{j=1}^{N} \left(\hat{\sigma}_j^z\,\hat{\rho}\,\hat{\sigma}_j^z - \hat{\rho}\right),
$$

$$
\mathcal{L}_{\mathrm{repump}}[\hat{\rho}] = -\frac{w}{2} \sum_{j=1}^{N} \left(\hat{\sigma}_j^- \hat{\sigma}_j^+\,\hat{\rho} + \hat{\rho}\,\hat{\sigma}_j^- \hat{\sigma}_j^+ - 2\hat{\sigma}_j^+\,\hat{\rho}\,\hat{\sigma}_j^-\right).
$$

Each Liouvillian encodes one physical process: cavity loss, spontaneous decay, pure dephasing, or incoherent pumping. This decomposition is not bookkeeping. It is the open-system statement that the cavity, the free-space vacuum, the dephasing environment, and the pump act as distinct reservoirs.

**Physical role**

The reduced density operator is used because the bath degrees of freedom are not of direct interest, but their irreversible influence is essential. The Liouvillian pieces are the mathematical trace of those discarded reservoirs.

**What this teaches us**

The Hamiltonian tells us how the system would exchange excitations if it were isolated. The Liouvillian is needed because the actual laser is open: photons leak out, spontaneous emission competes with cavity emission, dephasing destroys dipoles, and repumping restores inversion. Without all of these pieces the later threshold, power, and linewidth analysis would have no physical meaning.

### 3.3 Why the paper derives expectation-value equations instead of solving for $\hat{\rho}$

For large $N$, directly evolving the full reduced density matrix is intractable. The paper therefore moves from an operator equation for $\hat{\rho}$ to equations for selected expectation values. For any system operator $\hat{O}$,

$$
\frac{d}{dt}\langle \hat{O} \rangle = \frac{i}{\hbar}\langle [\hat{H},\hat{O}] \rangle + \langle \mathcal{L}^\dagger[\hat{O}] \rangle.
$$

This adjoint form makes it possible to derive equations term by term from the Hamiltonian and each dissipator.

For a Lindblad dissipator $\mathcal{D}[\hat{c}]\hat{\rho} = \hat{c}\hat{\rho}\hat{c}^\dagger - \tfrac{1}{2}\{\hat{c}^\dagger\hat{c},\hat{\rho}\}$, the adjoint action is

$$
\mathcal{D}[\hat{c}]^\dagger \hat{O} = \hat{c}^\dagger \hat{O} \hat{c} - \frac{1}{2}\left(\hat{c}^\dagger\hat{c}\,\hat{O} + \hat{O}\,\hat{c}^\dagger\hat{c}\right).
$$

For the dephasing channel on atom $j$,

$$
\mathcal{L}_{\mathrm{inhom},j}^\dagger[\hat{O}] = \frac{1}{2T_2}\left(\hat{\sigma}_j^z \hat{O} \hat{\sigma}_j^z - \hat{O}\right).
$$

For cavity loss,

$$
\mathcal{L}_{\mathrm{cavity}}^\dagger[\hat{O}] = \kappa\left(\hat{a}^\dagger \hat{O} \hat{a} - \frac{1}{2}\hat{a}^\dagger\hat{a}\,\hat{O} - \frac{1}{2}\hat{O}\,\hat{a}^\dagger\hat{a}\right).
$$

For spontaneous emission on atom $j$,

$$
\mathcal{L}_{\mathrm{spont},j}^\dagger[\hat{O}] = \gamma\left(\hat{\sigma}_j^+ \hat{O} \hat{\sigma}_j^- - \frac{1}{2}\hat{\sigma}_j^+\hat{\sigma}_j^-\,\hat{O} - \frac{1}{2}\hat{O}\,\hat{\sigma}_j^+\hat{\sigma}_j^-\right).
$$

For repumping on atom $j$,

$$
\mathcal{L}_{\mathrm{repump},j}^\dagger[\hat{O}] = w\left(\hat{\sigma}_j^- \hat{O} \hat{\sigma}_j^+ - \frac{1}{2}\hat{\sigma}_j^-\hat{\sigma}_j^+\,\hat{O} - \frac{1}{2}\hat{O}\,\hat{\sigma}_j^-\hat{\sigma}_j^+\right).
$$

The operator identities used repeatedly are

$$
[\hat{a},\hat{a}^\dagger] = 1,
\qquad
[\hat{\sigma}_j^+,\hat{\sigma}_j^-] = \hat{\sigma}_j^z,
\qquad
[\hat{\sigma}_j^z,\hat{\sigma}_j^\pm] = \pm 2\hat{\sigma}_j^\pm,
$$

$$
\hat{\sigma}_j^+\hat{\sigma}_j^- = \frac{1 + \hat{\sigma}_j^z}{2},
\qquad
\hat{\sigma}_j^-\hat{\sigma}_j^+ = \frac{1 - \hat{\sigma}_j^z}{2}.
$$

$$
[\hat{a},\hat{\sigma}_j^z] = 0,
\qquad
[\hat{a},\hat{\sigma}_j^\pm] = 0,
\qquad
[\hat{a}^\dagger,\hat{\sigma}_j^z] = 0,
\qquad
[\hat{a}^\dagger,\hat{\sigma}_j^\pm] = 0.
$$




**Physical role**

Expectation-value equations are the bridge from the exact open-system model to a manageable reduced description. They tell us which observables drive which others.

**What this teaches us**

The crucial issue is not just to write down expectation values, but to see which new objects are generated when one tries to evolve them. That is the origin of the hierarchy problem, and it is why the eventual choice of correlators in Eqs. (2)-(5) is dynamical rather than arbitrary.


## 4. How the expectation-value hierarchy is generated

This section keeps the pre-symmetry, pre-truncation equations visible. The point is to see the logic of growth: each equation reveals the next object that must be tracked.

### 4.1 Equation for the cavity amplitude $\langle \hat{a} \rangle$

Choose

$$
\hat{O} = \hat{a}.
$$
Given the TC Hamiltonian as 
$$
\hat{H} = \frac{\hbar\omega_a}{2}\sum_{j=1}^{N}\hat{\sigma}_j^z + \hbar\omega_c\,\hat{a}^\dagger\hat{a} + \frac{\hbar\Omega}{2}\sum_{j=1}^{N}\left(\hat{a}^\dagger\hat{\sigma}_j^- + \hat{a}\,\hat{\sigma}_j^+\right).
$$
The Hamiltonian contribution is obtained from

$$
[\hat{a},\hat{H}] = \hbar\omega_c[\hat{a},\hat{a}^\dagger\hat{a}] + \frac{\hbar\Omega}{2}\sum_{m=1}^{N}[\hat{a},\hat{a}^\dagger\hat{\sigma}_m^- + \hat{a}\hat{\sigma}_m^+].
$$

The atomic energy term drops out because $\hat{a}$ acts only on the cavity Hilbert space.Where as the $\hat{\sigma}_j^+$ acts on the atomic Hilbert space. Using $[\hat{a},\hat{a}^\dagger\hat{a}] = \hat{a}$ and $[\hat{a},\hat{a}^\dagger\hat{\sigma}_m^-] = \hat{\sigma}_m^-$ while $[\hat{a},\hat{a}\hat{\sigma}_m^+] = 0$, we get

$$
[\hat{a},\hat{H}] = \hbar\omega_c\hat{a} + \frac{\hbar\Omega}{2}\sum_{m=1}^{N}\hat{\sigma}_m^-.
$$

Since the equation of motion uses $(i/\hbar)\langle [\hat{H},\hat{a}] \rangle = -(i/\hbar)\langle [\hat{a},\hat{H}] \rangle$, this gives

$$
\frac{i}{\hbar}\langle [\hat{H},\hat{a}] \rangle = -i\omega_c\langle \hat{a} \rangle - i\frac{\Omega}{2}\sum_{m=1}^{N}\langle \hat{\sigma}_m^- \rangle.
$$

For the dissipators, only the cavity channel acts directly on $\hat{a}$. Using the adjoint cavity dissipator,

$$
\begin{aligned}
\mathcal{L}_{\mathrm{cavity}}^\dagger[\hat{a}]
&= \kappa\left(\hat{a}^\dagger \hat{a} \hat{a} - \frac{1}{2}\hat{a}^\dagger\hat{a}\hat{a} - \frac{1}{2}\hat{a}\hat{a}^\dagger\hat{a}\right) \\
&= \kappa\left(\hat{a}^\dagger \hat{a}^2 - \frac{1}{2}\hat{a}^\dagger \hat{a}^2 - \frac{1}{2}(\hat{a}^\dagger \hat{a}^2 + \hat{a})\right) \\
&= -\frac{\kappa}{2}\hat{a}.
\end{aligned}
$$
This is mirror loss, so the cavity field amplitude is directly damped.

The spontaneous-emission, repump, and dephasing dissipators vanish on $\hat{a}$ because they act only on the atomic Hilbert space and therefore commute with the cavity operator:

$$
\begin{aligned}
\mathcal{L}_{\mathrm{spont},m}^\dagger[\hat{a}]
&= \gamma\left(\hat{\sigma}_m^+ \hat{a} \hat{\sigma}_m^- - \frac{1}{2}\hat{\sigma}_m^+\hat{\sigma}_m^-\hat{a} - \frac{1}{2}\hat{a}\hat{\sigma}_m^+\hat{\sigma}_m^-\right) \\
&= \gamma\left(\hat{a}\hat{\sigma}_m^+\hat{\sigma}_m^- - \frac{1}{2}\hat{a}\hat{\sigma}_m^+\hat{\sigma}_m^- - \frac{1}{2}\hat{a}\hat{\sigma}_m^+\hat{\sigma}_m^-\right)=0,
\end{aligned}
$$

$$
\begin{aligned}
\mathcal{L}_{\mathrm{repump},m}^\dagger[\hat{a}]
&= w\left(\hat{\sigma}_m^- \hat{a} \hat{\sigma}_m^+ - \frac{1}{2}\hat{\sigma}_m^-\hat{\sigma}_m^+\hat{a} - \frac{1}{2}\hat{a}\hat{\sigma}_m^-\hat{\sigma}_m^+\right) \\
&= w\left(\hat{a}\hat{\sigma}_m^-\hat{\sigma}_m^+ - \frac{1}{2}\hat{a}\hat{\sigma}_m^-\hat{\sigma}_m^+ - \frac{1}{2}\hat{a}\hat{\sigma}_m^-\hat{\sigma}_m^+\right)=0,
\end{aligned}
$$

$$
\mathcal{L}_{\mathrm{inhom},m}^\dagger[\hat{a}] = \frac{1}{2T_2}\left(\hat{\sigma}_m^z \hat{a} \hat{\sigma}_m^z - \hat{a}\right) = 0.
$$

The dephasing dissipators  scrambles atomic phase but does not directly attenuate the cavity mode where as in the case of repump incoherent pumping resets atomic populations but does not directly create or destroy cavity amplitude.

Combining the Hamiltonian and dissipative pieces gives

$$
\frac{d\langle \hat{a} \rangle}{dt} = -\left(\frac{\kappa}{2} + i\omega_c\right)\langle \hat{a} \rangle - i\frac{\Omega}{2}\sum_{m=1}^{N}\langle \hat{\sigma}_m^- \rangle.
$$

The free cavity term gives the phase rotation $-i\omega_c\langle \hat{a} \rangle$, cavity loss gives $-\kappa\langle \hat{a} \rangle/2$, and the atom-cavity interaction couples the field amplitude to the collective atomic dipole.
A nonzero $\hat{a}$ means the cavity mode behaves, on average, like a classical EM wave with a well-defined phase reference.

**Physical role**

This is the simplest field equation. It shows that the mean cavity field amplitude(quantum version of the complex amplitude of the cavity wave) does not evolve independently; it is slaved to the collective atomic polarization.

**What this teaches us**

Already at first order, the field cannot be described without the atomic dipoles. Even before we meet higher moments, we learn that the cavity field is not the fundamental phase-storing object in the bad-cavity regime. It is driven by the atoms.



This first equation does not yet force higher moments, but it shows that a field variable immediately couples to a matter variable. The next unavoidable step is therefore the equation for $\langle \hat{\sigma}_j^- \rangle$.

### 4.2 Equation for the atomic dipole $\langle \hat{\sigma}_j^- \rangle$

Choose

$$
\hat{O} = \hat{\sigma}_j^-.
$$

Start with the Hamiltonian contribution. The cavity energy commutes with $\hat{\sigma}_j^-$, while the atomic energy gives

$$
\left[\frac{\hbar\omega_a}{2}\sum_{m=1}^{N}\hat{\sigma}_m^z,\hat{\sigma}_j^-\right] = \frac{\hbar\omega_a}{2}[\hat{\sigma}_j^z,\hat{\sigma}_j^-] = -\hbar\omega_a\hat{\sigma}_j^-.
$$

For the interaction term, all pieces with $m \neq j$ commute with $\hat{\sigma}_j^-$. Also $[\hat{a}^\dagger\hat{\sigma}_j^-,\hat{\sigma}_j^-] = 0$, so only $\hat{a}\hat{\sigma}_j^+$ contributes:

$$
\left[\frac{\hbar\Omega}{2}\sum_{m=1}^{N}(\hat{a}^\dagger\hat{\sigma}_m^- + \hat{a}\hat{\sigma}_m^+),\hat{\sigma}_j^-\right] = \frac{\hbar\Omega}{2}[\hat{a}\hat{\sigma}_j^+,\hat{\sigma}_j^-] = \frac{\hbar\Omega}{2}\hat{a}[\hat{\sigma}_j^+,\hat{\sigma}_j^-] = \frac{\hbar\Omega}{2}\hat{a}\hat{\sigma}_j^z.
$$

Hence

$$
\frac{i}{\hbar}\langle [\hat{H},\hat{\sigma}_j^-] \rangle = -i\omega_a\langle \hat{\sigma}_j^- \rangle + i\frac{\Omega}{2}\langle \hat{a}\,\hat{\sigma}_j^z \rangle.
$$

Now evaluate the dissipators. The cavity dissipator vanishes because $\hat{\sigma}_j^-$ commutes with all cavity operators. For spontaneous emission on atom $j$,

$$
\begin{aligned}
\mathcal{L}_{\mathrm{cavity}}^\dagger[\hat{\sigma}_j^-]
&= \kappa\left(\hat{a}^\dagger \hat{\sigma}_j^- \hat{a} - \frac{1}{2}\hat{a}^\dagger\hat{a}\hat{\sigma}_j^- - \frac{1}{2}\hat{\sigma}_j^-\hat{a}^\dagger\hat{a}\right) \\
&= \kappa\left(\hat{\sigma}_j^-\hat{a}^\dagger\hat{a} - \frac{1}{2}\hat{\sigma}_j^-\hat{a}^\dagger\hat{a} - \frac{1}{2}\hat{\sigma}_j^-\hat{a}^\dagger\hat{a}\right)=0.
\end{aligned}
$$

For spontaneous emission on atom $j$,

$$
\begin{aligned}
\mathcal{L}_{\mathrm{spont},j}^\dagger[\hat{\sigma}_j^-]
&= \gamma\left(\hat{\sigma}_j^+\hat{\sigma}_j^-\hat{\sigma}_j^- - \frac{1}{2}\hat{\sigma}_j^+\hat{\sigma}_j^-\hat{\sigma}_j^- - \frac{1}{2}\hat{\sigma}_j^-\hat{\sigma}_j^+\hat{\sigma}_j^-\right) \\
&= -\frac{\gamma}{2}\hat{\sigma}_j^-.
\end{aligned}
$$
Spontaneous emission destroys the optical coherence carried by that dipole.

For repumping on atom $j$,

$$
\begin{aligned}
\mathcal{L}_{\mathrm{repump},j}^\dagger[\hat{\sigma}_j^-]
&= w\left(\hat{\sigma}_j^-\hat{\sigma}_j^-\hat{\sigma}_j^+ - \frac{1}{2}\hat{\sigma}_j^-\hat{\sigma}_j^+\hat{\sigma}_j^- - \frac{1}{2}\hat{\sigma}_j^-\hat{\sigma}_j^-\hat{\sigma}_j^+\right) \\
&= -\frac{w}{2}\hat{\sigma}_j^-.
\end{aligned}
$$
Physically incoherent pumping also interrupts dipole phase coherence, while channels on atoms $m\neq j$ do not act directly.
For dephasing on atom $j$,

$$
\mathcal{L}_{\mathrm{inhom},j}^\dagger[\hat{\sigma}_j^-] = \frac{1}{2T_2}\left(\hat{\sigma}_j^z\hat{\sigma}_j^-\hat{\sigma}_j^z - \hat{\sigma}_j^-\right) = \frac{1}{2T_2}\left(-\hat{\sigma}_j^- - \hat{\sigma}_j^-\right) = -\frac{1}{T_2}\hat{\sigma}_j^-.
$$
Pure dephasing scrambles phase while leaving populations unchanged.
All dissipators acting on atoms $m \neq j$ give zero.


Combining everything gives

$$
\frac{d\langle \hat{\sigma}_j^- \rangle}{dt} = -\left(\frac{w+\gamma}{2} + \frac{1}{T_2} + i\omega_a\right)\langle \hat{\sigma}_j^- \rangle + i\frac{\Omega}{2}\langle \hat{a}\,\hat{\sigma}_j^z \rangle.
$$

The atomic dipole decays because spontaneous emission, incoherent repumping, and pure dephasing all destroy phase coherence. The source term is not proportional to $\langle \hat{a} \rangle$ alone, but to the mixed moment $\langle \hat{a}\,\hat{\sigma}_j^z \rangle$.

**Physical role**

This is the first sign that stimulated exchange depends on the local atomic population. A dipole can only be created if the atom has inversion available to convert into field coherence.

**What this teaches us**

This is the first clear sign that the moment hierarchy does not close at first order. The equation for a one-body atomic dipole already generates a two-body atom-field object.

**Why the hierarchy grows**

Because $\langle \hat{a}\,\hat{\sigma}_j^z \rangle$ appears, any first-order description is immediately insufficient. If we want a tractable theory, we must decide which second-order quantities carry the essential physics.

### 4.3 Equation for the inversion $\langle \hat{\sigma}_j^z \rangle$
Represents the inversion of atom j which tells you whtether the atoms are on average pumped into excited state or not.If we want to predict steady-state lasing, we must know how inversion is converted into emitted light
Choose

$$
\hat{O} = \hat{\sigma}_j^z.
$$

The free atomic and cavity energies commute with $\hat{\sigma}_j^z$, so only the interaction contributes to the Hamiltonian part:

$$
\left[\frac{\hbar\Omega}{2}\sum_{m=1}^{N}(\hat{a}^\dagger\hat{\sigma}_m^- + \hat{a}\hat{\sigma}_m^+),\hat{\sigma}_j^z\right] = \frac{\hbar\Omega}{2}\left([\hat{a}^\dagger\hat{\sigma}_j^-,\hat{\sigma}_j^z] + [\hat{a}\hat{\sigma}_j^+,\hat{\sigma}_j^z]\right).
$$

Using $[\hat{\sigma}_j^-,\hat{\sigma}_j^z] = 2\hat{\sigma}_j^-$ and $[\hat{\sigma}_j^+,\hat{\sigma}_j^z] = -2\hat{\sigma}_j^+$, we obtain

$$
[\hat{H},\hat{\sigma}_j^z] = \hbar\Omega\left(\hat{a}^\dagger\hat{\sigma}_j^- - \hat{a}\hat{\sigma}_j^+\right),
$$

and therefore

$$
\frac{i}{\hbar}\langle [\hat{H},\hat{\sigma}_j^z] \rangle = i\Omega\left(\langle \hat{a}^\dagger\hat{\sigma}_j^- \rangle - \langle \hat{a}\hat{\sigma}_j^+ \rangle\right).
$$

For the dissipators, cavity loss does not affect atomic inversion directly, and dephasing also vanishes because

$$
\begin{aligned}
\mathcal{L}_{\mathrm{cavity}}^\dagger[\hat{\sigma}_j^z]
&= \kappa\left(\hat{a}^\dagger \hat{\sigma}_j^z \hat{a} - \frac{1}{2}\hat{a}^\dagger\hat{a}\hat{\sigma}_j^z - \frac{1}{2}\hat{\sigma}_j^z\hat{a}^\dagger\hat{a}\right) \\
&= \kappa\left(\hat{\sigma}_j^z\hat{a}^\dagger\hat{a} - \frac{1}{2}\hat{\sigma}_j^z\hat{a}^\dagger\hat{a} - \frac{1}{2}\hat{\sigma}_j^z\hat{a}^\dagger\hat{a}\right)=0.
\end{aligned}
$$

Dephasing also vanishes because

$$
\mathcal{L}_{\mathrm{inhom},j}^\dagger[\hat{\sigma}_j^z] = \frac{1}{2T_2}\left(\hat{\sigma}_j^z\hat{\sigma}_j^z\hat{\sigma}_j^z - \hat{\sigma}_j^z\right) = 0.
$$
It destroys phase coherence but not populations.

Spontaneous emission on atom $j$ gives

$$
\begin{aligned}
\mathcal{L}_{\mathrm{spont},j}^\dagger[\hat{\sigma}_j^z]
&= \gamma\left(\hat{\sigma}_j^+\hat{\sigma}_j^z\hat{\sigma}_j^- - \frac{1}{2}\hat{\sigma}_j^+\hat{\sigma}_j^-\hat{\sigma}_j^z - \frac{1}{2}\hat{\sigma}_j^z\hat{\sigma}_j^+\hat{\sigma}_j^-\right) \\
&= \gamma\left(-\frac{1+\hat{\sigma}_j^z}{2} - \frac{1}{2}\frac{1+\hat{\sigma}_j^z}{2} - \frac{1}{2}\frac{1+\hat{\sigma}_j^z}{2}\right) \\
&= -\gamma(\hat{\sigma}_j^z + 1),
\end{aligned}
$$
Physically spontaneous decay pushes the inversion toward the ground state.

while repumping gives

$$
\begin{aligned}
\mathcal{L}_{\mathrm{repump},j}^\dagger[\hat{\sigma}_j^z]
&= w\left(\hat{\sigma}_j^-\hat{\sigma}_j^z\hat{\sigma}_j^+ - \frac{1}{2}\hat{\sigma}_j^-\hat{\sigma}_j^+\hat{\sigma}_j^z - \frac{1}{2}\hat{\sigma}_j^z\hat{\sigma}_j^-\hat{\sigma}_j^+\right) \\
&= w\left(\frac{1-\hat{\sigma}_j^z}{2} + \frac{1}{2}\frac{1-\hat{\sigma}_j^z}{2} + \frac{1}{2}\frac{1-\hat{\sigma}_j^z}{2}\right) \\
&= w(1 - \hat{\sigma}_j^z).
\end{aligned}
$$
The pump drives the atom back toward the excited state, while other atoms' channels do not enter directly.

Hence the full expectation-value equation is first

$$
\frac{d\langle \hat{\sigma}_j^z \rangle}{dt} = -\gamma\left(\langle \hat{\sigma}_j^z \rangle + 1\right) + w\left(1 - \langle \hat{\sigma}_j^z \rangle\right) + i\Omega\left(\langle \hat{a}^\dagger \hat{\sigma}_j^- \rangle - \langle \hat{a}\,\hat{\sigma}_j^+ \rangle\right).
$$

Collect the pump and decay terms,

$$
\frac{d\langle \hat{\sigma}_j^z \rangle}{dt} = -(w+\gamma)\langle \hat{\sigma}_j^z \rangle + (w-\gamma) + i\Omega\left(\langle \hat{a}^\dagger \hat{\sigma}_j^- \rangle - \langle \hat{a}\,\hat{\sigma}_j^+ \rangle\right),
$$

and then introduce

$$
d_0 = \frac{w-\gamma}{w+\gamma}
$$

to write the final form as

$$
\frac{d\langle \hat{\sigma}_j^z \rangle}{dt} = -(w+\gamma)\left(\langle \hat{\sigma}_j^z \rangle - d_0\right) + i\Omega\left(\langle \hat{a}^\dagger \hat{\sigma}_j^- \rangle - \langle \hat{a}\,\hat{\sigma}_j^+ \rangle\right),
$$

with

$$
d_0 = \frac{w-\gamma}{w+\gamma}.
$$

Spontaneous emission pushes the atom toward $\hat{\sigma}^z = -1$, repumping pushes it toward $\hat{\sigma}^z = +1$, and the cavity coupling transfers population into atom-field coherence.

**Physical role**

This equation measures gain. It tells us how inversion is replenished by the pump, depleted by free-space decay, and clamped by emission into the cavity.

**What this teaches us**

The inversion equation forces the mixed correlator $\langle \hat{a}^\dagger \hat{\sigma}_j^- \rangle$. That correlator is not introduced by hand; it is generated by the population dynamics themselves.


### 4.4 Equation for the cavity photon number $\langle \hat{a}^\dagger \hat{a} \rangle$
Represents the cavity photon number ie how much light in the cavity  and through 
$\kappa \langle \hat{a}^\dagger \hat{a} \rangle$ it determines output power.
Choose

$$
\hat{O} = \hat{a}^\dagger \hat{a}.
$$

The free Hamiltonian commutes with the photon number operator, so only the interaction contributes:

$$
\left[\frac{\hbar\Omega}{2}\sum_{m=1}^{N}(\hat{a}^\dagger\hat{\sigma}_m^- + \hat{a}\hat{\sigma}_m^+),\hat{a}^\dagger\hat{a}\right] = \frac{\hbar\Omega}{2}\sum_{m=1}^{N}\left([\hat{a}^\dagger\hat{\sigma}_m^-,\hat{a}^\dagger\hat{a}] + [\hat{a}\hat{\sigma}_m^+,\hat{a}^\dagger\hat{a}]\right).
$$

Using $[\hat{a}^\dagger,\hat{a}^\dagger\hat{a}] = -\hat{a}^\dagger$ and $[\hat{a},\hat{a}^\dagger\hat{a}] = \hat{a}$, together with the fact that atomic and cavity operators commute, we obtain

$$
[\hat{a}^\dagger\hat{\sigma}_m^-,\hat{a}^\dagger\hat{a}] = -\hat{a}^\dagger\hat{\sigma}_m^-,
\qquad
[\hat{a}\hat{\sigma}_m^+,\hat{a}^\dagger\hat{a}] = \hat{a}\hat{\sigma}_m^+.
$$

Therefore

$$
\frac{i}{\hbar}\langle [\hat{H},\hat{a}^\dagger\hat{a}] \rangle = \frac{\Omega}{2i}\sum_{m=1}^{N}\left(\langle \hat{a}^\dagger\hat{\sigma}_m^- \rangle - \langle \hat{a}\hat{\sigma}_m^+ \rangle\right).
$$

Since $\hat{a}$ commutes with $\hat{\sigma}_m^+$, the second term can be written as $\langle \hat{\sigma}_m^+\hat{a} \rangle$.

For the dissipators, only cavity loss acts directly:

$$
\begin{aligned}
\mathcal{L}_{\mathrm{cavity}}^\dagger[\hat{a}^\dagger\hat{a}]
&= \kappa\left(\hat{a}^\dagger (\hat{a}^\dagger\hat{a}) \hat{a} - \frac{1}{2}\hat{a}^\dagger\hat{a}\hat{a}^\dagger\hat{a} - \frac{1}{2}\hat{a}^\dagger\hat{a}\hat{a}^\dagger\hat{a}\right) \\
&= \kappa\left(\hat{a}^{\dagger 2}\hat{a}^2 - \hat{a}^\dagger\hat{a}\hat{a}^\dagger\hat{a}\right) \\
&= \kappa\left(\hat{a}^\dagger\hat{a}(\hat{a}^\dagger\hat{a}-1) - (\hat{a}^\dagger\hat{a})^2\right) \\
&= -\kappa\hat{a}^\dagger\hat{a}.
\end{aligned}
$$
Physically each leakage event removes a photon, so the number operator is directly damped.

The spontaneous-emission, repump, and dephasing dissipators vanish because they act only on the atomic Hilbert space:

$$
\begin{aligned}
\mathcal{L}_{\mathrm{spont},m}^\dagger[\hat{a}^\dagger\hat{a}] &= 0, \\
\mathcal{L}_{\mathrm{repump},m}^\dagger[\hat{a}^\dagger\hat{a}] &= 0, \\
\mathcal{L}_{\mathrm{inhom},m}^\dagger[\hat{a}^\dagger\hat{a}] &= 0,
\end{aligned}
$$

because $\hat{a}^\dagger\hat{a}$ commutes with every atomic collapse operator and with $\hat{\sigma}_m^z$. Pumping changes inversion, not the photon-counting operator itself.


Hence before symmetry reduction,

$$
\frac{d\langle \hat{a}^\dagger \hat{a} \rangle}{dt} = -\kappa\langle \hat{a}^\dagger \hat{a} \rangle + \frac{\Omega}{2i}\sum_{m=1}^{N}\left(\langle \hat{a}^\dagger \hat{\sigma}_m^- \rangle - \langle \hat{\sigma}_m^+ \hat{a} \rangle\right).
$$

If we now impose permutation symmetry, every atom contributes the same representative atom-field coherence, so

$$
\sum_{m=1}^{N}\langle \hat{a}^\dagger \hat{\sigma}_m^- \rangle = N\langle \hat{a}^\dagger \hat{\sigma}_1^- \rangle,
\qquad
\sum_{m=1}^{N}\langle \hat{\sigma}_m^+ \hat{a} \rangle = N\langle \hat{\sigma}_1^+ \hat{a} \rangle.
$$

Thus the symmetry-reduced form is

$$
\frac{d}{dt}\langle \hat{a}^\dagger \hat{a} \rangle = -\kappa \langle \hat{a}^\dagger \hat{a} \rangle + \frac{N\Omega}{2i}\left(\langle \hat{a}^\dagger \hat{\sigma}_1^- \rangle - \langle \hat{\sigma}_1^+ \hat{a} \rangle\right).
$$

The only direct damping comes from cavity loss. All atomic dissipators act only indirectly by changing the atom-field correlations that feed the cavity mode.

**Physical role**

This is the equation for the observable that later becomes output power. It says that photons accumulate only through atom-field coherence and are lost through the mirrors at rate $\kappa$.

**What this teaches us**

The photon number is not an independent lasing order parameter in this bad-cavity problem. It is driven by the same mixed correlator that appears in the inversion equation.



### 4.5 Equation for the atom-field coherence $\langle \hat{a}^\dagger \hat{\sigma}_j^- \rangle$

This is the key equation because it shows, in one place, why the reduced theory must include both photon number and interatomic coherence. This tells you whether the cavity field and an atom’s dipole are phase correlated.
For $\hat{O} = \hat{a}^\dagger \hat{\sigma}_j^-$,

$$
\hat{O} = \hat{a}^\dagger \hat{\sigma}_j^-.
$$

Split the Hamiltonian into free and interaction parts. The free contribution is

$$
\left[\frac{\hbar\omega_a}{2}\sum_{m=1}^{N}\hat{\sigma}_m^z + \hbar\omega_c\hat{a}^\dagger\hat{a},\hat{a}^\dagger\hat{\sigma}_j^-\right].
$$

Only atom $j$ contributes in the atomic sum, and using $[\hat{\sigma}_j^z,\hat{\sigma}_j^-] = -2\hat{\sigma}_j^-$ together with $[\hat{a}^\dagger\hat{a},\hat{a}^\dagger] = \hat{a}^\dagger$, we get

$$
\left[\frac{\hbar\omega_a}{2}\sum_{m=1}^{N}\hat{\sigma}_m^z,\hat{a}^\dagger\hat{\sigma}_j^-\right] = -\hbar\omega_a\hat{a}^\dagger\hat{\sigma}_j^-,
$$

$$
\left[\hbar\omega_c\hat{a}^\dagger\hat{a},\hat{a}^\dagger\hat{\sigma}_j^-\right] = \hbar\omega_c\hat{a}^\dagger\hat{\sigma}_j^-.
$$

Therefore the free evolution contributes

$$
\frac{i}{\hbar}\left\langle \left[\frac{\hbar\omega_a}{2}\sum_{m=1}^{N}\hat{\sigma}_m^z + \hbar\omega_c\hat{a}^\dagger\hat{a},\hat{a}^\dagger\hat{\sigma}_j^-\right] \right\rangle = i(\omega_c - \omega_a)\langle \hat{a}^\dagger\hat{\sigma}_j^- \rangle = i\delta\langle \hat{a}^\dagger\hat{\sigma}_j^- \rangle.
$$

Now turn to the interaction. Terms of the form $\hat{a}^\dagger\hat{\sigma}_m^-$ commute with $\hat{a}^\dagger\hat{\sigma}_j^-$. For the $m=j$ term,

$$
\begin{aligned}
[\hat{a}\hat{\sigma}_j^+,\hat{a}^\dagger\hat{\sigma}_j^-] &= \hat{a}\hat{a}^\dagger\hat{\sigma}_j^+\hat{\sigma}_j^- - \hat{a}^\dagger\hat{a}\hat{\sigma}_j^-\hat{\sigma}_j^+ \\
&= (\hat{a}^\dagger\hat{a} + 1)\hat{\sigma}_j^+\hat{\sigma}_j^- - \hat{a}^\dagger\hat{a}\hat{\sigma}_j^-\hat{\sigma}_j^+ \\
&= \hat{a}^\dagger\hat{a}(\hat{\sigma}_j^+\hat{\sigma}_j^- - \hat{\sigma}_j^-\hat{\sigma}_j^+) + \hat{\sigma}_j^+\hat{\sigma}_j^- \\
&= \hat{a}^\dagger\hat{a}\,\hat{\sigma}_j^z + \frac{1 + \hat{\sigma}_j^z}{2}.
\end{aligned}
$$

This is the origin of both the photon-assisted term and the self term proportional to the atomic inversion. For $m \neq j$,

$$
[\hat{a}\hat{\sigma}_m^+,\hat{a}^\dagger\hat{\sigma}_j^-] = \hat{a}\hat{a}^\dagger\hat{\sigma}_m^+\hat{\sigma}_j^- - \hat{a}^\dagger\hat{a}\hat{\sigma}_j^-\hat{\sigma}_m^+ = \hat{\sigma}_m^+\hat{\sigma}_j^-.
$$

So the interaction contribution is

$$
\frac{i}{\hbar}\langle [\hat{H}_{\mathrm{int}},\hat{a}^\dagger\hat{\sigma}_j^-] \rangle = \frac{i\Omega}{2}\left(\langle \hat{a}^\dagger\hat{a}\,\hat{\sigma}_j^z \rangle + \frac{\langle \hat{\sigma}_j^z \rangle + 1}{2} + \sum_{m \neq j}\langle \hat{\sigma}_m^+\hat{\sigma}_j^- \rangle\right).
$$

For the dissipators, only the cavity channel and the channels acting on atom $j$ contribute. They give

$$
\begin{aligned}
\mathcal{L}_{\mathrm{cavity}}^\dagger[\hat{a}^\dagger\hat{\sigma}_j^-]
&= \kappa\left(\hat{a}^\dagger (\hat{a}^\dagger\hat{\sigma}_j^-) \hat{a} - \frac{1}{2}\hat{a}^\dagger\hat{a}\hat{a}^\dagger\hat{\sigma}_j^- - \frac{1}{2}\hat{a}^\dagger\hat{\sigma}_j^-\hat{a}^\dagger\hat{a}\right) \\
&= \kappa\left(\hat{a}^{\dagger 2}\hat{a}\hat{\sigma}_j^- - \frac{1}{2}\hat{a}^\dagger(\hat{a}^\dagger\hat{a}+1)\hat{\sigma}_j^- - \frac{1}{2}\hat{a}^{\dagger 2}\hat{a}\hat{\sigma}_j^-\right) \\
&= -\frac{\kappa}{2}\hat{a}^\dagger\hat{\sigma}_j^-.
\end{aligned}
$$
Physically leakage damps the field half of the atom-field coherence.

$$
\begin{aligned}
\mathcal{L}_{\mathrm{spont},j}^\dagger[\hat{a}^\dagger\hat{\sigma}_j^-]
&= \gamma\left(\hat{\sigma}_j^+\hat{a}^\dagger\hat{\sigma}_j^-\hat{\sigma}_j^- - \frac{1}{2}\hat{\sigma}_j^+\hat{\sigma}_j^-\hat{a}^\dagger\hat{\sigma}_j^- - \frac{1}{2}\hat{a}^\dagger\hat{\sigma}_j^-\hat{\sigma}_j^+\hat{\sigma}_j^-\right) \\
&= -\frac{\gamma}{2}\hat{a}^\dagger\hat{\sigma}_j^-,
\end{aligned}
\qquad
\begin{aligned}
\mathcal{L}_{\mathrm{repump},j}^\dagger[\hat{a}^\dagger\hat{\sigma}_j^-]
&= w\left(\hat{\sigma}_j^-\hat{a}^\dagger\hat{\sigma}_j^-\hat{\sigma}_j^+ - \frac{1}{2}\hat{\sigma}_j^-\hat{\sigma}_j^+\hat{a}^\dagger\hat{\sigma}_j^- - \frac{1}{2}\hat{a}^\dagger\hat{\sigma}_j^-\hat{\sigma}_j^-\hat{\sigma}_j^+\right) \\
&= -\frac{w}{2}\hat{a}^\dagger\hat{\sigma}_j^-.
\end{aligned}
$$
Spontaneous decay destroys the dipole half of the same coherence.

Incoherent repumping on the same atom $j$ is therefore not zero. It also washes out the coherence, because the pump randomizes the phase of the very dipole operator appearing in $\hat a^\dagger \hat\sigma_j^-$. What does vanish are the repump channels on other atoms $m \neq j$.

For $m \neq j$,

$$
\begin{aligned}
\mathcal{L}_{\mathrm{repump},m}^\dagger[\hat{a}^\dagger\hat{\sigma}_j^-]
&= w\left(\hat{\sigma}_m^-\hat{a}^\dagger\hat{\sigma}_j^-\hat{\sigma}_m^+ - \frac{1}{2}\hat{\sigma}_m^-\hat{\sigma}_m^+\hat{a}^\dagger\hat{\sigma}_j^- - \frac{1}{2}\hat{a}^\dagger\hat{\sigma}_j^-\hat{\sigma}_m^-\hat{\sigma}_m^+\right) \\
&= w\left(\hat{a}^\dagger\hat{\sigma}_j^-\hat{\sigma}_m^-\hat{\sigma}_m^+ - \frac{1}{2}\hat{a}^\dagger\hat{\sigma}_j^-\hat{\sigma}_m^-\hat{\sigma}_m^+ - \frac{1}{2}\hat{a}^\dagger\hat{\sigma}_j^-\hat{\sigma}_m^-\hat{\sigma}_m^+\right) \\
&= 0.
\end{aligned}
$$

This cancellation happens because atom $m$ and atom $j$ live in different tensor factors of the Hilbert space. So $\hat\sigma_m^\pm$ commute with both $\hat a^\dagger$ and $\hat\sigma_j^-$, and once they are moved through, the three Lindblad pieces are identical up to the coefficients $1$, $-1/2$, and $-1/2$. Their sum is exactly zero.

So in this equation the repump contribution is local: the repump channel on atom $j$ gives the decay $-w\hat a^\dagger\hat\sigma_j^- /2$, while repump channels on atoms $m\neq j$ vanish.

$$
\begin{aligned}
\mathcal{L}_{\mathrm{inhom},j}^\dagger[\hat{a}^\dagger\hat{\sigma}_j^-]
&= \frac{1}{2T_2}\left(\hat{\sigma}_j^z\hat{a}^\dagger\hat{\sigma}_j^-\hat{\sigma}_j^z - \hat{a}^\dagger\hat{\sigma}_j^-\right) \\
&= \frac{1}{2T_2}\left(\hat{a}^\dagger\hat{\sigma}_j^z\hat{\sigma}_j^-\hat{\sigma}_j^z - \hat{a}^\dagger\hat{\sigma}_j^-\right) \\
&= \frac{1}{2T_2}\left(-\hat{a}^\dagger\hat{\sigma}_j^- - \hat{a}^\dagger\hat{\sigma}_j^-\right) \\
&= -\frac{1}{T_2}\hat{a}^\dagger\hat{\sigma}_j^-.
\end{aligned}
$$
dephasing scrambles the atomic phase while leaving populations intact.
All dissipators acting on atoms $m \neq j$ vanish.


The total damping factor is therefore

$$
\frac{\kappa}{2} + \frac{\gamma + w}{2} + \frac{1}{T_2} - i\delta.
$$

Combining the free, interaction, and dissipative pieces gives

$$
\frac{d\langle \hat{a}^\dagger \hat{\sigma}_j^- \rangle}{dt} = -\left(\frac{w+\gamma}{2} + \frac{1}{T_2} + \frac{\kappa}{2} - i\delta\right)\langle \hat{a}^\dagger \hat{\sigma}_j^- \rangle + \frac{i\Omega}{2}\left(\langle \hat{a}^\dagger \hat{a}\,\hat{\sigma}_j^z \rangle + \frac{\langle \hat{\sigma}_j^z \rangle + 1}{2} + \sum_{m \neq j}\langle \hat{\sigma}_m^+ \hat{\sigma}_j^- \rangle\right).
$$

The derivation comes from the commutators

$$
[\hat{a}\,\hat{\sigma}_j^+, \hat{a}^\dagger \hat{\sigma}_j^-] = \hat{a}^\dagger \hat{a}\,\hat{\sigma}_j^z + \hat{\sigma}_j^+\hat{\sigma}_j^- = \hat{a}^\dagger \hat{a}\,\hat{\sigma}_j^z + \frac{1 + \hat{\sigma}_j^z}{2},
$$

$$
[\hat{a}\,\hat{\sigma}_m^+, \hat{a}^\dagger \hat{\sigma}_j^-] = \hat{\sigma}_m^+\hat{\sigma}_j^-, \qquad m \neq j,
$$

while the dissipators contribute the total damping rate $\tfrac{w+\gamma}{2} + \tfrac{1}{T_2} + \tfrac{\kappa}{2}$.

**Physical role**

This quantity measures whether an atom emits into the cavity with a definite phase relation to the field. It is the microscopic signature of stimulated emission in this model.

**What this teaches us**

At this stage the hierarchy forces us beyond single-particle observables into genuinely collective quantities. The atom-field coherence equation naturally generates both the photon-assisted population term $\langle \hat{a}^\dagger \hat{a}\,\hat{\sigma}_j^z \rangle$ and the interatomic coherence $\langle \hat{\sigma}_m^+ \hat{\sigma}_j^- \rangle$.



### 4.6 Equation for the interatomic coherence $\langle \hat{\sigma}_i^+ \hat{\sigma}_j^- \rangle$
This is the spin-spin or atom-atom coherence.Without $\langle \hat{\sigma}_i^+ \hat{\sigma}_j^- \rangle$ there is no way to represent collective phase locking, no way to distinguish independent emission from superradiant emission, and no way to recover the later $N^2$ power scaling.

For continuity, it is useful to make explicit why the next object is the pair coherence. Choose distinct atoms $i \neq j$ and set

$$
\hat{O} = \hat{\sigma}_i^+\hat{\sigma}_j^-.
$$

The free cavity Hamiltonian commutes with this operator, and the free atomic term cancels between the raising operator on atom $i$ and the lowering operator on atom $j$:

$$
\left[\frac{\hbar\omega_a}{2}\sum_{m=1}^{N}\hat{\sigma}_m^z,\hat{\sigma}_i^+\hat{\sigma}_j^-\right] = \frac{\hbar\omega_a}{2}\left([\hat{\sigma}_i^z,\hat{\sigma}_i^+]\hat{\sigma}_j^- + \hat{\sigma}_i^+[\hat{\sigma}_j^z,\hat{\sigma}_j^-]\right) = 0.
$$

In the interaction part, only two terms survive:

$$
[\hat{a}^\dagger\hat{\sigma}_i^-,\hat{\sigma}_i^+\hat{\sigma}_j^-] = \hat{a}^\dagger\left(\hat{\sigma}_i^-\hat{\sigma}_i^+ - \hat{\sigma}_i^+\hat{\sigma}_i^-\right)\hat{\sigma}_j^- = -\hat{a}^\dagger\hat{\sigma}_i^z\hat{\sigma}_j^-,
$$

$$
[\hat{a}\hat{\sigma}_j^+,\hat{\sigma}_i^+\hat{\sigma}_j^-] = \hat{\sigma}_i^+\hat{a}\left(\hat{\sigma}_j^+\hat{\sigma}_j^- - \hat{\sigma}_j^-\hat{\sigma}_j^+\right) = \hat{\sigma}_i^+\hat{a}\hat{\sigma}_j^z.
$$

Thus

$$
\frac{i}{\hbar}\langle [\hat{H},\hat{\sigma}_i^+\hat{\sigma}_j^-] \rangle = \frac{\Omega}{2i}\left(\langle \hat{a}^\dagger\hat{\sigma}_i^z\hat{\sigma}_j^- \rangle - \langle \hat{\sigma}_i^+\hat{a}\hat{\sigma}_j^z \rangle\right).
$$
For the dissipators, cavity loss does not act directly:

$$
\begin{aligned}
\mathcal{L}_{\mathrm{cavity}}^\dagger[\hat{\sigma}_i^+\hat{\sigma}_j^-]
&= \kappa\left(\hat{a}^\dagger \hat{\sigma}_i^+\hat{\sigma}_j^- \hat{a} - \frac{1}{2}\hat{a}^\dagger\hat{a}\hat{\sigma}_i^+\hat{\sigma}_j^- - \frac{1}{2}\hat{\sigma}_i^+\hat{\sigma}_j^-\hat{a}^\dagger\hat{a}\right) \\
&= 0.
\end{aligned}
$$

Spontaneous emission contributes one factor $-\gamma/2$ from atom $i$ and one from atom $j$:

$$
\begin{aligned}
\mathcal{L}_{\mathrm{spont},i}^\dagger[\hat{\sigma}_i^+\hat{\sigma}_j^-]
&= \gamma\left(\hat{\sigma}_i^+\hat{\sigma}_i^+\hat{\sigma}_j^-\hat{\sigma}_i^- - \frac{1}{2}\hat{\sigma}_i^+\hat{\sigma}_i^-\hat{\sigma}_i^+\hat{\sigma}_j^- - \frac{1}{2}\hat{\sigma}_i^+\hat{\sigma}_j^-\hat{\sigma}_i^+\hat{\sigma}_i^-\right) \\
&= -\frac{\gamma}{2}\hat{\sigma}_i^+\hat{\sigma}_j^-,
\end{aligned}
$$

$$
\begin{aligned}
\mathcal{L}_{\mathrm{spont},j}^\dagger[\hat{\sigma}_i^+\hat{\sigma}_j^-]
&= \gamma\left(\hat{\sigma}_j^+\hat{\sigma}_i^+\hat{\sigma}_j^-\hat{\sigma}_j^- - \frac{1}{2}\hat{\sigma}_j^+\hat{\sigma}_j^-\hat{\sigma}_i^+\hat{\sigma}_j^- - \frac{1}{2}\hat{\sigma}_i^+\hat{\sigma}_j^-\hat{\sigma}_j^+\hat{\sigma}_j^-\right) \\
&= -\frac{\gamma}{2}\hat{\sigma}_i^+\hat{\sigma}_j^-.
\end{aligned}
$$

So spontaneous emission from either atom destroys their relative phase coherence.

Repumping contributes one factor $-w/2$ from each atom:

$$
\begin{aligned}
\mathcal{L}_{\mathrm{repump},i}^\dagger[\hat{\sigma}_i^+\hat{\sigma}_j^-]
&= w\left(\hat{\sigma}_i^-\hat{\sigma}_i^+\hat{\sigma}_j^-\hat{\sigma}_i^+ - \frac{1}{2}\hat{\sigma}_i^-\hat{\sigma}_i^+\hat{\sigma}_i^+\hat{\sigma}_j^- - \frac{1}{2}\hat{\sigma}_i^+\hat{\sigma}_j^-\hat{\sigma}_i^-\hat{\sigma}_i^+\right) \\
&= -\frac{w}{2}\hat{\sigma}_i^+\hat{\sigma}_j^-,
\end{aligned}
$$

$$
\begin{aligned}
\mathcal{L}_{\mathrm{repump},j}^\dagger[\hat{\sigma}_i^+\hat{\sigma}_j^-]
&= w\left(\hat{\sigma}_j^-\hat{\sigma}_i^+\hat{\sigma}_j^-\hat{\sigma}_j^+ - \frac{1}{2}\hat{\sigma}_j^-\hat{\sigma}_j^+\hat{\sigma}_i^+\hat{\sigma}_j^- - \frac{1}{2}\hat{\sigma}_i^+\hat{\sigma}_j^-\hat{\sigma}_j^-\hat{\sigma}_j^+\right) \\
&= -\frac{w}{2}\hat{\sigma}_i^+\hat{\sigma}_j^-.
\end{aligned}
$$

So incoherent repumping on either atom also erases phase locking, while atoms $m\neq i,j$ do not enter directly.

Dephasing contributes one factor $-1/T_2$ from each atom:

$$
\mathcal{L}_{\mathrm{inhom},i}^\dagger[\hat{\sigma}_i^+\hat{\sigma}_j^-] = \frac{1}{2T_2}\left(\hat{\sigma}_i^z\hat{\sigma}_i^+\hat{\sigma}_j^-\hat{\sigma}_i^z - \hat{\sigma}_i^+\hat{\sigma}_j^-\right) = -\frac{1}{T_2}\hat{\sigma}_i^+\hat{\sigma}_j^-,
$$

$$
\mathcal{L}_{\mathrm{inhom},j}^\dagger[\hat{\sigma}_i^+\hat{\sigma}_j^-] = \frac{1}{2T_2}\left(\hat{\sigma}_j^z\hat{\sigma}_i^+\hat{\sigma}_j^-\hat{\sigma}_j^z - \hat{\sigma}_i^+\hat{\sigma}_j^-\right) = -\frac{1}{T_2}\hat{\sigma}_i^+\hat{\sigma}_j^-.
$$

Here dephasing of either atom scrambles the shared phase while leaving populations untouched.




Altogether, the dissipative contribution is

$$
\left(\mathcal{L}_{\mathrm{cavity}}^\dagger + \mathcal{L}_{\mathrm{spont},i}^\dagger + \mathcal{L}_{\mathrm{spont},j}^\dagger + \mathcal{L}_{\mathrm{repump},i}^\dagger + \mathcal{L}_{\mathrm{repump},j}^\dagger + \mathcal{L}_{\mathrm{inhom},i}^\dagger + \mathcal{L}_{\mathrm{inhom},j}^\dagger\right)[\hat{\sigma}_i^+\hat{\sigma}_j^-] = -\left(w + \gamma + \frac{2}{T_2}\right)\hat{\sigma}_i^+\hat{\sigma}_j^-.
$$

Therefore

$$
\frac{d\langle \hat{\sigma}_i^+ \hat{\sigma}_j^- \rangle}{dt} = -\left(w + \gamma + \frac{2}{T_2}\right)\langle \hat{\sigma}_i^+ \hat{\sigma}_j^- \rangle + \frac{\Omega}{2i}\left(\langle \hat{a}^\dagger \hat{\sigma}_i^z \hat{\sigma}_j^- \rangle - \langle \hat{\sigma}_i^+ \hat{a}\,\hat{\sigma}_j^z \rangle\right).
$$

This follows because the free atomic phases cancel between the raising operator on atom $i$ and the lowering operator on atom $j$, while the interaction term couples the pair coherence back to cavity-assisted three-body moments.

**Physical role**

This is the quantity that measures phase locking between distinct atoms. It is the order parameter for collective emission in the bad-cavity regime.

**What this teaches us**

Interatomic coherence is not optional. It is generated naturally once the atom-field coherence is evolved. This is exactly why the paper keeps $\langle \hat{\sigma}_1^+ \hat{\sigma}_2^- \rangle$ as a central variable.



### 4.7 Why the paper sets $\langle \hat{a} \rangle = \langle \hat{\sigma}_j^- \rangle = 0$ in the cumulant treatment

The first-order equations carry one unit of the global optical phase charge. The Hamiltonian and all Liouvillian terms are invariant under the $U(1)$ transformation

$$
\hat{a} \mapsto e^{i\phi}\hat{a},
\qquad
\hat{\sigma}_j^- \mapsto e^{i\phi}\hat{\sigma}_j^-,
\qquad
\hat{\sigma}_j^+ \mapsto e^{-i\phi}\hat{\sigma}_j^+,
\qquad
\hat{\sigma}_j^z \mapsto \hat{\sigma}_j^z.
$$

To write that symmetry more explicitly, define the unitary phase-rotation operator

$$
\hat{U}(\phi) = \exp\!\left[i\phi\left(\hat{a}^\dagger \hat{a} + \sum_{m=1}^{N}\hat{\sigma}_m^+\hat{\sigma}_m^-\right)\right].
$$

This operator generates a common optical phase rotation of the cavity field and all lowering operators. It is the concrete implementation of the $U(1)$ symmetry written above.

In the standard active form, its action on the charged operators( using Hadamard's Lemma) is

$$
\hat{U}(\phi)\,\hat{a}\,\hat{U}^\dagger(\phi) = e^{-i\phi}\hat{a},
\qquad
\hat{U}(\phi)\,\hat{\sigma}_j^-\,\hat{U}^\dagger(\phi) = e^{-i\phi}\hat{\sigma}_j^-,
$$

$$
\hat{U}(\phi)\,\hat{a}^\dagger\,\hat{U}^\dagger(\phi) = e^{i\phi}\hat{a}^\dagger,
\qquad
\hat{U}(\phi)\,\hat{\sigma}_j^+\,\hat{U}^\dagger(\phi) = e^{i\phi}\hat{\sigma}_j^+.
$$


So your sign depends on which adjoint-action convention is being used. The proof below uses the second form, $\hat U^\dagger \hat O \hat U$, because that is what appears after inserting the symmetry of $\hat\rho$ into the trace.

These relations just restate that $\hat a$ and $\hat\sigma_j^-$ carry one unit of positive phase charge, while $\hat a^\dagger$ and $\hat\sigma_j^+$ carry one unit of negative phase charge.

If the initial state is phase symmetric, as for an incoherently pumped ensemble with no coherent seed, the evolution remains in that symmetry sector. The paper keeps that symmetric sector and therefore sets

$$
\hat{\rho} = \hat{U}(\phi)\,\hat{\rho}\,\hat{U}^\dagger(\phi)
\qquad
	ext{for all } \phi.
$$

This means the density operator is unchanged by a global phase rotation. Once that is true, every expectation value carrying nonzero phase charge must vanish.

For the cavity amplitude,

$$
\langle \hat{a} \rangle = \mathrm{Tr}(\hat{a}\hat{\rho}) = \mathrm{Tr}(\hat{a}\hat{U}\hat{\rho}\hat{U}^\dagger) = \mathrm{Tr}(\hat{U}^\dagger \hat{a} \hat{U}\,\hat{\rho}) = e^{i\phi}\,\mathrm{Tr}(\hat{a}\hat{\rho}) = e^{i\phi}\langle \hat{a} \rangle.
$$

The second equality uses phase symmetry of the state, and the third uses cyclicity of the trace. Because this must hold for every $\phi$, the only possible value is $\langle \hat a \rangle = 0$.

Exactly the same argument gives

$$
\langle \hat{\sigma}_j^- \rangle = \mathrm{Tr}(\hat{\sigma}_j^-\hat{\rho}) = \mathrm{Tr}(\hat{U}^\dagger \hat{\sigma}_j^- \hat{U}\,\hat{\rho}) = e^{i\phi}\langle \hat{\sigma}_j^- \rangle,
$$

$$
\langle \hat{a}^\dagger \rangle = e^{-i\phi}\langle \hat{a}^\dagger \rangle,
\qquad
\langle \hat{\sigma}_j^+ \rangle = e^{-i\phi}\langle \hat{\sigma}_j^+ \rangle.
$$

So all charged one-point functions must vanish in the symmetric sector.

$$
\langle \hat{a} \rangle = \langle \hat{a}^\dagger \rangle = \langle \hat{\sigma}_j^- \rangle = \langle \hat{\sigma}_j^+ \rangle = 0.
$$

**Physical role**

This is a statement about symmetry, not about the absence of radiation. It says that the theory does not choose a definite macroscopic optical phase.

**What this teaches us**

Vanishing first-order coherences do not mean there is no light and no coherence. They only mean that the phase-symmetric density operator has no nonzero one-point function. The physically relevant observables are phase-neutral second-order quantities such as $\langle \hat{a}^\dagger \hat{a} \rangle$, $\langle \hat{a}^\dagger \hat{\sigma}_j^- \rangle$, and $\langle \hat{\sigma}_i^+ \hat{\sigma}_j^- \rangle$.

**Why this matters for the reduction**

Once the charged first moments are set to zero, the second-order cumulants retained by the paper coincide with the corresponding raw moments. This is what makes the later cumulant closure especially simple.


## 5. Transition from the full hierarchy to the paper's reduced equations

### 5.1 Permutation symmetry

Because all atoms couple identically and in phase to the cavity, and all atoms experience the same single-particle rates, the dynamics is invariant under permutation of atomic labels. In the permutation-symmetric sector,

$$
\langle \hat{\sigma}_j^z \rangle_c = \langle \hat{\sigma}_1^z \rangle_c \equiv s_z,
\qquad
\langle \hat{a}^\dagger \hat{\sigma}_j^- \rangle_c = \langle \hat{a}^\dagger \hat{\sigma}_1^- \rangle_c \equiv a_\sigma,
$$

$$
\langle \hat{\sigma}_i^+ \hat{\sigma}_j^- \rangle_c = \langle \hat{\sigma}_1^+ \hat{\sigma}_2^- \rangle_c \equiv s_s \quad (i \neq j),
\qquad
\langle \hat{a}^\dagger \hat{a} \rangle_c \equiv n_{\mathrm{ph}}.
$$

The useful reductions are

$$
\sum_{m \neq 1}\langle \hat{\sigma}_m^+ \hat{\sigma}_1^- \rangle = (N-1)\langle \hat{\sigma}_1^+ \hat{\sigma}_2^- \rangle_c,
$$

$$
\sum_{m=1}^{N}\langle \hat{a}^\dagger \hat{\sigma}_m^- \rangle = N\langle \hat{a}^\dagger \hat{\sigma}_1^- \rangle_c.
$$

**Physical role**

Permutation symmetry converts a huge many-body hierarchy into a small set of representative observables.

**What this teaches us**

The paper is not claiming that only four observables exist. It is using exchange symmetry to show that only four independent second-order observables survive once one focuses on the symmetric sector relevant to the experiment.

### 5.2 Cumulants and the second-order closure

For two operators,

$$
\langle XY \rangle = \langle XY \rangle_c + \langle X \rangle_c\langle Y \rangle_c,
$$

and for three operators,

$$
\begin{aligned}
\langle XYZ \rangle = {} & \langle XYZ \rangle_c + \langle XY \rangle_c\langle Z \rangle_c + \langle XZ \rangle_c\langle Y \rangle_c \\
& + \langle YZ \rangle_c\langle X \rangle_c + \langle X \rangle_c\langle Y \rangle_c\langle Z \rangle_c.
\end{aligned}
$$

Because the charged first moments vanish, the retained second-order quantities satisfy

$$
\langle \hat{\sigma}_1^z \rangle = \langle \hat{\sigma}_1^z \rangle_c,
\qquad
\langle \hat{a}^\dagger \hat{\sigma}_1^- \rangle = \langle \hat{a}^\dagger \hat{\sigma}_1^- \rangle_c,
$$

$$
\langle \hat{\sigma}_1^+ \hat{\sigma}_2^- \rangle = \langle \hat{\sigma}_1^+ \hat{\sigma}_2^- \rangle_c,
\qquad
\langle \hat{a}^\dagger \hat{a} \rangle = \langle \hat{a}^\dagger \hat{a} \rangle_c.
$$

The only third-order decompositions needed immediately are

$$
\langle \hat{a}^\dagger \hat{a}\,\hat{\sigma}_1^z \rangle = \langle \hat{a}^\dagger \hat{a}\,\hat{\sigma}_1^z \rangle_c + \langle \hat{a}^\dagger \hat{a} \rangle_c\langle \hat{\sigma}_1^z \rangle_c,
$$

$$
\langle \hat{a}^\dagger \hat{\sigma}_1^z \hat{\sigma}_2^- \rangle = \langle \hat{a}^\dagger \hat{\sigma}_1^z \hat{\sigma}_2^- \rangle_c + \langle \hat{\sigma}_1^z \rangle_c\langle \hat{a}^\dagger \hat{\sigma}_2^- \rangle_c,
$$

$$
\langle \hat{\sigma}_1^+ \hat{a}\,\hat{\sigma}_2^z \rangle = \langle \hat{\sigma}_1^+ \hat{a}\,\hat{\sigma}_2^z \rangle_c + \langle \hat{\sigma}_2^z \rangle_c\langle \hat{\sigma}_1^+ \hat{a} \rangle_c.
$$

The second-order cumulant truncation is then

$$
\langle \hat{a}^\dagger \hat{a}\,\hat{\sigma}_1^z \rangle_c \approx 0,
\qquad
\langle \hat{a}^\dagger \hat{\sigma}_1^z \hat{\sigma}_2^- \rangle_c \approx 0,
\qquad
\langle \hat{\sigma}_1^+ \hat{a}\,\hat{\sigma}_2^z \rangle_c \approx 0.
$$


This is the step that replaces the exact infinite hierarchy by a closed second-order description.

**What this teaches us**

The neglected quantities are not arbitrary terms dropped for convenience. They are the connected three-body fluctuations left over after keeping the physically essential one- and two-body correlations. The paper’s approximation is that those genuine three-body connected pieces are subleading compared with the disconnected products of the retained second-order quantities.

### 5.3 The paper's closed equations, Eqs. (2)-(5)

After phase symmetry, permutation symmetry, and second-order truncation, the exact pre-symmetry hierarchy reduces to the paper’s working equations.

For the inversion,

$$
\frac{d\langle \hat{\sigma}_1^z \rangle_c}{dt} = -(w+\gamma)\left(\langle \hat{\sigma}_1^z \rangle_c - d_0\right) + i\Omega\left(\langle \hat{a}^\dagger \hat{\sigma}_1^- \rangle_c - \langle \hat{a}\,\hat{\sigma}_1^+ \rangle_c\right).
$$

This is Eq. (2). It is exact once one works in the symmetric sector; no third-order truncation is needed.

For the atom-field coherence,

$$
\frac{d\langle \hat{a}^\dagger \hat{\sigma}_1^- \rangle_c}{dt} = -\left(\frac{w+\gamma}{2} + \frac{1}{T_2} + \frac{\kappa}{2} - i\delta\right)\langle \hat{a}^\dagger \hat{\sigma}_1^- \rangle_c
$$

$$
 \frac{i\Omega}{2}\left[\langle \hat{a}^\dagger \hat{a}\,\hat{\sigma}_1^z \rangle_c + \langle \hat{a}^\dagger \hat{a} \rangle_c\langle \hat{\sigma}_1^z \rangle_c + \frac{\langle \hat{\sigma}_1^z \rangle_c + 1}{2} + (N-1)\langle \hat{\sigma}_1^+ \hat{\sigma}_2^- \rangle_c\right].
$$

This is the paper’s displayed Eq. (3), with the connected third-order term still visible before it is neglected in the closure.

For the interatomic coherence,

$$
\frac{d\langle \hat{\sigma}_1^+ \hat{\sigma}_2^- \rangle_c}{dt} = -\left(w + \gamma + \frac{2}{T_2}\right)\langle \hat{\sigma}_1^+ \hat{\sigma}_2^- \rangle_c + \frac{\Omega\langle \hat{\sigma}_1^z \rangle_c}{2i}\left(\langle \hat{a}^\dagger \hat{\sigma}_1^- \rangle_c - \langle \hat{\sigma}_1^+ \hat{a} \rangle_c\right).
$$

This is Eq. (4) after the corresponding connected third-order terms have been dropped.

For the photon number,

$$
\frac{d\langle \hat{a}^\dagger \hat{a} \rangle_c}{dt} = -\kappa\langle \hat{a}^\dagger \hat{a} \rangle_c + \frac{N\Omega}{2i}\left(\langle \hat{a}^\dagger \hat{\sigma}_1^- \rangle_c - \langle \hat{\sigma}_1^+ \hat{a} \rangle_c\right).
$$

This is Eq. (5). Like Eq. (2), it does not require third-order closure once symmetry reduction is made.

**Physical role**

These four equations track inversion, atom-field coherence, interatomic phase locking, and photon number.

**What this teaches us**

The variables in Eqs. (2)-(5) are not chosen arbitrarily. They are the smallest symmetry-reduced set dynamically forced by the hierarchy once one decides to keep the physically relevant second-order sector and discard only selected connected third-order cumulants.


## 6. Derivation sketch for Eq. (6)

Now set $\delta = 0$ and look for steady states. The purpose is to show how the reduced equations lead to the central algebraic condition for collective emission.

### 6.1 Adiabatic elimination from Eq. (3)

In the bad-cavity regime the paper keeps only the dominant cavity decay in Eq. (3) and keeps the collective source term proportional to $(N-1)s_s \approx Ns_s$,

$$
0 = -\frac{\kappa}{2}\,a_\sigma + \frac{i\Omega}{2}\left(N s_s\right).
$$

Solving gives

$$
a_\sigma = \frac{iN\Omega\,s_s}{\kappa}.
$$

On resonance this quantity is purely imaginary, so

$$
\langle \hat{a}\,\hat{\sigma}_1^+ \rangle_c = a_\sigma^* = -\frac{iN\Omega\,s_s}{\kappa}.
$$

**What this teaches us**

This shows explicitly that the cavity-assisted atom-field coherence is slaved to the interatomic coherence in the bad-cavity limit. The cavity is too short-lived to store phase by itself; it follows the collective atomic dipole.

### 6.2 Inversion from Eq. (2)

Substitute the steady-state relation for $a_\sigma$ into Eq. (2):

$$
\begin{aligned}
0 &= -(w+\gamma)(s_z - d_0) + i\Omega(a_\sigma - a_\sigma^*) \\
  &= -(w+\gamma)(s_z - d_0) + i\Omega\left(\frac{2iN\Omega\,s_s}{\kappa}\right) \\
  &= -(w+\gamma)(s_z - d_0) - \frac{2N\Omega^2}{\kappa}s_s \\
  &= -(w+\gamma)(s_z - d_0) - 2N\gamma C\,s_s.
\end{aligned}
$$

Hence

$$
s_z = d_0 - \frac{2N\gamma C\,s_s}{w+\gamma}.
$$

**What this teaches us**

Collective emission clamps the inversion below the free-atom value $d_0$. Once collective coherence develops, the pump no longer determines the inversion by itself; stimulated emission feeds back and reduces it.

### 6.3 Substitution into Eq. (4)

Using Eq. (4) at steady state,

$$
\begin{aligned}
0 &= -\Gamma s_s + \frac{\Omega s_z}{2i}(a_\sigma - a_\sigma^*) \\
  &= -\Gamma s_s + \frac{\Omega s_z}{2i}\left(\frac{2iN\Omega\,s_s}{\kappa}\right) \\
  &= -\Gamma s_s + \frac{N\Omega^2}{\kappa}s_z s_s \\
  &= -\Gamma s_s + N\gamma C\,s_z s_s.
\end{aligned}
$$

Substituting the expression for $s_z$ gives

$$
\begin{aligned}
0 &= s_s\left(-\Gamma + N\gamma C\left(d_0 - \frac{2N\gamma C\,s_s}{w+\gamma}\right)\right) \\
  &= s_s\left(-\Gamma + d_0 N\gamma C - \frac{2N^2\gamma^2 C^2}{w+\gamma}s_s\right).
\end{aligned}
$$

This is Eq. (6).

**What this teaches us**

The nontrivial solution is controlled by competition between gain and collective decoherence. The coefficient $d_0 N\gamma C$ is the effective collective gain, while $\Gamma$ is the total single-atom dipole relaxation rate. Collective emission exists only when the former exceeds the latter.

### 6.4 Threshold consequences

The nonzero solution is

$$
s_s = \frac{(w+\gamma)(d_0 N\gamma C - \Gamma)}{2N^2\gamma^2 C^2}.
$$

This requires

$$
d_0 N\gamma C > \Gamma.
$$

Substituting $d_0 = (w-\gamma)/(w+\gamma)$ and $\Gamma = w + \gamma + 2/T_2$ gives the lower-threshold condition. In the large-$N\gamma C$ limit it reduces roughly to $w > \gamma$.

For the upper threshold, use $d_0 \approx 1$ and $\Gamma \approx w$ at large pump to obtain

$$
w_{\max} = NC\gamma,
$$

which is Eq. (7).

**What this teaches us**

Too little pumping fails to create inversion, but too much pumping destroys collective dipole coherence through pump-induced decoherence. The superradiant laser therefore lives in a finite pump window rather than simply improving monotonically with pump strength.


## 7. Power derivation

From Eq. (5) at steady state,

$$
\begin{aligned}
0 &= -\kappa n_{\mathrm{ph}} + \frac{N\Omega}{2i}(a_\sigma - a_\sigma^*) \\
  &= -\kappa n_{\mathrm{ph}} + \frac{N\Omega}{2i}\left(\frac{2iN\Omega\,s_s}{\kappa}\right) \\
  &= -\kappa n_{\mathrm{ph}} + \frac{N^2\Omega^2}{\kappa}s_s.
\end{aligned}
$$

Therefore

$$
n_{\mathrm{ph}} = \frac{N^2\Omega^2}{\kappa^2}s_s = \frac{N^2\gamma C}{\kappa}s_s.
$$

The output power is then

$$
P = \hbar\omega_a\,\kappa\,n_{\mathrm{ph}} = \hbar\omega_a\,N^2\gamma C\,s_s.
$$

**What this teaches us**

Power inherits the collective enhancement through $s_s$. The $N^2$ scaling is not put in by hand; it comes from the fact that the photon number is driven by a collective coherence built from phase-locked atoms.

Using the approximate maximization of the nontrivial steady-state solution gives

$$
P_{\max} = \frac{\hbar\omega_a\,N^2 C\gamma}{8},
$$

which is Eq. (8).

**What this teaches us**

The maximum power occurs not when the pump is arbitrarily large, but near the middle of the collective-emission window. This is another expression of the same tradeoff seen in Eq. (6): inversion must be created, but coherence must not be over-dephased.


## 8. Linewidth analysis outline

The linewidth is extracted from the two-time field correlation function. The paper uses a regression equation equivalent to the matrix system

$$
M = \begin{pmatrix} -\kappa/2 & iN\Omega/2 \\ -i\Omega s_z/2 & -\Gamma/2 \end{pmatrix},
$$

where $s_z$ is the steady-state inversion.

The trace and determinant are

$$
\mathrm{Tr}(M) = -\frac{\kappa + \Gamma}{2},
\qquad
\det(M) = \frac{\kappa\Gamma}{4} + \frac{N\Omega^2 s_z}{4} = \frac{\kappa\Gamma}{4} + \frac{N\gamma C\kappa s_z}{4}.
$$

Hence

$$
\lambda_\pm = \frac{\mathrm{Tr}(M)}{2} \pm \sqrt{\left(\frac{\mathrm{Tr}(M)}{2}\right)^2 - \det(M)}.
$$

In the bad-cavity limit,

$$
\lambda_{\mathrm{fast}} \approx -\frac{\kappa}{2},
\qquad
\lambda_{\mathrm{slow}} \approx -\frac{\Gamma}{2} + \frac{N\gamma C\,s_z}{2}.
$$

Using the leading steady-state relation from Eq. (4), $N\gamma C\,s_z = \Gamma$ when $s_s \neq 0$, makes the leading contribution cancel.

**What this teaches us**

The linewidth is narrow precisely because the dominant terms cancel in the collective steady state. The residual linewidth therefore comes from subleading corrections, which is why the final result scales like $C\gamma$ rather than like the much larger cavity rate $\kappa$.

The remaining task is to retain the non-collective corrections from Eq. (3), especially the terms involving $\tfrac{s_z+1}{2}$ and $n_{\mathrm{ph}} s_z$, in order to recover the paper’s $\Delta\nu \sim C\gamma$ estimate quantitatively.


## 9. Exact steady-state algebraic system used later for numerics

At $\delta = 0$, write

$$
a_\sigma = iy,
$$

with $y$ real. Then the steady-state equations become

$$
s_z = d_0 - \frac{2\Omega y}{w+\gamma},
$$

$$
y = \frac{\Omega\left(n_{\mathrm{ph}} s_z + \frac{s_z + 1}{2} + (N-1)s_s\right)}{w + \gamma + 2/T_2 + \kappa},
$$

$$
s_s = \frac{\Omega s_z y}{\Gamma},
$$

$$
n_{\mathrm{ph}} = \frac{N\Omega y}{\kappa}.
$$

Substituting the last three relations into the second equation reduces the exact steady-state problem to a single cubic equation in $y$, with the trivial nonlasing root $y=0$ and a quadratic equation for the nontrivial branch.

**What this teaches us**

The approximate analysis around Eq. (6) is not the whole story. The exact second-order closure still remains algebraically simple enough to solve, which is why the paper can scan power and linewidth over large parameter ranges.


## 10. Sanity checks and limiting cases

### 10.1 No cavity coupling

If $\Omega = 0$, then

$$
y = 0,
\qquad
s_s = 0,
\qquad
n_{\mathrm{ph}} = 0,
\qquad
s_z = d_0.
$$

This is the expected free-atom limit.

### 10.2 No pump

If $w = 0$, then $d_0 = -1$ and the effective collective gain is negative. No collective emission exists.

### 10.3 Excessively strong pump

If $w \to \infty$, then $d_0 \to 1$ but $\Gamma \to w$, so the decoherence rate overwhelms the collective gain and the superradiant solution disappears.

### 10.4 Power scale

At $s_s = 1/8$,

$$
P = \frac{\hbar\omega_a\,N^2\gamma C}{8}.
$$

This sets the order of magnitude for Fig. 2.

### 10.5 Linewidth floor

The paper’s minimum linewidth scale is

$$
\Delta\nu \sim C\gamma.
$$

For the reference parameters, this is about $1.5 \times 10^{-3}\,\mathrm{s}^{-1}$, consistent with the mHz-scale floor shown in Fig. 3.


## 11. Why Eqs. (2)-(5) are the right reduced description

These four quantities are the correct reduced variables because each corresponds to one indispensable physical ingredient of collective lasing.

- $\langle \hat{\sigma}_1^z \rangle_c$ tracks inversion, which supplies gain.
- $\langle \hat{a}^\dagger \hat{\sigma}_1^- \rangle_c$ tracks atom-field coherence, which mediates stimulated transfer of excitation into the cavity mode.
- $\langle \hat{\sigma}_1^+ \hat{\sigma}_2^- \rangle_c$ tracks interatomic phase locking, which distinguishes collective emission from independent emission.
- $\langle \hat{a}^\dagger \hat{a} \rangle_c$ tracks photon number, which determines output power directly.

Taken together, they are the smallest symmetry-reduced second-order set that can represent gain, collective synchronization, emitted light, and the phase-sensitive couplings among them. That is why they feed naturally into the later physical results: Eq. (6) for the collective-emission window, Eq. (8) for output power, and Eq. (9) for linewidth via the two-time regression problem.


## 12. Remaining uncertainties to resolve later

1. The exact derivation of the linewidth floor $\Delta\nu = C\gamma$ still needs a careful subleading bad-cavity expansion. The leading terms cancel, so the residual depends on corrections that should be traced cleanly from Eq. (3).
2. The power estimate from the simple $s_{s,\max} = 1/8$ argument appears slightly larger than the paper’s qualitative statement about the output scale. This likely reflects the difference between the approximate analytic maximum and the exact numerical solution, but it should be checked explicitly.
3. The exact single-variable polynomial for the steady-state branch has been identified structurally as a cubic in $y$, but it has not yet been written out in its most transparent analytic form.
4. Outside the collective window, the interpretation of the regression eigenvalues for linewidth should be checked carefully so the linewidth plot is defined consistently across both collective and non-collective regimes.# Paper Notes — Meiser et al., "Prospects for a mHz-linewidth laser"

