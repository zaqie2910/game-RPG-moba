class Hero:
    def __init__(self, name, job, hp, hero_type="hero"):
        self.name = name
        self.job = job
        self.type = hero_type
        self.max_hp = hp
        self.hp = hp
        self.rage = False   # status rage boss

        # Role bonus
        if self.job == "Warrior":
            self.max_hp += 30
            self.hp += 30

        print(f"✨ {self.name} memasuki arena!")

    def is_alive(self):
        return self.hp > 0

    def attack(self, enemy, damage):

        # Tidak bisa menyerang jika mati
        if not self.is_alive():
            print(f"💀 {self.name} sudah mati dan tidak bisa menyerang!")
            return

        # Damage tidak boleh 0 / negatif
        if damage <= 0:
            print("⚠️ Damage tidak valid!")
            return

        # Bonus Mage
        if self.job == "Mage":
            damage += 15

        # Boss Rage Mode (aktif saat HP <= 50%)
        if self.type == "boss" and self.hp <= self.max_hp / 2:

            # Pesan rage cuma sekali
            if not self.rage:
                self.rage = True
                print("😈 Raja Iblis memasuki RAGE MODE!")

            # Damage boss jadi 2x
            damage *= 2
            print(f"🔥 CRITICAL HIT! {self.name} mengamuk!")

        print(f"⚔️ {self.name} menyerang {enemy.name} sebesar {damage} damage!")
        enemy.take_damage(damage)

    def take_damage(self, damage):
        self.hp -= damage

        # HP tidak boleh negatif
        if self.hp < 0:
            self.hp = 0

        print(f"❤️ {self.name} HP: {self.hp}/{self.max_hp}")

        # Jika mati
        if self.hp == 0:
            print(f"☠️ {self.name} telah mati!")

    def heal(self):

        # Hero mati tidak bisa heal
        if not self.is_alive():
            print(f"💀 {self.name} sudah mati dan tidak bisa heal!")
            return

        # Healer heal lebih besar
        if self.job == "Healer":
            heal_amount = 40
        else:
            heal_amount = 20

        self.hp += heal_amount

        # HP tidak boleh melebihi max
        if self.hp > self.max_hp:
            self.hp = self.max_hp

        print(f"💚 {self.name} heal {heal_amount} HP!")
        print(f"❤️ HP sekarang {self.hp}/{self.max_hp}")