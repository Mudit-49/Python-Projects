file=open('file_management/temp.txt', 'r')
content=file.read()
file.close()

print("Contents of temp.txt >>\n",content)