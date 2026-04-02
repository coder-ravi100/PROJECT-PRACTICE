from django.db import models

# Create your models here.
'''
Concepts And Topic
1.Foreign

*Situation
1 Comapny 
Many Employees

Company Table
-------------
id | name
1  | Google
2  | Amazon

Employee Table
--------------
id  | name | Company_id
1   | A    |  1  --->Google
2   | B    |  1  --->Google
3   | C    |  2  --->Amazon

Relation --> Company (1) --> Employee (Many)
Iss liye ForeignKey = Employee mein Hai

class Company(models.model):
    name = model.charField(max_length = 100)

class Employee(Models.model):
    name = models.charField(max_length = 100)
    company = models.ForeignKey(Company, On_delete = models.CASCADE)

------------------------------------------------------------------------
  
2.ONE TO ONE
*Situation
1.User
2.Profile

UserTable
---------
id  | Name
1   |  A
2   |  B

Profile Table
-------------
id  | user_id (UNIQUE) | Address
1   |        1         | Delhi
2   |        2         | Mumbai

--->User_id Repeat Nahi Ho Raha
Yahi UNIQUE Constraint Hai

Relation --->  User(1) <-> Profile(1)

class Profile(models.model):
    user = models.OneToOneField(User, On_delete = models.CASCADE)

---------------------------------------------------------------------------



'''
