import qrcode                              #also installed pillow to save the qrcode as img.
data = input("Enter text/URL: ")           #Write the URL of the website
file_name=input("Enter the file name: ")   #save the file_name without using (.png)
img = qrcode.make(data)                    #Here the qrcode is made as img. form            
img.save(f"{file_name}.png")               #the qrcode will save in different files with their particular file_name
#Thus you can easily found your th eqrcodes of your mostly use websites
print("QR code saved as qrcode.png\nThanks! For using this.❤️‍🩹")