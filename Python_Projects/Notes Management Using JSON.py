#Notes Management
import json
input1 = str(input("Enter the title of the note:"))
input2 = str(input("Enter the title of the note:"))
with open("notes.json","w") as file:
        notes = {
                  "title" : input1,
                  "content" : input2
            }              
        data = json.dump(notes,file)      
with open("notes.json","r") as file:
    data = json.load(file)
print(data)
if data["title"] == input1:
      print("note added successfully...")