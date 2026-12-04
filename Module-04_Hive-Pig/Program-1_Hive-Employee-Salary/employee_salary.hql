USE BDA;
CREATE TABLE IF NOT EXISTS Employee (
  emp_id INT,
  name STRING,
  department STRING,
  salary INT
);
INSERT INTO Employee VALUES
  (101, 'Rahul', 'IT', 60000),
  (102, 'Priya', 'HR', 45000),
  (103, 'Anil', 'Finance', 75000),
  (104, 'Sneha', 'IT', 52000),
  (105, 'Kiran', 'Sales', 40000);
SELECT * FROM Employee;
SELECT * FROM Employee WHERE salary > 50000;
