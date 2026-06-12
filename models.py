# Customer, Transaction, FoodItem, FoodMenu

class FoodItem:
    def __init__(self, food_id, name, price, category, popularity_rating):
        self._food_id = food_id
        self._name = name
        self._price = price
        self._category = category
        self._popularity_rating = popularity_rating

    def get_food_id(self):
        return self._food_id

    def get_name(self):
        return self._name

    def get_price(self):
        return self._price

    def get_category(self):
        return self._category

    def get_popularity_rating(self):
        return self._popularity_rating

    def set_name(self, name):
        self._name = name

    def set_price(self, price):
        self._price = price

    def set_category(self, category):
        self._category = category

    def set_popularity_rating(self, popularity_rating):
        self._popularity_rating = popularity_rating


class Transaction:
    def __init__(self):
        self._selected_items = []
        self._total = 0

    def add_item(self, item):
        self._selected_items.append(item)
        self._total += item.get_price()

    def remove_item(self, item):
        if item in self._selected_items:
            self._selected_items.remove(item)
            self._total -= item.get_price()

    def compute_total(self):
        return self._total

    def get_selected_items(self):
        return self._selected_items


class FoodMenu:
    def __init__(self):
        self._items = {}  # {category: [FoodItem, ...]}

    def add_item(self, item):
        self._items.setdefault(item.get_category(), []).append(item)

    def remove_item(self, item):
        category = item.get_category()
        if category in self._items and item in self._items[category]:
            self._items[category].remove(item)

    def get_item_by_id(self, food_id, category):
        for item in self._items.get(category, []):
            if item.get_food_id() == food_id:
                return item
        return None

    def filter_by_category(self, category):
        return self._items.get(category, [])


class Customer:
    def __init__(self, customer_id, first_name, last_name):
        self._customer_id = customer_id
        self._first_name = first_name
        self._last_name = last_name
        self._purchase_history = []

    def get_customer_id(self):
        return self._customer_id

    def get_first_name(self):
        return self._first_name

    def get_last_name(self):
        return self._last_name

    def set_first_name(self, first_name):
        self._first_name = first_name

    def set_last_name(self, last_name):
        self._last_name = last_name

    def get_purchase_history(self):
        return self._purchase_history

    def add_transaction(self, t):
        self._purchase_history.append(t)
