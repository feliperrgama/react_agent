def check_price(product: str) -> str:
    product = product.lower().strip()

    prices = {
        "monitor": 999.90,
        "teclado": 150.00,
        "mouse gamer": 99.50,
        "webcam": 120.00,
        "headset": 180.00,
        "impressora": 750.00
    }

    if product in prices.keys():
        return f"O preço de um(a) {product} é de R$ {prices[product]}."
    else:
        return f"O produto '{product}' não foi encontrado na lista de preços"