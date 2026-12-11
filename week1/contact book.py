contacts = [
    {"Name":"Mutero Titus", "phone" : "0725501582", "skill":"design", "City": "Nanyuki"},
    {"Name":"Onyango Peter", "phone": "0722678909", "skill": "Welding", "City": "Kisumu"},
    {"Name":"Mwangi  James", "phone": "0719234567", "skill": "carpentry", "City": "Nyeri"},
    {"Name":"Moraa Mary", "phone": "0748758398", "skill": "Dancing", "City": "Thika"},
    {"Name":"Kanja Douglas", "phone": "0707678909", "skill": "photography", "City": "Nakuru"},
    
]
print("contacts stored-", len(contacts))
print(contacts[0])
print("===== CONTACT BOOK =====")
for i, contact in enumerate(contacts):
    print(f"\n{i+1}. {contact["Name"]}")
    print(f"   Phone : {contact['phone']}")
    print(f"skill;{contact ["skill"]} ")
    print(f"   City  : {contact["City"]}")

search_Name = "Mwangi Patrick"
found = False

for contact in contacts:
    if contact["Name"] == search_Name:
        print("Contact found:")
        print(f"  Name  : {contact['Name']}")
        print(f"  Phone : {contact['phone']}")
        print(f"  Skill : {contact['skill']}")
        print(f"  City  : {contact['City']}")
        found = True
        break

if not found:
    print("No contact found with Name:", search_Name)

search_City = "Kisumu"
print(f"Contacts in {search_City}:")

for contact in contacts:
    if contact["City"] == search_City:
        print(f"  {contact['Name']} | {contact['skill']} | {contact['phone']}")

new_contact = {
    "Name": "Samuel Maina",
    "phone": "0789750166",
    "skill": "drawing",
    "City": "Nairobi"
}
contacts.append(new_contact)

print("After:", len(contacts), "contacts")
print("Last contact:", contacts[-1])
print(f"\nTotal contacts: {len(contacts)}")


fruits = ["apple","mango", "banana","orange","avocado"]
fruits.sort()
print(fruits)
fruits.reverse()
print(fruits)
fruits.append("lemon")
print(fruits)

student = { "name": "Mutero Titus", "age": 25, "grade" : "A"}
    
for key , value in student.items():
    print(f"{key}:{value}")

students = [
     {"name": "joseph", "grade": "B"},
      {"name": "Mary", "grade": "B"},
       {"name": "Titus", "grade": "A"},

]
for s in students:
    print(f"{s["name"]}:{s["grade"]}")


phonebook = {"Moses": "0712345678", "John": "0798765432", "Mary": "0756123456"}
print("--- Contacts ---")
for name, number in phonebook.items():
    print(f"{name}: {number}")