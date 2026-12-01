class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        def isSafe(x,y):
            if x>=m1 or x<0 or y>=m2 or y<0:
                return False
            return True
        q=deque()
        m1=n=len(grid)
        m2=len(grid[0])
        for i in range(m1):
            for j in range(m2):
                if grid[i][j]==2:
                    q.append((i,j))
        dir=[[0,1],[0,-1],[-1,0],[1,0]]
        elap_time=0
        while q:
            lenq=len(q)
            elap_time+=1
            for i in range(lenq):
                x,y=q.popleft()
                for dx,dy in dir:
                    if isSafe(x+dx,y+dy) and grid[x+dx][y+dy]==1:
                        grid[x+dx][y+dy]=2
                        q.append((x+dx,y+dy))
        for i in range(m1):
            for j in range(m2):
                if grid[i][j]==1:
                    return -1
        return 0 if elap_time==0 else elap_time-1