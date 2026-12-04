use LibraryDB
db.Books.drop()
db.createCollection("Books")
db.Books.insertMany([
 { book_id: 101, title: "Python Programming", author: "John Smith", price: 450 },
 { book_id: 102, title: "Database Management Systems", author: "Raghu Ram", price: 550 },
 { book_id: 103, title: "Java Programming", author: "James Gosling", price: 600 },
 { book_id: 104, title: "Computer Networks", author: "Andrew Tanenbaum", price: 500 }
])
db.Books.updateOne({ book_id: 101 }, { $set: { author: "John Doe" } })
db.Books.deleteOne({ book_id: 104 })
db.Books.find().sort({ book_id: 1 })
