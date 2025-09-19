'''
report.py
This module will display different type of reports
from all the tables
'''

import mysql.connector as ms
import job
import prisoner
import format_module

mycon=ms.connect(host="localhost",user="root",passwd="nandini", database="prisoner_db")
mycur=mycon.cursor()

'''
prisoner_jobs(): This function will display data from the
prisoner and prisoner_job_allotment table
It will display a report showing the details and count
of prisoners allotted the job
'''
def prisoner_jobs():
    query="""select a.prisonerid,p.prisonername,j.job_title
from prisoner_job_allotment a,prisoner p,job j
where a.prisonerid=p.prisonerid and a.srno=j.srno"""
    mycur.execute(query)
    rcount=mycur.rowcount
    data=mycur.fetchall()
    format_module.sweetgrid(data,mycur)
    print("No of prisoners allotted the job\t", rcount)

'''
popular_course():- This function will generate a report showing
the course name and number of prisoners enrolled in that course.
The data is sorted in descending order of the count
'''
def popular_course():
    query="""select c.coursename,count(s.prisonerid)
    from course c,prisoner_course_status s
    where c.courseid=s.courseid
    group by c.coursename
    order by count(s.prisonerid) desc
    """
    mycur.execute(query)
    data=mycur.fetchall()
    format_module.sweetgrid(data,mycur)


'''
complete_course():- This function will join data from prisoner
course and prisoner_course_status table and will display the prisoner id
prisonername and course name of Completed courses
'''


def complete_course():
    query="""select s.prisonerid, p.prisonername, c.coursename
from prisoner p,course c,prisoner_course_status s
where p.prisonerid=s.prisonerid and c.courseid=s.courseid
and s.ongoing_completed='C'"""
    mycur.execute(query)
    data=mycur.fetchall()
    format_module.sweetgrid(data,mycur)

'''
ongoing_course():- This function will join data from prisoner
course and prisoner_course_status table and will display the prisoner id
prisonername and course name of ongoing courses
'''

def ongoing_course():
    query="""select s.prisonerid, p.prisonername, c.coursename
from prisoner p,course c,prisoner_course_status s
where p.prisonerid=s.prisonerid and c.courseid=s.courseid
and s.ongoing_completed='O'"""
    mycur.execute(query)
    data=mycur.fetchall()
    format_module.sweetgrid(data,mycur)


    

    
