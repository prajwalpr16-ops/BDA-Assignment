# Program 1 — Library Management System (MongoDB CRUD)

**Aim:** Create Books collection, insert four books, update an author, delete a selected book and verify the final collection.

## Prerequisites
MongoDB Community Server and `mongosh`; start MongoDB service before running.

## Run
```bash
mongosh < library_crud.js
```
The script is repeatable: it drops and recreates its own `LibraryDB.Books` collection to avoid duplicate seed records.

## Pseudocode
Create LibraryDB; recreate Books; insert four books; update author of book 101; delete book 104; display final documents.

## Expected final records
101 Python Programming — John Doe — 450
102 Database Management Systems — Raghu Ram — 550
103 Java Programming — James Gosling — 600
