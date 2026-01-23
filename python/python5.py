# class student:
#     def __init__(self,name):
#         self.name=name
# s1=student("Yogeshwar")
# print(s1.name)
# del s1.name
# print(s1.name)

# class Car:
#     @staticmethod
#     def start():
#         print("Car started")
#     @staticmethod
#     def stop():
#         print("Car stopped")
    
# class ToyotaCar(Car):
#     def __inti__(self,name):
#         self.name=name
        

# car1=ToyotaCar("mahindra")
# print(car1.start())


class car:
    color="yellow"
    @staticmethod
    def start():
        print("car started")
    @staticmethod
    def stop():
        print("car stopped")
class toyotacar(car):
    def __init__(self,name):
        self.name=name
        
class mahindra(toyotacar):
    def __init__(self,type):
        self.type=type
car1=mahindra("diesel")
print(car1.start())