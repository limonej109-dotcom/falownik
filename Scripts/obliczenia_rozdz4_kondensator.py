"""Obliczenia do podrozdziału 4.3 (dobór kondensatorów magistrali DC).

Wyznacza prąd wejściowy mostka i_d = (s_a - s_b) * i_o dla bipolarnej
i unipolarnej SPWM, rozkłada go na składową stałą, składową 2 f_1
i składową wielkiej częstotliwości (pozostałą) oraz porównuje wynik
z wzorami analitycznymi użytymi w tekście.

Założenia: prąd wyjściowy sinusoidalny bez tętnień, łączniki idealne,
U_DC stałe w okresie łączeń.
"""
import numpy as np

U_DC = 100.0      # V
I_O = 10.0        # A, amplituda prądu wyjściowego (próg zabezpieczenia)
F1 = 50.0         # Hz
C_DC = 6.6e-3     # F (3 x 2200 uF)
N_C = 3           # liczba kondensatorów elektrolitycznych
MA = 1.0
MF = 400          # f_s = 20 kHz (wynik praktycznie nie zależy od f_s)

# Kondensator elektrolityczny (karta katalogowa, 105 st. C)
I_R_LF = 2.9      # A rms przy 120 Hz
I_R_HF = 4.35     # A rms przy 50 kHz

N = MF * 2000
th = np.arange(N) / N * 2 * np.pi
ph = (MF * th / (2 * np.pi)) % 1.0
tri = np.where(ph < 0.5, 1 - 4 * ph, -3 + 4 * ph)
ref = MA * np.sin(th)


def rozklad(i_d):
    spec = np.fft.rfft(i_d) / N
    dc = spec[0].real
    a2 = 2 * abs(spec[2])               # amplituda składowej 2 f_1
    rms_tot = np.sqrt(np.mean(i_d ** 2))
    rms_ac = np.sqrt(rms_tot ** 2 - dc ** 2)
    # składowe wolnozmienne (do 10 f_1) traktowane jako "niskie"
    lf = np.sqrt(np.sum(2 * abs(spec[1:11]) ** 2))
    hf = np.sqrt(rms_ac ** 2 - lf ** 2)
    return dc, a2, rms_ac, lf, hf


print(f"Tętnienia 2f1, wzór: dU_pp = m_a*I_o/(2*w1*C) = "
      f"{MA * I_O / (2 * 2 * np.pi * F1 * C_DC):.2f} V")
print(f"C_min dla dU_pp <= 10% U_DC: "
      f"{MA * I_O / (2 * 2 * np.pi * F1 * 0.1 * U_DC) * 1e3:.2f} mF")
print(f"3. harmoniczna od tętnień: "
      f"{MA * I_O / (4 * 2 * np.pi * F1 * C_DC) / (2 * U_DC) * 100:.2f} %")

for phi_deg in (0, 90):
    phi = np.radians(phi_deg)
    i_o = I_O * np.sin(th - phi)
    s_bip = np.where(ref > tri, 1, 0)
    sa_u = (ref > tri).astype(int)
    sb_u = (-ref > tri).astype(int)
    for nazwa, sa, sb in (("bipolarna", s_bip, 1 - s_bip),
                          ("unipolarna", sa_u, sb_u)):
        i_d = (sa - sb) * i_o
        dc, a2, rms_ac, lf, hf = rozklad(i_d)
        # wzory analityczne
        I_d = 0.5 * MA * I_O * np.cos(phi)
        if nazwa == "bipolarna":
            rms2 = I_O ** 2 / 2
        else:
            rms2 = MA * I_O ** 2 * (1 + np.cos(2 * phi) / 3) / np.pi
        ac_an = np.sqrt(rms2 - I_d ** 2)
        hf_an = np.sqrt(ac_an ** 2 - (0.5 * MA * I_O) ** 2 / 2)
        obc = np.sqrt((lf / N_C / I_R_LF) ** 2 + (hf / N_C / I_R_HF) ** 2)
        print(f"phi={phi_deg:2d}  {nazwa:10s}  I_d={dc:5.2f} ({I_d:5.2f})  "
              f"I_d2={a2:5.2f}  AC={rms_ac:5.2f} ({ac_an:5.2f})  "
              f"LF={lf:5.2f}  HF={hf:5.2f} ({hf_an:5.2f})  "
              f"obciazenie={obc:4.2f}  I_o,max={I_O / obc:4.1f} A")
