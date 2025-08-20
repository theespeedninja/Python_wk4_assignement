try:
    file_name = input("Enter the name of the file: ")
    with open(file_name, "r") as file:
        data= file.read()
        print(f"\n{data}")
except FileNotFoundError:
    print(f"\nError: The file '{file_name}' does not exist. Please check the file name or confirm that file exixts")
except IOError:
    print(f"\nError: An error occurred while reading the file '{file_name}'. Please check the file permissions or if the file is corrupted.")
finally:
    print("\nFile operation completed. Please resstart if not sastisfied with the output following the reccomendations given.")
    file.close() if 'file' in locals() else None
    print("\nThank you for using the file reader program!")
    print("Goodbye!")