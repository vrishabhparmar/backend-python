class PlusOne:
    def plusOne(self, digits):
        res = []
        carry = 1 if digits[-1] + 1 > 9 else 0
        digits[-1] = (digits[-1] + 1) % 10

        res.append(digits[-1])

        for index in range(len(digits) - 2, -1, -1):
            sum = digits[index] + carry
            if sum > 9:
                sum = sum % 10
                carry = 1
            else:
                carry = 0
            res.append(sum)

        if carry > 0: res.append(carry)
        print(res)
        return res

soln=PlusOne()
print(soln.plusOne([1,2,3]))