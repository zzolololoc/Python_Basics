# TODO здесь писать код
class BaseElem:
    elem = None
    def __str__(self):
        return self.elem

class Fire(BaseElem):
    elem = "fire"
    def __add__(self, other):
        if isinstance(other, Water):
            return Steam()
        elif isinstance(other, Earth):
            return Lava()
        elif isinstance(other, Air):
            return Lightning()


class Water(BaseElem):
    elem = "water"
    def __add__(self, other):
        if isinstance(other, Earth):
            return Dirt()
        elif isinstance(other, Air):
            return Storm()
        elif isinstance(other, Fire):
            return Steam()


class Earth(BaseElem):
    elem = "eart"
    def __add__(self, other):
        if isinstance(other, Water):
            return Dirt()
        elif isinstance(other, Air):
            return Dust()
        elif isinstance(other, Fire):
            return Lava()


class Air(BaseElem):
    elem = "air"
    def __add__(self, other):
        if isinstance(other, Water):
            return Storm()
        elif isinstance(other, Fire):
            return Lightning()
        elif isinstance(other, Earth):
            return Dust()


class Steam(BaseElem):
    elem = "steam"
class Storm(BaseElem):
    elem = "storm"
class Lightning(BaseElem):
    elem = "lighting"
class Dust(BaseElem):
    elem = "dust"
class Lava(BaseElem):
    elem = "lava"
class Dirt(BaseElem):
    elem = "dirt"


water = Water()
fire = Fire()
earth = Earth()
air = Air()

