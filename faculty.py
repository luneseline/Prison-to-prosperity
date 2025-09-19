'''
faculty.py
'''
import mysql.connector as ms
import course
import format_module
mycon=ms.connect(host="localhost",user="root",passwd="nandini", database="prisoner_db")
mycur=mycon.cursor()

'''
add_faculty():- This function will add data in the faculty table
'''
def add_faculty():
    fid=input("Enter faculty id \t")
    fname=input("Enter faculty name \t")
    fquali=input("Enter faculty qualifications \t")
    fexp=int(input("Enter experience in years \t"))
    print("The currently available courses are")
    course.display_course()
    
    cid1=input("Enter course id of the first course you wish to teach \t")
    cid2=input("Enter course id of the second course you wish to teach(press enter if none) \t")
    cid3=input("Enter course id of the third course you wish to teach(press enter if none) \t")
    if cid2=='':
        cid2=None
    if cid3=='':
        cid3=None    
    query="""insert into faculty(facultyid,faculty_name,qualification,experience,course_id1,course_id2,course_id3)
values('{}','{}','{}',{},'{}','{}','{}')""".format(fid,fname,fquali,fexp,cid1,cid2,cid3)
    mycur.execute(query)
    print("record added")
    mycon.commit()

'''
To display all the records from faculty table
'''  
def display_faculty():
    mycur.execute("select * from faculty")
    data=mycur.fetchall()
    #To display data in tabular form
    format_module.sweetgrid(data,mycur)

'''
This function will take courseid as parameter and
search the faculty id that is teaching that course
'''
def faculty_search_course(courseid):
    query="""select * from faculty
where course_id1='{}' or course_id2='{}' or course_id3='{}'""".format(courseid,courseid,courseid)
    mycur.execute(query)
    data=mycur.fetchall()
    #To display data in tabular form
    format_module.sweetgrid(data,mycur)

'''
This function will update the courses that faculty is teaching
'''
def update_faculty():
    cn=int(input("Enter course number you wish to replace 1/2/3"))
    fid=input("Enter faculty id")
    c1id=input("Enter new course id")
    if cn==1:
        query="""update faculty
    set course_id1='{}'
    where facultyid='{}'""".format(c1id,fid)
        mycur.execute(query)
        mycon.commit()
        print("Record Updated")
    elif cn==2:
        query="""update faculty
    set course_id2='{}'
    where facultyid='{}'""".format(c1id,fid)
        mycur.execute(query)
        mycon.commit()
        print("Record Updated")
    elif cn==3:
         query="""update faculty
    set course_id3='{}'
    where facultyid='{}'""".format(c1id,fid)
         mycur.execute(query)
         mycon.commit()
         print("Record Updated")
    else:
        print("Invalid choice")
        
    
'''
This function will delete the faculty id
'''    
def delete_faculty(id):
    query="select * from faculty where facultyid='{}'".format(id)
    mycur.execute(query)
    data=mycur.fetchall()
    if data:
        format_module.sweetgrid(data,mycur)
        print("Are you sure you want to delete record ")
        choice=int(input("Enter 1 to delete \nEnter 0 to stop \n"))
        
        if choice==1:
            delete="""delete from faculty where facultyid='{}'""".format(id)
            mycur.execute(delete)
            mycon.commit()
            print("Record deleted")
        elif choice==0:
            pass
    else:
        print("Faculty id does not exist")    

'''
This function will take faculty id and course id as parameter and
return 1 if faculty teaches that course
'''

def faculty_ret(fid,cid):
    query="select course_id1,course_id2,course_id3 from faculty where facultyid='{}'".format(fid)
    mycur.execute(query)
    data=mycur.fetchone()
    if data:
        if cid in data:
            return 1
        else:
            print("Faculty does not teach course")
            return 0
    else:
        print("Faculty id does not exist")
        return 0

