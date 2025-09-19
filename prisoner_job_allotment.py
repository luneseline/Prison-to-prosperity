'''
prisoner_job_allotment.py
'''

import mysql.connector as ms
import job
import prisoner
import format_module
mycon=ms.connect(host="localhost",user="root",passwd="nandini", database="prisoner_db")
mycur=mycon.cursor()

'''
This function will take prisonerid as parameter and
allow the prisoner to register for the job after completing the required course
The data of registered prisoner will be added in the
prisoner_job_allotment table

After the insertion the number of jobs will be decreased by 1
in the job table
'''
def prisoner_job_registration(prisonerid):
    c=prisoner.prisoner_ret(prisonerid)
    if c==1:
        print("Completed courses of prisoners")
        disp_c_completed(prisonerid)
        print()
        query="""select courseid,ongoing_completed from prisoner_course_status where prisonerid='{}'""".format(prisonerid)
        mycur.execute(query)
        cdata=mycur.fetchall()        
        for i in cdata:
            if i[1]=='C':
                job.job_course_search(i[0])

        ch=int(input("Enter serial number of job you want"))
        query=""" select * from job where srno='{}'""".format(ch)
        
        mycur.execute(query)
        data=mycur.fetchone()
        courseid=data[3]        
        for i in cdata:
            if i[0]==courseid:
                flag=1
                break
        else:
            flag=0

        if flag==1:
            #Search for a job from the job table on the basis of id
            job.search_job(ch)
            choice=input("Do you wish to register for this job Y/N\t")
            if choice.lower()=='y':
                allotmentid=input("Enter allotment id")
                query=""" insert into prisoner_job_allotment
    values('{}',CURDATE(),{},'{}')""".format(allotmentid,ch,prisonerid)
                mycur.execute(query)
                mycon.commit()
                print("Prisoner registered for job")
                
                #To Decrease the job by 1 from job table. Ch is job id
                job.autodecrement(ch)
        else:
            print(" Job not available for completed courses")

'''
This function will display all the data from prisoner_job_allotment table
'''

def pja_display():
    query=""" select * from prisoner_job_allotment"""
    mycur.execute(query)
    data=mycur.fetchall()
    format_module.sweetgrid(data,mycur)
    
'''
This function will take allotment id as parameter and search from the table
'''
def pja_search(allotmentid):
    query=""" select * from prisoner_job_allotment where allotmentid='{}'""".format(allotmentid)
    mycur.execute(query)
    data=mycur.fetchall()
    if data:
        format_module.sweetgrid(data,mycur)
    else:
        print("Invalid allotment id")

'''
This function will delete data from prisoner job allotment table on the basis
of id entered.
'''
def pja_delete(id):
    query=""" select * from prisoner_job_allotment where allotmentid='{}'""".format(id)
    mycur.execute(query)
    data=mycur.fetchall()
    if data:
        pja_search(id)
        print("Are you sure you wish to delete this record")
        c=input("Enter choice Y/N")
        if c.lower()=='y':
            delete="""delete from prisoner_job_allotment where allotmentid='{}'""".format(id)
            mycur.execute(delete)
            mycon.commit()
            print("Record deleted")
    else:
        print("Invalid allotment id")        

'''
This function will display the details of prisoner's ongoing courses on the basis of prisonerid
'''
def disp_c_ongoing(prisonerid):
    c=prisoner.prisoner_ret(prisonerid)
    if c==1:
        query="""select prisonerid,courseid,ongoing_completed from prisoner_course_status where prisonerid={}""".format(prisonerid)
        mycur.execute(query)
        cdata=mycur.fetchall()
        l=[]
        for i in cdata:
            if i[2]=='O':
                l.append(i)
        format_module.sweetgrid(l,mycur)
    else:
        print("Invalid prisoner id")

'''
This function will display the details of prisoner's complete courses on the basis of prisonerid
'''
def disp_c_completed(prisonerid):
    c=prisoner.prisoner_ret(prisonerid)
    
    if c==1:
        query="""select prisonerid,courseid,ongoing_completed from prisoner_course_status where prisonerid= '{}' """.format(prisonerid)
        mycur.execute(query)
        cdata=mycur.fetchall()
        l=[]
        for i in cdata:
            if i[2]=='C':
                l.append(i)
        format_module.sweetgrid(l,mycur)
    else:
        print("Invalid prisoner id")     
