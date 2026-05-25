# Student Management System using Python & MySQL

A simple CRUD-based Student Management System developed using Python and MySQL. This project allows users to add, view, update, and delete student records using database connectivity.

## Features

* Add Student Records
* View Student Details
* Update Student Information
* Delete Student Records

## Technologies Used

* Python
* MySQL
* VS Code

## MySQL Database Setup

```sql
CREATE DATABASE sturegtr_db;

USE sturegtr_db;

CREATE TABLE students (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100),
    age INT,
    department VARCHAR(100)
);
```

## Install Package

```bash
pip install mysql-connector-python
```

## Run Project

```bash
python student.py
```
