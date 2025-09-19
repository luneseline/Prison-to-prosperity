'''
job.py
'''

import format_module
import course
import mysql.connector as ms
mycon=ms.connect(host="localhost",user="root",passwd="nandini", database="prisoner_db")
mycur=mycon.cursor()

'''
add_job():- This function will add data in the job table
'''
def add_job():
    srno=int(input("Enter serial number \t"))
    compname=input("Enter company name \t")
    location=input("Enter location \t")
    courseid=input("Enter id of course req\t")
    jobtitle=input("Enter job tile\t")
    salary=int(input("Enter salary per annum\t"))
    nojob=int(input("Enter number of jobs available\t"))
    c=course.course_ret(courseid)
    if c==1:
        query="""insert into job(srno,company_name,location,courseid,job_title,salary,total_job,job_left)
        values({},'{}','{}','{}','{}',{},{},{})""".format(srno,compname,location,courseid,jobtitle,salary,nojob,nojob)
        mycur.execute(query)
        mycon.commit()
        print("record added")
    else:
        print("invalid courseid")

def ret_job(id):
    query=""" select * from job where srno={}""".format(id)
    mycur.execute(query)
    data=mycur.fetchall()
    if data:
        return 1
    else:
        return 0
    

'''
This function will take jobid as parameter and
display the data from job table. It will display an error message
if job id is not found.
'''
def search_job(id):
    flag=ret_job(id)
    if flag==1:
        query=""" select * from job where srno={}""".format(id)
        mycur.execute(query)
        data=mycur.fetchall()
        format_module.sweetgrid(data,mycur)
    else:
        print("Serial number not found")

'''
This function will take jobid as parameter and
search the data from job table on the basis of course id.
It will display an error message
if job id is not found.
'''
def job_course_search(id):
    f=course.course_ret(id)
    if f==1:
        query=""" select * from job where courseid='{}'""".format(id)
        mycur.execute(query)
        data=mycur.fetchall()
        format_module.sweetgrid(data,mycur)
    else:
        print("Serial number not found")
        
'''
This function will display all the data from job table

'''
def display_job():
    query=""" select * from job"""
    mycur.execute(query)
    data=mycur.fetchall()
    format_module.sweetgrid(data,mycur)

'''
This function will delete jobs on the basis of id passed
as parameter
'''   
def delete_job(id):
    flag=ret_job(id)
    if flag==1:
        search_job(id)
        print("Are you sure you wish to delete this record")
        c=input("Enter choice Y/N")
        if c.lower()=='y':
            delete="""delete from job where srno='{}'""".format(id)
            mycur.execute(delete)
            mycon.commit()
            print("Record deleted")
    else:
        print("Invalid serial number")

'''
This function will decrement the value of job left by 1
This function will be called in prisoner job_allotment.py
'''
def autodecrement(id):
    flag=ret_job(id)
    if flag==1:
        query=""" update job set job_left=job_left-1 where srno={}""".format(id)
        mycur.execute(query)
        mycon.commit()
    else:
        print("Invalid serial number")


        
        
            
    
