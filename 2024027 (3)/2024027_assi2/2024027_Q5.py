def mult(mat1, mat2):
    result = []
    for b in range(len(mat1)):
        row = []
        for a in range(len(mat2[0])):
            row.append(0)
        result.append(row) 
    for i in range(len(mat1)):           
        for j in range(len(mat2[0])):    
            sum_prod = 0
            for k in range(len(mat2)):     
                sum_prod += mat1[i][k] * mat2[k][j]
            result[i][j] = sum_prod
    return result

def scale(coords, cx, cy):
    shape_mat = [[x, y, 1] for x, y in coords]
    scale_mat = [[cx, 0, 0], [0, cy, 0], [0, 0, 1]]
    scaled_mat = mult(shape_mat, scale_mat)
    scaled_coords = [(row[0], row[1]) for row in scaled_mat]
    return scaled_coords
num_pts = int(input("Enter the number of coordinates: "))
coords = []
for i in range(num_pts):
    x = float(input(f"Enter x-coordinate for point {i+1}: "))
    y = float(input(f"Enter y-coordinate for point {i+1}: "))
    coords.append((x, y))
cx = float(input("Enter the scaling factor for x (cx): "))
cy = float(input("Enter the scaling factor for y (cy): "))
new_shape = scale(coords, cx, cy)
print(new_shape)
def test():
    mat1 = [[1, 2, 3], [4, 5, 6]]
    mat2 = [[7, 8], [9, 10], [11, 12]]
    assert mult(mat1, mat2) == [[58, 64], [139, 154]]
    coords = [(1, 1), (2, 3), (3, 1)]
    cx, cy = 0.5, 2
    assert scale(coords, cx, cy) == [(0.5, 2), (1, 6), (1.5, 2)]
test()



    
        
        
        
        
    
    
    
    
    
    
    
    