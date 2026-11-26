# Assignment 4, Question 32
# Accept variable-length arguments with *args

def order_total(*item_prices):
    return sum(item_prices)


if __name__ == "__main__":
    print(f"One item: Rs. {order_total(45):.2f}")
    print(f"Three items: Rs. {order_total(45, 38.50, 62):.2f}")
