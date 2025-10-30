'''a=int(input("enter a value:"))
b=int(input("enter b value:"))
print("add",a+b)
c=input("enter ur name:")
print("my name is",c)'''


unit=int(input("enter no of units:"))
if(unit<50):
    print("ur first section")
    unit_cost=7
    total_unit_cost=unit*unit_cost
    gst=total_unit_cost*0.05
    #gst=total_unit_cost*5/100
    gst_total=total_unit_cost+gst
    print("unit cost",unit_cost)
    print("total unit cost",total_unit_cost)
    print("gst amount",gst)
    print("gst with total amonut",gst_total)
    
elif(unit>50 and unit<100):
    print("ur second section")
    unit_cost=12
    total_unit_cost=unit*unit_cost
    gst=total_unit_cost*0.08
    #gst=total_unit_cost*5/100
    gst_total=total_unit_cost+gst
    print("unit cost",unit_cost)
    print("total unit cost",total_unit_cost)
    print("gst amount",gst)
    print("gst with total amonut",gst_total)
    
    
elif(unit>100 and unit<200):
    print("ur third section")
    unit_cost=15
    total_unit_cost=unit*unit_cost
    gst=total_unit_cost*0.10
    #gst=total_unit_cost*5/100
    gst_total=total_unit_cost+gst
    print("unit cost",unit_cost)
    print("total unit cost",total_unit_cost)
    print("gst amount",gst)
    print("gst with total amonut",gst_total)
 




