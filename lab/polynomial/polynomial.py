class Polynomial:
    def __init__(self, *coefficients):
        if len(coefficients) == 1:
            data = coefficients[0]
            if isinstance(data, list):
                self.coefficients = data.copy()
            elif isinstance(data, dict):
                max_degree = max(data, default=0)
                self.coefficients = [0] * (max_degree + 1)
                for degree, coefficient in data.items():
                    self.coefficients[degree] = coefficient
            elif isinstance(data, Polynomial):
                self.coefficients = data.coefficients.copy()
            else:
                self.coefficients = [data]
        else:
            self.coefficients = list(coefficients)
        if len(self.coefficients) == 0:
            self.coefficients = [0]
        while len(self.coefficients) > 1 and self.coefficients[-1] == 0:
            self.coefficients.pop()

    def __repr__(self):
        return f"Polynomial {self.coefficients}"

    def __str__(self):
        result = ""
        for degree in range(len(self.coefficients) - 1, -1, -1):
            coefficient = self.coefficients[degree]
            if coefficient == 0:
                continue
            value = abs(coefficient)
            if degree == 0:
                term = str(value)
            else:
                if value == 1: term = ""
                else: term = str(value)
                term += "x"
                if degree > 1:
                    term += f"^{degree}"
            if result == "":
                if coefficient < 0:
                    result += "-"
            else:
                result += " - " if coefficient < 0 else " + "
            result += term
        return result or "0"

    def __eq__(self, other):
        if isinstance(other, (int, float)):
            other = Polynomial(other)
        if not isinstance(other, Polynomial):
            return NotImplemented
        return self.coefficients == other.coefficients

    def __add__(self, other):
        if isinstance(other, (int, float)):
            other = Polynomial(other)
        if not isinstance(other, Polynomial):
            return NotImplemented
        size = max(len(self.coefficients), len(other.coefficients))
        result = [0] * size
        for i in range(len(self.coefficients)):
            result[i] += self.coefficients[i]
        for i in range(len(other.coefficients)):
            result[i] += other.coefficients[i]
        return Polynomial(result)

    def __radd__(self, other):
        return self + other

    def __neg__(self):
        result = []
        for c in self.coefficients:
            result.append(-c)
        return Polynomial(result)

    def __sub__(self, other):
        if isinstance(other, (int, float)):
            other = Polynomial(other)
        if not isinstance(other, Polynomial):
            return NotImplemented
        return self + (-other)

    def __rsub__(self, other):
        return (-self) + other

    def __call__(self, x):
        result = 0
        for degree in range(len(self.coefficients)):
            coefficient = self.coefficients[degree]
            result += coefficient * x ** degree
        return result

    def degree(self):
        return len(self.coefficients) - 1

    def der(self, d=1):
        if not isinstance(d, int):
            raise TypeError("Порядок производной должен быть целым числом")
        if d < 0:
            raise ValueError("Производный порядок должен быть неотрицательным")
        result = self.coefficients.copy()
        for _ in range(d):
            if len(result) <= 1:
                return Polynomial(0)
            new_result = []
            for i in range(1, len(result)):
                new_result.append(i * result[i])
            result = new_result
        return Polynomial(result)

    def __mul__(self, other):
        if isinstance(other, (int, float)):
            result = []
            for c in self.coefficients:
                result.append(c * other)
            return Polynomial(result)
        if not isinstance(other, Polynomial):
            return NotImplemented
        size = len(self.coefficients) + len(other.coefficients) - 1
        result = [0] * size
        for i in range(len(self.coefficients)):
            for j in range(len(other.coefficients)):
                result[i + j] += (
                    self.coefficients[i] * other.coefficients[j]
                )
        return Polynomial(result)

    def __rmul__(self, other):
        return self * other

    def __iter__(self):
        if getattr(self, "_is_iterator", False):
            return self
        iterator = Polynomial(self)
        iterator._index = 0
        iterator._is_iterator = True
        return iterator

    def __next__(self):
        if not hasattr(self, "_index"):
            self._index = 0
        if self._index >= len(self.coefficients):
            raise StopIteration
        degree = self._index
        coefficient = self.coefficients[degree]
        self._index += 1
        return degree, coefficient

