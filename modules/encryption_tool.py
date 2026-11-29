def start():
    print("===========ENCRYPTION TOOL===========")

    while True:

        print("\n1. Encrypt Text")
        print("2. Decrypt Text")
        print("3. Back")

        choice = input("choose an option: ")

        if choice == "1":
            text = input("Enter text: ")
            encrypted_text = ""
            for char in text:
                encrypted_text += chr(ord(char) + 3)
            print("Encrypted Text:", encrypted_text)   
            pass

        elif choice =="2":
            text = input("Enter encrypted text: ")
            decrypted_text = ""

            for char in text:

                decrypted_text += chr(ord(char) - 3)

            print("Decrypted Text:", decrypted_text)
            pass





        elif choice =="3":
            break

        else:
            print("Invalid Choice!")
