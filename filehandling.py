with open("input.txt", "r") as infile:
        data = infile.read() 
        #print(data) printing the info from the file just for checking purposes(optional)
        #counting the number of words in the file
        word_count = len(data.split())
        print(f"Number of words in the file: {word_count}")
        #converting all text to uppercase
        uppercase_text = data.upper()
with open("output.txt", "w") as outfile:
        outfile.write(uppercase_text)
with open("output.txt", "a") as outfile:
        outfile.write(f"\nthe number of words in the file are: {word_count}\n")


        