# Práctica de Análisis de Redes Sociales: el bulo del agua contaminada de Puerto Vera

Materiales docentes para aprender los conceptos básicos del Análisis de Redes Sociales (ARS / SNA): centralidad, intermediación, PageRank, componentes, modularidad y layouts.

El caso es **ficticio** y forma parte del universo de [*El Faro de Puerto Vera*](https://javicanton.github.io/ui1_farodigital/index.html), el medio simulado del Proyecto de Innovación Docente **NewsroomLab IA** (Universidad Isabel I).

Dos semanas después del [corte de agua del 2 de octubre de 2026](https://javicanton.github.io/ui1_farodigital/noticia.html), circula en redes sociales el bulo de que el agua del grifo de El Varadero y Los Molinos sigue contaminada y que AGUAVERA, la empresa municipal de aguas, lo oculta. Es la continuación del audio que [Charo Palomo frenó en un grupo de WhatsApp](https://javicanton.github.io/ui1_farodigital/2026-10-reportaje-charo-palomo-whatsapp.html) el día del corte. La red recoge 48 horas de conversación (19 y 20 de octubre): quién retuitea o menciona a quién.

> Puerto Vera no existe. Las cuentas, las publicaciones y los datos son sintéticos y no corresponden a ninguna red social real.

La misma red se trabaja de tres formas complementarias:

| Material | Para qué | Enlace |
|---|---|---|
| 🌐 **Pieza interactiva de El Faro** | Explorar la red en el navegador, sin instalar nada ni programar. Tiene el formato de una pieza del medio | [javicanton.github.io/practica_SNA](https://javicanton.github.io/practica_SNA/) |
| 📰 **Publicado en El Faro** | La pieza dentro del medio, con su portada y una pieza de metodología con el paso a paso en Gephi | [Así viajó el bulo](https://javicanton.github.io/ui1_farodigital/2026-10-red-bulo-agua-contaminada.html) · [Cómo hemos investigado el bulo](https://javicanton.github.io/ui1_farodigital/2026-10-como-hemos-investigado-el-bulo.html) |
| 🧭 **Guía de Gephi** | Práctica paso a paso para visualizar y analizar la red con Gephi | [`guia/practica_gephi_SNA.md`](guia/practica_gephi_SNA.md) |
| 🐍 **Cuaderno de Python** | Calcular las métricas con NetworkX y visualizar con Plotly | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/javicanton/practica_SNA/blob/main/notebooks/practica_SNA_colab.ipynb) |

---

## Contenido del repositorio

```
practica_SNA/
├── index.html                  Pieza interactiva con el diseño de El Faro (GitHub Pages)
├── datos/
│   ├── nodos.csv               185 cuentas con sus atributos
│   ├── aristas.csv             896 interacciones dirigidas y ponderadas
│   ├── red_bulo_puertovera.gexf  La red en formato nativo de Gephi
│   └── red.json                Red con métricas calculadas (alimenta index.html)
├── guia/
│   ├── practica_gephi_SNA.md   Guía paso a paso de la práctica con Gephi
│   └── solucionario_profesorado.md  Resultados, interpretación y respuestas
├── notebooks/
│   └── practica_SNA_colab.ipynb  Cuaderno para Google Colab
└── scripts/
    ├── generar_red.py          Genera los datos (semilla fija, siempre la misma red)
    ├── exportar_json.py        Calcula métricas y reconstruye index.html
    ├── exportar_faro.py        Copia la pieza al repositorio de El Faro con enlaces relativos
    └── plantilla_web.html      Plantilla de la visualización interactiva
```

---

## Los datos

### `datos/nodos.csv`

| Columna | Significado |
|---|---|
| `Id` | Identificador único (n001, n002...) |
| `Label` | Nombre de la cuenta (@...) |
| `tipo_cuenta` | Verificador, Medio de comunicación, Institución, Colectivo vecinal, Particular, Automatizada |
| `grupo_original` | Comunidad a la que pertenece la cuenta según el diseño del caso. Sirve para comprobar si el algoritmo de modularidad acierta |
| `postura_bulo` | Comparte, Desmiente o Neutral |
| `seguidores` | Número de seguidores |
| `antiguedad_dias` | Días desde que se creó la cuenta |
| `verificada` | Sí / No |

### `datos/aristas.csv`

| Columna | Significado |
|---|---|
| `Source` | Cuenta que retuitea o menciona |
| `Target` | Cuenta retuiteada o mencionada |
| `Type` | `Directed` (la red es dirigida) |
| `Weight` | Número de veces que ocurrió la interacción |
| `interaccion` | Tipo de interacción (retuit/mención) |

### Qué estructura tiene la red

La red está diseñada para que cada concepto se vea con claridad:

- **Comunidades:** verificadores (`@verifica_litoral`, `@faro_verifica`...), medios (`@elfaropv`, `@radiolitoralvera`, `@veratv`...), instituciones (`@ayto_puertovera`, `@aguavera`...), los vecinos de El Varadero (`@av_elvaradero`) y de Los Molinos (`@somos_losmolinos`), una comunidad conspirativa (`@la_verdad_oculta`) y un grupo de bots. Modularidad aproximada de 0,65.
- **Hubs:** cuentas centrales de cada comunidad, con mucho grado de entrada.
- **Bots:** 20 cuentas automatizadas, recientes y con mucho grado de salida, que inflan la atención de la cuenta conspirativa principal. Sirven para contrastar grado y PageRank.
- **Puentes:** cuentas con pocos vínculos pero mucha intermediación, que conectan comunidades.
- **Componentes:** un componente gigante, un grupo aislado (un club de lectura) y tres cuentas sin interacciones.

Con 185 nodos y 896 aristas, la red es lo bastante rica para la práctica y lo bastante pequeña para cualquier ordenador.

---

## Cómo usar los materiales

**Con Gephi:** descarga `datos/nodos.csv` y `datos/aristas.csv` (o directamente `datos/red_bulo_puertovera.gexf`) y sigue la [guía](guia/practica_gephi_SNA.md). El [solucionario para el profesorado](guia/solucionario_profesorado.md) recoge los resultados esperados, la interpretación de las métricas y las respuestas a las preguntas.

**En el navegador:** abre la [pieza interactiva](https://javicanton.github.io/practica_SNA/). Tiene la cabecera, la banda de simulación y los avisos de El Faro, y carga sus estilos desde el sitio del medio. Permite cambiar el tamaño de los nodos según distintas métricas, colorearlos por comunidad, grupo, postura o tipo de cuenta, filtrar, buscar cuentas y reordenar el layout.

**En Google Colab:** pulsa el botón *Abrir en Colab*. El cuaderno carga los datos directamente desde este repositorio, así que no hay que subir nada. Para guardar los cambios: **Archivo > Guardar una copia en Drive**.

---

## Coherencia con el universo de Puerto Vera

Los nombres de lugares, instituciones y personajes salen de la [enciclopedia de Puerto Vera](https://javicanton.github.io/ui1_farodigital/puerto-vera.html): El Varadero, Los Molinos, AGUAVERA, el Ayuntamiento, la alcaldesa Marta Llorente, Radio Litoral Vera, Vera TV o el Hospital Comarcal. El bulo es posterior al corte del 2 de octubre y respeta lo publicado: el audio del día del corte no pasó del grupo de WhatsApp de El Varadero y reaparece dos semanas después en redes abiertas.

## Regenerar los datos o la web

Requiere Python 3 con `networkx`.

```bash
python scripts/generar_red.py     # vuelve a crear los archivos de datos/
python scripts/exportar_json.py   # recalcula métricas y reconstruye index.html
python scripts/exportar_faro.py ../ui1_farodigital   # actualiza la pieza publicada en El Faro
```

La semilla es fija, así que se obtiene exactamente la misma red. Los nombres de las cuentas de medios, verificadores e instituciones se asignan al final del script, en las listas `NOMBRES_MEDIOS`, `NOMBRES_VERIF` y `NOMBRES_INST`: puedes cambiarlos sin alterar la estructura. Para crear una red distinta, cambia `random.seed(2026)`.

---

## Autoría

Dr. Francisco Javier Cantón-Correa ([javiercanton.com](https://javiercanton.com)).
