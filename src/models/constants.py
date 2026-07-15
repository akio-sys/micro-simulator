"""
Pedro Akio | 14/07/2026 at 22:16 GMT-03:00
"""

# Universal Constants
Q: float = 1.602176634e-19          # Elementary Charge [C]
K_B: float = 1.380649e-23           # Boltzmann Constant [J/K]
EPS_0: float = 8.8541878128e-14     # Vacuum Permittivity [F/cm]

# Silicon (Si) and Silicon Oxide (Ox) Constants at 300K
EPS_SI: float = 11.7 * EPS_0        # Si Permittivity [F/cm]
EPS_OX: float = 3.9 * EPS_0         # Permittivity SiO2 [F/cm]
N_I_300K: float = 1.5e10            # Intrinsic Concentration at 300K [cm^-3]
EG_300K: float = 1.12               # Si Bandgap [eV]
CHI_SI: float = 4.05                # Electron Affinity [eV]