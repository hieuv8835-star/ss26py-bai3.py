from abc import ABC, abstractmethod


# ==========================
# ABSTRACT CLASS
# ==========================

class Champion(ABC):
    """
    Abstract Base Class cho tất cả quân cờ.
    """

    def __init__(self, champion_id, name, base_hp, base_atk):
        self.champion_id = champion_id
        self.name = name

        self.base_hp = base_hp if base_hp > 0 else 100
        self.base_atk = base_atk if base_atk > 0 else 100

    @abstractmethod
    def calculate_skill_damage(self):
        """
        Tính sát thương kỹ năng.
        """
        pass

    def get_combat_power(self):
        """
        Chiến lực = HP + Skill Damage * 1.5
        """
        return self.base_hp + self.calculate_skill_damage() * 1.5

    def __add__(self, other):
        """
        Cho phép:
        champion + champion
        champion + number
        """

        if isinstance(other, Champion):
            return self.get_combat_power() + other.get_combat_power()

        elif isinstance(other, (int, float)):
            return self.get_combat_power() + other

        return NotImplemented

    def __gt__(self, other):
        return self.get_combat_power() > other.get_combat_power()


# ==========================
# WARRIOR
# ==========================

class Warrior(Champion):
    """
    Warrior Champion
    """

    def __init__(
            self,
            champion_id,
            name,
            base_hp,
            base_atk,
            shield_bonus
    ):
        super().__init__(
            champion_id,
            name,
            base_hp,
            base_atk
        )

        self.shield_bonus = shield_bonus

    def calculate_skill_damage(self):
        return self.base_atk * 2 + self.shield_bonus


# ==========================
# MAGE
# ==========================

class Mage(Champion):
    """
    Mage Champion
    """

    def __init__(
            self,
            champion_id,
            name,
            base_hp,
            base_atk,
            ability_power
    ):
        super().__init__(
            champion_id,
            name,
            base_hp,
            base_atk
        )

        self.ability_power = ability_power

    def calculate_skill_damage(self):
        return self.base_atk * self.ability_power


# ==========================
# HELPER FUNCTIONS
# ==========================

def find_champion(pool, champion_id):
    for champion in pool:
        if champion.champion_id.upper() == champion_id.upper():
            return champion
    return None


def display_pool(pool):
    print("\n--- DANH SÁCH QUÂN CỜ TRONG BỂ TƯỚNG ---")

    print(
        f"{'Mã':<8}"
        f"{'Tên tướng':<25}"
        f"{'Hệ':<12}"
        f"{'HP':<8}"
        f"{'ATK':<8}"
        f"{'Chỉ số riêng':<20}"
        f"{'Chiến lực'}"
    )

    print("-" * 100)

    for champion in pool:

        if isinstance(champion, Warrior):
            role = "Warrior"
            special = f"Armor: {champion.shield_bonus}"

        else:
            role = "Mage"
            special = f"AP: {champion.ability_power}"

        print(
            f"{champion.champion_id:<8}"
            f"{champion.name:<25}"
            f"{role:<12}"
            f"{champion.base_hp:<8}"
            f"{champion.base_atk:<8}"
            f"{special:<20}"
            f"{champion.get_combat_power():.0f}"
        )

    print("-" * 100)


def add_new_champion(pool):

    print("\n1. Warrior")
    print("2. Mage")

    choice = input("Chọn hệ: ")

    champion_id = input("Nhập mã tướng: ").strip()

    if find_champion(pool, champion_id):
        print("Lỗi: Mã tướng đã tồn tại!")
        return

    name = input("Nhập tên tướng: ")

    try:
        hp = int(input("Nhập HP: "))
        atk = int(input("Nhập ATK: "))
    except ValueError:
        print("Dữ liệu không hợp lệ!")
        return

    if choice == "1":

        try:
            armor = int(input("Nhập Armor: "))
        except ValueError:
            print("Dữ liệu không hợp lệ!")
            return

        champion = Warrior(
            champion_id,
            name,
            hp,
            atk,
            armor
        )

    elif choice == "2":

        try:
            ap = float(input("Nhập Ability Power: "))
        except ValueError:
            print("Dữ liệu không hợp lệ!")
            return

        champion = Mage(
            champion_id,
            name,
            hp,
            atk,
            ap
        )

    else:
        print("Lựa chọn không hợp lệ!")
        return

    pool.append(champion)

    print("\nThêm tướng thành công!")
    print(
        f"Mã: {champion.champion_id} | "
        f"Tên: {champion.name} | "
        f"Chiến lực: {champion.get_combat_power():.0f}"
    )


