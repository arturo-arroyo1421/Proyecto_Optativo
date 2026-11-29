"""
Marcado manual de picos R sobre una gráfica de ECG.

La persona decide dónde está cada R; el programa sólo ajusta el clic a la
muestra de mayor valor cercana, guarda los tiempos y calcula R–R, FC y
amplitud. No realiza detección automática de QRS.

Uso dentro de la ventana:
- clic izquierdo: marca un R;
- clic derecho: borra el último R marcado;
- lupa / mano de la barra de herramientas: zoom o desplazamiento
  (mientras estén activas, los clics no marcan picos);
- al terminar, ejecute la siguiente celda del notebook.

En el notebook se requiere el modo interactivo: %matplotlib widget
"""

import numpy as np


def activar_marcado(ax, time, signal, ventana_s=0.04):
    """Conecta el clic del mouse a la gráfica y devuelve la lista de índices
    de los R marcados (se llena mientras la ventana está abierta)."""
    time = np.asarray(time, dtype=float)
    signal = np.asarray(signal, dtype=float)
    fig = ax.figure
    marcas = []      # índices de muestra de cada R
    puntos = []      # marcadores dibujados, para poder borrarlos
    contador = ax.text(0.01, 0.03, "R marcados: 0", transform=ax.transAxes,
                       va="bottom", color="red")

    def al_hacer_clic(event):
        toolbar = fig.canvas.toolbar
        if event.inaxes is not ax or (toolbar is not None and toolbar.mode):
            return

        if event.button == 1:
            # Ajuste del clic al máximo de la señal dentro de ±ventana_s
            cerca = np.flatnonzero(np.abs(time - event.xdata) <= ventana_s)
            if cerca.size == 0:
                return
            i = int(cerca[np.argmax(signal[cerca])])
            if i in marcas:
                return
            marcas.append(i)
            puntos.append(ax.plot(time[i], signal[i], "rv", ms=8)[0])
            print(f"R {len(marcas)}: clic en {event.xdata:.3f} s "
                  f"-> pico en {time[i]:.3f} s")

        elif event.button == 3 and marcas:
            i = marcas.pop()
            puntos.pop().remove()
            print(f"Borrado el R en {time[i]:.3f} s")

        contador.set_text(f"R marcados: {len(marcas)}")
        fig.canvas.draw_idle()

    fig.canvas.mpl_connect("button_press_event", al_hacer_clic)
    print("Marque los picos R: clic izquierdo marca, clic derecho borra.")
    print("Al terminar, ejecute la siguiente celda.")
    return marcas


def resumir_picos_r(time, signal, marcas, ax, unidades="mV"):
    """Calcula RR, FC y amplitud de R a partir de los R marcados e imprime
    las tablas en el formato del reporte."""
    time = np.asarray(time, dtype=float)
    signal = np.asarray(signal, dtype=float)
    indices = np.sort(np.asarray(marcas, dtype=int))

    if len(indices) < 2:
        print("Se necesitan al menos 2 picos R para calcular intervalos R–R.")
        return None

    t_r = time[indices]
    linea_base = float(np.median(signal))
    amp = signal[indices] - linea_base
    rr = np.diff(t_r)
    fc = 60.0 / rr

    ax.axhline(linea_base, ls="--", lw=0.8, color="gray",
               label="línea basal (mediana)")
    ax.legend(loc="lower right", fontsize=8)

    print(f"\nPicos R marcados: {len(indices)}  ->  intervalos R–R: {len(rr)}")
    print("\n| Intervalo | RR (s) | FC (lpm) |")
    print("|---|---:|---:|")
    for k, (rr_k, fc_k) in enumerate(zip(rr, fc), start=1):
        print(f"| {k} | {rr_k:.3f} | {fc_k:.1f} |")

    print(f"\nRR promedio: {rr.mean():.3f} s  (DE {rr.std(ddof=1) if len(rr) > 1 else 0:.3f})")
    print(f"FC promedio (media de FC_i): {fc.mean():.1f} lpm  "
          f"(DE {fc.std(ddof=1) if len(fc) > 1 else 0:.1f})")
    print(f"FC a partir del RR promedio (60/RR): {60.0 / rr.mean():.1f} lpm")

    print(f"\nLínea basal (mediana del segmento): {linea_base:.3f} {unidades}")
    print(f"\n| R | t (s) | Amplitud R - línea basal ({unidades}) |")
    print("|---|---:|---:|")
    for k, (t_k, a_k) in enumerate(zip(t_r, amp), start=1):
        print(f"| {k} | {t_k:.3f} | {a_k:.3f} |")
    print(f"\nAmplitud de R promedio: {amp.mean():.3f} {unidades}  "
          f"(DE {amp.std(ddof=1):.3f})")

    return {"t_r": t_r, "rr": rr, "fc": fc, "amp": amp,
            "linea_base": linea_base}
