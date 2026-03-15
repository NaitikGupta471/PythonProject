class familymembers():
    name = "Naitik Gupta"
    Relation = "Self"
    Age = 15
    DOB = "30/06/2009"
    Occupation = "School Student"
    Height = "5.5"
    Weight = 42
    def info(self):
        print(f"{self.name} is a {self.Occupation} and his/her age is {self.Age}")

Naitik = familymembers()
jaya = familymembers()
Nitin = familymembers()
Asha = familymembers()
Nanhe = familymembers()

# Jaya Gupta

jaya.name = "Jaya Gupta"
jaya.Relation = "Sister"
jaya.Age = 18
jaya.DOB = "21/07/2005"
jaya.Occupation = "College Student"
jaya.Height = "5.3"
jaya.Weight = 40

# Nitin Gupta

Nitin.name = "Nitin Gupta"
Nitin.Relation = "Brother"
Nitin.Age = 17
Nitin.DOB = "27/02/2007"
Nitin.Occupation = "Student"
Nitin.Height = "5.6"
Nitin.Weight = 50

# Asha Gupta

Asha.name = "Asha Gupta"
Asha.Relation = "Mother"
Asha.Age = 38
Asha.DOB = "15/07/1986"
Asha.Occupation = "Housewife"
Asha.Height = "5.2"
Asha.Weight = 70

#Nanhe Gupta

Nanhe.name = "Nanhe Lal Gupta"
Nanhe.Relation = "Father"
Nanhe.Age = None
Nanhe.DOB = None
Nanhe.Occupation = "Vegetable Seller"
Nanhe.Height = "5.8"
Nanhe.Weight = 68

Naitik.info()
jaya.info()
Nitin.info()
Asha.info()
Nanhe.info()
input()