def compare_champions(pool):

    print("\n--- SO SÁNH 2 QUÂN CỜ ---")

    id1 = input("Nhập mã tướng thứ nhất: ")
    id2 = input("Nhập mã tướng thứ hai: ")

    c1 = find_champion(pool, id1)
    c2 = find_champion(pool, id2)

    if not c1:
        print(f"Mã tướng {id1} không hợp lệ!")
        return

    if not c2:
        print(f"Mã tướng {id2} không hợp lệ!")
        return

    print("\nThông tin so sánh:")

    print(
        f"{c1.champion_id} - {c1.name}"
        f" | Chiến lực: {c1.get_combat_power():.0f}"
    )

    print(
        f"{c2.champion_id} - {c2.name}"
        f" | Chiến lực: {c2.get_combat_power():.0f}"
    )

    if c1 > c2:
        print(
            f"\nKết quả: "
            f"{c1.champion_id} - {c1.name} mạnh hơn."
        )
    else:
        print(
            f"\nKết quả: "
            f"{c2.champion_id} - {c2.name} mạnh hơn."
        )


def calculate_team_power(pool):

    print("\n--- TÍNH TỔNG CHIẾN LỰC ĐỘI HÌNH ---")

    ids = input(
        "Nhập danh sách mã tướng (cách nhau bằng dấu phẩy): "
    )

    ids = [x.strip() for x in ids.split(",")]

    total_power = 0

    selected = []

    for champion_id in ids:

        champion = find_champion(pool, champion_id)

        if champion is None:
            print(
                f"Mã tướng {champion_id} không hợp lệ, bỏ qua!"
            )
            continue

        selected.append(champion)

        total_power = champion + total_power

    print("\nDanh sách đội hình:")

    for index, champion in enumerate(selected, start=1):

        print(
            f"{index}. "
            f"{champion.champion_id} - {champion.name}"
            f" | Chiến lực: {champion.get_combat_power():.0f}"
        )

    print(f"\nTổng chiến lực đội hình: {total_power:.0f}")


# ==========================
# MAIN PROGRAM
# ==========================

def main():

    champion_pool = [

        Warrior(
            "WAR01",
            "Rikkei Knight",
            1200,
            300,
            150
        ),

        Warrior(
            "WAR02",
            "Steel Guardian",
            1500,
            250,
            200
        ),

        Mage(
            "MAG01",
            "Rikkei Wizard",
            800,
            500,
            2.0
        )
    ]

    while True:

        print("\n========== RIKKEI RPG ==========")
        print("1. Hiển thị bể tướng")
        print("2. Thêm quân cờ mới")
        print("3. So sánh 2 quân cờ")
        print("4. Tính tổng chiến lực đội hình")
        print("5. Thoát")
        print("================================")

        choice = input("Chọn chức năng (1-5): ")

        if choice == "1":
            display_pool(champion_pool)

        elif choice == "2":
            add_new_champion(champion_pool)

        elif choice == "3":
            compare_champions(champion_pool)

        elif choice == "4":
            calculate_team_power(champion_pool)

        elif choice == "5":
            print(
                "\nCảm ơn bạn đã sử dụng "
                "Rikkei RPG - Auto-Battler Manager!"
            )
            break

        else:
            print("Lựa chọn không hợp lệ!")


if __name__ == "__main__":
    main()