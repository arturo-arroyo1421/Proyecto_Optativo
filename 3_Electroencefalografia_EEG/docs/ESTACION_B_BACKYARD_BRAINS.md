# Estación B — Backyard Brains

## Objetivo

Registrar respuestas evocadas (potenciales relacionados con eventos) mediante el sistema Backyard Brains y documentar su configuración instrumental.

## Actividad

1. Preparar al voluntario y colocar los electrodos según el montaje indicado para el módulo de EEG / potenciales evocados (p. ej. corteza occipital para estímulos visuales o corteza auditiva/central para estímulos auditivos).
2. Configurar la entrada de marcadores de eventos (triggers) para sincronizar cada estímulo presentado.
3. Registrar una serie de ensayos repetidos ante el estímulo sensorial.
4. Verificar visualmente la calidad del trazo continuo y descartar épocas con artefactos severos de parpadeo o movimiento.
5. Anotar:
   - montaje de electrodos;
   - frecuencia de muestreo;
   - filtros activos y ganancia del amplificador;
   - tipo de estímulo y número de repeticiones promediadas.
6. Guardar o exportar la señal y los tiempos de los marcadores (`backyard_brains_equipoX.csv`).
7. Extraer ventanas temporales alrededor de cada estímulo, aplicar **promediado coherente** para mejorar la relación señal-ruido (SNR) y medir latencia y amplitud del componente evocado.

## Producto

Registro experimental + datos de configuración + columna Backyard Brains de la plantilla comparativa.