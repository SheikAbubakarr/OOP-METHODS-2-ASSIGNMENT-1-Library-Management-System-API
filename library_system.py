import asyncio
from typing import List, Dict

# Fake database
books: List[Dict] = [
    {"id": 1, "title": "Clean Code", "author": "Robert Martin", "category": "Programming", "available": True},
    {"id": 2, "title": "Python Basics", "author": "John Doe", "category": "Education", "available": True}
]

# ----------------------------
# "Endpoint" 1: Get all books
# ----------------------------
async def get_books() -> List[Dict]:
    print("Fetching books...")
    await asyncio.sleep(1)  # simulate delay
    return books

# ----------------------------
# "Endpoint" 2: Borrow book
# ----------------------------
async def borrow_book(book_id: int) -> Dict:
    print(f"User trying to borrow book {book_id}...")
    await asyncio.sleep(2)  # simulate processing

    for book in books:
        if book["id"] == book_id:
            if book["available"]:
                book["available"] = False
                return {"message": f"You borrowed '{book['title']}'"}
            else:
                return {"error": "Book already borrowed"}

    return {"error": "Book not found"}

# ----------------------------
# "Endpoint" 3: Return book
# ----------------------------
async def return_book(book_id: int) -> Dict:
    print(f"User returning book {book_id}...")
    await asyncio.sleep(1)

    for book in books:
        if book["id"] == book_id:
            book["available"] = True
            return {"message": f"You returned '{book['title']}'"}

    return {"error": "Book not found"}

# ----------------------------
# Simulate multiple users
# ----------------------------
async def simulate_users():
    print("\n--- Simulating Multiple Users ---\n")

    task1 = get_books()
    task2 = borrow_book(1)
    task3 = return_book(1)

    results = await asyncio.gather(task1, task2, task3)

    print("\n--- Results ---")
    for result in results:
        print(result)

# Run program
if __name__ == "__main__":
    asyncio.run(simulate_users())