def c_f(x):
    return x * (9/5) + 32

def f_c(y):
    return (y-32) * (5/9)

while True :
    trans = input("F or C?: ").upper()
    temp = float(input("Enter temperature:"))
    if trans == "C":
        print(f'{temp} °C = {c_f(temp)} °F')
    elif trans == "F":
        print(f'{temp} °F = {f_c(temp)} °C')
    else:
        print("Error occured in input")
    break
