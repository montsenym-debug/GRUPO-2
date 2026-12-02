# Informe de fallos y propuestas de mejora · Grupo 2

**Integrantes:** Mar Montseny· Paula Paniagua. Rocío Rayo Cortés.
**Estado:** informe parcial con los retos 1, 2 y 3. Los retos 4 y 5 (imágenes) se añadirán en la próxima sesión.

## 1. Qué hemos analizado

- Carpeta de imágenes: `dataset_clean` (fotos etiquetadas del proyecto), guardada en local, fuera del repositorio. Se usará en los retos 4 y 5.
- Excel (versión del campus virtual): `matIA-Data Set.xlsx`, con la hoja Materiales (208 filas), la hoja Cajas (12 filas) y 9 hojas de composición de caja, más una hoja «Caja» vacía.
- Fecha y comando ejecutado: 02/12/2026, desde la raíz del repositorio con `config_local.py` apuntando a los datos reales:
  `py -3 retos/reto0_comprobar.py` · `py -3 retos/reto1_contar.py` · `py -3 retos/reto2_depurar.py` · `py -3 retos/reto3_cajas.py`

## 2. Resultados principales

### Reto 1 · Recuento de la hoja Materiales (sin depurar)

208 registros.

| Columna | Valores distintos | Vacíos | Repetidos | Comparaciones (ingenuo) | Pasos (diccionario) |
|---|---|---|---|---|---|
| id_material | 208 | 0 | 0 | 64.792 | 208 |
| codigo_material | 206 | 2 | 0 | 64.558 | 208 |
| Descripción (categoría) | 79 | 26 | 29 | 26.168 | 208 |

- Con la columna de códigos repetida 50 veces (10.400 valores), el recuento ingenuo tarda 0,1727 s y el diccionario 0,0012 s: unas **140 veces más rápido**.
- El ingenuo hace del orden de n × k comparaciones; el diccionario, una sola pasada (n pasos).
- **Categorías «repetidas» que no son un error:** una categoría es un tipo de instrumento (por ejemplo, «PORTA» o «CLAN VASCULAR»), y es normal que varios materiales distintos sean del mismo tipo. Lo que no debería repetirse son los ids ni los códigos, y en la tabla real no se repite ninguno.

### Reto 2 · Qué cambia al depurar

| Indicador | Antes | Después de normalizar |
|---|---|---|
| Códigos distintos (sin vacíos) | 206 | 206 |
| Códigos vacíos | 2 | 2 |
| Códigos repetidos | 0 | 0 |
| Categorías distintas | 79 | 79 |
| Materiales sin categoría | 26 | 26 |

- **1 código cambia al normalizar:** tenía un espacio al final.
- **15 códigos con un formato distinto del habitual** (2 letras, 3 cifras y 1 letra): números largos, códigos con guiones y nombres de fabricante como «CONMED».
- **Ninguna categoría** se diferenciaba solo por espacios, mayúsculas o tildes.
- **Posibles erratas:** `parecidas` hizo **3.081 comparaciones** (79 · 78 / 2) y propone **16 parejas** con parecido ≥ 0,85. Unas parecen erratas: «PINZA BAKEY» – «PINZA DE BAKEY» (0,88), «TIJERA MAR» – «TIJERAS MAR» (0,95), «TIJERA MEC» – «TIJERAS MEC» (0,95), «DISECTOR BABY-MIXTER» – «DISECTOR MIXTER» (0,86). Otras son **instrumentos distintos**: «C/D» y «S/D» (con y sin dientes; 4 parejas), «MANGO BISTURI 3», «4» y «4L» (3 parejas), «RECTO MED» y «RECTO PEQ». Las 4 parejas «TIJERA MAC / MAR / MEC» las tiene que aclarar el hospital.
- **Errata que el método no detecta:** «KOTCHER» (por «KOCHER») aparece así en todas sus apariciones, así que no tiene pareja correcta con la que compararse.
- **1 descripción repetida** en dos materiales distintos: «PINZA AGARRE LAPAROSCOPICA».

