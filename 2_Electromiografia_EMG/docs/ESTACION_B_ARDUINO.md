# Estación B — Arduino

## Objetivo

Registrar EMG de superficie con un sistema construido por el equipo y aplicar el mismo
procedimiento que en la estación A.

## Seguridad

Usen sólo el montaje revisado por el profesor. Un sistema conectado a una persona requiere
alimentación, aislamiento y protección adecuados. **No conecten un montaje corporal no
evaluado a una computadora alimentada desde la red** (usen la laptop con batería,
desconectada del cargador).

## Cadena de adquisición

```text
electrodos → sensor EMG analógico → A0 del Arduino (ADC 10 bits, 0–5 V)
           → puerto serie (500 000 baud, "t_us,adc")
           → src/emg_grafica.py → emg_AAAAMMDD_HHMMSS.csv
```

- Programa de la placa: `arduino/EMGAn/EMGAn.ino` (1000 muestras/s).
- Programa de la computadora: `src/emg_grafica.py` (gráfica en vivo; guarda `t_s,adc`).
  Antes de usarlo revisen `PUERTO`, `DURACION_S` y cierren el Monitor Serie del Arduino IDE.

## Actividad

1. Montar el sensor y colocar los electrodos sobre el **mismo músculo** que en Vernier.
2. Verificar en la gráfica en vivo que el reposo sea plano y las contracciones se distingan.
3. Registrar ~50 s con el protocolo de contracciones.
4. Anotar: modelo del sensor, placa Arduino, alimentación del sensor y de la computadora,
   longitud y tipo de cables.
5. Aplicar el procedimiento común con `notebooks/02_arduino.ipynb`.

## Notas de la sesión del 28/09/2026

- Se guardaron cinco archivos; el único completo es `132928` (50 s). `132348` no tiene señal
  (todo en 0) y los otros tres son pruebas interrumpidas.
- La señal está dominada por **interferencia de 120 Hz** (y armónicos de 60 Hz), con
  ~180 cuentas pico a pico, mayor que la propia EMG.
- `EMGAn.ino` tiene una línea incompleta (`if (++contador )`, sin cuerpo) y una constante
  sin usar (`ENVIAR_CADA`). Tal como está, se saltaría la impresión del tiempo una de cada
  256 muestras; los datos no muestran esas pérdidas, así que la versión cargada en la placa
  probablemente era otra. Conviene corregirla y registrar qué versión se usa.

## Producto

Registro experimental + datos de configuración + columna Arduino del reporte comparativo.
