#celsius = 7
#farenheit = (celsius * 9/5) + 32

#print(farenheit)

#-----------
# def temp_converter(celsius * 9/5) + 32
#      return (celsius * 9/5) + 32
# print(temp_converter(21.5))
# print(temp_converter(-7))
# print(temp_converter(11))
# print(temp_converter(0))

################################
# 18.5 degrees celsius are 65.3 degrees Farenheit


#def temp_converter(celsius):
   #msg1 = " degrees Celsius are"
   #msg2 = " degrees Fahrenheit "
   #result = (celsius * 9/5) + 32

   #return str(celsius) + msg1 + str(result) + msg2
#print(temp_converter(21))

def temp_converter(celsius):
    msg1 = " degrees Celsius are "
    msg2 = " degrees Fahrenheit "
    result = (celsius * 9/5) + 32
    if result >= 38:
        print("It's hot outside")
    else:
        return str(celsius) + msg1 + str(result) + msg2

print(temp_converter(2))
