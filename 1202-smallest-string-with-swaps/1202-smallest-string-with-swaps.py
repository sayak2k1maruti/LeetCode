from collections import defaultdict
class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(pairs)
        graph = defaultdict(list)
        for i,j in pairs:
            graph[i].append(j)
            graph[j].append(i)

        visited = set()

        def dfs(parent,indices:list,char_list:list):
            if parent in visited:
                return
            visited.add(parent)
            indices.append(parent)
            char_list.append(s[parent])
            for child in graph[parent]:
                dfs(child,indices,char_list)
        
        ans = [None]*len(s)

        for i in range(len(s)):
            if i in visited:
                continue
            indices = []
            char_list = []
            dfs(i, indices, char_list)
            indices.sort()
            char_list.sort()
            for indx,ch in zip(indices,char_list):
                ans[indx] = ch
        return ''.join(ans)
             

