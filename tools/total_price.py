from typing import List

def total_price_by_list_of_products(products_list: str | List[str]) -> str:
    prices = {
        "monitor": 999.90,
        "teclado": 150.00,
        "mouse gamer": 99.50,
        "webcam": 120.00,
        "headset": 180.00,
        "impressora": 750.00
    }

    if not prices:
        return f"Não há nenhum produto no inventário para realizar o cálculo do preço total"

    

    items = [item.strip().lower() for item in products_list.split(",")]
    unprocessed_items = []
    processed_items = []
    inexistent_items = []

    total_value = 0
    for item in items:
        if item not in prices.keys():
            inexistent_items.append(item)
        else:
            total_value += prices[item]
            processed_items.append(item)


    response = f"O valor total do(s) item(ns) {", ".join(items)} é R$ {total_value:.2f}. "

    if inexistent_items:
        response += f" O(s) item(ns) não foi(ram) encontrado(s) no inventário: {", ".join(inexistent_items)}"

    return response


