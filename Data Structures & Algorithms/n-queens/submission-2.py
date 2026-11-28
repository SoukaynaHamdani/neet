class Solution:

    """Go row by row (r = 0 to n - 1), and in each row try every column c using three sets—cols (c), pos_diag (r + c), and neg_diag (r - c)—to check safety in O(1). When a cell (r, c) is safe, place 'Q', add to all three sets, dive into backtrack(r + 1), and then immediately undo all four changes so the loop can test the next column; once r == n, save the board.
    
    space: o(n^2)
    time : o(n!)  """


    def solveNQueens(self, n: int) -> List[List[str]]:
        col=set()
        postdig=set() #(r+c)
        negdig=set() #(r-c)
        res=[]
        board=[["."]*n for i in range(n)]
        def backtrack(r):
            if r==n:
                copy=["".join(row) for row in board]
                res.append(copy)
                return


            for c in range(n):
                if c in col or (r+c) in postdig or (r-c) in negdig:
                    continue #go to the next iteration, next col 
                col.add(c)
                postdig.add(r+c)
                negdig.add(r-c)
                board[r][c]="Q"

                #pass the next row  before going to the next col 
                backtrack(r+1)   

                #backtrack
                col.remove(c)
                postdig.remove(r+c)
                negdig.remove(r-c)
                board[r][c]="."
        backtrack(0)
        return res
