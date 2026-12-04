use StudentDB
db.Student.drop()
db.createCollection("Student")
db.Student.insertMany([
 { usn: "4BD23CS001", name: "Asha", marks: 95 },
 { usn: "4BD23CS002", name: "Rahul", marks: 78 },
 { usn: "4BD23CS003", name: "Sneha", marks: 88 },
 { usn: "4BD23CS004", name: "Kiran", marks: 65 },
 { usn: "4BD23CS005", name: "Megha", marks: 92 },
 { usn: "4BD23CS006", name: "Arjun", marks: 82 }
])
db.Student.find()
db.Student.find({ marks: { $gt: 80 } }).sort({ marks: -1 })
