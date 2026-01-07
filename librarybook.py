import streamlit as st
# -------------------------
# OOP CLASSES
# -------------------------
class Book:
    def __init__(self, title, author, year, available=True):
        self.title, self.author, self.year, self.available = title, author, year, available
    def borrow(self): 
        if self.available: self.available = False; return True
        return False
    def return_book(self): self.available = True

class Library:
    def __init__(self): self.books = []
    def add_book(self, book): self.books.append(book)
    def remove_book(self, title): self.books = [b for b in self.books if b.title != title]
    def search_books(self, keyword): return [b for b in self.books if keyword.lower() in b.title.lower()]
    def list_books(self): return self.books

# -------------------------
# STREAMLIT APP
# -------------------------
st.set_page_config(page_title="Library Manager", page_icon="📚")
if "library" not in st.session_state: st.session_state.library = Library()
lib = st.session_state.library

st.title("📚 Library Book Manager")
menu = st.sidebar.radio("Menu", ["Add Book", "View Books", "Search Books", "Borrow / Return"])

def show_books(books):
    if books:
        for b in books:
            st.write(f"**{b.title}** by {b.author} ({b.year}) - {'✅ Available' if b.available else '❌ Borrowed'}")
    else: st.info("No books found.")

if menu == "Add Book":
    title, author = st.text_input("Book Title"), st.text_input("Author")
    year = st.number_input("Year", 1000, 2100, step=1)
    if st.button("Add Book") and title and author:
        lib.add_book(Book(title, author, year)); st.success(f"✅ '{title}' added!")
elif menu == "View Books":
    show_books(lib.list_books())
elif menu == "Search Books":
    kw = st.text_input("Enter keyword")
    if kw: show_books(lib.search_books(kw))
elif menu == "Borrow / Return":
    books = lib.list_books()
    if books:
        book = next(b for b in books if b.title == st.selectbox("Choose a Book", [b.title for b in books]))
        if book.available and st.button("Borrow"): book.borrow(); st.success(f"📕 Borrowed '{book.title}'")
        elif not book.available and st.button("Return"): book.return_book(); st.success(f"📗 Returned '{book.title}'")
    else: st.info("No books available.")
