products = {
    "phone": 500,
    "laptop": 1200,
    "tablet": 300,
    "watch": 150,
    "keyboard": 100
}

cheap = min(products, key=products.get)

print(cheap, "-", products[cheap])