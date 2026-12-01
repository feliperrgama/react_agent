from pathlib import Path

from ..model.model import model


class Agent:
    def __init__(self, system_prompt):
        self.system_prompt = system_prompt
        self.history = []

        if system_prompt:
            self.history.append({"role": "system", "content": self.system_prompt})

    def __call__(self, user_prompt):
        self.history.append({"role": "user", "content": user_prompt})
        result = self.execute()
        self.history.append({"role": "assistent", "content": result})

        return result

    def execute(self):
        prompt = ""

        for msg in self.history:
            prompt += f"{msg['role']}: {msg['content']}"

        response = model.invoke(prompt).content

        return response


system_prompt = Path("system_prompt.txt").read_text(encoding="utf-8")

agent = Agent(system_prompt=system_prompt)
   

