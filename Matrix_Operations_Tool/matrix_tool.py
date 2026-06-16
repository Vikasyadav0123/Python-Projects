import numpy as np

def input_matrix(name):
    rows = int(input(f"Enter number of rows for matrix {name}: "))
    cols = int(input(f"Enter number of columns for matrix{name}: "))

    print(f"\nEnter elements of matrix {name} row-wise:")

    matrix = []

    for i in range(rows):
        row = []
        for j in range(cols):
            value = float(input(f"Element[{i+1}][{j+1}]:"))
            row.append(value) 
        matrix.append(row)

    return np.array(matrix)

while True:

    print("\n======= MATRIX OPERATIONS =======")
    print("1. Addition")         
    print("2. Substraction")         
    print("3. Multipication")         
    print("4. Transpose")         
    print("5. Determinant")         
    print("6. Exit")

    choice = input("\nEnter your choice: ")

    if choice =="1":
        A = input_matrix("A")
        B = input_matrix("B")

        print("\nResult:")
        print(A+B)

    elif choice =="2":
        A = input_matrix("A")
        B = input_matrix("B")

        print("\nResult:")
        print(A-B)

    elif choice =="3":
        A = input_matrix("A")
        B = input_matrix("B")

        print("\nResult:")
        print(np.matmul(A,B))

    elif choice =="4":
        A = input_matrix("A")

        print("\nTranspose:")
        print(A.T)

    elif choice =="5":
        A = input_matrix("A")

        if A.shape[0] == A.shape[1]:
            print("\nDeterminant:")
            print(np.linalg.det(A))

        else:
            print("Determinant can only be calculated for square matrices.")

    elif choice =="6":
        print("Thank you for using Matrix Operations Tools. ")
        break

    else:
        print("Invalid Choice. Try Again.")


        


              