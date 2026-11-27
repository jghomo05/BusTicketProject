import pandas
options = ["0 choose a ticket type:","1 List the types"]
instructions = """
welcome to the NCTX Bus Ticket Application
Pick one of the following options
Enter the Option Number
"""
print(instructions)
for option in options
    print(option)
choice = int(input("Enter your choice: "))
print("You chose " , options[choice])

csvFile = pandas.read_csv('mobile_products.csv')
print(csvFile)

if line["category_title"] not in categoryList:
    categoryList.append(lines["category_title"])
    thisCategory = ticketcategory(line["category_id"],
                                  line["category_title"], line["category_description"])

    categoryobjectList.append(thisCategory)

    for data in categoryList:
        print(data)


#for data in categoryobjectList:
 #   print(data.getCode()+ " " +data.getTitle())

class category:                                              
    def __init__(this,code,title,desc):
        this.title = title
        this.code = code
        this.description = desc
    def getCode(this):
        return this.code
    def getTitle(this):
        return this.title
    def getDescription(this):
        return this.description
         
                                  
    


