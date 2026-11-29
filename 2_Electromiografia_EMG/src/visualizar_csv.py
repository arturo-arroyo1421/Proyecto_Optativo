"""
Visor genérico para señales EMG guardadas en CSV.

Sirve para el CSV exportado por Logger Pro (Vernier) o el que guarda
emg_grafica.py (Arduino). Muestra la señal y su envolvente RMS.

No realiza detección automática de contracciones.
"""

from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from marcar_contracciones import envolvente_rms

# ------------------------------------------------------------
# Parámetros que debe revisar el estudiante
# ------------------------------------------------------------
CSV_FILE = "arduino_equipoA_S1_132928.csv"
SIGNAL_COLUMN = None     # Ejemplo: "Potencial_mV" o "adc". None -> Potencial_mV si existe
                         # (no EKG_mV, que es el pasa-bajas de 16 Hz), si no la última numérica
TIME_COLUMN = None       # Ejemplo: "Tiempo_s" o "t_s". None -> primera columna
START_TIME = 0.0         # s
DURATION = 50.0          # s
VENTANA_RMS = 0.1        # s, ventana de la envolvente
# ------------------------------------------------------------

BASE = Path(__file__).resolve().parents[1]
path = BASE / "data" / "experimental" / CSV_FILE

df = pd.read_csv(path, encoding="utf-8-sig")
numeric = df.select_dtypes(include="number").columns.tolist()
time_col = TIME_COLUMN or df.columns[0]
signal_col = SIGNAL_COLUMN or ("Potencial_mV" if "Potencial_mV" in df else numeric[-1])

time_all = df[time_col].to_numpy(dtype=float)
signal_all = df[signal_col].to_numpy(dtype=float)
mask = (time_all >= START_TIME) & (time_all < START_TIME + DURATION)
time, signal = time_all[mask], signal_all[mask]
fs = 1.0 / np.median(np.diff(time))

print(f"Archivo: {CSV_FILE}")
print(f"Columna de señal: {signal_col}")
print(f"Frecuencia de muestreo estimada: {fs:.1f} Hz")
print(f"Número de muestras mostradas: {len(signal)}")

env = envolvente_rms(signal, fs, VENTANA_RMS)

plt.figure(figsize=(11, 4))
plt.plot(time, signal, lw=0.4, color="gray", label=signal_col)
plt.plot(time, env + signal.mean(), color="tab:blue",
         label=f"media + envolvente RMS {VENTANA_RMS * 1000:.0f} ms")
plt.xlabel("Tiempo (s)")
plt.ylabel(signal_col)
plt.title(f"EMG experimental — {CSV_FILE}")
plt.legend(loc="upper right")
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()
