class inventory:
    def __init__(self):
        print(f"{'-'*10} welcome to my inventory management system {'-'*10}")

    def choice(self):
         
        
        while True:
            print("1)Add Product "
              "\n2)View Inventory "
              "\n3)Search Product"
              "\n4)Update Product"
              "\n5)Delete Product"
              "\n6)Generate Report" 
              "\n7)Exit")
            try:
                self.num1=int(input("select the option from the given option in the from of 1,2.. "))
            except ValueError:
                print("plz enter the number: ")
                continue
            if self.num1==1:
                self.add_product()
            elif self.num1==2:
                self.view_inventory()
            elif self.num1==3:
                self.search_product()
            elif self.num1==4:
                self.update_product()
            elif self.num1==5:
                self.delete_data()
            elif self.num1==6:
                self.generate()
            elif self.num1==7:
                print("thanks for visting!! ")
                exit()
                break
            else:
                print("invalid choice select again")

    
    def add_product(self):
        print(f"\n{'-'*10} add product to inventory {'-'*10}\n")
        while True:
            self.product_id=input("enter the product idno:: ")
            if len(self.product_id) !=4 and self.product_id.isdigit():
                print("enter the 4 digit product id ")
            else:
                break    
        self.name=input("enter the name of the product:: ")
        if not self.name.replace(" "," ").isalnum():
            print("name should only contain letters space and number:: ")
        try:
            self.Quantity=int(input("input the Quantity of the product:: "))
            if self.Quantity<=0:
                print("qunatity must be in postitive and above then 0 ")
        except ValueError:
            print("number should be positive ")
        self.price=int(input("enter the price:: "))
        if self.price <=0:
            print("price should be positive and grater then 0...")



        with open("file_inventory.txt","a")as f:
            f.write(f"PORDUCT IDNO:: {self.product_id}\n")
            f.write(f"NAME:: {self.name}\n")
            f.write(f"QUANTITY:: {self.Quantity}\n")
            f.write(f"PRICE:: {self.price}\n")
            f.write(f"{'-'*40}\n")

            print("product include in the list...")



    def view_inventory(self):
        print(f"\n{'-'*10} view inventory {'-'*10}\n")
        
        with open("file_inventory.txt","r")as f:
            for line in f:
                print(line.strip())


    def search_product(self):
        print(f"\n{'-'*10} search the product in inventory {'-'*10}\n")

        while True:
            self.idno1=input("enter the product idno:: ")
            if len(self.idno1) !=4 and self.idno1.isdigit():
                print("enter the 4 digit product id ")
            else:
                break 

        with open("file_inventory.txt","r")as f:
            self.found=False
            self.line=f.readlines()

            for i in range(len(self.line)):
                if self.idno1 in self.line[i].strip():
                    self.found=True
                    print("product detail....")
                    print(f"IDNO OF PRODUCT:: {self.line[i].strip()}")
                    print(f"NAME OF PRODUCT:: {self.line[i+1].strip()}")
                    print(f"QUNATITY OF PRODUCT:: {self.line[i+2].strip()}")
                    print(f"PRICE OF PRODUCT:: {self.line[i+3].strip()}\n")
            if not self.found:
                print("no product found by this user name.. ")        
                    
    
    def update_product(self):
        print(f"\n{'-'*10} update the product in inventory {'-'*10}\n")
        while True:
            self.idno1=input("enter the product idno:: ")
            if len(self.idno1) !=4 and not self.idno1.isdigit():
                print("enter the 4 digit product id ")
            else:
                break 

        self.found=False
        with open("file_inventory.txt","r")as f:
            line=f.readlines()
            self.new_line=[]
            for i in range(0,len(line),5):
                self.block=line[i:i+5]
                if self.idno1 in line[i].strip():
                    self.found=True
                    print("product detail....")
                    print(f"IDNO OF PRODUCT:: {line[i].strip()}")
                    print(f"NAME OF PRODUCT:: {line[i+1].strip()}")
                    print(f"QUNATITY OF PRODUCT:: {line[i+2].strip()}")
                    print(f"PRICE OF PRODUCT:: {line[i+3].strip()}\n")
                    print("1)PRODUCT IDNO. \n2)NAME OF PRODUCT. \n3)QUNATITY OF PRODUCT. \n4)PRICE OF THE PRODUCT. 5)EXIT.")
                    self.choice=int(input("select the option:: "))

                    self.choice1()
                    break

            if not self.found:
                print("no product found by this user name.. ")     

    def choice1(self):
        match self.choice:
            case 1:
                while True:
                    self.product_id2=input("enter the product idno:: ")
                    if len(self.product_id2) !=4 and self.product_id2.isdigit():
                        print("enter the 4 digit product id ")
                        self.block[0] = f"IDNO:: {self.product_id2}\n"
                
                    else:
                        break  
            case 2:
                self.name2=input("enter the name of the product:: ")
                if not self.name2.replace(" "," ").isalnum():
                    print("name should only contain letters space and number:: ")
                self.block[1] = f"NAME:: {self.name2}\n"
    
            case 3:
                try:
                    self.Quantity1=int(input("input the Quantity of the product:: "))
                    self.block[2] = f"QUANTITY:: {self.Quantity1}\n"

                    if self.Quantity1<=0:
                        print("qunatity must be in postitive and above then 0 ")
                except ValueError:
                    print("number should be positive ")
            case 4:
                self.price1=int(input("enter the price:: "))
                self.block[3] = f"PRICE:: {self.price1}\n"

                if self.price1 <=0:
                     print("price should be positive and grater then 0...")
            case 5:
                print("no chnage in the product detail")
                exit()
        

        self.new_line.extend(self.block)
        with open("file_inventory.txt", "w") as f:
            f.writelines(self.new_line)
            print("update the detail!!")


    def delete_data(self):
        print(f"\n{'-'*10} delete the product in inventory {'-'*10}\n")

        while  True:
            self.idno3=input("enter the product id no ")
            if len(self.idno3) !=4 and not self.idno3.isdigit():
                print("enter the correct 4 digit id no ")
            else:
                break

        found=False
        with open("file_inventory.txt","r")as f:
            line=f.readlines()
            new_line=[]
            found=False
            for i in range(0,len(line),5):
                if(self.idno3 in line[i]):
                    print(f"delete user: {line[i].strip()}")

                    found=True
                    continue
                new_line.extend(line[i:i+5])
            with open("file_inventory.txt","w")as f:
                f.writelines(new_line)    
            if not found:
                print("no data found")    





    def generate(self):
        print(f"\n{'-'*10} genrate the inventory report {'-'*10}\n")

        with open("file_inventory.txt","r")as f:
            lines=f.readlines()
            found=True
            new_line=[]
            count_idno=0
            count_quantity=0
            price7=0
            for i in range(0,len(lines),5):
                if i + 3 < len(lines):  # make sure enough lines exist
                    idno5=lines[i].strip()

                    if idno5.startswith("PORDUCT IDNO"):
                        count_idno +=1

                    qunatity5=lines[i+2].strip()
                    qty=int(qunatity5.replace("QUANTITY::","").strip())
                    count_quantity +=qty

                    price5=lines[i+3].strip()
                    price=int(price5.replace("PRICE::","").strip())
                    price7 +=qty*price


        print("no of products is ",{count_idno})    
        print("no of products is ",{count_quantity})   
        print("price  of products ",{price7}) 




                








            


            


                
            







        

        
I=inventory()
I.choice()
