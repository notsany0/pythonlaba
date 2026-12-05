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

        if not self.coefficients:
            self.coefficients = [0]

        while len(self.coefficients) > 1 and self.coefficients[-1] == 0:
            self.coefficients.pop()

p1 = Polynomial(1, 2, 3)
p2 = Polynomial([1, 2, 3])
p3 = Polynomial({0: -3, 2: 1, 5: 4})
p4 = Polynomial(p3)
p5 = Polynomial(1, 2, 3, 0, 0)
p6 = Polynomial(0, 0, 0)

print(p1.coefficients)
print(p2.coefficients)
print(p3.coefficients)
print(p4.coefficients)
print(p5.coefficients)
print(p6.coefficients)