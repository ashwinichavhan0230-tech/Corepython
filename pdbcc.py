
# import mysql.connector
# class student_info:
#     def __init__(self):
#         self.con = mysql.connector.connect(
#             host="localhost",
#             user="root",
#             password="root",
#             database="students00"
#         )

#     def insertData(self):
#         cur = self.con.cursor()

#         query = "INSERT INTO batch11(id, name, age, course) VALUES (%s, %s, %s, %s)"

#         data = (3, 'Ashwini', 21, 'DS')

#         cur.execute(query, data)
#         self.con.commit()

#         print("Data Inserted Successfully!")

#         cur.close()
#         self.con.close()

# obj = student_info()
# obj.insertData()
#OUTPUT---Data Inserted Successfully!
#-----------------------------------------------------------------------------------------
 
#OUTPUT---Deleted Successfully!
#-----------------------------------------------------------------

# import mysql.connector
# class student_info:

#     def __init__(self):
#         self.con = mysql.connector.connect(
#             host="localhost",
#             user="root",
#             password="root",
#             database="students00"
#         )

#     def updateData(self):
#         cur = self.con.cursor()

#         cur.execute(
#             "UPDATE batch11 SET age=%s, course=%s WHERE id=%s",
#             (34, 'AI', 1)
#         )

#         self.con.commit()

#         if cur.rowcount > 0:
#             print("Updated Successfully!")
#         else:
#             print("Student ID Not Found!")

#         cur.close()
#         self.con.close()
# r = student_info()
# r.updateData()
# #----OUTPUT--Updated Successfully!
#-------------------------------------------------------------------------


# import mysql.connector

# class student_info:

#     def __init__(self):
#         self.con = mysql.connector.connect(
#             host="localhost",
#             user="root",
#             password="root",
#             database="students00"
#         )

#     def getAllData(self):
#         cur = self.con.cursor()

#         cur.execute("SELECT * FROM batch11")

#         record = cur.fetchall()

#         for r in record:
#             print(r)

#         cur.close()
#         self.con.close()

# obj = student_info()
# obj.getAllData()

#OUTPUT____(1, 'Aakansha', 34, 'AI')
            #(3, 'Ashwini', 21, 'DS')
#--------------------------------------------------------------------------------------------
# import mysql.connector

# class student_info:

#     def __init__(self):
#         self.con = mysql.connector.connect(
#             host="localhost",
#             user="root",
#             password="root",
#             database="students00"
#         )

#     def getSingleData(self):
#         cur = self.con.cursor()

#         cur.execute(
#             "SELECT * FROM batch11 WHERE id = %s",
#             (3,)
#         )

#         data = cur.fetchone()

#         if data:
#             print(data)
#         else:
#             print("Student Not Found!")

#         cur.close()
#         self.con.close()

# obj = student_info()
# obj.getSingleData()
# #OUTPUT--(3, 'Ashwini', 21, 'DS')
