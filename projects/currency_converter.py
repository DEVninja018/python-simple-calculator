USD_TO_EUR=0.84
USD_TO_INR=90.59
USD_TO_GBP=0.73
USD_TO_JPY=153.06
USD_TO_UAED=3.67

def convert_Currency(amount,target_currency):
    if target_currency=="EUR":
        converted_Amount=amount*USD_TO_EUR
        print(f"{amount} USD is equal to {converted_Amount} EUR")

    elif target_currency=="2":
        converted_Amount=amount*USD_TO_INR
        print(f"{amount} USD is equal to {converted_Amount} INR")

    elif target_currency=="3":
        converted_Amount=amount*USD_TO_GBP
        print(f"{amount} USD is equal to {converted_Amount} GBP")

    elif target_currency=="4":
        converted_Amount=amount*USD_TO_JPY
        print(f"{amount} USD is equal to {converted_Amount} JPY")

    elif target_currency=="5":
        converted_Amount=amount*USD_TO_UAED
        print(f"{amount} USD is equal to {converted_Amount} UAED")
    else:
        print("Invalid target currency")

amount_in_usd=float(input("Enter the amount in USD:"))

print("Select target currency(1 for EUR, 2 for INR, 3 for GBP, 4 for JPY, 5 for UAED):")
target_currency=input("Enter the number for respective currency")

convert_Currency(amount_in_usd,target_currency)