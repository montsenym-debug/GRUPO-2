# Informe de fallos y propuestas de mejora · Grupo 2

## 1. Qué hemos analizado

- Carpeta de imágenes: dataset_clean
- Excel (versión del campus virtual): matIA-Data Set.xlsx
- Fecha y comando ejecutado: 1 de diciembre de 2026 · `python3 retos/reto1_contar.py`

## 2. Resultados principales

### Reto 1 · Recuento de la hoja Materiales

La hoja Materiales tiene 208 registros.

| Columna | Valores distintos | Vacíos | Repetidos |
|---|---|---|---|
| id_material | 208 | 0 | 0 |
| codigo_material | 206 | 2 | 0 |
| Descripcion_material | 79 | 26 | 29 |

- Comparaciones del método ingenuo frente a pasos del diccionario (columna de ids): 64.792 frente a 208.
- Tiempo con 10.400 valores: 0,0550 s (ingenuo) frente a 0,0004 s (diccionario).
- Ids repetidos: ninguno. Códigos repetidos: ninguno.

**¿Por qué hay categorías «repetidas» que no son un error?**
Un id o un código identifica un material concreto, así que debería ser único, y en los datos reales no se repite ninguno. Una categoría como «PORTA» o «CLAN VASCULAR» describe un tipo de instrumento, y es normal que varios materiales distintos pertenezcan al mismo tipo. Por eso aparece muchas veces sin que sea un fallo.

### Reto 2

(pendiente)

### Reto 3

(pendiente)

## 3. Fallos encontrados

Un fallo por fila. Gravedad: alta (rompe la traza o puede hacer que no se cuente una pieza), media (obliga a corregir a mano), baja (de forma).

| N.º | Fallo | Evidencia (archivo, código o cifra concreta) | Elementos afectados | Gravedad |
|---|---|---|---|---|
| 1 | Materiales sin código | Reto 1: codigo_material tiene 2 valores vacíos | 2 de 208 materiales | Alta: sin código no se puede enlazar con las cajas ni con las fotos |
| 2 | Materiales sin descripción | Reto 1: Descripcion_material tiene 26 valores vacíos | 26 de 208 materiales (12,5 %) | Media: hay que completarlos a mano |

## 4. Propuestas de mejora

| N.º de fallo | Propuesta | Quién la haría (hospital, etiquetado, equipo técnico) | Cómo comprobaríamos que funciona |
|---|---|---|---|
| 1 | Asignar un código a los 2 materiales que no lo tienen | Hospital | Volver a ejecutar el reto 1 y ver que los vacíos de codigo_material bajan a 0 |
| 2 | Rellenar la descripción de los 26 materiales que no la tienen | Hospital | Volver a ejecutar el reto 1 y ver que los vacíos de Descripcion_material bajan a 0 |

## 5. Cómo lo hemos comprobado

- assert que pasan: reto 1 (`contar_diccionario` y `repetidos`).
- Cifras comprobadas a mano y con qué comando: con los datos de ejemplo salen los valores esperados del Anexo A (18 ids distintos, repetido ej013, 17 códigos distintos con 1 vacío, repetido QF200R, 508 comparaciones frente a 19 pasos) · `python3 retos/reto1_contar.py`.

## 6. Límites de la herramienta

(pendiente: se completa con los retos 4 y 5)

## 7. Uso de IA

Hemos usado IA para entender, no para resolver datos del hospital. Preguntamos cómo funciona `dict.get`, cómo ejecutar el reto desde el terminal de VS Code, cómo configurar `config_local.py` con las rutas, y cómo hacer commit y push. Lo comprobamos con los `assert` y con los valores esperados del Anexo A. No se pasó ningún dato del hospital a la IA.