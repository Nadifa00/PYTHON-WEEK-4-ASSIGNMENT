#creating and writing to a file
file = open("newFile.pdf", "w")
file.write("Hello. This is week 4 assignment.")

#reading the content of file
file = open("newFile.pdf", "r")
content = file.read()
print(content)

#writes to modified version
new_content = content.upper()
file = open("modifiedFile.pdf", "w")
file.write(new_content)

prompt = input("Enter the name of your file: ")

try:
  file = open(prompt, "r")
  content = file.read()
  print(content)
except FileNotFoundError:
  print("File not found.")

