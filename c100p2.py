amount = int(input("Enter amount for withdrawal: "))
note1 = amount//100
amount = amount%100
note2 = amount//50
amount = amount%50
note3 = amount//10
amount = amount%10
note4 = amount//5
amount = amount%5
note5 = amount//2
amount= amount%2
note6 = amount//1
print("the number of 100 dollar notes is", note1)
print("the number of 50 dollar notes is", note2)
print("the number of 10 dollar notes is", note3)
print("the number of 5 dollar notes is", note4)
print("the number of 2 dollar notes is" ,note5)
print("the number of 1 dollar notes is",note6)