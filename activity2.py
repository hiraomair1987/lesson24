#create class
class Vehicle:

    #create init mehthod
    def __init__(self, max_speed, milage):

        #bind the arugments
        self.max_speed = max_speed
        self.milage = milage


# ob creation
modleX = Vehicle(240, 18)

# access the variable inside init method
print("Modle Max Speed:" ,modleX.max_speed)
print("Modle Milage:" ,modleX.milage)