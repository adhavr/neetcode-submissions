import heapq
class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        seen = set((0, 0))
        mh = [(grid[0][0], 0, 0)]
        while mh:
            # print(mh)
            curr = heapq.heappop(mh)
            # seen.add((curr[1], curr[2]))
            if curr[1] == len(grid)-1 and curr[2] == len(grid[0])-1:
                # print(curr)
                return curr[0]
            if curr[1] > 0 and (curr[1]-1, curr[2]) not in seen:
                heapq.heappush(mh, (max(curr[0], grid[curr[1]-1][curr[2]]), curr[1]-1, curr[2]))
                seen.add((curr[1]-1, curr[2]))
            if curr[2] > 0 and (curr[1], curr[2]-1) not in seen:
                heapq.heappush(mh, (max(curr[0], grid[curr[1]][curr[2]-1]), curr[1], curr[2]-1))
                seen.add((curr[1], curr[2]-1))
            if curr[1] < len(grid)-1 and (curr[1]+1, curr[2]) not in seen:
                heapq.heappush(mh, (max(curr[0], grid[curr[1]+1][curr[2]]), curr[1]+1, curr[2]))
                seen.add((curr[1]+1, curr[2]))
            if curr[2] < len(grid[0])-1 and (curr[1], curr[2]+1) not in seen:
                heapq.heappush(mh, (max(curr[0], grid[curr[1]][curr[2]+1]), curr[1], curr[2]+1))
                seen.add((curr[1], curr[2]+1))
        return grid[-1][-1]