### Reto 3 · Piezas por caja

| Caja | Líneas válidas | Piezas calculadas | Total escrito en la hoja | ¿Está en la hoja Cajas? |
|---|---|---|---|---|
| CG-LAPAROTOMIA | 95 | 146 | 146 | sí |
| CG-TIROIDES | 46 | 66 | 66 | sí |
| CG-APENDICE | 37 | 52 | 52 | **no** |
| CG-BASICA | 35 | 49 | 49 | sí |
| CG-HERNIA | 33 | 46 | 46 | sí |
| CG-LPS_OBESIDAD | 30 | **40** | **43** | sí |
| CG-AMBULATORIA | 14 | 23 | 23 | sí |
| CG-LPS_O_LAPAROSCOPIA | 20 | 21 | 21 | sí |
| CG-FISTULA | 20 | **20** | **21** | sí |

- **463 piezas** en total · **179 de 208 materiales** están en alguna caja · **29 materiales** no están en ninguna.
- Códigos de caja **repetidos** en la hoja Cajas: CG-FISTULA y CG-LAPAROTOMIA.
- Caja con composición que **no está** en la hoja Cajas: CG-APENDICE.
- Incidencias: 9 filas de total mezcladas con los datos, 4 referencias que no existen en Materiales y 1 código de caja con espacios o minúsculas.

## 3. Fallos encontrados

| N.º | Fallo | Evidencia (archivo, código o cifra concreta) | Elementos afectados | Gravedad |
|---|---|---|---|---|
| 1 | El total escrito de la caja no coincide con la suma de sus líneas | reto3_cajas.py: CG-LPS_OBESIDAD 40 calculadas y 43 escritas · CG-FISTULA 20 y 21 | 2 de 9 cajas, 4 piezas sin explicar | Alta: el recuento de la caja sería incorrecto |
| 2 | Líneas de caja que citan un material que no existe en la hoja Materiales | reto3_cajas.py: 4 referencias que no existen | 4 líneas de caja | Alta: esas piezas no se pueden identificar ni contar |
| 3 | La hoja Cajas no coincide con las hojas de composición | reto3_cajas.py: CG-FISTULA y CG-LAPAROTOMIA repetidas; CG-APENDICE no aparece | 3 de 9 cajas | Media: obliga a corregir a mano la lista de cajas |
| 4 | Totales escritos a mano dentro de los datos | reto3_cajas.py: 9 filas de total | 9 de 9 cajas | Media: hay que reconocerlas para no sumarlas |
| 5 | Materiales sin categoría | reto1 y reto2: 26 de 208 materiales sin categoría (13 %) | 26 materiales | Media: no se pueden agrupar por tipo |
| 6 | Posibles erratas en las categorías | reto2_depurar.py: 16 parejas con parecido ≥ 0,85 (por ejemplo, «PINZA BAKEY» – «PINZA DE BAKEY»), y «KOTCHER» en lugar de «KOCHER» | 16 parejas por revisar, unas 4 erratas probables | Media: un mismo instrumento se contaría como dos tipos |
| 7 | Códigos con formato distinto del habitual del fabricante | reto2_depurar.py: 15 códigos | 15 de 206 códigos (7 %) | Media: hay que confirmar si son correctos |
| 8 | Materiales que no están en ninguna caja | reto3_cajas.py: 29 de 208 | 29 materiales | Baja: puede ser correcto (material suelto), pero hay que confirmarlo |
| 9 | Espacios y minúsculas en códigos | reto2: 1 código de material con espacio · reto3: 1 código de caja con espacios o minúsculas | 2 códigos | Baja: de forma, se arregla normalizando |
| 10 | Materiales sin código | reto1: codigo_material tiene 2 valores vacíos | 2 de 208 materiales | Alta: sin código no se puede enlazar con las cajas ni con las fotos |

