'''
menu.py will import all the modules
'''
import prisoner
import faculty
import course
import job
import prisoner_course_status
import prisoner_job_allotment
import report

def menu():    
    while True:
        print()
        print("1.Prisoner")
        print("2.Faculty")
        print("3.Course")
        print("4.Job")
        print("5.Prisoner course status")
        print("6.Prisoner job allotment")
        print("7.reports")
        print("8.Quit")
        choice=int(input("Enter Choice"))
        if choice==1:
            cp=0
            while cp!=7:
                print()
                print("1. Add a new prisoner")
                print("2. Show all prisoners")
                print("3. Find a prisoner")
                print("4. Search on basis of year")
                print("5. Update releasedate of a prisoner")
                print("6. Delete record of a prisoner")                
                print("7. Stop")
                cp=int(input("Enter choice\t"))
                print()
                if cp==1:
                    prisoner.add_prisoner()
                elif cp==2:
                    prisoner.display_prisoner()
                elif cp==3:
                    prisonerid=input("Enter prisoner id\t")
                    prisoner.search_prisoner(prisonerid)
                elif cp==4:
                    y=int(input("Enter year \t"))
                    prisoner.search_year(y)
                elif cp==5:
                    prisonerid=input("Enter prisoner id\t")
                    prisoner.update_releasedate(prisonerid)
                elif cp==6:
                    prisonerid=input("Enter prisoner id\t")
                    prisoner.del_prisoner(prisonerid)                
                elif cp==7:
                    pass
                else:
                    print("Invalid choice")
        elif choice==2:
            cf=0
            while cf!=6:
                print()                
                print("1. Add new faculty")
                print("2. Display all faculty")
                print("3. Search for teachers based on course")
                print("4. Update subject")
                print("5. Delete faculty information")
                print("6. Quit")
                cf=int(input("Enter your choice\t"))
                print()                
                if cf==1:
                    faculty.add_faculty()
                elif cf==2:
                    faculty.display_faculty()
                elif cf==3:
                    courseid=input("Enter course you want to search\t")
                    faculty.faculty_search_course(courseid)
                elif cf==4:
                    faculty.update_faculty()
                elif cf==5:
                    fid=input("Enter Facultyid you want to delete\t")
                    faculty.delete_faculty(fid)    
                elif cf==6:
                    pass
                else:
                    print("Invalid choice")
        elif choice==3:
            cc=0
            while cc!=7:
                print()                
                print("1. Add new course")
                print("2. Display all courses")
                print("3. Search for course")
                print("4. Search on the basis of category")
                print("5. Update course length")
                print("6. Delete course")                
                print("7. Quit")
                cc=int(input("Enter choice"))
                print()                
                if cc==1:
                    course.add_course()                    
                elif cc==2:
                    course.display_course()
                elif cc==3:
                    courseid=input("Enter course id to search\t")
                    course.course_search(courseid)
                elif cc==4:
                    course.search_categ() 
                elif cc==5:
                    courseid=input("Enter course id to update  duration of \t")
                    course.update_course(courseid)
                elif cc==6:
                    courseid=input("Enter course id to delete \t")
                    course.delete_course(courseid)                                   
                elif cc==7:
                    pass
                else:
                    print("Invalid choice")
        elif choice==4:
             cj=0
             while cj!=6:
                 print()                 
                 print("1. Add new job")
                 print("2. Display all jobs")
                 print("3. Search for job requiring a particular course")
                 print("4. Search on basis of serial number")
                 print("5. Delete job")                 
                 print("6. Quit")
                 cj=int(input("Enter choice"))
                 print()
                 if cj==1:
                     job.add_job()
                 elif cj==2:
                     job.display_job()                 
                 elif cj==3:
                     id=input("Enter course id to search\t")
                     job.job_course_search(id)    
                 elif cj==4:
                     id=input("Enter serial number to search\t")
                     job.search_job(id)
                 elif cj==5:
                     id=input("Enter serial number to delete\t")
                     job.delete_job(id)  
                 else:
                    print("Invalid choice")
        elif choice==5:
             choice_status=0
             while choice_status!=6:
                 print()
                 print("1. Registering prisoner for course")
                 print("2. Display records")
                 print("3. Search for courses of a prisoner")
                 print("4. Update status of courses")                 
                 print("5. Delete record")
                 print("6. Quit")
                 print()
                 choice_status=int(input("Enter choice"))
                 print()
                 if choice_status==1:
                     prisonerid=input("Enter prisoner id\t")                     
                     prisoner_course_status.prisoner_course_registration(prisonerid)
                 elif choice_status==2:
                     prisoner_course_status.prisoner_course_display()
                 elif choice_status==3:
                     prisonerid=input("Enter prisoner id\t")
                     prisoner_course_status.prisoner_course_search(prisonerid)
                 elif choice_status==4:
                     prisonerid=input("Enter prisoner id\t")
                     courseid=input("Enter course id")
                     prisoner_course_status.prisoner_course_update(prisonerid,courseid)                 
                 elif choice_status==5:
                     prisonerid=input("Enter prisoner id\t")
                     courseid=input("Enter course id")                     
                     prisoner_course_status.prisoner_course_delete(prisonerid,courseid)
                 elif choice_status==6:
                     pass                     
                 else:
                    print("Invalid choice")    
        elif choice==6:
            ca=0
            while ca!=5:
                print()
                print("1. Prisoner job registration")
                print("2. Display")
                print("3. Search")
                print("4. Delete ")
                print("5. Quit")
                print()
                ca=int(input("Enter choice"))
                print()
                if ca==1:
                       prisonerid=input("Enter prisoner id\t")
                       prisoner_job_allotment.prisoner_job_registration(prisonerid)
                elif ca==2:
                    prisoner_job_allotment.pja_display()
                elif ca==3:
                    allotmentid=input("Enter allotment id")
                    prisoner_job_allotment.pja_search(allotmentid)
                elif ca==4:
                    allotmentid=input("Enter allotment id")
                    prisoner_job_allotment.pja_delete(allotmentid)
                elif ca==5:
                    pass
                else:
                    print("Invalid choice")
        elif choice==7:
             cr=0
             while cr!=5:
                 print()
                 print("1. Show all the prisoners registered for jobs")
                 print("2. Show the popularity of courses")
                 print("3. Show all completed courses")
                 print("4. Show all ongoing cources")
                 print("5. Quit")
                 cr=int(input("Enter choice"))
                 print()
                 if cr==1:
                     report.prisoner_jobs()
                 elif cr==2:
                     report.popular_course()
                 elif cr==3:
                     report.complete_course()                     
                 elif cr==4:
                     report.ongoing_course()
                 elif cr==5:
                    pass
                 else:
                    print("Invalid choice") 
        else:
             print()
             print("Invalid choice")

print("Admin Login")
code=input("Enter password")
if code=='04101995':
    menu()
else:    
    print("Password entered is incorrect")
                    
                

        
