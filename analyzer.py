import numpy as np

class NumpyAnalyzer:

    def __init__(self):
        self.data_array = None

    
    def create_array(self):
        print("\nSelect array type:")
        print("1. 1D")
        print("2. 2D")
        print("3. 3D")

        choice = int(input("Enter choice: "))

        if choice == 1:
            values = list(map(float, input("Enter elements: ").split()))
            self.data_array = np.array(values)

        elif choice == 2:
            rows = int(input("Rows: "))
            cols = int(input("Columns: "))
            values = list(map(float, input(f"Enter {rows*cols} elements: ").split()))
            self.data_array = np.array(values).reshape(rows, cols)

        elif choice == 3:
            d1 = int(input("Dim 1: "))
            d2 = int(input("Dim 2: "))
            d3 = int(input("Dim 3: "))
            values = list(map(float, input(f"Enter {d1*d2*d3} elements: ").split()))
            self.data_array = np.array(values).reshape(d1, d2, d3)

        else:
            print("Invalid choice")
            return

        print("\nArray Created:")
        print(self.data_array)

        self.index_slice_menu()

 
    def index_slice_menu(self):
        while True:
            print("\n1. Indexing")
            print("2. Slicing")
            print("3. Back")

            option = int(input("Choice: "))

            if option == 1:
                self.indexing()
            elif option == 2:
                self.slicing()
            elif option == 3:
                break
            else:
                print("Invalid option")

    def indexing(self):
        if self.data_array.ndim == 1:
            pos = int(input("Index: "))
            print(self.data_array[pos])
        else:
            r_index = int(input("Row index: "))
            c_index = int(input("Column index: "))
            print(self.data_array[r_index, c_index])

    def slicing(self):
        if self.data_array.ndim == 1:
            start_i, end_i = map(int, input("start:end ").split(":"))
            print(self.data_array[start_i:end_i])

        elif self.data_array.ndim == 2:
            r_start, r_end = map(int, input("Row range start:end ").split(":"))
            c_start, c_end = map(int, input("Col range start:end ").split(":"))
            print(self.data_array[r_start:r_end, c_start:c_end])

        else:
            print("3D slicing not implemented")

  
    def math_ops(self):
        if self.data_array is None:
            print("Create array first")
            return

        print("\n1. Add\n2. Subtract\n3. Multiply\n4. Divide")
        option = int(input("Choice: "))

        total_items = self.data_array.size
        values = list(map(float, input(f"Enter {total_items} elements: ").split()))
        second_array = np.array(values).reshape(self.data_array.shape)

        if option == 1:
            print(self.data_array + second_array)
        elif option == 2:
            print(self.data_array - second_array)
        elif option == 3:
            print(self.data_array * second_array)
        elif option == 4:
            print(self.data_array / second_array)
        else:
            print("Invalid choice")

  
    def combine_split(self):
        if self.data_array is None:
            print("Create array first")
            return

        print("\n1. Combine\n2. Split")
        option = int(input("Choice: "))

        if option == 1:
            r_count, c_count = self.data_array.shape
            values = list(map(float, input(f"Enter {r_count*c_count} elements: ").split()))
            new_data = np.array(values).reshape(r_count, c_count)
            print(np.vstack((self.data_array, new_data)))

        elif option == 2:
            parts_count = int(input("Number of parts: "))
            split_parts = np.array_split(self.data_array, parts_count)
            for idx, part in enumerate(split_parts, 1):
                print(f"\nPart {idx}:\n{part}")
        else:
            print("Invalid option")

    def search_sort_filter(self):
        if self.data_array is None:
            print("Create array first")
            return

        print("\n1. Search\n2. Sort\n3. Filter")
        option = int(input("Choice: "))

        if option == 1:
            target = float(input("Value to search: "))
            locations = np.where(self.data_array == target)
            if locations[0].size:
                print(list(zip(locations[0], locations[1])))
            else:
                print("Not found")

        elif option == 2:
            print(np.sort(self.data_array, axis=1))

        elif option == 3:
            threshold = float(input("Filter > "))
            print(self.data_array[self.data_array > threshold])

        else:
            print("Invalid choice")

    def statistics(self):
        if self.data_array is None:
            print("Create array first")
            return

        print("\n1. Sum\n2. Mean\n3. Median\n4. Std\n5. Var")
        option = int(input("Choice: "))

        if option == 1:
            print(np.sum(self.data_array))
        elif option == 2:
            print(np.mean(self.data_array))
        elif option == 3:
            print(np.median(self.data_array))
        elif option == 4:
            print(np.std(self.data_array))
        elif option == 5:
            print(np.var(self.data_array))
        else:
            print("Invalid option")

 
    def menu(self):
        while True:
            print("\nNumPy Analyzer")
            print("1. Create + Index/Slice")
            print("2. Math Operations")
            print("3. Combine / Split")
            print("4. Search / Sort / Filter")
            print("5. Statistics")
            print("6. Exit")

            choice = int(input("Enter choice: "))

            if choice == 1:
                self.create_array()
            elif choice == 2:
                self.math_ops()
            elif choice == 3:
                self.combine_split()
            elif choice == 4:
                self.search_sort_filter()
            elif choice == 5:
                self.statistics()
            elif choice == 6:
                print("Goodbye!")
                break
            else:
                print("Invalid choice")


tool = NumpyAnalyzer()
tool.menu()