from abc import ABC, abstractmethod


class Companion(ABC):
    """
    Abstract Base Class cho toàn bộ sinh vật đồng hành.
    """

    def __init__(self, name, level=1, **kwargs):
        self.name = name
        self.level = level

    def __add__(self, other):
        """
        Lai tạo 2 sinh vật cùng loài.
        """

        if not isinstance(other, Companion):
            raise TypeError(
                "Chỉ có thể lai tạo 2 sinh vật cùng loài!"
            )

        if type(self) != type(other):
            raise TypeError(
                "Chỉ có thể lai tạo 2 sinh vật cùng loài!"
            )

        # Pet + Pet
        if isinstance(self, Pet) and not isinstance(self, Dragon):
            return Pet(
                name=f"{self.name} {other.name}",
                bonus_atk=self.bonus_atk + other.bonus_atk,
                level=max(self.level, other.level) + 1
            )

        # Mount + Mount
        if isinstance(self, Mount) and not isinstance(self, Dragon):
            return Mount(
                name=f"{self.name} {other.name}",
                bonus_speed=self.bonus_speed + other.bonus_speed,
                level=max(self.level, other.level) + 1
            )

        # Dragon + Dragon
        if isinstance(self, Dragon):
            return Dragon(
                name=f"{self.name} {other.name}",
                bonus_atk=self.bonus_atk + other.bonus_atk,
                bonus_speed=self.bonus_speed + other.bonus_speed,
                level=max(self.level, other.level) + 1
            )

    @abstractmethod
    def unleash_skill(self):
        pass


class Pet(Companion):
    """
    Thú cưng chiến đấu.
    """

    def __init__(self, name, bonus_atk, level=1, **kwargs):
        self.bonus_atk = bonus_atk
        super().__init__(name=name, level=level, **kwargs)

    def unleash_skill(self):
        print(
            f">> {self.name} gầm gừ: "
            f"Tấn công kẻ thù, gây {self.bonus_atk} sát thương!"
        )


class Mount(Companion):
    """
    Thú cưỡi.
    """

    def __init__(self, name, bonus_speed, level=1, **kwargs):
        self.bonus_speed = bonus_speed
        super().__init__(name=name, level=level, **kwargs)

    def unleash_skill(self):
        print(
            f">> {self.name} hí vang: "
            f"Tăng tốc độ di chuyển thêm "
            f"{self.bonus_speed} điểm!"
        )


class Dragon(Pet, Mount):
    """
    Rồng thần:
    vừa là Pet vừa là Mount.
    """

    def __init__(
        self,
        name,
        bonus_atk,
        bonus_speed,
        level=1
    ):
        super().__init__(
            name=name,
            level=level,
            bonus_atk=bonus_atk,
            bonus_speed=bonus_speed
        )

    def unleash_skill(self):
        print(f">> {self.name} thị uy:")

        print(
            f"   - Tấn công kẻ thù, gây "
            f"{self.bonus_atk} sát thương!"
        )

        print(
            f"   - Tăng tốc độ di chuyển thêm "
            f"{self.bonus_speed} điểm!"
        )


# ==========================
# TEST CASES
# ==========================

if __name__ == "__main__":

    print("=== TEST BẪY 1: ABSTRACT CLASS ===")

    try:
        test = Companion("Test")
    except TypeError as e:
        print("Lỗi:", e)

    print("\n=== TẠO PET ===")

    p1 = Pet(
        "Sói Trắng",
        bonus_atk=50
    )

    p2 = Pet(
        "Sói Đen",
        bonus_atk=60
    )

    print("Pet 1:", p1.name, p1.bonus_atk)
    print("Pet 2:", p2.name, p2.bonus_atk)

    print("\n=== LAI TẠO PET ===")

    p3 = p1 + p2

    print(
        f"Tên: {p3.name}"
    )

    print(
        f"Level: {p3.level}"
    )

    print(
        f"ATK: {p3.bonus_atk}"
    )

    print("\n=== TEST BẪY 2 ===")

    m1 = Mount(
        "Ngựa",
        bonus_speed=10
    )

    try:
        invalid = p1 + m1
    except TypeError as e:
        print("Lỗi:", e)

    try:
        invalid = p1 + 10
    except TypeError as e:
        print("Lỗi:", e)

    print("\n=== TEST DRAGON ===")

    d1 = Dragon(
        "Rồng Lửa",
        bonus_atk=500,
        bonus_speed=200
    )

    print("Tên:", d1.name)
    print("Level:", d1.level)
    print("ATK:", d1.bonus_atk)
    print("Speed:", d1.bonus_speed)

    print("\n=== TEST POLYMORPHISM ===")

    equipped = [
        p3,
        m1,
        d1
    ]

    for companion in equipped:
        companion.unleash_skill()