## 4. Propuestas de mejora

| N.º de fallo | Propuesta | Quién la haría (hospital, etiquetado, equipo técnico) | Cómo comprobaríamos que funciona |
|---|---|---|---|
| 1 | Revisar las líneas de esas dos cajas y calcular el total con una fórmula, no a mano | Hospital | reto3: piezas calculadas = total escrito en las 9 cajas |
| 2 | Dar de alta esos materiales o corregir la referencia; usar siempre el id_material en las hojas de caja | Hospital | reto3: 0 referencias que no existen |
| 3 | Un único código por caja en la hoja Cajas, siempre escrito igual, y añadir CG-APENDICE | Hospital | reto3: 0 cajas repetidas y 0 cajas que no están en la hoja Cajas |
| 4 | Quitar las filas de total de los datos (calcularlo fuera de la hoja) | Hospital | reto3: 0 filas de total mezcladas |
| 5 | Completar la categoría de los 26 materiales | Hospital | reto1: 0 vacíos en la categoría |
| 6 | Que una persona de quirófano o esterilización confirme cuáles son erratas y unificarlas | Hospital | reto2: solo quedan parejas que son instrumentos distintos |
| 7 | Confirmar los 15 códigos con el fabricante o el catálogo | Hospital | reto2: lista revisada de códigos con formato distinto |
| 8 | Confirmar si esos 29 materiales deberían estar en alguna caja | Hospital | reto3: materiales sin caja revisados uno a uno |
| 9 | Normalizar los códigos al introducirlos | Equipo técnico | reto2 y reto3: 0 códigos que cambian al normalizar |
| 10 | Asignar un código a los 2 materiales que no lo tienen | Hospital | reto1: los vacíos de codigo_material bajan a 0 |

## 5. Cómo lo hemos comprobado

- assert que pasan: las pruebas de `reto1_contar.py`, `herramienta/normalizar.py`, `reto2_depurar.py` y `reto3_cajas.py` (casos presente, ausente y vacío).
- Con los datos de ejemplo, los tres retos dan los valores esperados de `docs/RETOS.md`: 508 comparaciones frente a 19 pasos; 16 → 14 categorías y 91 comparaciones; CG-A 8 frente a 12 y CG-B 7 frente a 8.
- Cifras comprobadas a mano:
  - 79 · 78 / 2 = 3.081 parejas;
  - 179 + 29 = 208 materiales;
  - la diferencia de las cajas que no cuadran es 3 + 1 = 4 piezas, igual que las 4 referencias que no existen.
  - Revision del informe: Rocío ha revisado las cifras y la gravedad de los fallos.

## 6. Límites de la herramienta

(Se completa con los retos 4 y 5.) Por ahora:
- `parecidas` propone parejas, pero no sabe si son el mismo instrumento.
- `parecidas` no encuentra una errata que esté mal escrita en todas sus apariciones (por ejemplo, «KOTCHER RECTO MED» y «KOTCHER RECTO PEQ»).
- `parecidas` compara todas las parejas, con coste cuadrático.

## 7. Uso de IA

Hemos usado Claude (Anthropic) para entender dudas, para escribir código y para redactar el informe:
- **Reto 1:** usamos la IA para resolver dudas y para redactar algún apartado.
- **Retos 2 y 3:** las funciones las escribió la IA. Nosotras las comprobamos con los `assert` y con los valores esperados de los datos de ejemplo antes de usar los datos reales.
- **Informe:** la IA nos ayudó a redactarlo a partir de las salidas de nuestros programas.
- **Datos:** no pasamos el Excel del hospital a la IA. Sí le enseñamos una vez una captura de la salida de los retos con los datos reales (cifras y nombres de categorías) para que nos ayudara con el informe. Desde entonces solo le pasamos datos de ejemplo.
