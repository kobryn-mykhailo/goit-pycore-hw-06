# hw.06 Task 1: Address Book with OOP

from collections import UserDict


# base class for all record fields
class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)


# class for storing contact name, required field
class Name(Field):
    pass


# class for storing phone number, validates that it has exactly 10 digits
class Phone(Field):
    def __init__(self, value):
        # check that phone number is exactly 10 digits
        if not value.isdigit() or len(value) != 10:
            raise ValueError(f"Phone number must be 10 digits, got: {value}")
        super().__init__(value)


# class for storing contact info: name and list of phones
class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []

    # add a phone number to the contact
    def add_phone(self, phone):
        self.phones.append(Phone(phone))

    # remove a phone number from the contact
    def remove_phone(self, phone):
        for p in self.phones:
            if p.value == phone:
                self.phones.remove(p)
                return
        raise ValueError(f"Phone {phone} not found in contact {self.name}")

    # replace old phone number with new one
    def edit_phone(self, old_phone, new_phone):
        for i, p in enumerate(self.phones):
            if p.value == old_phone:
                self.phones[i] = Phone(new_phone)
                return
        raise ValueError(f"Phone {old_phone} not found in contact {self.name}")

    # find and return a phone object by number
    def find_phone(self, phone):
        for p in self.phones:
            if p.value == phone:
                return p
        return None

    def __str__(self):
        return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}"


# class for storing and managing contact records
class AddressBook(UserDict):

    # add a record to the address book using name as key
    def add_record(self, record):
        self.data[record.name.value] = record

    # find a record by name
    def find(self, name):
        return self.data.get(name, None)

    # delete a record by name
    def delete(self, name):
        if name in self.data:
            del self.data[name]


# --- Testing the code ---

# create new address book
book = AddressBook()

# create record for John
john_record = Record("John")
john_record.add_phone("1234567890")
john_record.add_phone("5555555555")

# add John to the address book
book.add_record(john_record)

# create and add record for Jane
jane_record = Record("Jane")
jane_record.add_phone("9876543210")
book.add_record(jane_record)

# print all records
for name, record in book.data.items():
    print(record)

# find and edit phone for John
john = book.find("John")
john.edit_phone("1234567890", "1112223333")

print(john)  # Contact name: John, phones: 1112223333; 5555555555

# search for specific phone in John's record
found_phone = john.find_phone("5555555555")
print(f"{john.name}: {found_phone}")  # John: 5555555555

# delete Jane's record
book.delete("Jane")