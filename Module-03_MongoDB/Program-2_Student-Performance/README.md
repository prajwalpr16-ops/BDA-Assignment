# Program 2 — Student Performance Analysis (Filter & Sort)

**Aim:** Insert six student documents, select marks > 80 and sort descending.

## Prerequisites
MongoDB Community Server and `mongosh`.

## Run
```bash
mongosh < student_performance.js
```
The script drops/recreates only `StudentDB.Student` for repeatable sample execution.

## Pseudocode
Create StudentDB.Student; insert six student records; display all; filter marks > 80 using `$gt`; sort descending using `.sort({marks:-1})`.

## Expected filtered order
Asha 95, Megha 92, Sneha 88, Arjun 82. Rahul 78 and Kiran 65 are excluded.
