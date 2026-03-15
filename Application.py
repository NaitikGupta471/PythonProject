# Information required to fill

name1 = input("Enter your name: ")
name = name1.capitalize()
Class = int(input("Enter your Class: "))
Section1 = input("Enter your section: ")
Section = Section1.capitalize()
Roll_no = int(input("Enter your roll no: "))
School_name1 = input("Enter your school name only(not any adress): ")
School_name = School_name1.capitalize()
School_Adress1 = input("Enter your school Adress now: ")
School_Adress = School_Adress1.capitalize()
LeaveFirstDate = input("Enter your First Date of leave(DD-MM-YYYY): ")
LeaveLastDate = input("Enter your last Date of leave(DD-MM-YYYY): ")
NumberOfDays = int(input("Enter Number of days of leave: "))
MobileNo = int(input("Enter your mobile number: "))
To1 = input("To sir or Mam: ")
To = To1.capitalize()

# Application start from here> 

Application = f'''
To
The Principal
{School_name}
{School_Adress}
\nSubject: An urgent piece of work
\nRespected {To},
\tI want to say that I am student of class {Class}-{Section} from our school.
I have an urgent piece of work at home. So, I cannot come to school {NumberOfDays} days
from {LeaveFirstDate} to {LeaveLastDate}. Kindly Grant me leave for {NumberOfDays} days.\n
Thank You
Yours Obediently\n
Name: {name}\t\t\t\tMobile No: {MobileNo}
Class: {Class}\t\t\t\t\tRoll no: {Roll_no}
'''
print(Application)
print(input("Press Enter to close: "))