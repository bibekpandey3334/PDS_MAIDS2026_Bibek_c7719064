# Opening a File

# with open(r"File/MyFile1.txt"
#         ,"r") as f:
#     data = f.read()
#     print(data)

# Opening and Closing a file "MyFile.txt" # for object name file1.
# file1 = open("MyFile1.txt","a")
# file1.close()

#
# "#Writing to a file"
# file1 = open("File/MyFile1.txt","w")
# L = ["This is Delhi \n","This is Paris \n","This is London \n"]
# file1.write("Hello \n")
# file1.writelines(L)
# file1.close() #to change file access modes
#
#
# file1 = open("File/MyFile1.txt","r+")
#
#
# print("Output of Read function is ")
# print(file1.read())
# print()
#
#
# # seek(n) takes the file handle to the nth # byte from the beginning.
# file1.seek(0)
# print( "Output of Readline function is ")
# print(file1.readline())
# print()
#
#
# file1.seek(0)
# # To show difference between read and readline print("Output of Read(9) function is ") print(file1.read(9))
# print()
# file1.seek(0)
# print("Output of Readline(9) function is ")
# print(file1.readline(9))
# #
# file1.seek(0)
# # readlines function
# print("Output of Readlines function is ")
# print(file1.readlines())
# file1.close()
# print()

#Appending to a file
file1 = open("File/MyFile1.txt","w")
L = ["This is Delhi \n","This is Paris \n","This is London \n"]
file1.writelines(L)
file1.close()


# Append-adds at last
file1 = open("File/MyFile1.txt","a")#append mode file1.write("Today \n")
file1.close()


file1 = open("File/MyFile1.txt","r")
print("Output of Readlines after appending")
print(file1.readlines())
print() file1.close()

# Write-Overwrites
file1 = open("File/MyFile1.txt","w")#write mode file1.write("Tomorrow \n")
file1.close()


file1 = open("File/MyFile1.txt","r")
print("Output of Readlines after writing")
print(file1.readlines())
print()
file1.close()
