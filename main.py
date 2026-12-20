from calculator import add, subtract, multiply, divide


def main():
    print("Sadə kalkulyator")
    a = float(input("Birinci ədəd: "))
    b = float(input("İkinci ədəd: "))
    op = input("Əməliyyat (+, -, *, /): ")

    if op == "+":
        result = add(a, b)
    elif op == "-":
        result = subtract(a, b)
    elif op == "*":
        result = multiply(a, b)
    elif op == "/":
        result = divide(a, b)
    else:
        print("Yanlış əməliyyat")
        return

    print("Nəticə:", result)


if __name__ == "__main__":
    main()
