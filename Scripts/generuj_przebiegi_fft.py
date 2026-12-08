# Przebiegi napiecia wyjsciowego (m_a = 0,8, m_f = 21), z ktorych liczono widma
# z rys. rozdz2_widma (FFT, ten sam algorytm co w generuj_rysunki_rozdz2.py).
# Uzycie: python3 generuj_przebiegi_fft.py <katalog_wyjsciowy>
import numpy as np, sys
out = sys.argv[1]
N = 2**18
ma, mf = 0.8, 21
th = np.arange(N+1)/N*2*np.pi
ph = (mf*th/(2*np.pi)) % 1.0
tri = np.where(ph < 0.5, 1-4*ph, -3+4*ph)
ref = ma*np.sin(th)
bip = np.where(ref > tri, 1, -1)
uni = (ref > tri).astype(int) - ((-ref) > tri).astype(int)
def steps(u):
    pts = [(th[0], u[0])]
    for i in np.nonzero(np.diff(u))[0]+1:
        pts.append((th[i], u[i]))
    pts.append((th[-1], u[-1]))
    return " ".join(f"({x:.4f},{y:g})" for x, y in pts)
ax = r"""width=0.92\textwidth, height=4.2cm, xmin=0, xmax=6.2832, enlarge x limits=false,
      xtick={0,1.5708,3.1416,4.7124,6.2832},
      xticklabels={$0$,$\frac{\pi}{2}$,$\pi$,$\frac{3\pi}{2}$,$2\pi$},
      tick label style={font=\footnotesize}, label style={font=\small},
      grid=major, grid style={gray!25}, ymin=-1.35, ymax=1.35, ytick={-1,0,1},
      ylabel={$u_\mathrm{o}/U_\mathrm{DC}$}"""
body = rf"""% Przebiegi u_o (m_a = {ma}, m_f = {mf}) uzyte do obliczenia widm (FFT) -- wygenerowane skryptem
% Scripts/generuj_przebiegi_fft.py
\begin{{tikzpicture}}
  \begin{{groupplot}}[group style={{group size=1 by 2, vertical sep=14mm, xticklabels at=edge bottom}},
      {ax}]
    \nextgroupplot[title={{\small a) modulacja bipolarna}}]
      \addplot[black, const plot, thin] coordinates {{{steps(bip)}}};
      \addplot[black, dashed, thick, domain=0:6.2832, samples=200] {{{ma}*sin(deg(x))}};
    \nextgroupplot[title={{\small b) modulacja unipolarna}}, xlabel={{$\omega_1 t$}}]
      \addplot[black, const plot, thin] coordinates {{{steps(uni)}}};
      \addplot[black, dashed, thick, domain=0:6.2832, samples=200] {{{ma}*sin(deg(x))}};
  \end{{groupplot}}
\end{{tikzpicture}}
"""
open(f"{out}/rozdz2_przebiegi_fft.tex", "w").write(body)
print("ok")
