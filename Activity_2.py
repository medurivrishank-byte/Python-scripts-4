amount=int(input("Enter an amount for withdraw: "))
note100=amount//100
note50=(amount%100)//50
note10=((amount%100)%50)//10
print(f"Notes of 100 rupees {note100}")
print(f"Notes of 50 rupees {note50}")
print(f"Notes of 10 rupees {note10}")
