def most_expensive_product() -> str:
    prices = {
        "monitor": 999.90,
        "teclado": 150.00,
        "mouse gamer": 99.50,
        "webcam": 120.00,
        "headset": 180.00,
        "impressora": 750.00
    }

    major_value = 0
    for key, value in prices.items():
        if value > major_value:
            major_value = value
            item = key
        else:
            continue

    if not prices:
        return f"Não há produtos no inventário para verificarmos o preço."

    return f"O produto mais caro (com maior valor) é {item}, custando R$ {str(major_value).replace(".", ",")}."
