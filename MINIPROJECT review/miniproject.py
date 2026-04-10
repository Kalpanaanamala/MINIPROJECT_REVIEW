class student:
    def __init__(self, name, reg_no, marks, branch):
        self.name = name
        self.reg_no = reg_no
        self.marks = marks
        self.branch = branch
    def display(self):
        print("Name:", self.name)
        print("Reg_no:", self.reg_no)
        print("Marks:", self.marks)
        print("Branch:", self.branch)

s1 = student("Kalpana", 192323016, 90, "Agri")
s2 = student("Bhavya", 192319042, 85, "BME")
s3 = student("Sameera", 192372172, 91, "CSE")
s1.display()
s2.display()
s3.display()