from data.products import products


cart = []


def add_item(product, quantity):
    cart.append([product, quantity])


def remove_item(product):
    for item in cart:
        if item[0] == product:
            item[1] = item[1] - 1

            if item[1] == 0:
                cart.remove(item)

            return


def calculate_total():
    total = 0

    for item in cart:
        product = item[0]
        quantity = item[1]

        total = total + products[product] * quantity

    return total