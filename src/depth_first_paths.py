class DepthFirstPaths:

    def __init__(self, graph, s):
        self.marked = [False] * graph.V
        self.edgeTo = [-1] * graph.V
        self.s = s
        self.visit_order = []  

        self.dfs(graph, s)

    def dfs(self, graph, v):
        self.marked[v] = True
        self.visit_order.append(v)  

        for w in graph.adj[v]:  
            if not self.marked[w]:
                self.edgeTo[w] = v
                self.dfs(graph, w)

    def hasPathTo(self, v):
        return self.marked[v]

    def pathTo(self, v):
        if not self.hasPathTo(v):
            return None

        path = []
        x = v
        while x != self.s:
            path.append(x)
            x = self.edgeTo[x]
        path.append(self.s)

        path.reverse()
        return path

    def reachable(self):
        return [i for i in range(len(self.marked)) if self.marked[i]]

    def visitOrder(self):
        return self.visit_order