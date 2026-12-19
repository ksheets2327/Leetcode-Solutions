MOD = 10**9 + 7
class Solution(object):
    def colorTheGrid(self, m, n):
        """
        :type m: int
        :type n: int
        :rtype: int
        """

        #keep track of all columns that are valid
        validCols = []

        #helper function to backtrack and save all valid column combinations
        def generate(col):
            #backtracking, so we need a base case
            #  this column is completed if its as long as m
            if len(col) == m:
                validCols.append(tuple(col))
                return
            #enumerate the colors for calculations; 0=red, 1=green, 2=blue
            for color in (0, 1, 2):
                if not col or col[-1] != color:
                    col.append(color)
                    generate(col)
                    col.pop()
        #now fill in the valid columns list
        generate([])

        #find all valid neighbors
        neighbors = {
            col : [ other for other in validCols if all(a != b for a,b in zip(col, other))]
            for col in validCols
        }

        #calculate number of ways
        # first initialize all columns to 1
        ways = {col: 1 for col in validCols}

        #until we have filled out all of the rows....
        for _ in range(n - 1):
            next_ways = {}
            #give each column a chance to be the first column in the grid
            for col in validCols:
                #with this starting column, calculate the number of valid grid configurations
                #  that exist based on which columns can be neighbors
                next_ways[col] = sum(ways[prev] for prev in neighbors[col]) % MOD
            ways = next_ways # save the found sum before moving on
        #final result is is the number of valid grids made from each starting column
        return sum(ways.values()) % MOD 





