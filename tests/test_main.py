import sqlite3,unittest,main
class BookTests(unittest.TestCase):
 def setUp(self):
  self.db=sqlite3.connect(":memory:");self.db.row_factory=sqlite3.Row
  self.db.execute("CREATE TABLE books(id INTEGER PRIMARY KEY,title TEXT,author TEXT,borrower TEXT,due_date TEXT,added_on TEXT)")
 def test_lend_return(self):
  i=main.add_book(self.db,"Dune","Frank Herbert");main.lend_book(self.db,i,"Sam","2026-01-10")
  self.assertEqual(main.overdue_books(self.db,"2026-01-11")[0]["borrower"],"Sam")
  main.return_book(self.db,i);self.assertEqual(main.overdue_books(self.db,"2026-01-11"),[])
 def test_double_loan_rejected(self):
  i=main.add_book(self.db,"Solaris");main.lend_book(self.db,i,"Alex")
  with self.assertRaises(ValueError):main.lend_book(self.db,i,"Riley")
if __name__=="__main__":unittest.main()