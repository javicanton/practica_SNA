"""Calcula las métricas de red, guarda datos/red.json y construye index.html a partir de plantilla_web.html."""
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
DATOS = ROOT / "datos"
import csv, json, networkx as nx
from networkx.algorithms import community as C
D=nx.DiGraph(); attrs={}
for r in csv.DictReader(open(DATOS/'nodos.csv',encoding='utf-8')):
    D.add_node(r['Id']); attrs[r['Id']]=r
for r in csv.DictReader(open(DATOS/'aristas.csv',encoding='utf-8')):
    D.add_edge(r['Source'],r['Target'],weight=int(r['Weight']))
U=D.to_undirected()
pr=nx.pagerank(D,weight='weight'); bt=nx.betweenness_centrality(D); cl=nx.closeness_centrality(D)
cs=sorted(C.louvain_communities(U,weight='weight',seed=1),key=len,reverse=True)
mod=C.modularity(U,cs,weight='weight')
# nombrar comunidades por su grupo mayoritario
from collections import Counter
com={}; comnames=[]
for i,c in enumerate(cs):
    if len(c)>1:
        top=Counter(attrs[n]['grupo_original'] for n in c).most_common(2)
        name=" + ".join(g for g,k in top if k>=len(c)*0.25)
    else: name="Aislado"
    comnames.append(name)
    for n in c: com[n]=i
comp={}
for i,c in enumerate(sorted(nx.weakly_connected_components(D),key=len,reverse=True)):
    for n in c: comp[n]=i
nodes=[]
for n in D:
    a=attrs[n]
    nodes.append(dict(id=n,label=a['Label'],tipo=a['tipo_cuenta'],grupo=a['grupo_original'],postura=a['postura_bulo'],
      seguidores=int(a['seguidores']),antiguedad=int(a['antiguedad_dias']),verificada=a['verificada'],
      indeg=D.in_degree(n),outdeg=D.out_degree(n),deg=D.degree(n),
      pagerank=round(pr[n],5),betweenness=round(bt[n],5),closeness=round(cl[n],4),
      comunidad=comnames[com[n]] if comnames[com[n]]!="Aislado" else "Aislado",componente=comp[n]))
links=[dict(source=s,target=t,weight=d['weight']) for s,t,d in D.edges(data=True)]
gc=U.subgraph(max(nx.connected_components(U),key=len))
stats=dict(nodos=D.number_of_nodes(),aristas=D.number_of_edges(),densidad=round(nx.density(D),4),
  grado_medio=round(D.number_of_edges()/D.number_of_nodes(),2),componentes=nx.number_weakly_connected_components(D),
  diametro=nx.diameter(gc),camino_medio=round(nx.average_shortest_path_length(gc),2),
  modularidad=round(mod,3),comunidades=len(cs))
json.dump(dict(nodes=nodes,links=links,stats=stats),open(DATOS/'red.json','w',encoding='utf-8'),ensure_ascii=False)
print(stats); print(Counter(n['comunidad'] for n in nodes))

plantilla = (ROOT/'scripts'/'plantilla_web.html').read_text(encoding='utf-8')
datos = (DATOS/'red.json').read_text(encoding='utf-8')
(ROOT/'index.html').write_text(plantilla.replace('/*__DATA__*/null', datos), encoding='utf-8')
print('index.html actualizado')
