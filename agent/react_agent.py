import os
import re

from dotenv import load_dotenv
from groq import Groq

from tools.price import check_price
from tools.stock import check_stock
from tools.most_expensive import most_expensive_product
from tools.total_price import total_price_by_list_of_products


load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

groq_client = Groq(api_key=GROQ_API_KEY)


def run_react_agent(user_prompt: str, system_prompt: str, max_interations: int = 5) -> str:
    history = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt}
    ]

    for i in range(max_interations):
        response = groq_client.chat.completions.create(
            model="openai/gpt-oss-120b",
            temperature=0,
            messages=history,
            stop=["Observação: "]
        )

        response_content = response.choices[0].message.content.strip()

        print(f"--- Interação {i + 1} ---")
        print(f"O modelo respondeu/pensou:\n{response_content}\n")

        if response_content.startswith("Resposta:"):
            return response_content.replace("Resposta:", "").strip()

        match = re.search(r"Ação:\s*(\w+):\s*(.*)", response_content)

        if match:
            action_name = match.group(1).strip()
            action_arg = match.group(2).strip()

            observation = ""

            if action_name == "check_price":
                observation = check_price(action_arg)
            elif action_name == "check_stock":
                observation = check_stock(action_arg)
            elif action_name == "most_expensive_product":
                observation = most_expensive_product()
            elif action_name == "total_price_by_list_of_products":
                observation = total_price_by_list_of_products(action_arg)
            else:
                observation = f"Erro -> Ação '{action_name}' desconhecida"

            current_prompt = f"Observação: {observation}\nResposta:"

            print(f"Executou a ação: {action_name}({action_arg})")
            print(f"Observação: {observation}")

        else:
            history.append({"role": "assistant", "content": response_content or "(vazio)"})
            history.append({
                "role": "user",
                "content": "Formato inválido. Responda com 'Ação: ferramenta: argumento' ou 'Resposta: ...'.",
            })

    return "Erro -> Número máximo de interações atingido\n\n"



        