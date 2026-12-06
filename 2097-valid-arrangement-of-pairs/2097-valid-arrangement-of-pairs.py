from collections import defaultdict

class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        graph = defaultdict(list)   
        diff = defaultdict(int)     

        for a, b in pairs:
            graph[a].append(b)
            diff[a] += 1
            diff[b] -= 1


        start = pairs[0][0]
        for node, d in diff.items():
            if d == 1:
                start = node
                break

        path = []

        def dfs(a):
            while graph[a]:
                b = graph[a].pop()
                dfs(b)
                path.append([a,b])
        dfs(start)
        path.reverse()
        return path
 