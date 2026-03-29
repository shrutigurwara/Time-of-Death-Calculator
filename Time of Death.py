import math
def tod_hrs():
    min=round(((td%1)*60),3)
    hrs=int(td)
    t1=int(tf[0:2])-hrs
    t2=int(tf[2:4])-min
    if t2<0:
        t2=round(60+t2)
        t1-=1
    if t1<0:
        t1=24+t1
    time = f"{t1:02d}{t2:02d}"
    print("Subject died at",time)
print("Time of Death Calculator")
T1=float(input("Enter first reading of temperature in Celcius: "))
T2=float(input("Enter second reading of temperature in Celcius: "))
Ta=float(input("Enter ambient temperature in Celcius: "))
tf=input("What time of first reading (Militiary Time):")
ti=float(input("Enter time interval between the two readings: "))
unit=input("Enter unit of time given: ")
td=0.0
C=T1-Ta
m=math.log((T2-Ta)/C)
n=math.log((37-Ta)/C)
k=m/ti
td=-(n/k)
td=round(td,3)
print("Subject died",td,unit,"before first reading")
if unit=="hours" or unit=="hour" or unit=="hrs" or unit=="hr":
    tod_hrs()
if unit=="mins" or unit=="min" or unit=="minutes" or unit=="minute":
    td=td/60
    tod_hrs()