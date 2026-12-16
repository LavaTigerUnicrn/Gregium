from collections.abc import Sequence
from typing import Self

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

    def __init__(self, *args: T): ...
    def __len__(self) -> int: ...
    def __getitem__(self, i: int) -> T: ...
    def __add__(self, other: Self | T) -> Self: ...
    def __radd__(self, other: Self | T) -> Self: ...
    def __iadd__(self, other: Self | T) -> Self: ...
    def __sub__(self, other: Self | T) -> Self: ...
    def __rsub__(self, other: Self | T) -> Self: ...
    def __isub__(self, other: Self | T) -> Self: ...
    def __mul__(self, other: Self | T) -> Self: ...
    def __rmul__(self, other: Self | T) -> Self: ...
    def __imul__(self, other: Self | T) -> Self: ...
    def __truediv__(self, other: Self | float) -> Vector[float]: ...
    def __itruediv__(self, other: Self | float) -> Vector[float]: ...
    def __floordiv__(self, other: Self | T) -> Self: ...
    def __ifloordiv__(self, other: Self | T) -> Self: ...
    def __mod__(self, other: Self | T) -> Self: ...
    def __imod__(self, other: Self | T) -> Self: ...
    def __lshift__(self, other: Self | T) -> Self: ...
    def __ilshift__(self, other: Self | T) -> Self: ...
    def __rshift__(self, other: Self | T) -> Self: ...
    def __irshift__(self, other: Self | T) -> Self: ...
    def __contains__(self, value: T) -> bool: ...
    def __pow__(self, other: Self | T) -> Self: ...
    def __ipow__(self, other: Self | T) -> Self: ...
    def __xor__(self, other: Self | T) -> Self: ...
    def __ixor__(self, other: Self | T) -> Self: ...
    def __and__(self, other: Self | T) -> Self: ...
    def __iand__(self, other: Self | T) -> Self: ...
    def __or__(self, other: Self | T) -> Self: ...
    def __ior__(self, other: Self | T) -> Self: ...
    def __invert__(self) -> Self: ...
    def __abs__(self) -> Self: ...
    def __round__(self,digits:int=0) -> Self: ...
    def __bool__(self) -> bool: ...
    def __eq__(self, other: object) -> bool: ...
    def __ne__(self, other: object) -> bool: ...
    def __neg__(self) -> Self: ...
    def __str__(self): ...
    def __repr__(self): ...
    def magnitude(self) -> float:
        """
        Returns the magnitude (distance) of the vector
        """

    def unit(self) -> Vector[float]:
        """
        Gets the unit vector
        """

    def distance(self, other: Self) -> float:
        """
        Returns the distance to the other vector
        """

    def relative(self, other: Self) -> Vector[float]:
        """
        Finds the unit vector pointing towards the other vector

        `v1.distance(v2) * v1.relative(v2) == v1 - v2`
        """

class Vector2[T: int | float](Vector):
    """
    A 2D vector with dimensions (x,y)
    
    This has access to the `from_polar`, `as_polar`, and `angle` methods
    """

    position: tuple[T, T]

    def __init__(self, x: T, y: T): ...
    def angle(self) -> float:
        """
        Gets the angle of the Vector [0-2π)
        """

    def as_polar(self) -> tuple[float, float]:
        """
        Returns the vector as a polar coordinate (r,θ)

        Uses radians
        """

    @classmethod
    def from_polar(cls: type, coordinate: tuple[float, float]) -> Vector2[float]:
        """
        Creates a new vector using the polar coordinate (r,θ)

        :param coordinate: The polar coordinate (r,θ)
        :type coordinate: tuple[float,float]

        Uses radians
        """

    @property
    def x(self) -> T:
        "The X value of the vector (0)"

    @property
    def y(self) -> T:
        "The Y value of the vector (1)"

    def __truediv__(self, other: Self | float) -> Vector2[float]: ...
    def __itruediv__(self, other: Self | float) -> Vector2[float]: ...

class Vector3[T: int | float](Vector):
    """
    A 3D vector with dimensions (x,y,z)
    """

    position: tuple[T, T, T]

    def __init__(self, x: T, y: T, z: T): ...
    @property
    def x(self) -> T:
        "The X value of the vector (0)"

    @property
    def y(self) -> T:
        "The Y value of the vector (1)"

    @property
    def z(self) -> T:
        "The Z value of the vector (2)"

    def __truediv__(self, other: Self | float) -> Vector3[float]: ...
    def __itruediv__(self, other: Self | float) -> Vector3[float]: ...

class Vector4[T: int | float](Vector):
    """
    A 4D vector with dimensions (x,y,z,w)
    """

    position: tuple[T, T, T, T]

    def __init__(self, x: T, y: T, z: T, w: T): ...
    @property
    def x(self) -> T:
        "The X value of the vector (0)"

    @property
    def y(self) -> T:
        "The Y value of the vector (1)"

    @property
    def z(self) -> T:
        "The Z value of the vector (2)"

    @property
    def w(self) -> T:
        "The W value of the vector (3)"

    def __truediv__(self, other: Self | float) -> Vector4[float]: ...
    def __itruediv__(self, other: Self | float) -> Vector4[float]: ...