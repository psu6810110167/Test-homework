def gridChallenge(grid):
    # Sort each row in the grid alphabetically
    sorted_grid = [''.join(sorted(row)) for row in grid]
    
    # Check if each column is sorted alphabetically
    rows = len(sorted_grid)
    cols = len(sorted_grid[0])
    
    for c in range(cols):
        for r in range(1, rows):
            if sorted_grid[r][c] < sorted_grid[r-1][c]:
                return "NO"
                
    return "YES"
