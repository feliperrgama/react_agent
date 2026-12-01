from pathlib import Path
from time import sleep

from agent.react_agent import run_react_agent     
        
def main():
    while True:
        user_prompt = input("O que você deseja? ").lower().strip()

        if user_prompt == "sair":
            print("\nAté logo. Saindo", end="")
            for i in range(0, 3, 1):
                sleep(0.7)
                print(".", end="", flush=True)
            print()
            break

        print("Agente: Processando")
        frames = ["\\", "|", "/", "-"]
        for frame in frames:
            print(f"\r{frame}", end="", flush=True)
            sleep(0.7)

        print("\r ")

        system_prompt = Path("system_prompt.txt").read_text(encoding="utf-8").strip()

        try:
            response = run_react_agent(user_prompt, system_prompt)
            print(f"\nAgente: {response}")
        except Exception as e:
            print("Agente: Ocorreu um erro no processamento da resposta.")
            print(f"Erro -> {e}")


main()