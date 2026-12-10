import math 
import heapq 
class Solution:

    def shortestPath(self, n: int, edges: List[List[int]], src: int) -> Dict[int, int]:
        dist = [math.inf] * n  # array
        pq = [] # priority queue for which vertex to visit next
        dist[src] = 0 # initialise dist to src = 0
        seen = set()
        ans = {}
        adj = {i:[] for i in range(n)} # every node has a list

        # build adj dict -> u: [(v1,d1),(v2,d2)]
        for u,v,cost in edges:
            adj[u].append((v,cost))

        print(adj)
        heapq.heappush(pq,(dist[src],src))
        while pq:
            _, u = heapq.heappop(pq)
            if u in seen:
                continue # skip that one node [ not break-> stops whole search]
            for v,c in adj[u]: #v: adj vertex, c: cost
                if dist[u] + c < dist[v]:
                    dist[v] = dist[u] + c
            
                heapq.heappush(pq,(dist[v],v))
            seen.add(u)

        for i in range(n):
            ans[i] = dist[i] if dist[i]<math.inf else -1
        return ans
            

            
    


