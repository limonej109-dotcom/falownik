"""Obliczenia do podrozdziału 4.3 (dobór kondensatorów obwodu prądu stałego).

Wyznacza prąd wejściowy mostka i_DC = (s_a - s_b) * i_o dla bipolarnej
i unipolarnej SPWM, rozkłada go na składową stałą, składową 2 f_1
i składową wielkiej częstotliwości (pozostałą) oraz porównuje wynik
z wzorami analitycznymi użytymi w tekście.

Kondensatory dobrano dla najgorszego przypadku (modulacja bipolarna).
Baterię kondensatorów elektrolitycznych można przełączać na płytce:
  K1 - normalna praca        (3 kondensatory),
  K2 - zbyt mała pojemność   (1 kondensator, nie dobierana obliczeniowo).
Wyniki dla modulacji unipolarnej liczone tylko dla porównania.

Założenia: prąd wyjściowy sinusoidalny bez tętnień, łączniki idealne,
U_DC stałe w okresie łączeń, cały prąd przemienny mostka płynie przez
kondensatory elektrolityczne (oszacowanie z zapasem).
"""
import math

import numpy as np

U_DC = 48.0       # V, napięcie znamionowe DC-link
U_OV = 120.0      # V, próg zabezpieczenia nadnapięciowego (praca do 100 V)
I_O = 10.0        # A, amplituda prądu wyjściowego (próg zabezpieczenia)
F1 = 50.0         # Hz
MA = 1.0
MF = 400          # f_s = 20 kHz (wynik praktycznie nie zależy od f_s)
L_O = 0.1         # H, największa indukcyjność obciążenia (założenie)

# Nichicon LGG2C152MELB35: 1500 uF, 160 V, 30 x 35 mm (karta katalogowa GG)
C1 = 1500e-6      # F
U_R = 160.0       # V
I_R120 = 2.5      # A rms przy 120 Hz, 105 st. C
# współczynniki częstotliwościowe (160-250 V): 60 Hz 0,85; 120 Hz 1,00;
# 10 kHz 1,45; 50 kHz i więcej 1,50
K_100 = 0.85 + (100 - 60) / (120 - 60) * (1.00 - 0.85)   # interpolacja: 0,95
I_R_LF = K_100 * I_R120          # A rms przy 2 f_1 = 100 Hz
I_R_HF = 1.50 * I_R120           # A rms przy 50 kHz
I_R_HF10 = 1.45 * I_R120         # A rms przy 10 kHz (sprawdzenie)

w1 = 2 * np.pi * F1

# --- pojemność i napięcie (nie zależą od metody modulacji) -------------
C_min = MA * I_O / (2 * w1 * 0.1 * U_DC)
print(f"C_min (dU_pp <= 10% U_DC) = {C_min * 1e3:.2f} mF")
print(f"U_R >= {math.sqrt(U_OV**2 + L_O*I_O**2/C_min):.1f} V")
for n in (3, 1):
    C = n * C1
    dU = MA * I_O / (2 * w1 * C)
    Udcmax = math.sqrt(U_OV ** 2 + L_O * I_O ** 2 / C)
    Lmax = C * (U_R ** 2 - U_OV ** 2) / I_O ** 2
    print(f"N={n}: C={C * 1e3:.1f} mF (-20%: {0.8 * C * 1e3:.2f} mF)  "
          f"dU_pp={dU:5.2f} V ({dU/U_DC*100:.1f}%)  U_DC,max={Udcmax:5.1f} V  L_o,max={Lmax:.2f} H")

