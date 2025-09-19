'''
sampledata.py
This file is containing the dummy data of all the tables.
This file will be used for the project demonstation
'''

import mysql.connector as ms
mycon=ms.connect(host="localhost",user="root",passwd="nandini",database="prisoner_db")
mycur=mycon.cursor()

'''
Adding sample data to prisoner table
'''
def sample_prisoner():
    add_prisoner="""insert into prisoner(prisonerid,prisonername,date_of_release,remaining_days)
values('P001', 'John Doe', '2025-02-15',1),
('P002', 'Jane Smith', '2024-08-20',1),
('P003', 'Bob Johnson', '2026-01-10',1),
('P004', 'Maria Davis', '2025-05-25',1),
('P005', 'David Lee', '2024-12-01',1),
('P006', 'Sophia Brown', '2026-03-15',1),
('P007', 'Michael White', '2025-09-20',1),
('P008', 'Emily Chen', '2024-06-15',1),
('P009', 'William Harris', '2026-02-05',1),
('P010', 'Olivia Martin', '2025-11-10',1),
('P011', 'John Doe', '2024-12-15', 38),
('P012', 'Jane Smith', '2025-01-10', 64),
('P013', 'Mike Johnson', '2024-11-20', 13),
('P014', 'Emily Brown', '2025-02-25', 110),
('P015', 'Chris Evans', '2024-12-05', 28),
('P016', 'Anna Davis', '2024-11-30', 23),
('P017', 'James Wilson', '2025-03-15', 128),
('P018', 'Laura Thomas', '2025-01-25', 79),
('P019', 'Daniel Lee', '2025-02-10', 95),
('P020', 'Sophia Clark', '2024-12-30', 43)
"""
    mycur.execute(add_prisoner)    
    mycon.commit()
    
'''
Adding sample data to course table
'''    
def sample_course():
    add_course="""insert into course(courseid,coursename,duration_course,course_category)
values('C001','Business Management',50,'business'),
('C002','Data Science', 90,'computer science'),
('C003','Marketing Strategies', 40,'business'),
('C004','Artificial Intelligence', 80,'AI'),
('C005','Financial Accounting', 30,'Business'),
('C006','Tally', 60,'business'),
('C007','Human Resource Management', 20,'Human resources'),
('C008','Introduction to ms office', 100,'Computer science'),
('C009','Entrepreneurship', 10,'business'),
('C010','Biotechnology', 70,'engineering')

"""
    mycur.execute(add_course)
    mycon.commit()

'''
Adding sample data to faculty table
'''
def sample_faculty():
    add_faculty="""insert into faculty(facultyid,faculty_name,qualification,experience,course_id1,course_id2,course_id3)
values('F001', 'John Smith', 'MBA', 10, 'C001', 'C003', 'C006'),
  ('F002', 'Jane Doe', 'Master in CS', 5, 'C002', 'C008', NULL),
  ('F003', 'Bob Johnson', 'Ph.D in AI', 15, 'C004', 'C008', 'C010'),
  ('F004', 'Maria Rodriguez', 'BAcc', 3, 'C005', 'C001', 'C003'),
  ('F005', 'David Lee', 'Master Cybersecurity', 8, 'C007', 'C009', NULL)"""
    mycur.execute(add_faculty)
    mycon.commit()

