from warrior import warrior
from mage import mage
from healer import healer
from hero import Hero

# MUSUH
goblin = Hero("Goblin", "Monster", 60, "normal")
boss = Hero("Raja Iblis", "Boss", 200, "boss")

print("\n=== PARTY VS GOBLIN ===")

# Serangan biasa
warrior.attack(goblin, 25)
mage.attack(goblin, 20)

# Goblin menyerang healer
goblin.attack(healer, 30)
healer.heal()

# Goblin mati
warrior.attack(goblin, 50)

# Goblin mati tidak bisa menyerang
goblin.attack(warrior, 20)

print("\n=== PARTY VS RAJA IBLIS ===")

# Serangan ke boss
warrior.attack(boss, 60)
mage.attack(boss, 50)

# Boss masuk Rage Mode
warrior.attack(boss, 10)

# Critical hit boss
boss.attack(warrior, 25)

# Warrior mati
boss.attack(warrior, 100)

# Warrior mati tidak bisa menyerang
warrior.attack(boss, 30)

# Boss dikalahkan
mage.attack(boss, 40)
healer.attack(boss, 30)

print("\n🎉 PARTY BERHASIL MENGALAHKAN RAJA IBLIS!")