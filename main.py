class Expression:
    # 1. THE BLUEPRINT: Setting up num1, num2, and num3 to wait for data
    def __init__(self, num1, num2, num3):
        self.num1 = num1
        self.num2 = num2
        self.num3 = num3

    # 2. THE ACTION: Method to calculate and print the addition
    def calculate_addition(self):
        result = self.num1 + self.num2 + self.num3
        print(f"The addition of {self.num1}, {self.num2}, and {self.num3} is: {result}")

# ==========================================
# MAIN PROGRAM
# ==========================================

print("Welcome to Kanish's Math Solver!")

# 3. THE DATA: Building the object and passing the actual numbers (10, 25, 5)
my_math_problem = Expression(10, 25, 5)

# 4. THE RESULT: Telling the object to run the calculation
my_math_problem.calculate_addition()