import psycopg2

db = psycopg2.connect(
    dbname='homework_6',
    user='postgres',
    host='localhost',
    password='2006'
)

cursor = db.cursor()

cursor.execute('''
drop table if exists teachers cascade;
drop table if exists departments cascade;
drop table if exists faculties cascade;

CREATE TABLE faculties (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL
);

CREATE TABLE departments (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    faculty_id INT REFERENCES faculties(id)
);

CREATE TABLE teachers (
    id SERIAL PRIMARY KEY,
    full_name VARCHAR(100) NOT NULL,
    department_id INT REFERENCES departments(id),
    manager_id INT
);
''')

db.commit()

cursor.execute('''
SELECT teachers.full_name, departments.name AS department, faculties.name AS faculty
FROM teachers
INNER JOIN departments ON teachers.department_id = departments.id
INNER JOIN faculties ON departments.faculty_id = faculties.id;
''')
print(cursor.fetchall())

cursor.execute('''
SELECT faculties.name AS faculty, departments.name AS department
FROM faculties
LEFT JOIN departments ON faculties.id = departments.faculty_id;
''')
print(cursor.fetchall())

cursor.execute('''
SELECT faculties.name AS faculty, departments.name AS department, teachers.full_name
FROM faculties
FULL JOIN departments ON faculties.id = departments.faculty_id
FULL JOIN teachers ON departments.id = teachers.department_id;
''')
print(cursor.fetchall())

cursor.execute('''
SELECT * FROM departments
NATURAL JOIN faculties;
''')
print(cursor.fetchall())

cursor.execute('''
SELECT faculties.name AS faculty, departments.name AS department
FROM faculties
CROSS JOIN departments ;
''')
print(cursor.fetchall())


cursor.execute('''
SELECT 
    manager_table.full_name AS manager,
    employee_table.full_name AS employee
FROM teachers AS employee_table
LEFT JOIN teachers AS manager_table
    ON employee_table.manager_id = manager_table.id;
''')

print(cursor.fetchall())

db.close()
