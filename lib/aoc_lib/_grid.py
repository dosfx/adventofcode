import re
from typing import Generator, Generic, Iterable, TypeVar

from aoc_lib._vector2 import Vector2

T = TypeVar("T", int, str, float)


class BaseGrid(Generic[T]):
    def __init__(self, data: Iterable[Iterable[T]]) -> None:
        self._data: list[list[T]] = [
            [cell for cell in row]
            for row in data
        ]
        self._width = len(self._data[0])
        self._height = len(self._data)

    def __eq__(self, other: object) -> bool:
        return isinstance(other, BaseGrid) and self._data == other._data

    def __str__(self) -> str:
        return "\n".join(["".join([str(cell) for cell in row]) for row in self._data])

    @property
    def width(self) -> int:
        return self._width

    @property
    def height(self) -> int:
        return self._height

    def at(self, x: int, y: int) -> T:
        return self._data[y][x]

    def atp(self, p: Vector2) -> T:
        return self.at(p.x, p.y)

    def at_none(self, x: int, y: int) -> T | None:
        if not self.contains(x, y):
            return None
        return self.at(x, y)

    def atp_none(self, p: Vector2) -> T | None:
        return self.at_none(p.x, p.y)

    def contains(self, x: int, y: int) -> bool:
        return 0 <= x and x < self.width and 0 <= y and y < self.height

    def containsp(self, p: Vector2) -> bool:
        return self.contains(p.x, p.y)

    def set(self, x: int, y: int, v: T) -> None:
        self._data[y][x] = v

    def setp(self, p: Vector2, v: T) -> None:
        self.set(p.x, p.y, v)

    def swap(self, x1: int, y1: int, x2: int, y2: int) -> None:
        temp = self.at(x1, y1)
        self.set(x1, y1, self.at(x2, y2))
        self.set(x2, y2, temp)

    def swapp(self, p1: Vector2, p2: Vector2) -> None:
        self.swap(p1.x, p1.y, p2.x, p2.y)

    def rows(self) -> Generator[tuple[int, list[T]], None, None]:
        for y, row in enumerate(self._data):
            yield (y, row)

    def cells(self) -> Generator[tuple[int, int, T], None, None]:
        for y, row in self.rows():
            for x, cell in enumerate(row):
                yield (x, y, cell)

    def cellsp(self) -> Generator[tuple[Vector2, T], None, None]:
        for x, y, c in self.cells():
            yield (Vector2(x, y), c)

    def find(self, target: T) -> Generator[tuple[int, int], None, None]:
        for x, y, cell in self.cells():
            if cell == target:
                yield (x, y)

    def findp(self, target: T) -> Generator[Vector2, None, None]:
        for x, y in self.find(target):
            yield Vector2(x, y)

    @classmethod
    def from_size[TParent: BaseGrid](cls: type[TParent], width: int, height: int, fill: T) -> TParent:
        return cls([[fill for _ in range(width)] for _ in range(height)])


class StrGrid(BaseGrid[str]):
    def findr(self, pattern: str) -> Generator[tuple[int, int, str], None, None]:
        re_pattern = re.compile(pattern)
        for x, y, cell in self.cells():
            if re.match(re_pattern, cell):
                yield (x, y, cell)

    @staticmethod
    def from_lines(lines: Iterable[str], sep: str | None = None) -> "StrGrid":
        if sep is None:
            return StrGrid(lines)
        return StrGrid([
            [cell for cell in line.split(sep)]
            for line in lines
        ])

    @staticmethod
    def from_file(path: str, sep: str | None = None) -> "StrGrid":
        with open(path) as file:
            return StrGrid.from_lines([line.strip() for line in file.readlines()], sep)


class IntGrid(BaseGrid[int]):
    @staticmethod
    def from_str(grid: StrGrid) -> "IntGrid":
        return IntGrid([
            [int(num) for num in row]
            for _, row in grid.rows()
        ])

    @staticmethod
    def from_lines(lines: Iterable[str], sep: str | None = None) -> "IntGrid":
        grid = StrGrid.from_lines(lines, sep)
        return IntGrid.from_str(grid)

    @staticmethod
    def from_file(path: str, sep: str | None = None) -> "IntGrid":
        grid = StrGrid.from_file(path, sep)
        return IntGrid.from_str(grid)


class Matrix(BaseGrid[float]):
    def __str__(self) -> str:
        lines = ["" for _ in range(self.height)]
        for x in range(self.width):
            w = max([len(str(self.at(x, y))) for y in range(self.height)])
            for y in range(self.height):
                lines[y] += str(self.at(x, y)).rjust(w + 1)
        return "\n".join(lines)

    def forward_elimination(self) -> None:
        y = 0
        x = 0
        while x < self.width and y < self.height:
            y_max = y
            # find biggest pivot row
            for yy in range(y, self.height):
                if abs(self.at(x, y_max)) < abs(self.at(x, yy)):
                    y_max = yy
            # move to next column
            if self.at(x, y_max) == 0:
                x += 1
                continue
            # and swap with current
            for xx in range(self.width):
                temp = self.at(xx, y_max)
                self.set(xx, y_max, self.at(xx, y))
                self.set(xx, y, temp)
            # now make it all 0 below the pivot
            for yy in range(y + 1, self.height):
                # scalar to make the pivot cell equal the leftmost cell of each row
                # so we can subtract it to 0
                f = self.at(x, yy) / self.at(x, y)
                self.set(x, yy, 0)
                # apply to the rest of the row
                for xx in range(x + 1, self.width):
                    self.set(xx, yy, self.at(xx, yy) - (f * self.at(xx, y)))
            x += 1
            y += 1
