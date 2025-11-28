# Define a class to represent a basic student account
class StudentAccount:  
    # Constructor method to initialize student name, ID, and balance
    def __init__(self, student_name, student_id, balance=0.0):  
        self.student_name = student_name  # Store the student's full name
        self.student_id = student_id      # Store the student's unique ID
        self.balance = balance            # Store the amount of school fees paid so far
    # Method to add a payment to the student's balance
    def pay_fees(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"You have successfully paid ${amount:,.2f}. Current balance: ${self.balance:,.2f}")

    def deduct_fees(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            print(f"${amount:,.2f} has been deducted. Remaining balance: ${self.balance:,.2f}")

    # Override the __str__ method to return a readable string of the student's account details
    def __str__(self):  
        return f"Student Name: {self.student_name}\nStudent ID: {self.student_id}\nBalance: ${self.balance:.2f}"



# Part 2: Define a subclass for students with scholarships
class ScholarshipAccount(StudentAccount):  
    # Constructor method to initialize student info and scholarship rate
    def __init__(self, student_name, student_id, balance=0.0, scholarship_rate=0.0):  
        super().__init__(student_name, student_id, balance)  # Call the parent class constructor to set name, ID, and balance
        self.scholarship_rate = scholarship_rate  # Store the scholarship rate as a percentage (e.g., 50 for 50%)

    # Method to calculate the scholarship amount based on the current balance
    def calculate_scholarship(self):  
        return self.balance * (self.scholarship_rate / 100)  # Calculate and return the scholarship amount

    # Override the __str__ method to include scholarship details in the printed output
    def __str__(self):  
        base_info = super().__str__()  # Get the string representation from the parent class
        scholarship_amount = self.calculate_scholarship()  # Calculate the scholarship amount
        # Return a formatted string with all account and scholarship details
        return f"{base_info}\nScholarship Rate: {self.scholarship_rate}%\nScholarship Amount: ${scholarship_amount:.2f}"


#Question 3
# Define a subclass for students with boarding accounts
class BoardingAccount(StudentAccount):
    def __init__(self, student_name, student_id, balance=0.0, boarding_allowance=0.0):
        super().__init__(student_name, student_id, balance)  # Call the parent class constructor
        self.boarding_allowance = boarding_allowance  # a. Maximum credit allowed for meals and boarding

    def deduct_fees(self, amount):
        # b. Allow deduction if within balance + boarding allowance
        if amount <= self.balance + self.boarding_allowance: # Check if deduction is within limits
            self.balance -= amount
            print(f"${amount:,.2f} has been deducted. Your new balance: ${self.balance:,.2f}")
        else:
            print("Boarding allowance exceeded!")

    def __str__(self):
        # c. Override __str__ to include boarding allowance
        return (f"{super().__str__()}\nBoarding Allowance: ${self.boarding_allowance:,.2f}")