# --- analitycznie: składowe prądu kondensatorów przy phi = 90 st. -------
I_C2 = MA * I_O / 2 / math.sqrt(2)
I_C_bip = I_O / math.sqrt(2)
I_C_uni = math.sqrt(2 * MA * I_O ** 2 / (3 * math.pi))
HF_bip = math.sqrt(I_C_bip ** 2 - I_C2 ** 2)
HF_uni = math.sqrt(I_C_uni ** 2 - I_C2 ** 2)
print(f"\nI_R,LF = {I_R_LF:.3f} A (wsp. {K_100:.2f}),  I_R,HF = {I_R_HF:.2f} A")
print(f"I_C2 = {I_C2:.2f} A")
for nazwa, IC, HF in (("bipolarna", I_C_bip, HF_bip),
                      ("unipolarna", I_C_uni, HF_uni)):
    k1 = math.hypot(I_C2 / I_R_LF, HF / I_R_HF)
    k1_10 = math.hypot(I_C2 / I_R_LF, HF / I_R_HF10)
    n_min = math.ceil(k1)
    print(f"{nazwa:10s}: I_C={IC:.2f} A  I_C,HF={HF:.2f} A  "
          f"N_C >= {k1:.2f} -> N_C = {n_min}, k_C = {k1 / n_min:.2f} "
          f"(dla N_C-1: {k1 / max(n_min - 1, 1):.2f}; "
          f"przy 10 kHz: k_C = {k1_10 / n_min:.2f}); I_o,K2 = {I_O / k1:.2f} A, "
          f"dU_K2 = {MA * I_O / k1 / (2 * w1 * C1):.2f} V")

# --- numerycznie: sprawdzenie wzorów ------------------------------------
N = MF * 2000
th = np.arange(N) / N * 2 * np.pi
ph = (MF * th / (2 * np.pi)) % 1.0
tri = np.where(ph < 0.5, 1 - 4 * ph, -3 + 4 * ph)
ref = MA * np.sin(th)


def rozklad(i_dc):
    spec = np.fft.rfft(i_dc) / N
    dc = spec[0].real
    a2 = 2 * abs(spec[2])               # amplituda składowej 2 f_1
    rms_tot = np.sqrt(np.mean(i_dc ** 2))
    rms_ac = np.sqrt(rms_tot ** 2 - dc ** 2)
    # składowe wolnozmienne (do 10 f_1) traktowane jako "niskie"
    lf = np.sqrt(np.sum(2 * abs(spec[1:11]) ** 2))
    hf = np.sqrt(rms_ac ** 2 - lf ** 2)
    return dc, a2, rms_ac, lf, hf


print("\nSprawdzenie numeryczne (FFT):")
for phi_deg in (0, 90):
    phi = np.radians(phi_deg)
    i_o = I_O * np.sin(th - phi)
    s_bip = np.where(ref > tri, 1, 0)
    sa_u = (ref > tri).astype(int)
    sb_u = (-ref > tri).astype(int)
    for nazwa, sa, sb in (("bipolarna", s_bip, 1 - s_bip),
                          ("unipolarna", sa_u, sb_u)):
        i_dc = (sa - sb) * i_o
        dc, a2, rms_ac, lf, hf = rozklad(i_dc)
        I_dc = 0.5 * MA * I_O * np.cos(phi)
        if nazwa == "bipolarna":
            rms2 = I_O ** 2 / 2
        else:
            rms2 = MA * I_O ** 2 * (1 + np.cos(2 * phi) / 3) / np.pi
        ac_an = np.sqrt(rms2 - I_dc ** 2)
        hf_an = np.sqrt(ac_an ** 2 - (0.5 * MA * I_O) ** 2 / 2)
        print(f"phi={phi_deg:2d}  {nazwa:10s}  I_DC={dc:5.2f} ({I_dc:5.2f})  "
              f"I_DC2={a2:5.2f}  AC={rms_ac:5.2f} ({ac_an:5.2f})  "
              f"LF={lf:5.2f}  HF={hf:5.2f} ({hf_an:5.2f})")

# m_a = 1 jest przypadkiem najgorszym (sprawdzenie dla m_a < 1, phi = 90)
print("\nk_C*N_C w funkcji m_a (phi = 90 st.):")
for ma in (0.2, 0.4, 0.6, 0.8, 0.85, 1.0):
    lf2 = (ma * I_O / 2) ** 2 / 2
    kb = math.hypot(math.sqrt(lf2) / I_R_LF,
                    math.sqrt(I_O ** 2 / 2 - lf2) / I_R_HF)
    ku = math.hypot(math.sqrt(lf2) / I_R_LF,
                    math.sqrt(2 * ma * I_O ** 2 / (3 * math.pi) - lf2) / I_R_HF)
    print(f"m_a={ma:4.2f}: bipolarna {kb:.2f}, unipolarna {ku:.2f}")
