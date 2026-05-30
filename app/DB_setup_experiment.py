import psycopg2
import logging
# importing necessary libraries at the start
# is the standard best practice 


# in practice, the credentials sit in a config file, 
# credentials should not appear embedded in normal code.
# but for the purpose of a simple sample,
# below is the declaration of initial database credentials, 
# connection= psycopg2.connect(
#     host='localhost',
#     database='EswatiniPharma',
#     user='postgres',
#     password='Eswatinipharma!6',
#     port='5432'
# )

# # using SQL commands to define a "pharmacy table"
# sql_query_for_pharmacy_table_creation= '''
#     CREATE TABLE Pharmacy_table(
#         BIN_NUMBER INT PRIMARY KEY NOT NULL,
#         LICENCE_NUMBER INT NOT NULL,
#         GRANT_NUMBER INT NOT NULL,
#         COMPANY_NAME TEXT NOT NULL,
#         PHARMACY_NAME TEXT NOT NULL,
#         ADDRESS CHAR(100)
#     )
# '''
# # using SQL commands to define a "doctor table"
# sql_query_for_doctor_table_creation= '''
#     CREATE TABLE Doctor_table(
#         NATIONAL_ID_NUMBER INT PRIMARY KEY NOT NULL,
#         NAMES TEXT NOT NULL,
#         SURNAME TEXT NOT NULL,
#         PASSWORD TEXT NOT NULL,
#         QUALIFICATION TEXT NOT NULL,
#         WORK_CENTRE_NAME TEXT NOT NULL,
#         WORK_CENTRE_BIN INT NOT NULL
#     )
# '''
# # using SQL commands to define a "patient table"
# sql_query_for_patient_table_creation= '''
#     CREATE TABLE Patient_table(
#         NATIONAL_ID_NUMBER INT PRIMARY KEY NOT NULL,
#         NAMES TEXT NOT NULL,
#         SURNAME TEXT NOT NULL,
#         GENDER TEXT NOT NULL,
#         DATE_OF_BIRTH DATE NOT NULL,
#         VISIT_INSTANCE_LOG DATE NOT NULL,
#         SYMPTOMS CHAR(200),
#         DIAGNOSIS CHAR(100),
#         PRESCRIPTION CHAR(100)
#     )
# '''
# # the pointer below can be used to create the actual tables defined
# pointer= connection.cursor()

# # the code below used the pointer to execute the tables defined above
# try:
#     pointer.execute(sql_query_for_doctor_table_creation)

#     print("table is created")

#     pointer.execute(sql_query_for_pharmacy_table_creation)

#     print("table is created")

#     pointer.execute(sql_query_for_patient_table_creation)

#     print("table is created")

#     # a commit command is used to confirm the operations
#     # without the commit command the tables are not create in the DB
#     connection.commit()

#     # keeping a log of events is standard best practice
#     # in case something breaks, logs can help easily 
#     # identify the point of logic failure 
#     logging.info("table is created")

# except Exception as e: # Basic error handling
#     logging.error("table is duplicated") 

# finally:
#     # all connections must be closed after completion of operations
#     # this avoids unnecessary networking logic failure  
#     # also avoids security flaws, this is standard practice
#     connection.close()  