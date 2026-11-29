"""
Visor genérico para señales EEG exportadas a CSV.

Puede emplearse con BIOPAC (BSL/AcqKnowledge) o Backyard Brains (SpikeRecorder)
cuando el software permita exportar la señal.

Muestra el trazo temporal y la Densidad Espectral de Potencia (PSD)
con las bandas fisiológicas EEG delimitadas.
"""

from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.signal import welch

# ------------------------------------------------------------
# Parámetros que debe revisar el estudiante
# ------------------------------------------------------------
CSV_FILE = "biopac_equipoX.csv"
SIGNAL_COLUMN = None     # Ejemplo: "EEG". None -> primera columna numérica
TIME_COLUMN = None       # Ejemplo: "Time". None -> se construye con FS
FS = 200.0               # Hz; usar sólo si no hay columna de tiempo
START_TIME = 0.0         # s
DURATION = 10.0          # s
# ------------------------------------------------------------

BASE = Path(__file__).resolve().parents[1]
path = BASE / "data" / "experimental" / CSV_FILE

df = pd.read_csv(path)

if SIGNAL_COLUMN is None:
    numeric = df.select_dtypes(include="number").columns.tolist()
    if not numeric:
        raise ValueError("No se encontró ninguna columna numérica.")
    signal_col = numeric[0]
else:
    signal_col = SIGNAL_COLUMN

signal_all = df[signal_col].to_numpy(dtype=float)

if TIME_COLUMN is not None:
    time_all = df[TIME_COLUMN].to_numpy(dtype=float)
    mask = (time_all >= START_TIME) & (time_all < START_TIME + DURATION)
    time = time_all[mask]
    signal = signal_all[mask]

    if len(time) > 1:
        fs_est = 1.0 / np.median(np.diff(time))
    else:
        fs_est = float("nan")
else:
    fs_est = float(FS)
    start = int(START_TIME * fs_est)
    stop = min(start + int(DURATION * fs_est), len(signal_all))
    signal = signal_all[start:stop]
    time = np.arange(start, stop) / fs_est

# Cálculo de Densidad Espectral de Potencia (Método de Welch)
nperseg = min(len(signal), int(fs_est * 2))
freqs, psd = welch(signal, fs=fs_est, nperseg=nperseg)

print(f"Archivo: {CSV_FILE}")
print(f"Columna de señal: {signal_col}")
print(f"Frecuencia de muestreo usada/estimada: {fs_est:.3f} Hz")
print(f"Número de muestras mostradas: {len(signal)}")

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(11, 6.5))

# Dominio del tiempo
ax1.plot(time, signal, color="#1f77b4", linewidth=0.9)
ax1.set_xlabel("Tiempo (s)")
ax1.set_ylabel("Amplitud (uV)")
ax1.set_title(f"EEG experimental — {CSV_FILE}")
ax1.grid(True, alpha=0.3)

# Dominio de la frecuencia (0.5 a 45 Hz)
mask_f = (freqs >= 0.5) & (freqs <= 45.0)
ax2.plot(freqs[mask_f], psd[mask_f], color="#d62728", linewidth=1.2)
ax2.axvspan(0.5, 4, color="purple", alpha=0.1, label="Delta (0.5-4 Hz)")
ax2.axvspan(4, 8, color="blue", alpha=0.1, label="Theta (4-8 Hz)")
ax2.axvspan(8, 13, color="green", alpha=0.15, label="Alfa (8-13 Hz)")
ax2.axvspan(13, 30, color="orange", alpha=0.1, label="Beta (13-30 Hz)")
ax2.set_xlabel("Frecuencia (Hz)")
ax2.set_ylabel("PSD (uV²/Hz)")
ax2.set_title("Densidad Espectral de Potencia (PSD)")
ax2.legend(loc="upper right", fontsize=8)
ax2.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()