'''
prisoner_course_status.py
This file will register prisoner in a course, display and update the details
from prisoner_course_status table.
'''

#importing modules
import prisoner
import course
import job
import faculty
import format_module

#Establishing connection
import mysql.connector as ms
mycon=ms.connect(host="localhost",user="root",passwd="nandini", database="prisoner_db")

mycur=mycon.cursor()
'''
This function will register prisoner for a course
The record will be inserted in prisoner_course_status table
'''
def prisoner_course_registration(prisonerid):
    #To check prisoner id from prisoner table
    c=prisoner.prisoner_ret(prisonerid)
    if c==1:
        print("Available Courses")
        print()
        #To display course detail from course table
        course.display_course()

        #Search for course id
        courseid=input("Enter course id of course you are interested in")

        #To check whether course id exists or not
        check=course.course_ret(courseid)
        
        if check==1:
            print()
            #To display the details of faculties teaching that course
            faculty.faculty_search_course(courseid)

            
            facultyid=input("Enter faculty id of teacher you want to study from")
            checkf=faculty.faculty_ret(facultyid,courseid)
            if checkf==1:
                choice=input("Do you want to continue with this course Y/N")
                if choice =='Y'or choice=="y":
                   q="""Insert into prisoner_course_status(courseid,prisonerid,facultyid,date_of_start)
                   values('{}','{}','{}',CURDATE()+1)""".format(courseid, prisonerid,facultyid)
                   mycur.execute(q)
                   mycon.commit() 
                   print("You are registered in course")
                elif choice=='N':
                   pass
        else:
            print("invalid course id")
    else:
        print("prisoner not found")
        
'''
This function will display from prisoner_course_status
'''
def prisoner_course_display():
    display_prisoner="select * from prisoner_course_status"
    mycur.execute(display_prisoner)
    prisoner=mycur.fetchall()
    format_module.sweetgrid(prisoner,mycur)

'''
This function will take prisonerid as parameter and
display the data from prisoner_course_status.
It will display an error message if prisoner id is not found.
'''
def prisoner_course_search(pid):
    search="""select * from prisoner_course_status
where prisonerid='{}' """.format(pid)
    mycur.execute(search)
    data=mycur.fetchall()
    if data:
        format_module.sweetgrid(data,mycur)
    else:
        print("Prisoner not found")
'''
This function will update the status to Complete in
ongoing_completed attribute.
'''
def prisoner_course_update(pid,cid):
    query="""update prisoner_course_status
set ongoing_completed='C'
where prisonerid='{}' and courseid='{}'""".format(pid,cid)
    mycur.execute(query)
    mycon.commit()
    print("Course status is now completed")

'''
This function will delete the data from prisoner_course_status table
on the basis of prisoner id and course id
'''
def prisoner_course_delete(pid,cid):
    query="select * from prisoner_course_status where prisonerid='{}' and courseid='{}'""".format(pid,cid)
    mycur.execute(query)
    data=mycur.fetchall()
    if data:
        format_module.sweetgrid(data,mycur)
        print("Are you sure you want to delete record ")
        choice=int(input("Enter 1 to delete \nEnter 0 to stop \n"))
        
        if choice==1:
            delete="""delete from prisoner_course_status where prisonerid='{}' and courseid='{}'""".format(pid,cid)
            mycur.execute(delete)
            mycon.commit()
            print("Record deleted")
        elif choice==0:
            pass
    else:
        print("Record does not exist")    
    






    
  
