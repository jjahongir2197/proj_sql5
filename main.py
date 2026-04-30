-- Departments
INSERT INTO departments (id, name) VALUES
(1, 'IT'),
(2, 'Marketing'),
(3, 'Finance');


-- Employees
INSERT INTO employees (id, firstname, lastname, department_id) VALUES
(1, 'Azamat', 'Tohirov', 1),
(2, 'Dilshod', 'Karimov', 2),
(3, 'Malika', 'Xasanova', 3);


-- Projects
INSERT INTO projects (id, title, employee_id) VALUES
(1, 'CRM System', 1),
(2, 'Ad Campaign', 2),
(3, 'Budget Plan', 3);


-- Tasks
INSERT INTO tasks (id, name, project_id) VALUES
(1, 'Backend yozish', 1),
(2, 'Reklama dizayni', 2),
(3, 'Hisobot tayyorlash', 3);


-- EmployeeTasks
INSERT INTO employee_tasks (id, employee_id, task_id) VALUES
(1, 1, 1),
(2, 2, 2),
(3, 3, 3);
