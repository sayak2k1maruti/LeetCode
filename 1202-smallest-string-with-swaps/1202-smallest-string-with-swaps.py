class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        graph = [[] for _ in range(len(s))]
        for i,j in pairs:
            graph[i].append(j)
            graph[j].append(i)

        visited = set()

        def dfs(parent,indices:list,char_list:list):
            stack = [parent]
            while stack:
                curr = stack.pop()
                if curr not in visited:
                    visited.add(curr)
                    indices.append(curr)
                    char_list.append(s[curr])
                    for child in graph[curr]:
                        stack.append(child)
        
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
             

