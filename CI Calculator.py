p = float(input("Enter the principle value: "))
r = float(input("Enter the rate %: "))
r=r/100
t = float(input("Enter the time(in years): "))

i=1
while i<=t:
    a = p*pow(1+r,i)
    print(f"amount after {i} years: {a:.2f}")
    i+=1

c = round(a,2) - p
print(f"Compound interest = {c:.2f}")