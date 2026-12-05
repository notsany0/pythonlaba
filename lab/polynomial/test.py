from polynomial import Polynomial

p = Polynomial(1, 2, 3)
q = Polynomial(1, 1)

print("p =", p)
print("q =", q)

print("repr(p):", repr(p))
print("p == q:", p == q)
print("p + q:", p + q)
print("p + 5:", p + 5)
print("5 + p:", 5 + p)
print("-p:", -p)
print("p - q:", p - q)
print("5 - p:", 5 - p)
print("p(1):", p(1))
print("degree:", p.degree())
print("der(1):", p.der())
print("der(2):", p.der(2))
print("der(3):", p.der(3))
print("p * q:", p * q)
print("p * 2:", p * 2)
print("2 * p:", 2 * p)

print("Iteration:")
for item in p:
    print(item)