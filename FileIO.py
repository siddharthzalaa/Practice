class file:
    def FileOpen(self,file):
        f = open(file,"r")
        content =  f.read()
        print(content)

    def FileWrite(self, file):
        with open(file, "a+") as f:       # append + read
            f.write("Heyyyy")
            f.seek(0)                     # go back to start of file
            content = f.read()            # now read works
            print(content)


f = file()
# f.FileOpen("C:\\Users\siddharthz\Documents\early_getpackdetails.txt")
f.FileWrite("C:\\Users\\siddharthz\\Documents\\early_getpackdetails.txt")