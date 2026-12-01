def check_stock(product: str) -> str:

    product = product.lower().strip()

    stock = {
      "monitor": 75,
      "teclado": 120,
      "mouse gamer": 80,
      "webcam": 40,
      "headset": 60,
      "impressora": 15
    }

    if product in stock.keys():
        return f"Temos {stock[product]} unidade(s) de {product} no estoque"
    else: 
        return f"Item '{product}' não encontrado no inventário"