'''class fita():
    def __init__(self,name,course,duration):
        self.name=name
        self.course=course
        self.duration=duration
        print("constructor call")
    
    def dis(self):
        print(self.name)
        print(self.course)
        print(self.duration)

kaviya=fita("kaviya","python","4 months")
vijay=fita("vijya","java","5 months")

print("stu name",kaviya.name)
print("course",kaviya.course)
print("duration",kaviya.duration)
print("--------------------")

print("stu name",vijay.name)
print("course",vijay.course)
print("duration",vijay.duration)'''


'''class fita():
    def java(self):
        print("java class")
    def python(self):
        print("python class")
        
        
class uniq(fita):
    def java(self):
        print("java class")
    def php(self):
        print("php class")
        
vijay=uniq()
vijay.python()'''



'''class fita():
    def java(self):
        print("java class")
    def python(self):
        print("python class")
        
        
class uniq(fita):
    def java(self):
        print("java class")
    def php(self):
        print("php class")
        
class besan(uniq,fita):
    def java(self):
        print("java class")
    def react(self):
        print("php class")
        
vijay=besan()
vijay.python()'''



'''class fita():
    def java(self):
        print("java1 class")
    def python(self):
        print("python class")
        
        
class uniq(fita):
    def java(self):
        print("java3 class")
    def php(self):
        print("php class")
        
class besan(uniq):
    def java(self):
        print("java2 class")
    def react(self):
        print("php class")
        
vijay=besan()
vijay.java()'''



'''class fita():
    def java(self):
        print("java1 class")
    def python(self):
        print("python class")
        
        
class uniq(fita):
    def java(self):
        print("java3 class")
    def php(self):
        print("php class")
        
class besan(uniq,fita):
    def java(self):
        print("java2 class")
    def react(self):
        print("react class")
vijay=besan()
vijay.react()
vijay.php()'''
