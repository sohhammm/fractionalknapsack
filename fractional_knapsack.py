def knapsack(weight,value ,capacity):
    n=len(value)
    items=[]

    for i in range(n):
        ratio=value[i]/weight[i]
        items.append((ratio,weight[i],value[i]))
    
    items.sort(reverse=True)
    total_value=0.0

    for ratio,wt,val in items:
        if capacity>=wt:
            capacity-=wt
            total_value+=val
        else:
            total_value=val*(capacity/wt)
            break
    return total_value

value=[60,100,120]
weight=[10,20,30]

capacity=int(input('enter'))

max=knapsack(weight,value,capacity)
print(max)

# tc=o(nlogn)  sc=o(n)