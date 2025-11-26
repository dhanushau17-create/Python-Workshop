class Aadhar:
    def __init__(self, name, aadhar_number, dob, finger_print, retina):
        self.name = name
        self.aadhar_number = aadhar_number
        self.dob = dob
        self._finger_print = finger_print
        self.__retina = retina

    def display_userData(self):

        print(f"aadhar:{self.aadhar_number},retina:{self.__retina}")
var=Aadhar("dhanush",26554,"17/02/2003","sgh","gfdgg")
var.display_userData()
retina_var=var.getRetina()
print(retina_var)

