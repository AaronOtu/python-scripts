#from typing import override

class  Vehicle:
    def __init__(self, year:int, model:str):
        self.year = year
        self.model = model

    def start_engine(self):
        print(f" {self.model}'s engine started.")
        
    def stop_engine(self):
        print(f"{self.model}'s engine stopped.")    
        
        
        
   
 
 
# car = Vehicle("Toyota", "Camry")
# car.start_engine()    


class Car(Vehicle):
    def __init__(self, year:int, model:str, doors:int):
        super().__init__(year, model)
        self.doors = doors

    def start_engine(self):
        print(f"{self.model}'s engine started with a roar!")
    
    def info(self):
        print(f" {self.model} with {self.doors} doors, year {self.year}.")
        
        
        
car1 = Car(2019 ,"Camry", 4)      
car1.start_engine()
car1.info()
car1.stop_engine()        


class Truck(Vehicle):
    def __init__(self, year, model, capacity):
        if capacity < 5 or capacity > 10:
            raise ValueError("Capacity must be between 5 and 20 tons.")
        super().__init__(year, model)
        self.capacity = capacity

    def start_engine(self):
        print(f"{self.model}'s engine started with a rumble!")
    
    def info(self):
        print(f" {self.model} with a capacity of {self.capacity} tons, year {self.year}.")
        
        
  
  
  
  
        
#Truck(2018, "Ford F-150", 20).start_engine()
truck = Truck(2018, "Ford F-150", 10)
truck.info()   