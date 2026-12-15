"""Genera una red ficticia de difusión de un bulo para prácticas de SNA en Gephi.
Semilla fija: el resultado es siempre el mismo."""
import csv, random
from pathlib import Path
import networkx as nx

DATOS = Path(__file__).resolve().parent.parent / "datos"
DATOS.mkdir(exist_ok=True)

random.seed(2026)

NOMBRES = ["lucia","mario","carmen","javier","elena","pablo","rocio","diego","marta","sergio",
           "nuria","alvaro","ines","raul","paula","hugo","sara","ivan","laura","jorge","alba",
           "ruben","clara","adrian","noelia","victor","irene","oscar","eva","manu","rosa","dani",
           "silvia","toni","olga","fran","maite","quique","bea","alex","nerea","luis","celia",
           "andres","pilar","gonzalo","lidia","marcos","ana","pedro","julia","miguel","teresa",
           "samuel","aitana","ramon","vega","joaquin","marina","santi","lola","berta","jaime"]
SUF = ["_vlva","92","_gr","_77","villa","_norte","_sur","84","_ok","2003","_bcn","_real","_x","01"]
usados = set()
def handle(base=None):
    while True:
        h = base or (random.choice(NOMBRES) + random.choice(SUF))
        if h not in usados:
            usados.add(h); return "@" + h
        base = None

nodos = {}   # id -> attrs
def nodo(grupo, tipo, postura, seg, ant, h=None, verif="No"):
    i = f"n{len(nodos)+1:03d}"
    nodos[i] = dict(Id=i, Label=handle(h), tipo_cuenta=tipo, grupo_original=grupo,
                    postura_bulo=postura, seguidores=seg, antiguedad_dias=ant, verificada=verif)
    return i

G = {}
def arista(s, t, w=1):
    if s == t: return
    G[(s, t)] = G.get((s, t), 0) + w

def grupo(nombre, n, tipo, posturas, seg_rng, ant_rng):
    return [nodo(nombre, tipo, random.choices(*posturas)[0],
                 random.randint(*seg_rng), random.randint(*ant_rng)) for _ in range(n)]

def conectar(miembros, p, wmax=3):
    for a in miembros:
        for b in miembros:
            if a != b and random.random() < p:
                arista(a, b, random.randint(1, wmax))

# ---------- Comunidades ----------
# Hubs (cuentas centrales de cada comunidad)
h_verif  = nodo("Verificadores", "Verificador", "Desmiente", 85000, 3900, "verifica_ya", "Sí")
h_medio  = nodo("Medios", "Medio de comunicación", "Desmiente", 120000, 5200, "diario_villanueva", "Sí")
h_ayto   = nodo("Instituciones", "Institución", "Desmiente", 64000, 4800, "ayto_villanueva", "Sí")
h_consp  = nodo("Conspiración", "Particular", "Comparte", 41000, 900, "la_verdad_oculta")
h_norte  = nodo("Vecinos Norte", "Colectivo vecinal", "Neutral", 9000, 2600, "vecinos_norte")
h_mercado= nodo("Vecinos Mercado", "Colectivo vecinal", "Comparte", 6500, 2100, "plaza_mercado_vlva")

verif = [h_verif] + grupo("Verificadores", 13, "Verificador", (["Desmiente","Neutral"],[9,1]), (800,20000), (1000,4000))
medios = [h_medio] + grupo("Medios", 19, "Medio de comunicación", (["Desmiente","Neutral","Comparte"],[6,3,1]), (2000,60000), (1500,6000))
inst = [h_ayto] + grupo("Instituciones", 7, "Institución", (["Desmiente","Neutral"],[7,3]), (1500,30000), (1500,5000))
norte = [h_norte] + grupo("Vecinos Norte", 39, "Particular", (["Neutral","Desmiente","Comparte"],[6,2,2]), (50,2500), (200,5000))
mercado = [h_mercado] + grupo("Vecinos Mercado", 34, "Particular", (["Comparte","Neutral","Desmiente"],[5,4,1]), (40,2000), (200,5000))
consp = [h_consp] + grupo("Conspiración", 34, "Particular", (["Comparte"],[1]), (100,15000), (100,3000))
bots = grupo("Bots", 20, "Automatizada", (["Comparte"],[1]), (0,150), (5,60))

