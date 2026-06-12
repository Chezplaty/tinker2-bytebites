from models import FoodItem, FoodMenu, Transaction, Customer


# ── Fixtures ─────────────────────────────────────────────────────────────────

def make_burger():
    return FoodItem('f1', 'Spicy Burger', 8.99, 'Entrees', 4.5)

def make_soda():
    return FoodItem('f2', 'Large Soda', 2.49, 'Drinks', 3.8)

def make_cake():
    return FoodItem('f3', 'Chocolate Cake', 4.99, 'Desserts', 4.9)


# ── FoodItem ──────────────────────────────────────────────────────────────────

def test_food_item_getters():
    item = make_burger()
    assert item.get_food_id() == 'f1'
    assert item.get_name() == 'Spicy Burger'
    assert item.get_price() == 8.99
    assert item.get_category() == 'Entrees'
    assert item.get_popularity_rating() == 4.5

def test_food_item_set_name():
    item = make_burger()
    item.set_name('BBQ Burger')
    assert item.get_name() == 'BBQ Burger'

def test_food_item_set_name_empty_string():
    item = make_burger()
    item.set_name('')
    assert item.get_name() == ''

def test_food_item_set_price():
    item = make_burger()
    item.set_price(12.50)
    assert item.get_price() == 12.50

def test_food_item_set_price_zero():
    item = make_burger()
    item.set_price(0)
    assert item.get_price() == 0

def test_food_item_set_category():
    item = make_burger()
    item.set_category('Specials')
    assert item.get_category() == 'Specials'

def test_food_item_set_popularity_rating():
    item = make_burger()
    item.set_popularity_rating(2.0)
    assert item.get_popularity_rating() == 2.0

def test_food_item_food_id_unchanged_after_setters():
    item = make_burger()
    item.set_name('New Name')
    item.set_price(1.00)
    item.set_category('Other')
    item.set_popularity_rating(1.0)
    assert item.get_food_id() == 'f1'


# ── Transaction ───────────────────────────────────────────────────────────────

def test_transaction_starts_empty():
    t = Transaction()
    assert t.get_selected_items() == []
    assert t.compute_total() == 0

def test_transaction_add_item():
    t = Transaction()
    burger = make_burger()
    t.add_item(burger)
    assert burger in t.get_selected_items()

def test_transaction_compute_total():
    t = Transaction()
    t.add_item(make_burger())
    t.add_item(make_soda())
    assert round(t.compute_total(), 2) == round(8.99 + 2.49, 2)

def test_transaction_add_multiple_items():
    t = Transaction()
    t.add_item(make_burger())
    t.add_item(make_soda())
    t.add_item(make_cake())
    assert len(t.get_selected_items()) == 3

def test_transaction_remove_item():
    t = Transaction()
    burger = make_burger()
    soda = make_soda()
    t.add_item(burger)
    t.add_item(soda)
    t.remove_item(burger)
    assert burger not in t.get_selected_items()
    assert round(t.compute_total(), 2) == 2.49

def test_transaction_remove_item_not_in_list():
    t = Transaction()
    t.add_item(make_soda())
    burger = make_burger()
    t.remove_item(burger)  # burger was never added
    assert round(t.compute_total(), 2) == 2.49

def test_transaction_remove_all_items():
    t = Transaction()
    burger = make_burger()
    t.add_item(burger)
    t.remove_item(burger)
    assert t.get_selected_items() == []
    assert t.compute_total() == 0


# ── FoodMenu ──────────────────────────────────────────────────────────────────

def test_food_menu_add_item():
    menu = FoodMenu()
    menu.add_item(make_burger())
    assert len(menu.filter_by_category('Entrees')) == 1

def test_food_menu_add_items_same_category():
    menu = FoodMenu()
    soda = make_soda()
    latte = FoodItem('f4', 'Latte', 3.99, 'Drinks', 4.2)
    menu.add_item(soda)
    menu.add_item(latte)
    assert len(menu.filter_by_category('Drinks')) == 2

def test_food_menu_filter_by_category_returns_empty_for_missing():
    menu = FoodMenu()
    menu.add_item(make_burger())
    assert menu.filter_by_category('Drinks') == []

def test_food_menu_get_item_by_id():
    menu = FoodMenu()
    menu.add_item(make_burger())
    result = menu.get_item_by_id('f1', 'Entrees')
    assert result.get_name() == 'Spicy Burger'

def test_food_menu_get_item_by_id_wrong_category():
    menu = FoodMenu()
    menu.add_item(make_burger())
    result = menu.get_item_by_id('f1', 'Drinks')  # wrong category
    assert result is None

def test_food_menu_get_item_by_id_not_found():
    menu = FoodMenu()
    result = menu.get_item_by_id('f99', 'Entrees')
    assert result is None

def test_food_menu_remove_item():
    menu = FoodMenu()
    burger = make_burger()
    menu.add_item(burger)
    menu.remove_item(burger)
    assert menu.filter_by_category('Entrees') == []

def test_food_menu_remove_item_not_in_menu():
    menu = FoodMenu()
    menu.add_item(make_soda())
    burger = make_burger()
    menu.remove_item(burger)  # never added — should not raise
    assert len(menu.filter_by_category('Drinks')) == 1


# ── Customer ──────────────────────────────────────────────────────────────────

def test_customer_getters():
    c = Customer('c1', 'Mai-Linh', 'Vu')
    assert c.get_customer_id() == 'c1'
    assert c.get_first_name() == 'Mai-Linh'
    assert c.get_last_name() == 'Vu'

def test_customer_purchase_history_starts_empty():
    c = Customer('c1', 'Mai-Linh', 'Vu')
    assert c.get_purchase_history() == []

def test_customer_add_transaction():
    c = Customer('c1', 'Mai-Linh', 'Vu')
    t = Transaction()
    t.add_item(make_burger())
    c.add_transaction(t)
    assert len(c.get_purchase_history()) == 1
    assert c.get_purchase_history()[0] is t

def test_customer_add_multiple_transactions():
    c = Customer('c1', 'Mai-Linh', 'Vu')
    c.add_transaction(Transaction())
    c.add_transaction(Transaction())
    assert len(c.get_purchase_history()) == 2

def test_customer_set_first_name():
    c = Customer('c1', 'Mai-Linh', 'Vu')
    c.set_first_name('Mai')
    assert c.get_first_name() == 'Mai'

def test_customer_set_last_name():
    c = Customer('c1', 'Mai-Linh', 'Vu')
    c.set_last_name('Smith')
    assert c.get_last_name() == 'Smith'

def test_customer_id_unchanged_after_name_update():
    c = Customer('c1', 'Mai-Linh', 'Vu')
    c.set_first_name('Mai')
    c.set_last_name('Smith')
    assert c.get_customer_id() == 'c1'

def test_customer_set_name_empty_string():
    c = Customer('c1', 'Mai-Linh', 'Vu')
    c.set_first_name('')
    assert c.get_first_name() == ''


# ── Runner ────────────────────────────────────────────────────────────────────

if __name__ == '__main__':
    import sys

    tests = {name: fn for name, fn in globals().items() if name.startswith('test_')}
    passed, failed = 0, []

    for name, fn in tests.items():
        try:
            fn()
            passed += 1
        except AssertionError as e:
            failed.append((name, e))

    print(f'\n{passed}/{passed + len(failed)} tests passed')
    for name, err in failed:
        print(f'  FAIL: {name} — {err}')

    sys.exit(len(failed))