'''
Adding sample data to job table
'''
def sample_job():
    add_job="""insert into job(srno,company_name,location,courseid,job_title,salary,total_job,job_left)
values(1, 'ABC Corp', 'New Delhi', 'C002', 'Cybersecurity Analyst', 80000, 5, 3),
  (2, 'DEF Tech', 'Hyderabad', 'C004', 'AI Engineer', 120000, 3, 2),
  (3, 'GHI Consult', 'Bangalore', 'C001', 'Business Management Consultant', 60000, 4, 1),
  (4, 'JKL Inc.', 'Kolkata', 'C006', 'Network Administrator', 70000, 2, 1),
  (5, 'MNO', 'Mumbai', 'C008', 'Data Scientist', 100000, 6, 4),
  (6, 'BizSolutions', 'Mumbai', 'C001', 'Business Analyst', 600000, 8, 3),
  (7, 'DataCorp', 'Bengaluru', 'C002', 'Data Scientist', 1200000, 10, 5),
  (8, 'MarketMaster', 'Delhi', 'C003', 'Marketing Specialist', 700000, 7, 2),
  (9, 'AIVision', 'Hyderabad', 'C004', 'AI Engineer', 1500000, 6, 4),
  (10, 'FinServe', 'Chennai', 'C005', 'Financial Accountant', 800000, 5, 1),
  (11, 'AccountsPro', 'Pune', 'C006', 'Tally Accountant', 500000, 8, 3),
  (12, 'HRConnect', 'Ahmedabad', 'C007', 'HR Manager', 750000, 4, 2),
  (13, 'OfficePlus', 'Kolkata', 'C008', 'Office Administrator', 450000, 9, 4),
  (14, 'StartUpLab', 'Jaipur', 'C009', 'Entrepreneur Mentor', 900000, 3, 1),
  (15, 'BioTech.inc', 'Lucknow', 'C010', 'Biotech Lab Assistant', 600000, 5, 2)"""
    mycur.execute(add_job)
    mycon.commit()

'''
Adding sample data to course_status table
'''

def sample_course_status():
    add_coursestatus="""insert into prisoner_course_status(sno,courseid,prisonerid,facultyid,ongoing_completed,date_of_start)
values(1, 'C001', 'P001', 'F001', 'O', '2024-08-15'),
  (2, 'C002', 'P002', 'F002', 'C', '2024-05-01'),
  (3, 'C003', 'P003', 'F001', 'O', '2024-08-20'),
  (4, 'C004', 'P004', 'F003', 'C', '2024-04-10'),
  (5, 'C001', 'P011', 'F001', 'O', '2024-01-10'),
  (6, 'C002', 'P014', 'F002', 'C', '2023-06-15'),
  (7, 'C003', 'P005', 'F001', 'O', '2024-02-01'),
  (8, 'C004', 'P018', 'F003', 'C', '2023-09-20'),
  (9, 'C005', 'P009', 'F004', 'O', '2024-03-05'),
  (10, 'C006', 'P017', 'F001', 'C', '2023-12-10'),
  (11, 'C007', 'P002', 'F005', 'O', '2024-04-25'),
  (12, 'C008', 'P019', 'F002', 'C', '2023-07-30'),
  (13, 'C009', 'P016', 'F005', 'O', '2024-05-15'),
  (14, 'C010', 'P007', 'F003', 'C', '2023-11-01'),
  (15, 'C001', 'P020', 'F004', 'O', '2024-01-18'),
  (16, 'C003', 'P010', 'F001', 'C', '2023-10-22'),
  (17, 'C004', 'P015', 'F003', 'O', '2024-02-14'),
  (18, 'C005', 'P013', 'F004', 'C', '2023-09-29'),
  (19, 'C006', 'P003', 'F001', 'O', '2024-03-12'),
  (20, 'C009', 'P008', 'F005', 'C', '2023-08-05');"""
    mycur.execute(add_coursestatus)
    mycon.commit()

'''
Adding sample data to prisoner job allotment table
'''
def sample_prisoner_job_allotment():
    add_allotment="""insert into prisoner_job_allotment(allotmentid, allotment_date, srno, prisonerid) values
('A001', '2024-01-15', 6, 'P002'),  
('A002', '2024-02-10', 7, 'P003'),  
('A003', '2024-03-01', 3, 'P004'),  
('A004', '2024-04-12', 4, 'P006'),  
('A005', '2024-05-20', 13, 'P008'), 
('A006', '2024-06-25', 6, 'P010'),  
('A007', '2024-07-30', 7, 'P011'),  
('A008', '2024-08-14', 8, 'P013')"""
    mycur.execute(add_allotment)
    mycon.commit()

#Calling Functions to add sample data in the tables
#sample_prisoner()
#sample_course()
#sample_faculty()
#sample_job()
#sample_course_status()
#sample_prisoner_job_allotment()
print("All data inserted")    
    
    
