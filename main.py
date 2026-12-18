from collections import deque
books = {}
book_ids = set()
requests = deque()
history = []
while True :
    print("\n1.Add 2. search 3. borrow 4. back 5. Display 6. Exit")
    ch = input("Enter choice:")
    if ch == "1":
        bid = input("Book ID:")
        if bid in book_ids:
            print("ID already exists")
        else:books[bid] = input("Book title:")
        book_ids.add(bid)
        print("Book added")
    elif ch == "2":
            bid = input ("search ID:")
            print(books.get(bid,"Book not found"))
            if bid in books: history.append(bid)
    elif ch =="3":
            requests.append(input("Borrow ID:"))
            print("Request added")
    elif ch =="4":
        if history : history.pop()
    elif ch =="5":print(books)
    elif ch =="6":break                        