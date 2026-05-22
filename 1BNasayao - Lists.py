#This project is an advanced hazard word scanner that uses a list to check Safety Data Sheet (SDS) warnings for multiple dangerous keywords.
#As a first year ChE Student, reading and understanding chemical safety protocols is a crucial part of laboratory work.

inyou = input('Hello! Please state your name: ')
inSDS = input('Enter the SDS warning phrase to scan: ')
#input variables
#inyou is a variable that defines the user's name
#inSDS is a variable that holds the safety warning text typed by the user

hazard_database = ['FLAMMABLE', 'TOXIC', 'CORROSIVE', 'REACTIVE', 'OXIDIZER', 'VOLATILE']
#hazard_database is a Python list storing multiple hazard classifications. 

print("Hello", inyou, "! Scanning the SDS text...")

#string and list manipulation functions
inSDS_upper = inSDS.upper()
#The .upper() method ensures case-insensitivity.

sds_words = inSDS_upper.split()
#The .split() method from Chapter 8 breaks the user's sentence into a list of individual words.

found_hazards = []
#An empty list to store the specific hazards we actually find in the text.

#iteration through the list of words
for word in sds_words:
    if word in hazard_database:
        if word not in found_hazards:
            found_hazards.append(word)
            #If a word from the user's text matches our database, it is added to the found_hazards list.

#The output will show all the hazardous keywords detected.
print("\n--- Scanning Report for", inyou, "---")
print("Original Text:", inSDS)
print("Total Words Analyzed:", len(sds_words))

#We use len() to check if our list of found hazards has anything inside it.
if len(found_hazards) > 0:
    print("ALERT: The following hazards were detected in your text:")
    
    found_hazards.sort()
    #The .sort() method from Chapter 8 puts our detected hazards in alphabetical order.
    
    for hazard in found_hazards:
        print("-", hazard)
        #A for loop prints each item in our final list neatly.
        
else:
    print("Notice: No hazardous keywords from the database were detected in this phrase.")