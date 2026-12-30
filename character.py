import random


class Character:
    def __init__(self, name, hp, attack):
        self.name = name
        self.hp = hp
        self.attack = attack

    def take_damage(self, damage):
        self.hp -= damage
        if self.hp < 0:
            self.hp = 0
        print(f"{self.name} 체력: {self.hp}")

    def is_alive(self):
        return self.hp > 0

    def attack_target(self, target):
        damage = random.randint(self.attack - 5, self.attack + 5)
        print(f"{self.name}의 공격! ({damage} 데미지")
        target.take_damage(damage)

