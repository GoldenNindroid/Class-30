class roman():
    def __init__(self,num):
        self.num = num
    num_dict = {1000:"m",
                900:"cm",
                500:"d",
                400:"cd",
                100:"c",
                50:"l",
                40:"xl",
                10:"x",
                9:"ix",
                5:"v",
                4:"iv",
                1:"i"}
    def convert(self):
        result = ""
        if self.num >= 1000:
            self.num -= 1000
            result = result + "M "
        if self.num >= 900:
            self.num -= 900
            result = result + "CM "
        if self.num >= 500:
            self.num -= 500
            result = result + "D "
        if self.num >= 400:
            self.num -= 400
            result = result + "CD "
        if self.num >= 100:
            self.num -= 100
            result = result + "C "
        if self.num >= 50:
            self.num -= 50
            result = result + "L "
        if self.num >= 40:
            self.num -= 40
            result = result + "XL "
        if self.num >= 10:
            self.num -= 10
            result = result + "X "
        if self.num >= 9:
            self.num -= 9
            result = result + "IX "
        if self.num >= 5:
            self.num -= 5
            result = result + "V "
        if self.num >= 4:
            self.num -= 4
            result = result + "IV "
        if self.num >= 1:
            self.num -= 1
            result = result + "I "
        return result



to_check = int(input("Enter your number that you would like to turn into a roman numeral: "))

obj = roman(to_check)
print("The convert numerals are: \n->", obj.convert())