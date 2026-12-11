def main():
    emptyDict = {}  # here we will put all the items mentioned by user!
    while True:
        try:
            item = input().strip().upper()
            if item in emptyDict:
                emptyDict[item] = emptyDict[item] + 1 # also += can be used - just for readibilty i used normal
            else:
                emptyDict[item]= 1
        except EOFError: # deliberately ctrl + D as it is interrupted this will be printed
            for item in sorted(emptyDict): # I didnt knew this sorted() looked up in internet - sorted() takes a collection and gives you back a new list of its items in order. For strings, the order is alphabetical.
                print(emptyDict[item], item) 
            break

main() 