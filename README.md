# Favourite Food Manager

## Topics Covered
- List
- List Methods
- Loop
- Conditional Statements

## How the App Works

### 1. **List** - Storage
```
fav_food = []
```
A list named `fav_food` stores all favourite food items.

### 2. **List Methods** - Data Manipulation
- **`append()`**: Adds a new food item to the list
  ```
  fav_food.append(food_item)
  ```
- **`remove()`**: Removes a food item from the list
  ```
  fav_food.remove(food_item)
  ```
- **`in`**: Checks if a food item exists in the list
  ```
  if food_item in fav_food:
  ```

### 3. **Loop** - Continuous Menu
```
while True:
```
The `while True` loop keeps the menu running until the user chooses to exit (choice == '0').

### 4. **Conditional Statements** - User Choices
- `if choice == '0'`: Exit the app
- `elif choice == '1'`: Add food item to list
- `elif choice == '2'`: Remove food item from list (with validation)
- `elif choice == '3'`: View all foods with numbering using `enumerate()`

---

## Menu Structure

```
Welcome to the Favorite Food App!
0. Exit
1. Add Favourite Food
2. Remove Food Item
3. View All Favorite Foods
```

---

## Student Task: Create Favourite Book Manager

### Objective
Create a new application called `book_app.py` that works exactly like the Favourite Food Manager, but for managing favourite books instead.

### Requirements
Your app must include:
1. **Use a List** to store book names (e.g., `fav_books = []`)
2. **Add Books** - Allow users to add books to their favourite list using `append()`
3. **Remove Books** - Allow users to remove books from their favourite list using `remove()`
4. **View Books** - Display all favourite books with numbering using `enumerate()`
5. **Exit** - Exit the application gracefully
6. **Input Validation** - Check if a book exists before removing it using `in` operator

### Menu Structure for Book App
```
Welcome to the Favorite Book App!
0. Exit
1. Add Favourite Book
2. Remove Book Item
3. View All Favorite Books
```

### Implementation Guide
- Replace `fav_food` with `fav_books`
- Replace `food_item` with `book_item`
- Replace "Food" with "Book" in all print messages
- The logic and structure remain exactly the same!

### Key Code Concepts to Use
| Concept | Example |
|---------|---------|
| List | `fav_books = []` |
| append() | `fav_books.append(book_item)` |
| remove() | `fav_books.remove(book_item)` |
| in operator | `if book_item in fav_books:` |
| while loop | `while True:` |
| enumerate() | `for index, book in enumerate(fav_books, start=1):` |
| if/elif/else | Menu option selection |

---

## Bonus Challenge
Create a combined application that allows users to choose at the start whether they want to manage:
- Favourite Foods, OR
- Favourite Books

Then run the appropriate manager based on their choice!