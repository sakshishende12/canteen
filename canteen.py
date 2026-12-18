order = []
n = int(input("enter the number of order :"))
if n == 0:
    print("no order available:")
else:
    for i in range(n):
        food = input("enter food order:")
        order.append(food)
        print("\nAll 0rders:", order)
        print("\n0rder processing:")
    while len(order)>0:
            completed = orders.pop(0)
            print("complete order:",completed)
            print("All orders completed!")


    
