text = input("Enter text: ")
width = int(input("Enter width: "))

print("\nLeft Aligned:")
print(text.ljust(width))

print("\nRight Aligned:")
print(text.rjust(width))

print("\nCenter Aligned:")
print(text.center(width))
