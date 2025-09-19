'''
course.py
'''
import mysql.connector as ms
import format_module
mycon=ms.connect(host="localhost",user="root",passwd="nandini", database="prisoner_db")
mycur=mycon.cursor()

'''
add_course():- This function will add data in the course table
'''
def add_course():
    id=input("Enter course id \t")
    name=input("Enter course name \t")
    dur=int(input("Enter course duration\t"))
    categ=input("Enter course category\t")
    query="""insert into course(courseid,coursename,duration_course,course_category)
values('{}','{}',{},'{}')""".format(id,name,dur,categ)
    mycur.execute(query)
    mycon.commit()
    print("Record added")
    
'''
To display all the records from course table
format_module is created for displaying the data in tabular form
sweetgrid() is user defined function from format_module
'''

def display_course():
    display_course="select * from course"
    mycur.execute(display_course)
    course=mycur.fetchall()
    format_module.sweetgrid(course,mycur)

'''
This function will take courseid as parameter and
display the data from course table.
The function will also display an error message
if course id is not found.
'''

def course_search(courseid):
    search="""select * from course
where courseid='{}'""".format(courseid)
    mycur.execute(search)
    data=mycur.fetchall()
    if data:
        format_module.sweetgrid(data,mycur)
    else:
        print("Course not found")

'''
This function will take category name as input and will display the
list of courses belonging to that category. Following are the categories
Business, Computer Sc, AI, Human Resource Management and Engineering
'''
def search_categ():
    query="select distinct(course_category) as categories from course"
    mycur.execute(query)
    data=mycur.fetchall()
    format_module.sweetgrid(data,mycur)
    category=input("Enter category name of category to see")
    query1="""select * from course where course_category='{}'""".format(category)
    mycur.execute(query1)
    data1=mycur.fetchall()
    format_module.sweetgrid(data1,mycur)
'''
This function will return 1 if course id exists otherwise
will return 0
'''

def course_ret(id):
    query="select * from course where courseid='{}'".format(id)
    mycur.execute(query)
    data=mycur.fetchall()
    if data:
        return 1
    else:
        return 0
'''
This function will update the course duration
on the basis of id entered.
'''
def update_course(id):
    ch=course_ret(id)
    if ch==1:
        dur=int(input("Enter the new course duration"))
        query="""update course
set duration_course={}
where courseid='{}'""".format(dur,id)
        mycur.execute(query)
        mycon.commit()
        print("Course duration updated")
    else:
        print("Course id does not exist")

'''
This function will delete the course 
on the basis of id entered.
'''
def delete_course(id):
    c=course_ret(id)
    if c==1:
        course_search(id)
        ch=input("Are you sure you wish to delete Y/N \t")
        if ch.lower()=='y':
            delete="""delete from course where courseid='{}'""".format(id)
            mycur.execute(delete)
            mycon.commit()
            print("Record deleted")
    else:
        print("Course does not exist")
