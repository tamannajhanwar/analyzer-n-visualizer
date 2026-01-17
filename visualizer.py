import pandas as pd
import matplotlib.pyplot as plt


class SalesDataAnalyzer:

    def __init__(self):
        self.df = None

    # ---------- Utility Methods ----------
    def _read_int(self, msg):
        try:
            return int(input(msg))
        except ValueError:
            return -1

    def _check_data(self):
        if self.df is None:
            print("Data is not available. Please load the dataset first.")
            return False
        return True

    def _show_columns(self):
        print("Available columns:", ", ".join(map(str, self.df.columns)))

    def _select_column(self, msg, numeric_only=False):
        self._show_columns()
        column_name = input(msg).strip()

        if column_name not in self.df.columns:
            print("Invalid column name.")
            return None

        if numeric_only and not pd.api.types.is_numeric_dtype(self.df[column_name]):
            print("Selected column is not numeric.")
            return None

        return column_name

    def _display_plot(self):
        plt.show()
        input("Press Enter to continue...")
        plt.close()

    # ---------- Core Features ----------
    def load_data(self):
        file_path = input("Enter the path of the dataset: ")
        try:
            self.df = pd.read_csv(file_path)
            print("Dataset loaded successfully!")
        except Exception as err:
            print("Error loading dataset:", err)

    def explore_data(self):
        if not self._check_data():
            return

        print("\nExplore Data")
        print("1. First 5 rows")
        print("2. Last 5 rows")
        print("3. Column names")
        print("4. Data types")
        print("5. Dataset info")

        user_choice = self._read_int("Enter choice: ")

        options = {
            1: lambda: print(self.df.head()),
            2: lambda: print(self.df.tail()),
            3: lambda: print(self.df.columns),
            4: lambda: print(self.df.dtypes),
            5: lambda: self.df.info()
        }

        task = options.get(user_choice)
        print() if task else print("Invalid choice")
        if task:
            task()

    def dataframe_operations(self):
        if not self._check_data():
            return

        while True:
            print("\nDataFrame Operations")
            print("1. Add two columns")
            print("2. Filter by value")
            print("3. Delete column")
            print("4. Back")

            user_choice = self._read_int("Enter choice: ")

            if user_choice == 1:
                first_col = self._select_column("Enter first column: ", True)
                second_col = self._select_column("Enter second column: ", True)
                if first_col and second_col:
                    new_name = input("Enter new column name: ")
                    self.df[new_name] = self.df[first_col] + self.df[second_col]
                    print(f"{new_name} created successfully.")

            elif user_choice == 2:
                col_name = self._select_column("Enter column: ")
                if col_name:
                    search_val = input("Enter value to filter: ")
                    output = self.df[self.df[col_name] == search_val]
                    print(output if not output.empty else "No matching records.")

            elif user_choice == 3:
                del_col = self._select_column("Enter column to delete: ")
                if del_col:
                    self.df.drop(columns=del_col, inplace=True)
                    print("Column deleted successfully.")

            elif user_choice == 4:
                break
            else:
                print("Invalid choice")

    def handle_missing_values(self):
        if not self._check_data():
            return

        while True:
            print("\nHandle Missing Values")
            print("1. Show rows with missing values")
            print("2. Fill with mean")
            print("3. Drop rows")
            print("4. Replace with specific value")
            print("5. Back")

            user_choice = self._read_int("Enter choice: ")

            missing_rows = self.df[self.df.isna().any(axis=1)]

            if missing_rows.empty and user_choice != 5:
                print("No missing values found.")
                continue

            if user_choice == 1:
                print(missing_rows)

            elif user_choice == 2:
                self.df.fillna(self.df.mean(numeric_only=True), inplace=True)
                print("Missing numeric values filled with mean.")

            elif user_choice == 3:
                self.df.dropna(inplace=True)
                print("Rows with missing values dropped.")

            elif user_choice == 4:
                replace_val = input("Enter replacement value: ")
                self.df.fillna(replace_val, inplace=True)
                print("Missing values replaced.")

            elif user_choice == 5:
                break
            else:
                print("Invalid choice")

    def descriptive_statistics(self):
        if not self._check_data():
            return

        while True:
            print("\nData Analysis")
            print("1. Search record")
            print("2. Conditional filter")
            print("3. Sort")
            print("4. Aggregations")
            print("5. Descriptive stats")
            print("6. Back")

            user_choice = self._read_int("Enter choice: ")

            if user_choice == 1:
                col_name = self._select_column("Enter column: ")
                if col_name:
                    find_val = input("Enter value: ")
                    print(self.df[self.df[col_name] == find_val])

            elif user_choice == 2:
                num_col = self._select_column("Enter column: ", True)
                if num_col:
                    operator = input("Operator (>, <): ")
                    limit = float(input("Enter value: "))
                    if operator == ">":
                        print(self.df[self.df[num_col] > limit])
                    elif operator == "<":
                        print(self.df[self.df[num_col] < limit])
                    else:
                        print("Invalid operator")

            elif user_choice == 3:
                sort_col = self._select_column("Enter column to sort: ")
                if sort_col:
                    print(self.df.sort_values(by=sort_col))

            elif user_choice == 4:
                print("Sum:\n", self.df.sum(numeric_only=True))
                print("Mean:\n", self.df.mean(numeric_only=True))
                print("Max:\n", self.df.max(numeric_only=True))
                print("Min:\n", self.df.min(numeric_only=True))

            elif user_choice == 5:
                print(self.df.describe())
                print("Std:\n", self.df.std(numeric_only=True))
                print("Var:\n", self.df.var(numeric_only=True))
                print("Quantiles:\n", self.df.quantile(numeric_only=True))

            elif user_choice == 6:
                break
            else:
                print("Invalid choice")

    def visualize_data(self):
        if not self._check_data():
            return

        while True:
            print("\nVisualization")
            print("1. Bar")
            print("2. Line")
            print("3. Scatter")
            print("4. Pie")
            print("5. Histogram")
            print("6. Stack")
            print("7. Back")

            user_choice = self._read_int("Enter choice: ")

            if user_choice in {1, 2, 3, 6}:
                x_col = self._select_column("X-axis: ")
                y_col = self._select_column("Y-axis: ", True)
                if not x_col or not y_col:
                    continue

            if user_choice == 1:
                plt.bar(self.df[x_col], self.df[y_col])
            elif user_choice == 2:
                plt.plot(self.df[x_col], self.df[y_col])
            elif user_choice == 3:
                plt.scatter(self.df[x_col], self.df[y_col])
            elif user_choice == 4:
                cat_col = self._select_column("Category column: ")
                val_col = self._select_column("Value column: ", True)
                if cat_col and val_col:
                    self.df.groupby(cat_col)[val_col].sum().plot.pie(autopct="%0.2f%%")
            elif user_choice == 5:
                hist_col = self._select_column("Column: ", True)
                if hist_col:
                    plt.hist(self.df[hist_col], bins=10)
            elif user_choice == 6:
                plt.stackplot(self.df[x_col], self.df[y_col])
            elif user_choice == 7:
                break
            else:
                print("Invalid choice")
                continue

            plt.title("Visualization")
            plt.tight_layout()
            self._display_plot()

    def save_visualization(self):
        file_name = input("Enter filename (e.g., plot.png): ")
        plt.savefig(file_name)
        print("Visualization saved successfully.")

    # ---------- Main Loop ----------
    def run(self):
        while True:
            print("\nData Analysis & Visualization")
            print("1. Load Dataset")
            print("2. Explore Data")
            print("3. DataFrame Operations")
            print("4. Handle Missing Data")
            print("5. Descriptive Statistics")
            print("6. Visualization")
            print("7. Save Plot")
            print("8. Exit")

            user_choice = self._read_int("Enter choice: ")

            menu_map = {
                1: self.load_data,
                2: self.explore_data,
                3: self.dataframe_operations,
                4: self.handle_missing_values,
                5: self.descriptive_statistics,
                6: self.visualize_data,
                7: self.save_visualization,
                8: exit
            }

            task = menu_map.get(user_choice)
            task() if task else print("Invalid choice")


if __name__ == "__main__":
    SalesDataAnalyzer().run()