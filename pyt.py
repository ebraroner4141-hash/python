email=input("e-mail adresisi giriniz: ")
while True:
    if "@" in email and "gmail.com" in email:
        print("e-mail adresiniz geçerlidir")
        break
    else:
        print("e-mail adresiniz geçersiz, lütfen tekrar deneyiniz.")
        email=input("e-mail adresisinizi giriniz: ")