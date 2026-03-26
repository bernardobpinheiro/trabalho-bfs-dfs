from graph import Graph
from breadth_first_paths import BreadthFirstPaths
from depth_first_paths import DepthFirstPaths

def read_graph(filename):
    with open(filename, "r") as f:
        V = int(f.readline().strip())  
        g = Graph(V)

        for line in f:
            line = line.strip()
            if line == "":
                continue  

            v, w = map(int, line.split())
            g.add_edge(v, w)

    return g



g = read_graph("dados/nordeste.txt")


origem = int(input("Digite o estado de origem: "))
destino = int(input("Digite o estado de destino: "))

# BFS
bfs = BreadthFirstPaths(g, origem)

print("\nBFS")
print("Tem caminho?", bfs.hasPathTo(destino))
print("Caminho BFS:", bfs.pathTo(destino))
print("Alcançáveis:", bfs.reachable())
print("Ordem de visita:", bfs.visitOrder())

# DFS
dfs = DepthFirstPaths(g, origem)

print("\nDFS")
print("Tem caminho?", dfs.hasPathTo(destino))
print("Caminho DFS:", dfs.pathTo(destino))
print("Alcançáveis:", dfs.reachable())
print("Ordem de visita:", dfs.visitOrder())