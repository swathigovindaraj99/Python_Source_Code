create database stu1;
create database stu2;
use stu1;
create table fita(
id int,
name varchar(50),
cgpa decimal(3,2)
);
describe fita;

insert into fita(id,name,cgpa)values
(1,"kavi",8.66),
(2,"maha",8.22);

-- select * from fita;
drop database stu1;

use stu2;
create table employees(
id int,
name varchar(50),
salary decimal(10,2),
job_description varchar(50),
age int);
describe employees;
insert into employees(id,name,salary,job_description,age)values
(1,"swathi",90000,"supervisor",35),
(2,"tejashree",180000,"team leader",34);
select * from employees;
select AVG(salary) AS avg_salary from employees;

drop database stu2;

create database employee;

use employee;
create table info(
emp_id int,
name varchar(50),
department varchar(50),
salary decimal(10,2)
);

insert into info (emp_id,name,department,salary)values
(1,"Alice","HR",50000),
(2,"Bob","IT",60000),
(3,"Charlie","Finance",55000),
(4,"David","IT",70000),
(5,"Eva","HR",48000);

-- select * from info;
select name and salary from info;
 

