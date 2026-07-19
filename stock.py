stocks={
    "AAPL":180,
    "TSLA":240,
    "GOOG":250
}
p=0
for stock_name in stocks:
   share=int(input(f"Enter the shares for {stock_name} :"))
   total=stocks[stock_name]*share
   print(f"Total price of {stock_name} is {total}")
   p=p+total
print("Total Investment =", p)  
file = open("portfolio.txt", "w")
file.write(f"Total Investment = {p}")
file.close()

print("Result saved to portfolio.txt")