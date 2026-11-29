"""
Visor de un registro EEG local de PhysioNet (formato EDF o WFDB).

Uso docente:
- permite visualizar un segmento temporal y su espectro de potencia (PSD)
  para calcular frecuencias dominantes y potencia por bandas EEG.

Coloque el archivo .edf (o .hea/.dat) dentro de:
data/physionet/
"""

from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import welch

# ------------------------------------------------------------
# Parámetros que puede modificar el estudiante
# ------------------------------------------------------------
RECORD_NAME = "SC4001E0-PSG.edf"   # Nombre del archivo (.edf) o registro WFDB
CHANNEL = 0                        # 0 suele ser Fpz-Cz en Sleep-EDF
START_TIME = 0.0                   # s
DURATION = 10.0                    # s
# ------------------------------------------------------------

BASE = Path(__file__).resolve().parents[1]
record_path = BASE / "data" / "physionet" / RECORD_NAME

if RECORD_NAME.lower().endswith(".edf"):
    import mne
    raw = mne.io.read_raw_edf(str(record_path), preload=True, verbose=False)
    fs = float(raw.info["sfreq"])
    start = int(START_TIME * fs)
    stop = min(start + int(DURATION * fs), raw.n_times)
    # MNE guarda datos en Volts; convertimos a microvolts (uV)
    signal = raw.get_data(picks=[CHANNEL], start=start, stop=stop)[0] * 1e6
    sig_name = raw.ch_names[CHANNEL]
    units = "uV"
else:
    import wfdb
    record = wfdb.rdrecord(str(record_path))
    fs = float(record.fs)
    start = int(START_TIME * fs)
    stop = min(start + int(DURATION * fs), record.p_signal.shape[0])
    signal = record.p_signal[start:stop, CHANNEL]
    sig_name = (
        record.sig_name[CHANNEL]
        if getattr(record, "sig_name", None)
        else f"Canal {CHANNEL}"
    )
    units = (
        record.units[CHANNEL]
        if getattr(record, "units", None)
        else "uV"
    )

time = (start + np.arange(len(signal))) / fs
nperseg = min(len(signal), int(fs * 2))
freqs, psd = welch(signal, fs=fs, nperseg=nperseg)

print(f"Registro: {RECORD_NAME}")
print(f"Canal: {CHANNEL} ({sig_name})")
print(f"Frecuencia de muestreo: {fs:g} Hz")
print(f"Unidad: {units}")
print(f"Segmento mostrado: {START_TIME:g} s a {time[-1]:.3f} s")

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(11, 6.5))

ax1.plot(time, signal, color="#1f77b4", linewidth=0.9)
ax1.set_xlabel("Tiempo (s)")
ax1.set_ylabel(units)
ax1.set_title(f"PhysioNet EEG — {RECORD_NAME} — {sig_name}")
ax1.grid(True, alpha=0.3)

mask_f = (freqs >= 0.5) & (freqs <= 45.0)
ax2.plot(freqs[mask_f], psd[mask_f], color="#d62728", linewidth=1.2)
ax2.axvspan(0.5, 4, color="purple", alpha=0.1, label="Delta (0.5-4 Hz)")
ax2.axvspan(4, 8, color="blue", alpha=0.1, label="Theta (4-8 Hz)")
ax2.axvspan(8, 13, color="green", alpha=0.15, label="Alfa (8-13 Hz)")
ax2.axvspan(13, 30, color="orange", alpha=0.1, label="Beta (13-30 Hz)")
ax2.set_xlabel("Frecuencia (Hz)")
ax2.set_ylabel(f"PSD ({units}²/Hz)")
ax2.set_title("Densidad Espectral de Potencia (PSD)")
ax2.legend(loc="upper right", fontsize=8)
ax2.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()