Student Management System using Python & MySQL

A simple CRUD-based Student Management System developed using Python and MySQL. This project allows users to add, view, update, and delete student records using database connectivity.

Features:
Add Student Records
View Student Details
Update Student Information
Delete Student Records
MySQL Database Connectivity

Technologies Used:
Python
MySQL
VS Code

CRUD Operations:
Create
Read
Update
Delete

MySQL Database Setup:
Run the following queries in MySQL Workbench:

CREATE DATABASE stdreg_db;
USE stdreg_db;
CREATE TABLE students (id INT PRIMARY KEY AUTO_INCREMENT,name VARCHAR(100),age INT,department VARCHAR(100));
SHOW TABLES;
SELECT*FROM students;

Install Required Package:
pip install mysql-connector-python

How to Run:
python student.py

Sample Output:
1.Add 2.View 3.Update 4.Delete 5.Exit
Enter choice: 1
Enter Name: Ruba
Enter Age: 20
Enter Department: ECE
Student Added Successfully!
