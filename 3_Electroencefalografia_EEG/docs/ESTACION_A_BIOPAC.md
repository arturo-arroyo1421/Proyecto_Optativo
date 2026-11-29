# Estación A — BIOPAC

## Objetivo

Obtener un registro EEG real de actividad espontánea y documentar la configuración instrumental.

## Actividad

1. Preparar al voluntario, limpiar la zona de contacto y colocar los electrodos según el montaje indicado (derivación occipital/parietal, p. ej. $O_1\text{--}O_2$ o $P_z\text{--}O_z$ con referencia en mastoides/lóbulo de la oreja).
2. Verificar la impedancia de contacto y confirmar que el canal esté configurado para EEG.
3. Registrar aproximadamente 30 s alternando condiciones de **ojos abiertos** y **ojos cerrados** (o según el protocolo indicado en sesión).
4. Verificar que el registro no esté saturado y que puedan distinguirse trenes de ondas alfa ($8\text{--}13\text{ Hz}$) al cerrar los ojos.
5. Anotar:
   - derivación o montaje (Sistema 10-20);
   - frecuencia de muestreo ($F_s$);
   - filtros analógicos/digitales activos;
   - ganancia o escala;
   - unidades ($\mu\text{V}$).
6. Guardar o exportar el registro con un nombre trazable (`biopac_equipoX.csv`).
7. Seleccionar segmentos representativos de ojos abiertos y ojos cerrados y aplicarles el análisis espectral común.

## Producto

Registro experimental + datos de configuración + columna BIOPAC de la plantilla comparativa.