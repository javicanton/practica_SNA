# Solucionario de la práctica de Análisis de Redes Sociales
## El bulo del agua contaminada de Puerto Vera

> Material para el profesorado. Acompaña a la [guía de la práctica](practica_gephi_SNA.md) e incluye los resultados esperados (A), una interpretación de las métricas (B) y las respuestas a las preguntas (C). Las secciones citadas son las de la guía.


## A. Resultados esperados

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

## B. Interpretación de las métricas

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

## C. Respuestas a las preguntas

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
