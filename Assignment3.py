import csv
import numpy as np
import matplotlib.pyplot as plt

# Function 1: File I/O - Writing and Reading from a Text File
# Prompts the user for numbers, writes them to a file, then reads them back.
def write_and_read_txt(filename, numbers):
    print()
    print("=== Function 1: Write and Read TXT ===")
    # Create a new file (write mode)
    opfile = open(filename, 'w')
    # Writing to the file as a single string
    opfile.write(",".join(str(num) for num in numbers))
    # Ensure changes are saved
    opfile.close()
    # Read again properly and return list of integers
    with open(filename, 'r') as file:
        content = file.read().strip()  # Read the entire content as one string
        # Split by commas and convert to integers
        read_numbers = [int(num) for num in content.split(',')]

    return read_numbers

# Test Data for Function 1
# Txt list of numbers
numbers = [1, 2, 3, 4]
# Calls the function
result = write_and_read_txt("output.txt", numbers)
print("Function #1 Results:", result)



# Function 2: File I/O - Writing and Reading from a CSV File
# Writes a list of numbers to a CSV file and reads it back.
def writing_and_raed_csv(filename, data):
    print()
    print("=== Function 2: Write and Read CSV ===")
    # Write the list of lists to a CSV file
    with open(filename, 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerows(data)
    # Read and return the data as a list of lists
    with open(filename, 'r') as file:
        reader = csv.reader(file)
        # Convert values back to int
        return [[int(x) for x in row] for row in reader]
    
# Test Data for Function 2
data = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
result = writing_and_raed_csv("output.csv", data)
print("Function #2 Results:", result)



# Function 3: Reading an Array from a File
def read_array_from_file(filename):
    print()
    print("=== Function 3: Read Array from File ===")
    with open(filename, 'r') as file:
        data = []
        for line in file:
            row = [float(x) for x in line.strip().split()]
            data.append(row)
    import numpy as np
    return np.array(data)

# Test Data for Function 3
test_data = ["1 2 3", "4 5 6", "7 8 9"]
with open("array_test.txt", 'w') as file:
    for line in test_data:
        file.write(line + "\n")

result = read_array_from_file("array_test.txt")
print("Function #3 Results:")
print(result)



# Function 4: Plotting Data with plot() and show()
def plot_numbers(data):
    print()
    print("=== Function 4: Plot Numbers ===")
    plt.figure(1)  # New figure
    plt.plot(data)
    plt.title("Line Graph of Numbers - Function 4")
    plt.xlabel("Index")
    plt.ylabel("Value")
    plt.show()

# Test Data for Function 4
numbers = [1, 4, 2, 8, 5, 7, 3, 9, 6]
plot_numbers(numbers)
print("Function #4 Results: Plot shown")


# Function 5: Density Plot
def plot_density(data):
    import matplotlib.pyplot as plt
    import numpy as np
    print()
    print("=== Function 5: Density Plot ===")
    plt.figure(2)  # New figure
    plt.hist(data, bins=30, density=True, alpha=0.7, color='green')
    plt.title("Density Plot - Function 5")
    plt.xlabel("Values")
    plt.ylabel("Density")
    plt.show()

 # Test Data for Function 5
import numpy as np
data = np.random.normal(0, 1, 1000)
plot_density(data)
print("Function #5 Results: Density plot shown")