#inventory management
stock = {
  "Pen" : 50,
  "Book": 20,
  "Pencil": 100
}
input = str(input("Enter the product name:").title())
for name,item in stock.items():
  if name == input:
    print("Stock Available:", item)
