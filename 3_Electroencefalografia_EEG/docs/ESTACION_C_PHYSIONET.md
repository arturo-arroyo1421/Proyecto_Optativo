# Estación C — Procedimiento de análisis EEG con PhysioNet

## Objetivo

Validar el procedimiento de filtrado y análisis espectral que después se aplicará a los registros experimentales de BIOPAC y Backyard Brains.

## Datos de PhysioNet

Para esta práctica se utilizará un registro de la **Sleep-EDF Database Expanded** (o la base de datos EEG asignada en PhysioNet).

Base de datos:

https://physionet.org/content/sleep-edfx/1.0.0/

El programa está configurado para trabajar con un segmento de referencia (canal `Fpz-Cz`, $F_s = 100\text{ Hz}$).

## Actividad

1. Abrir el registro asignado con `src/visualizar_physionet.py`.
2. Anotar:
   - identificador anónimo del registro;
   - canal (`Fpz-Cz`);
   - frecuencia de muestreo ($100\text{ Hz}$);
   - unidades ($\mu\text{V}$).
3. Seleccionar un segmento de aproximadamente 10 a 30 s con:
   - línea basal razonablemente estable;
   - ausencia de saturación o artefactos grandes de movimiento.
4. Aplicar filtrado digital pasabanda ($0.5\text{--}45\text{ Hz}$) y calcular la Densidad Espectral de Potencia (PSD).
5. Obtener la frecuencia dominante ($\text{Hz}$) y la potencia relativa (%) en las bandas Delta ($0.5\text{--}4\text{ Hz}$), Theta ($4\text{--}8\text{ Hz}$), Alfa ($8\text{--}13\text{ Hz}$) y Beta ($13\text{--}30\text{ Hz}$).
6. Evaluar:
   - estabilidad de línea basal;
   - presencia de componentes lentos o rápidos;
   - ruido de red ($60\text{ Hz}$) y artefactos oculares (EOG).
7. Completar únicamente la columna PhysioNet de la plantilla.

## Producto

Primera versión del reporte comparativo EEG.