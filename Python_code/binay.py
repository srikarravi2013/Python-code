class Binary:

    @staticmethod
    def my_bin(number) -> str:
        binary = ""

        while number > 0:
            mod = number % 2
            result = number // 2

            binary = str(mod) + binary
            number = result

        return binary


    @staticmethod
    def add_zero_bin(x, y):

        while len(x) > len(y):
            y = "0" + y

        while len(y) > len(x):
            x = "0" + x

        return x, y
        




    @staticmethod
    def add_bin(x, y):

        result = ""
        carry = 0

        for i in range(len(x) - 1, -1, -1):
            sum = int(x[i]) + int(y[i]) + carry

            if sum == 0:
                result = "0" + result
                carry = 0
            elif sum == 1:
                result = "1" + result
                carry = 0
            elif sum == 2:
                result = "0" + result
                carry = 1
            elif sum == 3:
                result = "1" + result
                carry = 1

        if carry == 1:
            result = "1" + result

        return result

binary = Binary()
x = binary.my_bin(13)
y = binary.my_bin(7)

x, y = binary.add_zero_bin(x, y)

result = binary.add_bin(x, y)

print(x)
print(y)
print(result)
print(int(result, 2))