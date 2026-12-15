# Práctica de Análisis de Redes Sociales con Gephi
## El bulo del agua contaminada de Puerto Vera

> **Caso (ficticio):** Puerto Vera es la ciudad imaginaria de *El Faro de Puerto Vera*, el medio simulado del proyecto NewsroomLab IA. Dos semanas después del corte de agua del 2 de octubre de 2026, circula en redes sociales el bulo de que el agua del grifo de El Varadero y Los Molinos sigue contaminada y que AGUAVERA, la empresa municipal de aguas, lo oculta. Hemos recogido quién retuitea o menciona a quién durante 48 horas (19 y 20 de octubre). Todas las cuentas y los datos son inventados. Más contexto sobre la ciudad en la [enciclopedia de Puerto Vera](https://javicanton.github.io/ui1_farodigital/puerto-vera.html).

**Objetivo:** visualizar la red e identificar quién ocupa posiciones clave en la difusión del bulo y de su desmentido, aplicando los conceptos básicos del ARS: grado, intermediación, PageRank, componentes, modularidad y layouts.

**Duración estimada:** 90 minutos.

**Materiales complementarios:** [pieza interactiva de El Faro](https://javicanton.github.io/practica_SNA/) y [cuaderno de Python en Google Colab](https://colab.research.google.com/github/javicanton/practica_SNA/blob/main/notebooks/practica_SNA_colab.ipynb).
**Software:** Gephi 0.10 o posterior (gratuito, [gephi.org](https://gephi.org)). Los menús se indican en español con el nombre en inglés entre paréntesis, por si tienes la interfaz en inglés.

---

## 0. Los archivos

Descárgalos de la carpeta [`datos/`](../datos/) del repositorio.

| Archivo | Contenido |
|---|---|
| `nodos.csv` | 185 cuentas con sus atributos |
| `aristas.csv` | 896 interacciones dirigidas y ponderadas |
| `red_bulo_puertovera.gexf` | La misma red en formato nativo de Gephi (plan B si falla la importación de CSV) |

**Atributos de los nodos (`nodos.csv`)**

| Columna | Significado |
|---|---|
| `Id` | Identificador único (n001, n002...) |
| `Label` | Nombre de la cuenta (@...) |
| `tipo_cuenta` | Verificador, Medio de comunicación, Institución, Colectivo vecinal, Particular, Automatizada |
| `grupo_original` | Comunidad a la que pertenece la cuenta (la "verdad" con la que compararemos la modularidad) |
| `postura_bulo` | Comparte, Desmiente o Neutral |
| `seguidores` | Número de seguidores |
| `antiguedad_dias` | Días desde que se creó la cuenta |
| `verificada` | Sí / No |

**Aristas (`aristas.csv`):** `Source` retuitea o menciona a `Target`. La dirección indica hacia dónde va la atención. `Weight` es el número de veces que ocurrió.

---

## 1. Importar los datos

1. Abre Gephi y crea un proyecto nuevo: **Archivo > Nuevo proyecto** (*File > New Project*).
2. Ve a la pestaña **Laboratorio de datos** (*Data Laboratory*).
3. **Importar nodos:** pulsa **Importar hoja de cálculo** (*Import Spreadsheet*) y elige `nodos.csv`.
   - Separador: **coma**. Tabla: **Tabla de nodos** (*Nodes table*). Codificación: **UTF-8**.
   - En el paso siguiente revisa los tipos de columna: `seguidores` y `antiguedad_dias` deben ser **Integer**; el resto, **String**.
   - En el informe final, elige **Nuevo espacio de trabajo** (*New workspace*).
4. **Importar aristas:** vuelve a **Importar hoja de cálculo** y elige `aristas.csv`.
   - Tabla: **Tabla de aristas** (*Edges table*). `Weight` como **Double** o **Integer**.
   - Desmarca la opción de crear nodos que falten (ya existen todos).
   - En el informe final, elige **Añadir al espacio de trabajo existente** (*Append to existing workspace*). **Este paso es crítico:** si eliges un espacio nuevo, tendrás aristas sin atributos de nodo.
5. Comprueba en la esquina superior derecha de la **Vista general** (*Overview*): **Nodos: 185, Aristas: 896**, grafo **dirigido**.

> 💡 Si algo falla, abre directamente `red_bulo_puertovera.gexf` con **Archivo > Abrir**.

---

## 2. Primer vistazo: la "bola de pelo"

Ve a **Vista general**. Verás un cuadrado de puntos sin sentido. Esto es normal: Gephi coloca los nodos al azar. **Una red sin layout no dice nada.**

Pregunta para el alumnado: *¿qué se puede afirmar de esta red ahora mismo?* (Respuesta: casi nada.)

---

## 3. Layouts: dar forma a la red

Panel **Distribución** (*Layout*), abajo a la izquierda.

### 3.1. ForceAtlas 2 (el más usado)
1. Selecciona **ForceAtlas 2** y ajusta:
   - **Escalado** (*Scaling*): 10
   - Marca **Evitar el solapamiento** (*Prevent Overlap*) solo al final (ver paso 4)
   - Marca **Disuadir hubs** (*Dissuade Hubs*) para separar mejor los grupos
   - **Influencia del peso de las aristas** (*Edge Weight Influence*): 1
2. Pulsa **Ejecutar** (*Run*). Espera a que la red se estabilice (unos segundos) y pulsa **Parar** (*Stop*).
3. Si los grupos quedan muy apretados, sube el **Escalado** y vuelve a ejecutar.
4. Activa **Evitar el solapamiento**, ejecuta unos segundos más y para.

**Lógica del algoritmo:** los nodos se repelen como imanes y las aristas los atraen como muelles. Los nodos muy conectados entre sí acaban juntos. Por eso **los grupos visibles ya sugieren comunidades**, antes de calcular nada.

### 3.2. Comparar con otros layouts (opcional, 10 min)
Prueba **Fruchterman Reingold** y **Yifan Hu** y vuelve a ForceAtlas 2. Discute: *¿cambia la estructura o solo el aspecto?* Los layouts no son "la verdad": son una interpretación espacial. La posición exacta de un nodo no significa nada; la **proximidad relativa** sí.

### 3.3. Ajustes finales
- **Noverlap:** elimina solapamientos residuales.
- **Ajuste de etiquetas** (*Label Adjust*): úsalo cuando muestres etiquetas.

---

## 4. Estadísticas: calcular las métricas

Panel **Estadísticas** (*Statistics*), a la derecha. Ejecuta, en este orden:

| Métrica | Botón en Gephi | Qué calcula |
|---|---|---|
| Grado medio | **Grado medio** (*Average Degree*) | Grado de entrada, de salida y total de cada nodo |
| Grado medio ponderado | **Grado medio con pesos** (*Avg. Weighted Degree*) | Igual, sumando pesos |
| Diámetro | **Diámetro de la red** (*Network Diameter*) | Diámetro, longitud media de camino, **intermediación**, **cercanía** y excentricidad. Elige **Dirigido** |
| Densidad | **Densidad del grafo** (*Graph Density*) | Proporción de vínculos existentes sobre los posibles |
| Componentes | **Componentes conexos** (*Connected Components*) | Subredes desconectadas entre sí |
| PageRank | **PageRank** | Importancia según la importancia de quien te enlaza |
| Modularidad | **Modularidad** (*Modularity*) | Detección de comunidades (Louvain). Deja **Resolución = 1.0** y marca **Usar pesos** |

Todos los resultados se guardan como nuevas columnas en el **Laboratorio de datos**. Allí puedes ordenar por cualquier columna haciendo clic en su cabecera.

---

## 5. Apariencia: que la red hable

Panel **Apariencia** (*Appearance*), arriba a la izquierda. Tiene dos modos: **Partición** (categorías, colores distintos) y **Ranking** (valores numéricos, degradado o tamaño).

### 5.1. Tamaño por grado de entrada
**Nodos > Tamaño (icono de círculos) > Ranking > Grado de entrada** (*In-Degree*). Mínimo 5, máximo 40. **Aplicar**.
Ahora los nodos más grandes son los que más retuits o menciones reciben.

### 5.2. Color por comunidad detectada
**Nodos > Color (icono de paleta) > Partición > Modularity Class**. **Aplicar**.

### 5.3. Aristas
**Aristas > Color > Unique** en gris claro, o hereda el color del nodo de origen en **Previsualización** (paso 8).

### 5.4. Etiquetas
En la barra inferior de la **Vista general**, activa las etiquetas (icono **T**) y ajusta su tamaño **proporcional al nodo**. Pasa **Ajuste de etiquetas** si se solapan.

---

## 6. Interpretar: preguntas guiadas

### 6.1. Centralidad de grado
Cambia el tamaño entre **Grado de entrada**, **Grado de salida** y **Grado total**.
- *¿Qué cuenta recibe más atención?*
- *¿Quiénes tienen mucho grado de salida pero casi nada de entrada?* Fíjate en su `tipo_cuenta` y su `antiguedad_dias` en el Laboratorio de datos.

### 6.2. PageRank frente a grado
Pon el tamaño por **PageRank**.
- *¿Por qué una cuenta puede tener mucho grado de entrada y no tanto PageRank, o al revés?*
- Pista: PageRank no cuenta cuántos te enlazan, sino **quién**. Un retuit de una cuenta con poca importancia aporta poco.

### 6.3. Intermediación (*betweenness*)
Pon el tamaño por **Centralidad de intermediación** (*Betweenness Centrality*).
- *¿Qué nodos crecen mucho respecto a su grado?* Son los **puentes**: conectan comunidades que de otro modo estarían separadas.
- Busca a la cuenta que conecta el grupo vecinal de Los Molinos con la comunidad conspirativa. *¿Qué papel juega en la difusión del bulo?*
- *¿Hay algún puente inesperado, una cuenta "anónima" con pocas conexiones pero alta intermediación?*

### 6.4. Componentes conexos
- *¿Cuántos componentes tiene la red?* *¿Qué es el pequeño grupo separado?* (Mira su `grupo_original`.)
- *¿Qué significa un nodo con grado 0?*

### 6.5. Modularidad y comunidades
- Anota el **valor de modularidad** y el **número de comunidades**. Una modularidad por encima de 0,4 suele indicar una estructura comunitaria clara.
- Compara la columna **Modularity Class** con `grupo_original` (colorea primero por una y luego por otra). *¿Coinciden? ¿Qué comunidades "originales" ha fusionado el algoritmo y por qué?*
- Vuelve a ejecutar Modularidad con **Resolución = 0,5** y luego **2,0**. *¿Qué ocurre con el número de comunidades?* La resolución es una decisión del analista, no un dato.

### 6.6. La postura ante el bulo
Colorea por **Partición > postura_bulo**.
- *¿El bulo y el desmentido circulan por los mismos sitios?* *¿Hay comunidades donde convivan ambas posturas?*
- *¿Qué comunidades estratégicas debería priorizar la sección de Verificación de El Faro para que el desmentido llegue a quien recibió el bulo?*

---

## 7. Filtros

Panel **Filtros** (*Filters*), a la derecha. Arrastra un filtro al área de **Consultas** (*Queries*) y pulsa **Filtrar** (*Filter*).

1. **Topología > Componente gigante** (*Giant Component*): oculta el club de lectura y las cuentas aisladas. Úsalo para la visualización final.
2. **Topología > Rango de grado** (*Degree Range*): muestra solo los nodos con grado ≥ 10. Te quedas con el "esqueleto" de la red.
3. **Atributos > Partición > tipo_cuenta**: selecciona solo **Automatizada**. *¿Hacia quién apuntan todas sus aristas?*
4. **Atributos > Partición > postura_bulo**: muestra solo **Comparte**. Es la subred del bulo.

> Para quitar un filtro, pulsa **Filtrar** de nuevo para desactivarlo o elimina la consulta.

---

## 8. Previsualización y exportación

1. Pestaña **Previsualización** (*Preview*).
2. Ajustes recomendados:
   - **Nodos:** grosor de borde 0.
   - **Etiquetas de nodo:** activar **Mostrar etiquetas**, **Tamaño proporcional**, fuente de 12 pt.
   - **Aristas:** **Curvas** activado, **Grosor** 0,5, **Color: origen** (*source*), **Opacidad** 50 %.
   - **Flechas:** tamaño 2 (o 0 si satura demasiado).
3. Pulsa **Actualizar** (*Refresh*).
4. **Exportar** (*Export*): **SVG** o **PDF** si vas a editar en Illustrator o Inkscape; **PNG** a 4000 px de ancho para presentaciones.

---

## 9. Entregable

Un documento breve con:
1. La visualización final (componente gigante, color por comunidad, tamaño por la métrica que elijas justificándola).
2. Una tabla con las **5 cuentas más centrales** según grado de entrada, PageRank e intermediación.
3. Respuestas a las preguntas de la sección 6 (máximo 400 palabras).
4. Una recomendación de 100 palabras: *si fueras la sección de Verificación de El Faro, ¿con qué tres cuentas contactarías primero para frenar el bulo y por qué?*

---

## 10. Glosario rápido

| Concepto | Definición breve |
|---|---|
| **Nodo** | Actor de la red (aquí, una cuenta) |
| **Arista** | Vínculo entre dos nodos (aquí, un retuit o mención) |
| **Red dirigida** | Las aristas tienen sentido: A→B no es lo mismo que B→A |
| **Peso** | Intensidad del vínculo (número de interacciones) |
| **Grado** | Número de vínculos de un nodo. De entrada (recibe), de salida (emite) |
| **Densidad** | Vínculos existentes / vínculos posibles |
| **Camino más corto** | Menor número de pasos entre dos nodos |
| **Diámetro** | El camino más corto más largo de la red |
| **Intermediación** | Cuántos caminos más cortos pasan por un nodo. Mide su papel de puente |
| **Cercanía** | Lo cerca que está un nodo, de media, del resto |
| **PageRank** | Importancia de un nodo según la importancia de quienes lo enlazan |
| **Componente conexo** | Subred en la que todos los nodos están conectados entre sí por algún camino |
| **Modularidad** | Medida (de -0,5 a 1) de lo bien que una red se divide en comunidades densas por dentro y escasas por fuera |
| **Layout** | Algoritmo que coloca los nodos en el espacio |

---

## Anexo para el profesorado

Incluye los resultados esperados (A), una interpretación de las métricas (B) y las respuestas a las preguntas de la práctica (C).

### A. Resultados esperados

*Calculados con NetworkX sobre los mismos datos. Gephi puede dar valores ligeramente distintos (la modularidad tiene un componente aleatorio y la intermediación se muestra sin normalizar), pero los rankings deben coincidir en lo esencial.*

**Datos generales**
- 185 nodos, 896 aristas, grafo dirigido y ponderado.
- Densidad ≈ 0,026. Grado medio ≈ 4,8.
- 5 componentes débilmente conexos: el gigante (176 nodos), el club de lectura (6) y 3 nodos aislados.
- En el componente gigante, tratado como no dirigido: diámetro 6, longitud media de camino ≈ 2,9.

**Centralidad**
- **Grado de entrada:** `@la_verdad_oculta` (63) destaca muy por encima del resto, seguida de `@elfaropv` (34), `@av_elvaradero` (27) y `@somos_losmolinos` (24).
- **Grado de salida:** lo dominan las 20 cuentas **Automatizadas** (10 aristas de salida cada una, menos de 60 días de antigüedad; solo reciben interacciones de otros bots). Es el patrón típico de amplificación artificial: inflan el grado de entrada de `@la_verdad_oculta`.
- **PageRank:** `@la_verdad_oculta` sigue primera, pero `@ayto_puertovera` sube al segundo puesto aunque su grado de entrada es menor. Recibe enlaces de cuentas importantes (medios, verificadores), no de bots. Los bots tienen un PageRank mínimo.
- **Intermediación (dirigida):** `@la_verdad_oculta`, `@elfaropv`, `@teresa92`, `@verifica_litoral` y `@profe_quimica_pv` en los primeros puestos.
  - `@teresa92` es el **puente inesperado**: una vecina con solo 9 vínculos que, por estar conectada al diario, es la tercera en intermediación.
  - `@profe_quimica_pv` une verificadores y vecinos de El Varadero.
  - `@tia_merche_63` es el puente entre el grupo vecinal de Los Molinos y la comunidad conspirativa (sube mucho si la intermediación se calcula como no dirigida).
  - `@periodista_ana_r` conecta medios con vecinos de El Varadero.

**Modularidad (Louvain, resolución 1, con pesos)**
- Modularidad ≈ 0,66 y unas 10 comunidades (incluidos el club de lectura y los 3 aislados, que cuentan como comunidad propia cada uno).
- Las comunidades detectadas reproducen casi exactamente `grupo_original`, con una excepción didáctica: **Conspiración y Bots se fusionan en una sola comunidad** (55 nodos). Buen punto de debate: el algoritmo detecta patrones de conexión, no la naturaleza de las cuentas.

### B. Interpretación de las métricas

**Medidas globales**

| Medida | Valor | Cómo leerlo |
|---|---|---|
| Densidad | 0,026 | Solo existe el 2,6 % de los vínculos posibles (896 de 34.040). Es lo normal en redes sociales: cada cuenta interactúa con muy pocas del total. |
| Grado medio | 4,84 | Cada cuenta difunde, de media, a unas 5 cuentas distintas. La media esconde una distribución muy desigual: unas pocas cuentas concentran la mayor parte de la atención. |
| Reciprocidad | 13,8 % | Pocas relaciones son mutuas. La atención fluye en una dirección: de muchas cuentas hacia unos pocos hubs. |
| Coeficiente de agrupamiento | 0,34 | Los vecinos de una cuenta suelen estar conectados entre sí. Es la huella de las comunidades. |
| Componentes | 5 | La conversación sobre el bulo es una sola red (176 cuentas). Lo que queda fuera no participa en ella. |
| Diámetro y camino medio | 6 y 2,9 | Cualquier cuenta está, de media, a menos de 3 pasos de cualquier otra. Un mensaje puede atravesar la red entera en muy pocos saltos: es el efecto *mundo pequeño*. |
| Modularidad | 0,66 | Muy alta (por encima de 0,4 se considera una estructura comunitaria clara). La conversación está fragmentada en grupos que hablan sobre todo entre sí. |

**Lo que dicen las centralidades, en conjunto**

- **Cada métrica responde a una pregunta distinta.** El grado de entrada dice quién recibe atención; el PageRank, quién recibe atención *de cuentas importantes*; la intermediación, quién controla el paso entre grupos. Una cuenta puede estar arriba en una y abajo en otra, y esa diferencia es lo más informativo.
- **La popularidad no equivale a centralidad.** La cuenta con más seguidores, `@gaceta_almadel` (57.210), es la 67.ª en intermediación, y `@eco_del_puerto` (37.758 seguidores) es la 176.ª. En esta conversación, tener muchos seguidores no ha servido para ocupar una posición clave.
- **El bulo tiene un centro y una periferia amplificada.** `@la_verdad_oculta` es primera en grado de entrada, PageRank, intermediación y cercanía. Pero una parte importante de su atención es artificial: 20 de las 63 cuentas que la difunden son bots.
- **El desmentido no tiene un único centro.** Se reparte entre `@elfaropv`, `@ayto_puertovera`, `@verifica_litoral` y `@aguavera`. Son cuentas con autoridad (alto PageRank), pero conectadas sobre todo entre sí y con El Varadero.

### C. Respuestas a las preguntas

**Sección 2. ¿Qué se puede afirmar de la red sin layout?**
Solo su tamaño (185 nodos, 896 aristas) y que es dirigida. La posición de cada nodo es aleatoria, así que no se puede decir nada sobre su estructura.

**Sección 3.2. ¿Cambia la estructura o solo el aspecto?**
Solo el aspecto. Quién está conectado con quién no cambia; cambian la forma y las distancias. Fruchterman Reingold tiende a una forma más redonda y uniforme, con los grupos menos separados; Yifan Hu y ForceAtlas 2 separan mejor las comunidades. Con cualquiera de ellos se ven los mismos grupos. Conclusión: no hay que interpretar la orientación ni las distancias absolutas, solo la proximidad relativa.

**6.1. ¿Qué cuenta recibe más atención?**
`@la_verdad_oculta`, con 63 cuentas que la retuitean o mencionan, casi el doble que `@elfaropv` (34). Su atención viene de la comunidad conspirativa (28 cuentas), de los bots (20), de vecinos de Los Molinos (11) y de 4 cuentas verificadoras que la mencionan para desmentirla. Este último dato recuerda que una mención no es un apoyo.

**6.1. ¿Quiénes tienen mucho grado de salida pero casi nada de entrada?**
Las 20 cuentas automatizadas: 10 aristas de salida cada una, entre 6 y 60 días de antigüedad y 150 seguidores como máximo. Las pocas interacciones que reciben vienen solo de otros bots: se retuitean entre ellas para parecer cuentas orgánicas. Es el patrón típico de la amplificación artificial.

**6.2. ¿Por qué una cuenta puede tener mucho grado de entrada y poco PageRank, o al revés?**
Porque PageRank pondera cada enlace por la importancia de quien lo da.
- *Sube en PageRank:* `@ayto_puertovera` pasa del 8.º puesto en grado de entrada al 2.º en PageRank, porque la enlazan medios, verificadores e instituciones. `@martallorente_pv` (la alcaldesa) salta del 109.º al 18.º: recibe pocos enlaces, pero del Ayuntamiento. `@verifica_litoral` sube del 9.º al 4.º.
- *Baja en PageRank:* `@periodista_ana_r` es la 5.ª en grado de entrada, pero la 20.ª en PageRank, porque la difunden muchos vecinos con poco peso en la red. `@av_elvaradero` baja del 3.º al 8.º por el mismo motivo.
- *Los bots:* su PageRank medio (0,0011) está por debajo de la mediana de la red (0,0027). Inflan los recuentos, pero transmiten poca importancia.

**6.3. ¿Qué nodos crecen mucho respecto a su grado?**
- `@teresa92`: es la 79.ª en grado total (solo 9 vínculos) y la 3.ª en intermediación. Es el **puente inesperado**: una vecina de El Varadero que conecta su barrio con `@elfaropv` y con `@la_verdad_oculta`. Muchos caminos cortos entre esos mundos pasan por ella.
- `@verifica_litoral` (7.ª en grado, 4.ª en intermediación) y `@profe_quimica_pv`, que une a los verificadores (10 vínculos) con los vecinos de El Varadero (9).
- `@periodista_ana_r` conecta medios (10 vínculos) y vecinos de El Varadero (13).

**6.3. ¿Qué cuenta conecta Los Molinos con la comunidad conspirativa, y qué papel juega?**
`@tia_merche_63`: 16 vínculos con vecinos de Los Molinos y 8 con cuentas conspirativas. Difunde a `@la_verdad_oculta` y sus vecinos la difunden a ella: es la **puerta de entrada del bulo en Los Molinos**. No es una cuenta influyente (380 seguidores), pero su posición sí lo es. Con la intermediación dirigida está en el 11.º puesto, y con la no dirigida sube al 5.º: la elección de la métrica cambia el diagnóstico.

**6.4. ¿Cuántos componentes tiene la red? ¿Qué es el grupo separado?**
Cinco componentes (débilmente conexos): el gigante (176 cuentas), el club de lectura (6 cuentas que interactúan entre sí pero no participan en la conversación sobre el bulo) y 3 cuentas aisladas. Gephi también informa de los componentes *fuertemente* conexos, que son muchos más, porque en una red dirigida casi nunca se puede ir y volver entre dos cuentas.

**6.4. ¿Qué significa un nodo con grado 0?**
Una cuenta que está en los datos pero no retuitea ni es retuiteada por nadie de la red: por ejemplo, alguien que publicó sobre el tema sin interactuar. En un análisis real conviene revisar si son ruido de la recogida de datos.

**6.5. ¿Coinciden las comunidades detectadas con los grupos originales?**
Casi por completo: 10 comunidades, 7 con más de una cuenta. La excepción es que **los bots y la comunidad conspirativa se fusionan** en una sola comunidad de 55 cuentas, porque los bots solo interactúan con ella. Además, una cuenta vecinal de El Varadero queda asignada a los medios. El algoritmo detecta patrones de conexión, no la naturaleza de las cuentas: para separar bots hacen falta atributos (antigüedad, seguidores, comportamiento).

**6.5. ¿Qué ocurre al cambiar la resolución?**
- *Resolución 0,5:* salen menos comunidades (8 o 9). Los medios y los vecinos de El Varadero se fusionan en un bloque de 61 cuentas, unidos por `@periodista_ana_r` y `@elfaropv`.
- *Resolución 2,0:* salen más (12 o 13). La comunidad conspirativa se divide en 3 o 4 subgrupos y los bots se separan de ella.
- La resolución funciona como un zoom: no hay una correcta. La elección depende de la pregunta, y hay que justificarla al publicar.

**6.6. ¿El bulo y el desmentido circulan por los mismos sitios?**
No. Casi la mitad de las interacciones (418 de 896) va de cuentas que comparten el bulo a otras que también lo comparten, mientras que solo 35 van de cuentas que lo comparten a cuentas que lo desmienten, y 18 en sentido contrario. Las 89 cuentas que comparten el bulo forman un bloque compacto (87 de ellas, conectadas entre sí): una **cámara de eco** a la que el desmentido apenas llega.

**6.6. ¿Hay comunidades donde convivan ambas posturas?**
Sí, tres:
- *Los Molinos:* 20 cuentas comparten el bulo, 13 son neutrales y 3 lo desmienten.
- *El Varadero:* 9 lo comparten, 24 son neutrales y 6 lo desmienten.
- *Medios:* 10 lo desmienten, 7 son neutrales y 5 lo comparten.
La comunidad conspirativa (todas comparten) y la de instituciones y verificadores (casi todas desmienten) son homogéneas.

**6.6. ¿Qué comunidades debería priorizar la sección de Verificación de El Faro?**
Las mixtas, porque ahí el desmentido todavía puede cambiar posturas. En primer lugar **Los Molinos**, donde la mayoría comparte el bulo y la puerta de entrada está identificada. Después, la gran **masa neutral de El Varadero**, que aún no se ha posicionado. Dirigirse a la comunidad conspirativa tiene poco recorrido: es cerrada y está amplificada por bots.

**Sección 7. Filtros**
1. *Componente gigante:* quedan 176 cuentas; desaparecen el club de lectura y los aislados.
2. *Grado ≥ 10:* quedan 75 cuentas. Es el esqueleto de la red: los hubs de cada comunidad, los puentes principales y los bots (que superan ese grado gracias a sus retuits).
3. *Solo cuentas automatizadas:* las 20 apuntan a `@la_verdad_oculta`. El resto de sus 193 aristas se reparte entre otras cuentas conspirativas (98) y otros bots (95): no interactúan con nadie más.
4. *Solo postura «Comparte»:* 89 cuentas y 418 aristas; 87 de ellas forman un único bloque conectado.

**Sección 9, punto 4. ¿Con qué tres cuentas contactar primero?**
Respuesta modelo: con los puentes y los hubs de las comunidades mixtas, no con el origen del bulo.
1. `@tia_merche_63`: es la puerta de entrada del bulo en Los Molinos. Si ella corrige, el desmentido viaja por el mismo camino que el bulo.
2. `@somos_losmolinos`: es el colectivo vecinal más difundido del barrio y comparte el bulo. Convencerlo llega a toda la comunidad.
3. `@teresa92` o `@profe_quimica_pv`: conectan El Varadero con los verificadores y con El Faro. Son buenos aliados para llegar a los vecinos neutrales.

No compensa dirigirse a `@la_verdad_oculta` ni a los bots: no son persuadibles, y lo adecuado con los bots es denunciarlos a la plataforma. Una buena respuesta también justifica la elección con métricas: intermediación para los puentes, grado de entrada dentro de la comunidad para los hubs.

---

*Dataset generado con `scripts/generar_red.py` (semilla fija 2026). Si se ejecuta de nuevo, produce exactamente la misma red.*
