# ByteBites — Draft Class Design (from Claude)

This is a refined draft based on [bytebites_spec.md](bytebites_spec.md) and the design decisions discussed.

# Candidate Classes

## Customer
- `firstName`
- `lastName`
- `purchaseHistory` — a list of `Transaction` objects (past purchases used to verify a real user)

## FoodItem
- `foodId` — unique identifier
- `name`
- `price`
- `category` (e.g. "Drinks", "Desserts")
- `popularityRating`

## FoodMenu
- References many `FoodItem` objects
- Can look up a food item by its `foodId`
- Can filter items by `category`

## Transaction
- Stores the selected `FoodItem` objects
- Computes the total cost of the selected items

# Relationships
- A `Customer` has many `Transaction`s (their purchase history)
- A `FoodMenu` has many `FoodItem`s, retrievable by `foodId`
- A `Transaction` references `FoodItem`s and computes a total

# UML Class Diagram

```mermaid
classDiagram
    class Customer {
        -String firstName
        -String lastName
        -List~Transaction~ purchaseHistory
        +getFirstName() String
        +getLastName() String
        +getPurchaseHistory() List~Transaction~
        +addTransaction(Transaction t) void
    }

    class FoodItem {
        -String foodId
        -String name
        -double price
        -String category
        -double popularityRating
        +getFoodId() String
        +getName() String
        +getPrice() double
        +getCategory() String
        +getPopularityRating() double
    }

    class FoodMenu {
        -List~FoodItem~ items
        +addItem(FoodItem item) void
        +getItemById(String foodId) FoodItem
        +filterByCategory(String category) List~FoodItem~
    }

    class Transaction {
        -List~FoodItem~ selectedItems
        +addItem(FoodItem item) void
        +computeTotal() double
        +getSelectedItems() List~FoodItem~
    }

    Customer "1" o-- "*" Transaction : purchaseHistory
    FoodMenu "1" o-- "*" FoodItem : items
    Transaction "*" --> "*" FoodItem : selectedItems
```

# UML Diagram
![alt text](image.png)