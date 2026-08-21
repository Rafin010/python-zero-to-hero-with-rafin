from dataclasses import dataclass

@dataclass
class User:
    name: str
    level: int = 1

user = User("Rafin")
print(user)