# Puentes: pocos vínculos, mucha intermediación
p_periodista = nodo("Medios", "Particular", "Desmiente", 7800, 3100, "periodista_ana_r", "Sí")
p_profe      = nodo("Verificadores", "Particular", "Desmiente", 3200, 2800, "profe_quimica_vlva")
p_tia        = nodo("Vecinos Mercado", "Particular", "Comparte", 380, 1500, "tia_merche_63")
p_concejal   = nodo("Instituciones", "Particular", "Desmiente", 5400, 2300, "concejal_aguas")
medios.append(p_periodista); verif.append(p_profe); mercado.append(p_tia); inst.append(p_concejal)

# Componente aislado: club de lectura que no participa en la conversación principal
club = grupo("Club de lectura", 6, "Particular", (["Neutral"],[1]), (30,800), (500,4000))
# Nodos aislados (degree 0)
aislados = grupo("Sin interacción", 3, "Particular", (["Neutral"],[1]), (5,300), (30,3000))

# ---------- Aristas internas ----------
conectar(verif, 0.22); conectar(medios, 0.12); conectar(inst, 0.30)
conectar(norte, 0.07); conectar(mercado, 0.08); conectar(consp, 0.10)
conectar(club, 0.45, 2)

# Todos los miembros miran a su hub
for g, h, p in [(verif,h_verif,.9),(medios,h_medio,.8),(inst,h_ayto,.9),(norte,h_norte,.6),
                (mercado,h_mercado,.6),(consp,h_consp,.85)]:
    for m in g:
        if random.random() < p: arista(m, h, random.randint(1, 5))

# Bots: amplifican a la cuenta conspirativa y se retuitean entre sí
for b in bots:
    arista(b, h_consp, random.randint(4, 9))
    for c in random.sample(consp, 4): arista(b, c, random.randint(1, 3))
    for b2 in random.sample(bots, 5): arista(b, b2, 1)

# ---------- Puentes (vínculos entre comunidades) ----------
for m in random.sample(norte, 12): arista(m, p_periodista, random.randint(1, 3))
for m in random.sample(medios, 8): arista(m, p_periodista, random.randint(1, 3))
arista(p_periodista, h_medio, 4); arista(p_periodista, h_norte, 2); arista(p_periodista, h_verif, 2)

for m in random.sample(norte, 8): arista(m, p_profe, random.randint(1, 3))
for m in random.sample(verif, 6): arista(m, p_profe, random.randint(1, 2))
arista(p_profe, h_verif, 3); arista(p_profe, h_norte, 1)

for m in random.sample(mercado, 14): arista(m, p_tia, random.randint(1, 4))
for c in random.sample(consp, 6): arista(c, p_tia, random.randint(1, 3))
arista(p_tia, h_consp, 5); arista(p_tia, h_mercado, 3)

for m in random.sample(inst, 5): arista(m, p_concejal, 2)
for m in random.sample(medios, 4): arista(m, p_concejal, 1)
arista(p_concejal, h_ayto, 3); arista(p_concejal, h_medio, 2)

# Vínculos estructurales entre hubs institucionales
arista(h_medio, h_verif, 6); arista(h_verif, h_ayto, 4); arista(h_medio, h_ayto, 5)
arista(h_ayto, h_medio, 3); arista(h_verif, h_medio, 2)
for m in random.sample(medios, 5): arista(m, h_ayto, 2)
for v in random.sample(verif, 4): arista(v, h_consp, 1)   # verificadores mencionan el bulo para desmentirlo

# Ruido entre comunidades (poco, para que la modularidad tenga sentido)
todos = norte + mercado + consp + medios + verif + inst
for _ in range(40):
    a, b = random.sample(todos, 2)
    if nodos[a]["grupo_original"] != nodos[b]["grupo_original"]:
        arista(a, b, 1)
for m in random.sample(norte, 15): arista(m, h_medio, random.randint(1, 2))
for m in random.sample(mercado, 10): arista(m, h_consp, random.randint(1, 3))

# ---------- Exportar ----------
with open(DATOS / "nodos.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(next(iter(nodos.values())).keys()))
    w.writeheader(); w.writerows(nodos.values())
with open(DATOS / "aristas.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["Source","Target","Type","Weight","interaccion"])
    for (s, t), wt in sorted(G.items()):
        w.writerow([s, t, "Directed", wt, "retuit/mención"])

D = nx.DiGraph()
for i, a in nodos.items():
    D.add_node(i, **{k: v for k, v in a.items() if k != "Id"}, label=a["Label"])
for (s, t), wt in G.items(): D.add_edge(s, t, weight=wt)
nx.write_gexf(D, DATOS / "red_bulo_villanueva.gexf")
print(len(nodos), "nodos", len(G), "aristas")
