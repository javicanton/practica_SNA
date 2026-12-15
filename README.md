# Práctica de Análisis de Redes Sociales: el bulo del agua de Villanueva

Materiales docentes para aprender los conceptos básicos del Análisis de Redes Sociales (ARS / SNA): centralidad, intermediación, PageRank, componentes, modularidad y layouts.

El caso es **ficticio**: en la ciudad imaginaria de Villanueva circula en redes sociales el bulo de que el agua del grifo está contaminada. La red recoge 48 horas de conversación, es decir, quién retuitea o menciona a quién. Todas las cuentas y los datos son inventados.

La misma red se trabaja de tres formas complementarias:

| Material | Para qué | Enlace |
|---|---|---|
| 🌐 **Visualización interactiva** | Explorar la red en el navegador, sin instalar nada ni programar | [javicanton.github.io/practica_SNA](https://javicanton.github.io/practica_SNA/) |
| 🧭 **Guía de Gephi** | Práctica paso a paso para visualizar y analizar la red con Gephi | [`guia/practica_gephi_SNA.md`](guia/practica_gephi_SNA.md) |
| 🐍 **Cuaderno de Python** | Calcular las métricas con NetworkX y visualizar con Plotly | [![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/javicanton/practica_SNA/blob/main/notebooks/practica_SNA_colab.ipynb) |

---

## Contenido del repositorio

```
practica_SNA/
├── index.html                  Visualización interactiva (GitHub Pages)
├── datos/
│   ├── nodos.csv               185 cuentas con sus atributos
│   ├── aristas.csv             896 interacciones dirigidas y ponderadas
│   ├── red_bulo_villanueva.gexf  La red en formato nativo de Gephi
│   └── red.json                Red con métricas calculadas (alimenta index.html)
├── guia/
│   └── practica_gephi_SNA.md   Guía paso a paso de la práctica con Gephi
├── notebooks/
│   └── practica_SNA_colab.ipynb  Cuaderno para Google Colab
└── scripts/
    ├── generar_red.py          Genera los datos (semilla fija, siempre la misma red)
    ├── exportar_json.py        Calcula métricas y reconstruye index.html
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

- **Comunidades:** verificadores, medios, instituciones, dos grupos vecinales, una comunidad conspirativa y un grupo de bots. Modularidad aproximada de 0,65.
- **Hubs:** cuentas centrales de cada comunidad, con mucho grado de entrada.
- **Bots:** 20 cuentas automatizadas, recientes y con mucho grado de salida, que inflan la atención de la cuenta conspirativa principal. Sirven para contrastar grado y PageRank.
- **Puentes:** cuentas con pocos vínculos pero mucha intermediación, que conectan comunidades.
- **Componentes:** un componente gigante, un grupo aislado (un club de lectura) y tres cuentas sin interacciones.

Con 185 nodos y 896 aristas, la red es lo bastante rica para la práctica y lo bastante pequeña para cualquier ordenador.

---

## Cómo usar los materiales

**Con Gephi:** descarga `datos/nodos.csv` y `datos/aristas.csv` (o directamente `datos/red_bulo_villanueva.gexf`) y sigue la [guía](guia/practica_gephi_SNA.md). Al final de la guía hay un anexo con los resultados esperados para el profesorado.

**En el navegador:** abre la [visualización interactiva](https://javicanton.github.io/practica_SNA/). Permite cambiar el tamaño de los nodos según distintas métricas, colorearlos por comunidad, grupo, postura o tipo de cuenta, filtrar, buscar cuentas y reordenar el layout.

**En Google Colab:** pulsa el botón *Abrir en Colab*. El cuaderno carga los datos directamente desde este repositorio, así que no hay que subir nada. Para guardar los cambios: **Archivo > Guardar una copia en Drive**.

---

## Regenerar los datos o la web

Requiere Python 3 con `networkx`.

```bash
python scripts/generar_red.py     # vuelve a crear los archivos de datos/
python scripts/exportar_json.py   # recalcula métricas y reconstruye index.html
```

La semilla es fija, así que se obtiene exactamente la misma red. Para crear una red distinta, cambia `random.seed(2026)` en `generar_red.py`.

---

## Autoría

Dr. Francisco Javier Cantón-Correa ([javiercanton.com](https://javiercanton.com)).
