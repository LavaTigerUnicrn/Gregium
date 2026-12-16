import math
from collections.abc import Sequence
from typing import Self

pi = math.pi
hpi = math.pi / 2


class Vector[T: int | float](Sequence):
    """
    A vector that can be any length

    .. code-block:: python3

        from gregium.vector import Vector

        Vector(1,2,3)
        Vector(5)
        Vector(5,10,15,20,25,30,35,...)
        Vector(*(1.3,1.5,0.3,0.2))
    """

    position: tuple[T, ...]

    def __init__(self, *args: T):

        self.position = tuple(args)

    def __len__(self) -> int:

        return len(self.position)

    def __getitem__(self, i: int) -> T:

        return self.position[i]

    def __add__(self, other: Self | T) -> Self:

        other_type = type(other)

        if isinstance(other, type(self)):

            return type(self)(*(x + y for x, y in zip(self, other)))

        elif other_type is int or other_type is float:

            return type(self)(*(x + other for x in self))

        raise TypeError(
            f"unsupported operand type(s) for +: '{type(self).__name__}' and '{other_type.__name__}'"
        )

    def __radd__(self, other: Self | T) -> Self:

        try:
            return self.__add__(other)
        except TypeError:
            raise TypeError(
                f"unsupported operand type(s) for +: '{type(other).__name__}' and '{type(self).__name__}'"
            )

    def __iadd__(self, other: Self | T) -> Self:

        try:
            return self.__add__(other)
        except TypeError:
            raise TypeError(
                f"unsupported operand type(s) for +=: '{type(self).__name__}' and '{type(other).__name__}'"
            )

    def __sub__(self, other: Self | T) -> Self:

        other_type = type(other)

        if isinstance(other, type(self)):

            return type(self)(*(x - y for x, y in zip(self, other)))

        elif other_type is int or other_type is float:

            return type(self)(*(x - other for x in self))

        raise TypeError(
            f"unsupported operand type(s) for -: '{type(self).__name__}' and '{other_type.__name__}'"
        )

    def __rsub__(self, other: Self | T) -> Self:

        try:
            return self.__sub__(other).__neg__()
        except TypeError:
            raise TypeError(
                f"unsupported operand type(s) for -: '{type(other).__name__}' and '{type(self).__name__}'"
            )

    def __isub__(self, other: Self | T) -> Self:

        try:
            return self.__sub__(other)
        except TypeError:
            raise TypeError(
                f"unsupported operand type(s) for -=: '{type(self).__name__}' and '{type(other).__name__}'"
            )

    def __mul__(self, other: Self | T) -> Self:

        other_type = type(other)

        if isinstance(other, type(self)):

            return type(self)(*(x * y for x, y in zip(self, other)))

        elif other_type is int or other_type is float:

            return type(self)(*(x * other for x in self))

        raise TypeError(
            f"unsupported operand type(s) for *: '{type(self).__name__}' and '{other_type.__name__}'"
        )

    def __rmul__(self, other: Self | T) -> Self:

        try:
            return self.__mul__(other)
        except TypeError:
            raise TypeError(
                f"unsupported operand type(s) for *: '{type(other).__name__}' and '{type(self).__name__}'"
            )

    def __imul__(self, other: Self | T) -> Self:

        try:
            return self.__mul__(other)
        except TypeError:
            raise TypeError(
                f"unsupported operand type(s) for *=: '{type(self).__name__}' and '{type(other).__name__}'"
            )

    def __truediv__(self, other: Self | float) -> Self:

        other_type = type(other)

        if isinstance(other, type(self)):

            return type(self)(*(x / y for x, y in zip(self, other)))

        elif other_type is int or other_type is float:

            return type(self)(*(x / other for x in self))

        raise TypeError(
            f"unsupported operand type(s) for /: '{type(self).__name__}' and '{other_type.__name__}'"
        )

    def __itruediv__(self, other: Self | float) -> Self:

        try:
            return self.__truediv__(other)
        except TypeError:
            raise TypeError(
                f"unsupported operand type(s) for /=: '{type(self).__name__}' and '{type(other).__name__}'"
            )

    def __floordiv__(self, other: Self | T) -> Self:

        other_type = type(other)

        if isinstance(other, type(self)):

            return type(self)(*(x // y for x, y in zip(self, other)))

        elif other_type is int or other_type is float:

            return type(self)(*(x // other for x in self))

        raise TypeError(
            f"unsupported operand type(s) for //: '{type(self).__name__}' and '{other_type.__name__}'"
        )

    def __ifloordiv__(self, other: Self | T) -> Self:

        try:
            return self.__floordiv__(other)
        except TypeError:
            raise TypeError(
                f"unsupported operand type(s) for //=: '{type(self).__name__}' and '{type(other).__name__}'"
            )

    def __mod__(self, other: Self | T) -> Self:

        other_type = type(other)

        if isinstance(other, type(self)):

            return type(self)(*(x % y for x, y in zip(self, other)))

        elif other_type is int or other_type is float:

            return type(self)(*(x % other for x in self))

        raise TypeError(
            f"unsupported operand type(s) for %: '{type(self).__name__}' and '{other_type.__name__}'"
        )

    def __imod__(self, other: Self | T) -> Self:

        try:
            return self.__mod__(other)
        except TypeError:
            raise TypeError(
                f"unsupported operand type(s) for %=: '{type(self).__name__}' and '{type(other).__name__}'"
            )

    def __lshift__(self, other: Self | T) -> Self:

        other_type = type(other)

        if isinstance(other, type(self)):

            return type(self)(*(x << y for x, y in zip(self, other)))

        elif other_type is int or other_type is float:

            return type(self)(*(x << other for x in self))

        raise TypeError(
            f"unsupported operand type(s) for <<: '{type(self).__name__}' and '{other_type.__name__}'"
        )

    def __ilshift__(self, other: Self | T) -> Self:

        try:
            return self.__lshift__(other)
        except TypeError:
            raise TypeError(
                f"unsupported operand type(s) for <<=: '{type(self).__name__}' and '{type(other).__name__}'"
            )

    def __rshift__(self, other: Self | T) -> Self:

        other_type = type(other)

        if isinstance(other, type(self)):

            return type(self)(*(x >> y for x, y in zip(self, other)))

        elif other_type is int or other_type is float:

            return type(self)(*(x >> other for x in self))

        raise TypeError(
            f"unsupported operand type(s) for >>: '{type(self).__name__}' and '{other_type.__name__}'"
        )

    def __irshift__(self, other: Self | T) -> Self:

        try:
            return self.__rshift__(other)
        except TypeError:
            raise TypeError(
                f"unsupported operand type(s) for >>=: '{type(self).__name__}' and '{type(other).__name__}'"
            )

    def __contains__(self, value: object) -> bool:
        return self.position.__contains__(value)

    def __pow__(self, other: Self | T) -> Self:

        other_type = type(other)

        if isinstance(other, type(self)):

            return type(self)(*(x**y for x, y in zip(self, other)))

        elif other_type is int or other_type is float:

            return type(self)(*(x**other for x in self))

        raise TypeError(
            f"unsupported operand type(s) for **: '{type(self).__name__}' and '{other_type.__name__}'"
        )

    def __ipow__(self, other: Self | T) -> Self:

        try:
            return self.__pow__(other)
        except TypeError:
            raise TypeError(
                f"unsupported operand type(s) for **=: '{type(self).__name__}' and '{type(other).__name__}'"
            )

    def __xor__(self, other: Self | T) -> Self:

        other_type = type(other)

        if isinstance(other, type(self)):

            return type(self)(*(x ^ y for x, y in zip(self, other)))

        elif other_type is int or other_type is float:

            return type(self)(*(x ^ other for x in self))

        raise TypeError(
            f"unsupported operand type(s) for ^: '{type(self).__name__}' and '{other_type.__name__}'"
        )

    def __ixor__(self, other: Self | T) -> Self:

        try:
            return self.__xor__(other)
        except TypeError:
            raise TypeError(
                f"unsupported operand type(s) for ^=: '{type(self).__name__}' and '{type(other).__name__}'"
            )

    def __and__(self, other: Self | T) -> Self:

        other_type = type(other)

        if isinstance(other, type(self)):

            return type(self)(*(x & y for x, y in zip(self, other)))

        elif other_type is int or other_type is float:

            return type(self)(*(x & other for x in self))

        raise TypeError(
            f"unsupported operand type(s) for &: '{type(self).__name__}' and '{other_type.__name__}'"
        )

    def __iand__(self, other: Self | T) -> Self:

        try:
            return self.__and__(other)
        except TypeError:
            raise TypeError(
                f"unsupported operand type(s) for &=: '{type(self).__name__}' and '{type(other).__name__}'"
            )

    def __or__(self, other: Self | T) -> Self:

        other_type = type(other)

        if isinstance(other, type(self)):

            return type(self)(*(x | y for x, y in zip(self, other)))

        elif other_type is int or other_type is float:

            return type(self)(*(x | other for x in self))

        raise TypeError(
            f"unsupported operand type(s) for |: '{type(self).__name__}' and '{other_type.__name__}'"
        )

    def __ior__(self, other: Self | T) -> Self:

        try:
            return self.__or__(other)
        except TypeError:
            raise TypeError(
                f"unsupported operand type(s) for |=: '{type(self).__name__}' and '{type(other).__name__}'"
            )

    def __invert__(self) -> Self:

        return type(self)(*(~x for x in self))

    def __abs__(self) -> Self:

        return type(self)(*(abs(x) for x in self))

    def __round__(self,digits:int=0) -> Self:

        return type(self)(*(round(x,digits) for x in self))

    def __bool__(self) -> bool:

        return any(self)

    def __eq__(self, other: object) -> bool:

        if isinstance(other,Vector) and len(other) == len(self):

            return not all(x - y for x, y in zip(self, other))

        return False

    def __ne__(self, other: object) -> bool:

        return not self.__eq__(other)

    def __neg__(self) -> Self:

        return type(self)(*(-x for x in self))

    def __str__(self):

        return str(self.position)

    def __repr__(self):

        return type(self).__name__ + repr(self.position)

    def magnitude(self) -> float:
        """
        Returns the magnitude (distance) of the vector
        """
        return math.sqrt(sum(x**2 for x in self))

    def unit(self) -> Self:
        """
        Gets the unit vector
        """

        magnitude = self.magnitude()
        if magnitude == 0:
            return type(self)(*([0] * len(self))) # type: ignore
        return self / magnitude

    def distance(self, other: Self) -> float:
        """
        Returns the distance to the other vector
        """

        return (self - other).magnitude()

    def relative(self, other: Self) -> Self:
        """
        Finds the unit vector pointing towards the other vector

        `v1.distance(v2) * v1.relative(v2) == v1 - v2`
        """

        return (self - other).unit()


class Vector2[T: int | float](Vector):
    """
    A 2D vector with dimensions (x,y)

    This has access to the `from_polar`, `as_polar`, and `angle` methods
    """

    position: tuple[T, T]

    def __init__(self, x: T, y: T):

        super().__init__(x, y)

    def angle(self) -> float:
        """
        Gets the angle of the Vector [0-2π)
        """

        if len(self.position) != 2:
            raise ValueError('Vector must be 2D to run "angle"')

        x = self.position[0]
        y = self.position[1]

        if x == 0 and y == 0:

            return 0

        if x == 0:
            return hpi + (pi if y < 0 else 0)
        return math.atan(y / x) + (pi if x < 0 else 0)

    def as_polar(self) -> tuple[float, float]:
        """
        Returns the vector as a polar coordinate (r,θ)

        Uses radians
        """

        return (self.magnitude(), self.angle())

    @classmethod
    def from_polar(cls: type, coordinate: tuple[float, float]) -> "Vector2[float]":
        """
        Creates a new vector using the polar coordinate (r,θ)

        :param coordinate: The polar coordinate (r,θ)
        :type coordinate: tuple[float,float]

        Uses radians
        """

        x: float = coordinate[0] * math.cos(coordinate[1])
        y: float = coordinate[0] * math.sin(coordinate[1])

        return cls(x, y)

    @property
    def x(self) -> T:
        "The X value of the vector (0)"

        return self.position[0]

    @property
    def y(self) -> T:
        "The Y value of the vector (1)"

        return self.position[1]


class Vector3[T: int | float](Vector):
    """
    A 3D vector with dimensions (x,y,z)
    """

    position: tuple[T, T, T]

    def __init__(self, x: T, y: T, z: T):

        super().__init__(x, y, z)

    @property
    def x(self) -> T:
        "The X value of the vector (0)"

        return self.position[0]

    @property
    def y(self) -> T:
        "The Y value of the vector (1)"

        return self.position[1]

    @property
    def z(self) -> T:
        "The Z value of the vector (2)"

        return self.position[2]


class Vector4[T: int | float](Vector):
    """
    A 4D vector with dimensions (x,y,z,w)
    """

    position: tuple[T, T, T, T]

    def __init__(self, x: T, y: T, z: T, w: T):

        super().__init__(x, y, z, w)

    @property
    def x(self) -> T:
        "The X value of the vector (0)"

        return self.position[0]

    @property
    def y(self) -> T:
        "The Y value of the vector (1)"

        return self.position[1]

    @property
    def z(self) -> T:
        "The Z value of the vector (2)"

        return self.position[2]

    @property
    def w(self) -> T:
        "The W value of the vector (3)"

        return self.position[3]
