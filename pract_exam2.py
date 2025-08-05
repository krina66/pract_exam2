# Inventory List Anallyzer - Store Stock Review.
print("Welcome to Inventory List Anallyzer!")
inventory = []
category =set()
while True:
    item_name=input("Enter item name:").strip().capitalize()
    item_category=input("Enter category:").strip().lower()
    item_quantity=int(input("Enter quantity:"))
    inventory.append((item_name,item_category,item_quantity))
    category.add(item_category)
    choice = input("\nDo you want to add more items?(y/n):").lower()
    if choice != 'y':
        break
print("\n===== INVENTORY SUMMARY =====")   
total_items = len(inventory)
print(f"Total Different Items{total_items}:")
items_names = [item[0]for item in inventory]
print(f"Explanation: you entered {total_items} different items:(','.join(item_name)),")
total_quantity = sum ([item[2]for item in inventory])
print(f"Total Quantity in Stock:{total_quantity}")
quantities = ','.join(str(item[2]for item in inventory))
print(f"Explanation:sum of all quantities:{quantities }= {total_quantity}")
avg_quantity = total_quantity/total_items
print(f"Average quantity per Item:{avg_quantity}:.2")
print(f"Explanation:Average ={total_quantity}total/{total_items}items")
most_stocked = max (inventory ,key=lambda x:x[2])
least_stocked = min (inventory ,key=lambda x:x[2])                      
print(f"Most Stocked Item: {most_stocked[0]}({most_stocked[2]}unites)")
print(f"Explanation: {most_stocked[0]}has the highest quantity among all items.")      
print(f"least Stocked Item: {least_stocked[0]}({least_stocked[2]}unites)")
print(f"Explanation: {least_stocked[0]}has the lowest quantity .")      
print(f"Unique  Category in Inventory:{category}")
print(f"Explanation: category are taken from user input and converted to lowercase.")
print(f"No duplicates are shown here.")
print(f"Items sorted by quantity(High to Low): ")
sorted_items = sorted(inventory,key = lambda x:x[2],reverse = True)
for idx,item in enumerate(sorted_items,start=1):
 print(f"{idx},{item[0]}-{item[2]}unites")
print(f"Explanation: Items are sorted using the quantity field from highest6 to lowest")
print(f"Category in Alphabetical order")
for idx,category in enumerate(sorted(category),start=2):
 print(f"{idx},{category}")
print(f"Explanation: The set of unique categories was sorted alphabetically for display. ")
print("===== END OF REPORT =====")
'''    
 
Welcome to Inventory List Anallyzer!
Enter item name:Milk
Enter category:Dairy
Enter quantity:10

Do you want to add more items?(y/n):y
Enter item name:Rice
Enter category:Grain
Enter quantity:50

Do you want to add more items?(y/n):y
Enter item name:Salt
Enter category:Spice
Enter quantity:5

Do you want to add more items?(y/n):y
Enter item name:Sugar
Enter category:Grain
Enter quantity:40

Do you want to add more items?(y/n):n

===== INVENTORY SUMMARY =====
Total Different Items4:
Explanation: you entered 4 different items:(','.join(item_name)),
Total Quantity in Stock:105
Explanation:sum of all quantities:<,g,e,n,e,r,a,t,o,r, ,o,b,j,e,c,t, ,<,g,e,n,e,x,p,r,>, ,a,t, ,0,x,0,0,0,0,0,2,1,8,1,6,4,E,A,4,D,0,>= 105
Average quantity per Item:26.25:.2
Explanation:Average =105total/4items
Most Stocked Item: Rice(50unites)
Explanation: Ricehas the highest quantity among all items.
least Stocked Item: Salt(5unites)
Explanation: Salthas the lowest quantity .
Unique  Category in Inventory:{'grain', 'spice', 'dairy'}
Explanation: category are taken from user input and converted to lowercase.
No duplicates are shown here.
Items sorted by quantity(High to Low): 
1,Rice-50unites
2,Sugar-40unites
3,Milk-10unites
4,Salt-5unites
Explanation: Items are sorted using the quantity field from highest6 to lowest
Category in Alphabetical order
2,dairy
3,grain
4,spice
Explanation: The set of unique categories was sorted alphabetically for display. 
===== END OF REPORT =====
'''
