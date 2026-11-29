# Git en la práctica EEG

## ¿Por qué usar Git?

En una práctica experimental el resultado final no aparece de una sola vez.
El análisis cambia conforme se incorporan nuevas señales, mediciones y correcciones.

Git permite conservar:

- qué cambió;
- cuándo cambió;
- por qué cambió;
- versiones anteriores;
- evolución del análisis.

## Secuencia mínima sugerida

Después de PhysioNet:

```bash
git add .
git commit -m "Agrega analisis espectral del EEG de referencia PhysioNet"