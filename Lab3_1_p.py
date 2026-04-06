import math
class Fraction(object):
    def __init__(self, num, den):
        self._num = num
        self._den = den
        self.reduce()
    def __str__(self):
        return "%d/%d" % (self._num, self._den)
    def reduce(self):
        g = Fraction.gcd(self._num, self._den)
        self._num /= g
        self._den /= g
    @staticmethod
    def gcd(n, m):
        if m == 0:
            return n
        else:
            return Fraction.gcd(m, n % m)
    #Добавленные методы 
    def __neg__(self):
        """Унарный минус: -frac """
        return Fraction(-self._num, self._den)

    def __invert__(self):
        """Инверсия (переворот дроби): ~frac """
        return Fraction(self._den, self._num)

    def __pow__(self, power):
        """Возведение в степень: frac**n [cite: 38]"""
        return Fraction(self._num**power, self._den**power)

    def __float__(self):
        """Приведение к числу с плавающей точкой: float(frac) [cite: 42]"""
        return float(self._num) / float(self._den)

    def __int__(self):
        """Приведение к целому числу (отбрасывание дробной части): int(frac) [cite: 44]"""
        return int(self._num / self._den)

# результат
frac = Fraction(7, 2)
print(f"Отрицание: {-frac}")  # -7/2
print(f"Инверсия: {~frac}")   # 2/7
print(f"Степень (2): {frac**2}") # 49/4
print(f"Вещественное: {float(frac)}") # 3.5
print(f"Целое: {int(frac)}")     # 3
