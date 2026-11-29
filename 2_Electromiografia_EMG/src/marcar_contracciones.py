"""
Marcado manual de contracciones sobre una gráfica de EMG.

La persona decide dónde empieza y termina cada contracción; el programa
sólo guarda los tiempos y calcula duración, RMS, pico de la envolvente y
relación señal/ruido respecto a un segmento de reposo. No realiza
detección automática de actividad muscular.

Uso dentro de la ventana:
- clic izquierdo: primero marca el INICIO y después el FIN de una contracción
  (el intervalo se sombrea al completarse);
- clic derecho: borra la última marca (un inicio suelto o un intervalo completo);
- lupa / mano de la barra de herramientas: zoom o desplazamiento
  (mientras estén activas, los clics no marcan);
- al terminar, ejecute la siguiente celda del notebook.

En el notebook se requiere el modo interactivo: %matplotlib widget
"""

import numpy as np


def envolvente_rms(signal, fs, ventana_s=0.1):
    """Envolvente RMS móvil (ventana centrada de `ventana_s` segundos) de la
    señal sin su valor medio. Sirve para ver la actividad, no para filtrar."""
    x = np.asarray(signal, dtype=float)
    x = x - x.mean()
    n = max(int(round(ventana_s * fs)), 1)
    return np.sqrt(np.convolve(x ** 2, np.ones(n) / n, mode="same"))


def activar_marcado(ax, intervalos=None):
    """Conecta el clic del mouse a la gráfica y devuelve la lista de
    intervalos [(inicio_s, fin_s), ...] (se llena mientras la ventana está
    abierta). Si se pasa `intervalos`, se dibujan y se pueden seguir editando."""
    fig = ax.figure
    intervalos = [] if intervalos is None else list(intervalos)
    sombras = []        # axvspan de cada intervalo completo
    pendiente = []      # [tiempo, línea] del inicio aún sin fin
    contador = ax.text(0.01, 0.97, "", transform=ax.transAxes,
                       va="top", color="red")

    def dibujar(a, b):
        sombras.append(ax.axvspan(a, b, color="orange", alpha=0.3))

    def actualizar_texto():
        contador.set_text(f"Contracciones marcadas: {len(intervalos)}"
                          + ("  (falta el fin)" if pendiente else ""))

    for a, b in intervalos:
        dibujar(a, b)
    actualizar_texto()

    def al_hacer_clic(event):
        toolbar = fig.canvas.toolbar
        if event.inaxes is not ax or (toolbar is not None and toolbar.mode):
            return

        if event.button == 1:
            t = float(event.xdata)
            if not pendiente:
                pendiente[:] = [t, ax.axvline(t, color="orange", lw=1)]
                print(f"Inicio en {t:.3f} s (falta el fin)")
            else:
                a, linea = pendiente
                linea.remove()
                pendiente.clear()
                a, b = sorted((a, t))
                intervalos.append((a, b))
                dibujar(a, b)
                print(f"Contracción {len(intervalos)}: {a:.3f}–{b:.3f} s "
                      f"({b - a:.3f} s)")

        elif event.button == 3:
            if pendiente:
                pendiente[1].remove()
                pendiente.clear()
                print("Borrado el inicio pendiente")
            elif intervalos:
                a, b = intervalos.pop()
                sombras.pop().remove()
                print(f"Borrada la contracción {a:.3f}–{b:.3f} s")

        actualizar_texto()
        fig.canvas.draw_idle()

    fig.canvas.mpl_connect("button_press_event", al_hacer_clic)
    print("Marque las contracciones: clic izquierdo = inicio y luego fin; "
          "clic derecho borra.")
    print("Al terminar, ejecute la siguiente celda.")
    return intervalos


def _rms(x):
    return float(np.sqrt(np.mean(np.square(x)))) if len(x) else float("nan")


def resumir_contracciones(time, signal, intervalos, reposo, fs,
                          unidades="mV", ventana_s=0.1):
    """Calcula, para cada contracción marcada, duración, RMS y pico de la
    envolvente; y el RMS del reposo y la SNR. Imprime las tablas en el
    formato del reporte.

    - `reposo`: (inicio_s, fin_s) de un segmento sin contracción.
    - El nivel de referencia (línea basal) es la media del reposo; todos los
      RMS se calculan sobre la señal menos ese nivel.
    """
    time = np.asarray(time, dtype=float)
    signal = np.asarray(signal, dtype=float)
    intervalos = sorted((float(a), float(b)) for a, b in intervalos)
    if not intervalos:
        print("Se necesita al menos 1 contracción marcada.")
        return None

    m_rep = (time >= reposo[0]) & (time < reposo[1])
    base = float(signal[m_rep].mean())
    x = signal - base
    rms_rep = _rms(x[m_rep])
    env = envolvente_rms(signal, fs, ventana_s)

    filas = []
    for a, b in intervalos:
        m = (time >= a) & (time < b)
        filas.append((a, b, b - a, _rms(x[m]), float(env[m].max())))
    filas = np.array(filas)
    dur, rms_c, pico = filas[:, 2], filas[:, 3], filas[:, 4]
    snr = 20 * np.log10(rms_c / rms_rep)

    print(f"Reposo: {reposo[0]:.2f}–{reposo[1]:.2f} s   "
          f"línea basal (media) = {base:.4g} {unidades}   "
          f"RMS = {rms_rep:.4g} {unidades}")
    print(f"\nContracciones marcadas: {len(filas)}")
    print(f"\n| # | Inicio (s) | Fin (s) | Duración (s) | RMS ({unidades}) "
          f"| Pico envolvente ({unidades}) | SNR (dB) |")
    print("|---|---:|---:|---:|---:|---:|---:|")
    for k, ((a, b, d, r, p), s) in enumerate(zip(filas, snr), start=1):
        print(f"| {k} | {a:.2f} | {b:.2f} | {d:.2f} | {r:.4g} | {p:.4g} | {s:.1f} |")

    def de(v):
        return v.std(ddof=1) if len(v) > 1 else 0.0

    print(f"\nDuración promedio: {dur.mean():.2f} s (DE {de(dur):.2f})")
    print(f"RMS promedio en contracción: {rms_c.mean():.4g} {unidades} "
          f"(DE {de(rms_c):.3g})")
    print(f"SNR promedio: {snr.mean():.1f} dB (DE {de(snr):.1f})")

    return {"intervalos": filas[:, :2], "duracion": dur, "rms": rms_c,
            "pico_env": pico, "snr_db": snr, "rms_reposo": rms_rep,
            "linea_base": base, "envolvente": env}


def frecuencia_mediana(f, P, fmin=0.0, fmax=None):
    """Frecuencia que divide en dos mitades iguales la potencia del espectro
    entre `fmin` y `fmax`."""
    f = np.asarray(f)
    P = np.asarray(P)
    m = (f >= fmin) & (f <= (f[-1] if fmax is None else fmax))
    acumulada = np.cumsum(P[m])
    return float(f[m][np.searchsorted(acumulada, acumulada[-1] / 2)])
