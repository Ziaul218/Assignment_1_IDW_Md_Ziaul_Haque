import math


def idw(grid):
    p = 2

# here p is the power parameter and its value can be any integer number as per the requirement

    rows = len(grid)

    cols = len(grid[0])
# We need to know the row and colums number so that the loops can understand where to stop


    known = []
    for r in range(rows):
        for c in range(cols):
            if grid [r][c] is not None:
                known.append((r, c, grid[r][c]))

# by running this functions we can get the list of the known values

    if len(known) == 0:
        print ("The grid has no known values, interpolation is not possible")
        return grid 

#If there is no known value interpolation is not possibble to run
    result = []
    for r in range(rows):
        new_raw = []
        for c in range(cols):
            if grid [r][c] is not None:
                new_raw.append(grid[r][c])
            else:
                numerator = 0.0
                denumerator = 0.0
                for (kr, kc, value) in known:
                    d = math.sqrt((r-kr)**2 + (c-kc)**2)

                    w = 1 / (d**p)
                    numerator = numerator + w*value
                    denumerator = denumerator + w

                new_raw.append(numerator / denumerator)
        result.append(new_raw)


    return result

example_input = [
    [2.0, None, 8.0],
    [None, 7.0, None],
    [5.0, 3.0, None]
]
output = idw(example_input)

for row in output:
    print(row)





