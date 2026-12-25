# class student:
#     inName="FBS"
    
#     def __init__(self,rollno,name,batch):
#         self.rollNo=rollno
#         self.name=name
#         self.batch=batch
    
#     def display(self):
#         print(f"RollNo={self.rollNo}\t Name={self.name}\t Batch={self.batch}\t Institute Name={student.
#         inName}")
    
# s1=student(12,"Suraj","JulyPython")
# s2=student(13,"Swaraj","JulyPython")
# s3=student(1,"Ritik","JunePython")

# s1.display()
# s2.display()
# s3.display()

# student.inName='Firstbitsolutions'
# print("============================") 

# s1.display()
# s2.display()
# s3.display() 


# class student:
#     inName="FBS"
#     stdCount=0
#     @staticmethod
    
#     def getInName():
#         return student.inName
    
#     @staticmethod
#     def setinName(nm):
#         student.inName=nm
        
#     def __init__(self,rollno,name,batch):
#         self.rollNo=rollno
#         self.name=name
#         self.batch=batch
    
#     def display(self):
#         print(f"RollNo={self.rollNo}\t Name={self.name}\t Batch={self.batch}\t Institute Name={student.
#         inName}")
    
# s1=student(12,"Suraj","JulyPython")
# s2=student(13,"Swaraj","JulyPython")
# s3=student(1,"Ritik","JunePython")

# s1.display()
# s2.display()
# s3.display()
# print(student.stdCount)


##homework
class Student:

    inName = "FBS"
    stdCount = 0

    @staticmethod
    def getInName():
        return Student.inName

    @staticmethod
    def setInName(nm):
        Student.inName = nm

    def __init__(self, rollno, name, batch):
        self.rollNo = rollno
        self.name = name
        self.batch = batch

        Student.stdCount += 1

    def getRollNo(self):
        return self.rollNo
    def setRollNo(self, rollno):
            self.rollNo = rollno
            
    def getName(self):
        return self.name
    def setName(self, name):
            self.name = name
    
    def getBatch(self):
        return self.batch
    def setBatch(self, batch):
            self.batch = batch

    def display(self):
        print(f"RollNo={self.rollNo}\tName={self.name}\tBatch={self.batch}\tInstitute Name={Student.inName}")


s1 = Student(12, "Suraj", "JulyPython")
s2 = Student(13, "Swaraj", "JulyPython")
s3 = Student(1, "Ritik", "JunePython") 

s1.display()
s2.display()
s3.display()

print("Student Count =", Student.stdCount)
print("============================")

s1.setName("Omkar")
s1.setBatch("AugustPython")

print("Name =", s1.getName())
print("Batch =", s1.getBatch())

Student.setInName("FirstBit")


print("Institute =", Student.getInName())

s1.display()