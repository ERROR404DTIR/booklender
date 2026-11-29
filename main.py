#!/usr/bin/env python3
"""Home library catalogue and lending register."""
import argparse,datetime as dt,sqlite3
from pathlib import Path
def connect(path):
 d=sqlite3.connect(path);d.row_factory=sqlite3.Row
 d.execute("CREATE TABLE IF NOT EXISTS books(id INTEGER PRIMARY KEY,title TEXT NOT NULL,author TEXT NOT NULL DEFAULT '',borrower TEXT,due_date TEXT,added_on TEXT NOT NULL)")
 return d
def add_book(db,title,author=""):
 title=title.strip()
 if not title:raise ValueError("title is required")
 cur=db.execute("INSERT INTO books(title,author,added_on) VALUES(?,?,?)",(title,author.strip(),dt.date.today().isoformat()));db.commit();return cur.lastrowid
def lend_book(db,book_id,borrower,due_date=None):
 borrower=borrower.strip()
 if not borrower:raise ValueError("borrower is required")
 if due_date:dt.date.fromisoformat(due_date)
 row=db.execute("SELECT borrower FROM books WHERE id=?",(book_id,)).fetchone()
 if row is None:raise ValueError("book not found")
 if row["borrower"]:raise ValueError("book is already on loan")
 db.execute("UPDATE books SET borrower=?,due_date=? WHERE id=?",(borrower,due_date,book_id));db.commit()
def return_book(db,book_id):
 row=db.execute("SELECT borrower FROM books WHERE id=?",(book_id,)).fetchone()
 if row is None:raise ValueError("book not found")
 if not row["borrower"]:raise ValueError("book is not currently loaned")
 db.execute("UPDATE books SET borrower=NULL,due_date=NULL WHERE id=?",(book_id,));db.commit()
def overdue_books(db,today=None):
 day=today or dt.date.today().isoformat();dt.date.fromisoformat(day)
 return [dict(r) for r in db.execute("SELECT * FROM books WHERE borrower IS NOT NULL AND due_date IS NOT NULL AND due_date<? ORDER BY due_date",(day,))]
def main(argv=None):
 p=argparse.ArgumentParser(description=__doc__);p.add_argument("--db",default=str(Path.home()/".booklender.sqlite3"));s=p.add_subparsers(dest="action",required=True)
 a=s.add_parser("add");a.add_argument("title");a.add_argument("--author",default="")
 l=s.add_parser("lend");l.add_argument("id",type=int);l.add_argument("borrower");l.add_argument("--due")
 r=s.add_parser("return");r.add_argument("id",type=int);o=s.add_parser("overdue");o.add_argument("--today");s.add_parser("list")
 x=p.parse_args(argv)
 with connect(x.db) as db:
  if x.action=="add":print("Added book #"+str(add_book(db,x.title,x.author)))
  elif x.action=="lend":lend_book(db,x.id,x.borrower,x.due);print("Loan recorded.")
  elif x.action=="return":return_book(db,x.id);print("Book returned.")
  elif x.action=="overdue":
   for b in overdue_books(db,x.today):print(f'#{b["id"]} {b["title"]} — {b["borrower"]}, due {b["due_date"]}')
  else:
   for b in db.execute("SELECT * FROM books ORDER BY title"):
    status=("with "+b["borrower"]+" (due "+(b["due_date"] or "not set")+")") if b["borrower"] else "available"
    print(f'#{b["id"]} {b["title"]} — {b["author"] or "Unknown author"} — {status}')
 return 0
if __name__=="__main__":
 try:raise SystemExit(main())
 except (ValueError,sqlite3.Error) as e:raise SystemExit("booklender: "+str(e))