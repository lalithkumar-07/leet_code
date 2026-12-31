class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        graph={}
        k=0
        for a,b in edges:
            graph[a]=graph.get(a,0)+1
            graph[b]=graph.get(b,0)+1
        for k,v in graph.items():
            if v>=2:
                return k