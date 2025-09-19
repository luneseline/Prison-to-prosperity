'''
prisoner.py
'''
import mysql.connector as ms
import format_module
from datetime import datetime

mycon=ms.connect(host="localhost",user="root",passwd="nandini", database="prisoner_db")
mycur=mycon.cursor()

'''
add_prisoner():- This function will add data in the prisoner table
'''
def add_prisoner():
    prisonerid=input("Enter prisoner id\t")
    prisonername=input("Enter prison name\t")
    releasedate=input("Enter date of release YYYY/MM/DD. Use / as separator\t")
    
    year,mon,day=map(int,releasedate.split('/'))
    reldate=datetime(year,mon,day).date()
                     
    today = datetime.now().date()
    if reldate<today:
        print("release date has already passed")
    else:
        remdays=rem_days(reldate)
        add_prisoner="""insert into prisoner(prisonerid,prisonername,date_of_release,remaining_days)
values('{}','{}','{}',{})""".format(prisonerid,prisonername,releasedate,remdays)
        mycur.execute(add_prisoner)
        print("Record inserted in Prisoner table")
        mycon.commit()
'''
This function calculates the days remaining
'''

def rem_days(release_date):
    #To find the today's date
    today = datetime.now().date()    
    
    #To calculate remaining days
    remaining_days = (release_date - today).days
    return remaining_days

'''
To display all the records from prisoner table
format_module is created for displaying the data in tabular form
sweetgrid() is user defined function from format_module
'''
def display_prisoner():
    display_prisoner="select * from prisoner"
    mycur.execute(display_prisoner)
    prisoner=mycur.fetchall()
    #To display data in tabular form
    format_module.sweetgrid(prisoner,mycur)    

'''
This function will take prisonerid as parameter and
display the data of that prisoner. It will display an error message
if prisoner id is not found.
'''
def search_prisoner(prisonerid):    
    search="""select * from prisoner
where prisonerid='{}'""".format(prisonerid)
    mycur.execute(search)
    data=mycur.fetchall()
    if data:
        format_module.sweetgrid(data,mycur)
    else:
        print("Prisoner not found")

'''
This function will take year as parameter and
generate the report of the prisoners releasing in that year
'''
def search_year(year):
    #year=int(input("Enter year of release you want to see\t"))
    query=""" select * from prisoner
where date_of_release like '{}%' """.format(year)
    mycur.execute(query)
    data=mycur.fetchall()
    
    if data:
        format_module.sweetgrid(data,mycur)    
       
    else:
        print("no prisoner releasing that year") 

'''
This function will update the release date of the prisoner id entered.
'''
def update_releasedate(prisonerid):
    var_newreleasedate=input("Enter new date of release YYYY/MM/DD\t")
    
    update="""update prisoner
set date_of_release='{}'
where prisonerid='{}'""".format(var_newreleasedate,prisonerid)
    mycur.execute(update)
    mycon.commit()
    print("Record updated")
    
'''
This function will delete the prisoner data on the basis of id.
'''  
def del_prisoner(prisonerid):
    confirm="""select * from prisoner
where prisonerid='{}'""".format(prisonerid)
    
    mycur.execute(confirm)
    data=mycur.fetchall()
    if data:
        format_module.sweetgrid(data,mycur)
        print("Are you sure you want to delete record ")
        choice=int(input("Enter 1 to delete \nEnter 0 to stop \n"))
        
        if choice==1:
            delete="""delete from prisoner where prisonerid='{}'""".format(prisonerid)
            mycur.execute(delete)
            mycon.commit()
            print("Record deleted")
        elif choice==0:
            pass
        else:
            print("invalid choice")
    else:
        print("Prisoner not found")

'''
This function will take cursor as parameter and update
the remaining days automatically when the project runs
This function will be called in prisoner.py
'''

def update_rem_days(mycur):
    today = datetime.now().date()
    mycur.execute("SELECT prisonerid,date_of_release FROM prisoner")
    prisoners =mycur.fetchall()
    for prisoner in prisoners:
        id, release_date = prisoner
        rem_day= rem_days(release_date)
        query='''update prisoner
            set remaining_days=%s
            where prisonerid =%s '''
        mycur.execute(query,(rem_day,id))

'''
This function will delete any records of prisoners who have been released automatically
This function will be called in prisoner.py
'''
        
def auto_delete(mycur):
    mycur.execute("select prisonerid,remaining_days from prisoner")
    data=mycur.fetchall()
    for prisoner in data:
        if prisoner[1]<=0 :
            delete="""delete from prisoner where prisonerid='{}'""".format(prisoner[0])
            mycur.execute(delete)
    mycon.commit()
'''
This function will check if the given prisonerid exists or not
'''    

def prisoner_ret(id):
    query="select * from prisoner where prisonerid='{}'".format(id)
    mycur.execute(query)
    data=mycur.fetchall()
    
    if data:
        return 1
    else:
        return 0

#Calling functions for auto delete of prisoner record if remaining days are 0
auto_delete(mycur)
#Calling function for auto updation of remaining days
update_rem_days(mycur)
