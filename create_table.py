'''
create_table.py
This module will create tables in the prisoner_db database
'''

import mysql.connector as ms
mycon=ms.connect(host="localhost",user="root",passwd="nandini")

    
mycur=mycon.cursor()
db="create database IF NOT EXISTS prisoner_db"
mycur.execute(db)
opendb_query="use prisoner_db"
mycur.execute(opendb_query)

'''
This function will create prisoner table"
'''    
def create_prisoner_table():
    #mycur=mycon.cursor()
    create_prisoner_table="""create table prisoner
(prisonerid varchar(5) PRIMARY KEY NOT NULL,
prisonername varchar(25),
date_of_release DATE,
remaining_days integer)"""
    mycur.execute(create_prisoner_table)
    print("Table Prisoner Created")

'''
This function will create course table"
'''
def create_course_table():
    create_course_query="""create table course
(courseid varchar(5) PRIMARY KEY NOT NULL,
coursename varchar(25),
duration_course integer,
course_category varchar(25))"""
    mycur.execute(create_course_query)
    print("Table Course Created")

'''
This function will create faculty table"
'''
def create_faculty_table():
    create_faculty_query="""create table faculty
(facultyid varchar(5) PRIMARY KEY NOT NULL,
faculty_name varchar(25),
qualification varchar(25),
experience integer,
course_id1 varchar(5),
course_id2 varchar(5),
course_id3 varchar(5))"""
    mycur.execute(create_faculty_query)
    print("Table Faculty Created")

'''
This function will create job table"
'''
#Company table
def job_table():
    job_table="""create table job
(srno integer PRIMARY KEY NOT NULL,
company_name varchar(15),
location varchar(45),
courseid varchar(4),
job_title varchar(45),
salary integer,
total_job integer,
job_left integer)"""
    mycur.execute(job_table)
    print("Table Job Created")

'''
This function will create prisoner course status table"
'''
def prisoner_course_status():
    prisoner_course_status="""create table prisoner_course_status
(sno integer  PRIMARY KEY NOT NULL AUTO_INCREMENT,
courseid varchar(5),
prisonerid varchar(5),
facultyid varchar(5),
ongoing_completed varchar(1) DEFAULT 'O',
date_of_start DATE)"""
    mycur.execute(prisoner_course_status)
    print("Table Prisoner Course Status Created")

'''
This function will create prisoner job allotment table"
'''
def prisoner_job_allotment():
    prisoner_job_allotment="""create table prisoner_job_allotment
(allotmentid varchar(5) PRIMARY KEY NOT NULL,
allotment_date date,
srno integer,
prisonerid varchar(5))"""
    mycur.execute(prisoner_job_allotment)
    print("Table Prisoner Job Allotment Created")   



#Calling functions to create table
create_prisoner_table()
create_course_table()
create_faculty_table()
job_table()
prisoner_course_status()
prisoner_job_allotment()


mycon.commit()
mycon.close()
