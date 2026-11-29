"""
EMG en vivo desde Arduino — ventana de tiempo y eje Y fijos.

Formato serie esperado desde la Arduino: t_us,adc
Durante la medición muestra los últimos VENTANA_S segundos.
Al terminar (DURACION_S) muestra la medición completa y guarda un CSV.

IMPORTANTE: cierra el Serial Monitor / Serial Plotter del Arduino IDE antes
de correr este script (si no, sale "port busy").
"""
import csv
import threading
import time
from datetime import datetime

import matplotlib.pyplot as plt
import serial
from matplotlib.animation import FuncAnimation

# ===================== AJUSTES =====================
PUERTO = "/dev/cu.usbserial-1120"   # puerto de tu Arduino
BAUD = 500000

DURACION_S = 50      # tiempo total de medición (s)
VENTANA_S = 5        # segundos visibles en la gráfica en vivo

EN_VOLTS = False     # False: eje Y en cuentas ADC (0–1023); True: en voltios (0–5 V)
Y_MIN = 0            # límite inferior del eje Y (en cuentas o en V según EN_VOLTS)
Y_MAX = 600         # límite superior del eje Y
# ===================================================

datos_t = []          # tiempo (s) desde el inicio
datos_y = []          # valor (cuentas o V)
lock = threading.Lock()
terminado = threading.Event()
error_puerto = None
guardado = False
archivo = f"emg_{datetime.now():%Y%m%d_%H%M%S}.csv"


def lector():
    """Lee el puerto serie en segundo plano, descartando líneas dañadas."""
    global error_puerto
    descartadas = 0
    try:
        with serial.Serial(PUERTO, BAUD, timeout=0.5) as s:
            time.sleep(2)                 # la Arduino se reinicia al abrir el puerto
            s.reset_input_buffer()
            s.readline()                  # la primera línea puede venir cortada
            t0 = None
            t_anterior = None
            seguidas = 0
            ultimo_dato = time.time()
            while not terminado.is_set():
                linea = s.readline().decode(errors="ignore").strip()
                try:
                    a, b = linea.split(",")
                    t_us, adc = int(a), int(b)
                except ValueError:
                    if datos_t and time.time() - ultimo_dato > 2:
                        print("Fin: la Arduino dejó de enviar datos")
                        break
                    continue

                # --- Validación: ADC en rango y tiempo coherente ---
                valida = 0 <= adc <= 1023
                if valida and t_anterior is not None:
                    dt = (t_us - t_anterior) & 0xFFFFFFFF
                    valida = 0 < dt < 100000          # entre muestras: menos de 0.1 s
                if not valida:
                    descartadas += 1
                    seguidas += 1
                    if seguidas < 20:
                        continue
                    # 20 seguidas "malas" = la Arduino se reinició: continuar el tiempo
                    t0 = (t_us - int(datos_t[-1] * 1e6)) & 0xFFFFFFFF if datos_t else t_us
                seguidas = 0
                t_anterior = t_us
                ultimo_dato = time.time()

                if t0 is None:
                    t0 = t_us
                t = ((t_us - t0) & 0xFFFFFFFF) / 1e6
                if t >= DURACION_S:
                    print(f"Fin: se completaron {DURACION_S} s")
                    break
                y = adc * 5.0 / 1023.0 if EN_VOLTS else adc
                with lock:
                    datos_t.append(t)
                    datos_y.append(y)
    except Exception as e:
        error_puerto = e
    finally:
        print(f"Líneas dañadas descartadas: {descartadas}")
        terminado.set()


def guardar_csv():
    global guardado
    if guardado:
        return
    with lock:
        filas = list(zip(datos_t, datos_y))
    with open(archivo, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["t_s", "volts" if EN_VOLTS else "adc"])
        w.writerows(filas)
    guardado = True
    print(f"Guardado: {archivo}  ({len(filas)} muestras)")


# ---------------- Gráfica ----------------
fig, ax = plt.subplots(figsize=(11, 5))
(linea,) = ax.plot([], [], lw=0.8)
ax.set_ylim(Y_MIN, Y_MAX)
ax.set_xlim(0, VENTANA_S)
ax.set_xlabel("tiempo (s)")
ax.set_ylabel("voltaje (V)" if EN_VOLTS else "ADC (0–1023)")
ax.grid(True, alpha=0.3)
titulo = ax.set_title("Esperando datos...")


def actualizar(_):
    if error_puerto is not None:
        titulo.set_text(f"Error en el puerto: {error_puerto}")
        return (linea,)

    if terminado.is_set():
        # Medición terminada: mostrar todo y guardar
        with lock:
            linea.set_data(datos_t, datos_y)
        ax.set_xlim(0, DURACION_S)
        titulo.set_text(f"Medición completa ({DURACION_S} s) — guardada en {archivo}")
        guardar_csv()
        ani.event_source.stop()
        return (linea,)

    with lock:
        if not datos_t:
            return (linea,)
        n = int(VENTANA_S * 1100)          # puntos aprox. de la ventana visible
        t = datos_t[-n:]
        y = datos_y[-n:]
    t_actual = t[-1]
    linea.set_data(t, y)
    ax.set_xlim(max(0, t_actual - VENTANA_S), max(VENTANA_S, t_actual))
    titulo.set_text(f"EMG en vivo — {t_actual:5.1f} / {DURACION_S} s")
    return (linea,)


hilo = threading.Thread(target=lector, daemon=True)
hilo.start()

ani = FuncAnimation(fig, actualizar, interval=50, cache_frame_data=False)
plt.tight_layout()
plt.show()

# Si cierras la ventana antes de tiempo, se guarda lo que se alcanzó a medir
terminado.set()
hilo.join(timeout=2)
if datos_t:
    guardar_csv()
