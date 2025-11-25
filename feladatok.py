
""" n oszlopa, m sora - nxm matrix """
matrix = [
    [1, 2, 3, 4],
    [11, 12, 13, 14],
    [21, 22, 23, 24]
]

# print(matrix[0])
# print(matrix[0][0])
# print(matrix[2][3])
# print(matrix[len(matrix)-1][len(matrix[len(matrix)-1])-1])


""" Írd ki a mátrix elemeit egymás alá rendezve """
def kiir(matrix = []):
    i = 0
    while i < len(matrix):
        #print(matrix[i])
        j = 0
        while j < len(matrix[i]):
            print(f"{matrix[i][j]:>3}", end=" ")
            j += 1
        i += 1
        print("\n")

kiir(matrix)

tictactoe = [
    ["X","O","_"],
    ["X","O","_"],
    ["X","O","_"]
]

#feladatok.kiir(tictactoe)


def szorzotabla10():
    i = 0
    tabla = []
    while i < 10:
        tabla.append([])
        j = 0
        while j < 10:
            szorzat = (i+1) * (j+1)
            tabla[i].append(szorzat) 
            # tabla[i].append((i+1)*(j+1)) 
            j += 1
        i += 1
    return tabla



i = 0
while i < 10:
    print(i)
    i += 1

for i in range(0,10,1): # kezdo, zaro nem veszi fel, lepesköz
    print(i)

def for10tabla():
    tabla = []

    for i in range(0, 10, 1):
        tabla.append([])
        for j in range(0, 10, 1): 
            tabla[i].append((i+1)*(j+1)) 
    return tabla