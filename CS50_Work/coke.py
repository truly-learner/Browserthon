due = 50 # 50 cents COKE

while due > 0: # this keeps the loop going as long as money is still owed.
    print(f"Amount Due: {due}") # show due
    coin = int(input("Insert Coin: ")) # take coins

    if coin == 25 or coin == 10 or coin == 5: # the 'or' is game changer cuz one of the elemnts is true here it updates the due 
        due = due - coin # Update the coins pending 
        # it completely skips when user puts cents other than 25, 10 or 5 cuz there is no other cent coins except these

change = abs(due) # I was getting so many -ve symbols when I was running 10-25 so checked the internet found abs() function that removes - sign !
print(f"Change Owed: {change}") # display the change owed by user