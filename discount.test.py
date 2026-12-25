subtotal = int(input("Subtotal (Toman): ")) 
if subtotal >= 2_000_000: percent = 10 
elif subtotal >= 500_000: percent = 5 
else: percent = 0 
print(f"Discount: {percent}%")