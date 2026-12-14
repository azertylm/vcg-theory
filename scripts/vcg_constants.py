"""
Shared physical and cosmological constants (Planck 2018) for the VCG V11.1
reproducibility suite.
"""
import numpy as np

HBAR = 1.054571817e-34
C_SI = 2.99792458e8
C_KMS = 299792.458
C_CGS = 2.99792458e10
G_SI = 6.67430e-11
G_CGS = 6.67430e-8
G_ASTRO = 4.30091e-9
EV_J = 1.602176634e-19
KB_SI = 1.380649e-23
KB_CGS = 1.380649e-16
M_PROTON_SI = 1.6726219e-27
M_PROTON_G = 1.6726219e-24

MSUN_KG = 1.9885e30
MSUN_G = 1.9885e33
MPC_M = 3.08567758e22
MPC_CM = 3.08567758e24
KPC_M = MPC_M / 1000.0
PC_M = MPC_M / 1.0e6
AU_M = 1.4959787e11
AU_CM = 1.4959787e13
GYR_S = 3.15576e16

H0_KMS_MPC = 67.4
H_LITTLE = H0_KMS_MPC / 100.0
H0_SI = H0_KMS_MPC * 1e3 / MPC_M
OMEGA_M = 0.315
OMEGA_B = 0.049
OMEGA_DM = OMEGA_M - OMEGA_B
OMEGA_L = 0.685
SIGMA_8 = 0.811
N_S = 0.965

RHO_CRIT_SI = 3.0 * H0_SI**2 / (8.0 * np.pi * G_SI)
RHO_CRIT_ASTRO = 3.0 * H0_KMS_MPC**2 / (8.0 * np.pi * G_ASTRO)
RHO_M_ASTRO = OMEGA_M * RHO_CRIT_ASTRO
RHO_B_ASTRO = OMEGA_B * RHO_CRIT_ASTRO
RHO_DM_ASTRO = OMEGA_DM * RHO_CRIT_ASTRO

A0_SI = 1.20e-10
A0_ASTRO = A0_SI * MPC_M / 1e6
L_PL_M = np.sqrt(HBAR * G_SI / C_SI**3)
M_PL_RED_GEV = np.sqrt(HBAR * C_SI / (8.0 * np.pi * G_SI)) * C_SI**2 / (EV_J * 1e9)
R_HUBBLE_M = C_SI / H0_SI
EPS_LAMBDA_SI = OMEGA_L * RHO_CRIT_SI * C_SI**2
E_LAMBDA_EV = (EPS_LAMBDA_SI * (HBAR * C_SI)**3)**0.25 / EV_J
L0_M = HBAR * C_SI / (E_LAMBDA_EV * EV_J)

def nu_mcgaugh(y):
    y_safe = np.maximum(y, 1e-14)
    return 1.0 / (1.0 - np.exp(-np.sqrt(y_safe)))

def mu_from_gN(y):
    return 1.0 / nu_mcgaugh(y)
