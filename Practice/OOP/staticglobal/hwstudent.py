class StudentPlacement:

    Studentcount =0
    inname="FBS"
    
    # @staticmethod
    def __init__(self, inname, frn, salary, company):
        self.name = inname
        self.frn = frn
        self.salary = salary
        self.company = company
    
        StudentPlacement.Studentcount += 1
    
    def getname(self):
        return self.name
    def setname(self, inname):
            self.name = inname
            
    def getfrn(self):
        return self.frn
    def setfrn(self, frn):
            self.frn = frn

    def getsalary(self):
        return self.salary
    def setsalary(self, salary):
            self.salary = salary

    def getcompany(self):
        return self.company
    def setcompany(self, company):
            self.company = company

    def display(self):
        print(f"name={self.inname},\t frn={self.frn},\t salary={self.salary}, \t company={self.company}")

s1 = StudentPlacement("Omkar", 12345, 25000 ,"chrome")
s2 = StudentPlacement("Rahul", 12346, 30000, "AMzo")
s3 = StudentPlacement("piyush", 12346, 30000, "aws")

s1.display()
s2.display()
s3.display()

print("+++++++++++++++++++++++++++++++++++++++++++++++")

print("Total Students:", StudentPlacement.Studentcount)