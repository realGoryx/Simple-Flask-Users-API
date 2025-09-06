import json

class UserManager:
    def __init__(self):
        self.users = []
        self.id = 1

    # SIMPLE CRUD

    # CREATE
    def create_users(self, name, age):
        user = {"id": self.id, "name": name, "age": age}
        self.users.append(user)
        self.id += 1
        return user

    # READ
    def read_users(self):
        return self.users

    # UPDATE
    def update_users(self, user_id, new_name=None, new_age=None):
        for user in self.users:
            if user["id"] == user_id:
                if new_name:
                    user["name"] = new_name
                if new_age:
                    user["age"] = new_age
                return user
        return None


    # DELETE
    def delete_users_by_id(self, user_id):
        for user in self.users:
            if user["id"] == user_id:
                self.users.remove(user)
                return True
        return False

    def delete_users_by_name(self, user_name):
        for user in self.users[:]:
            if user["name"] == user_name:
                self.users.remove(user)


    # OTHER FUNCTIONS

    # Find user by ID
    def find_user_by_id(self, user_id):
        for user in self.users:
            if user["id"] == user_id:
                return user
        return None

    # Find user by name
    def find_user_by_name(self, user_name):
        found_users = []

        for user in self.users:
            if user["name"] == user_name:
                found_users.append(user)

        if len(found_users) == 0:
            return None
        else:
            return found_users

    # Filter users by age range

    def filter_users_by_age(self, given_age):
        found_users = []

        for user in self.users:
            if user["age"] == given_age:
                found_users.append(user)

        if len(found_users) == 0:
            return None
        else:
            return found_users

    # Get avarage age
    def get_average_age(self):
        return sum(user["age"] for user in self.users) / len(self.users)


    # Save user list into a file
    def save_to_file(self, filename="userlist.json"):
        with open(filename, "w") as f:
            json.dump(self.users, f)

    # Load users from a file
    def load_from_file(self, filename="userlist.json"):
        with open(filename, "r") as f:
            self.users = json.load(f)

        if self.users:
            temp_id = max(user["id"] for user in self.users)
            self.id = temp_id + 1



if __name__ == "__main__":
    print("CRUD:")
    manager = UserManager()

    print("Users: ", manager.read_users())

    manager.create_users("Martyna", 21)
    manager.create_users("Szymon", 22)
    manager.create_users("Martyna", 20)
    manager.create_users("Olga", 23)
    manager.create_users("Olaf", 20)
    manager.create_users("Martyna", 24)


    print("Users: ", manager.read_users())

    manager.delete_users_by_id(1)
    #manager.delete_users_by_name("Martyna")

    print("Users: ", manager.read_users())

    manager.update_users(2, "Rafal", 23)

    print("Users: ", manager.read_users())

    print(manager.find_user_by_id(4))

    print(manager.find_user_by_name("Martyna"))
    print(manager.filter_users_by_age(23))

    print(manager.get_average_age())

    manager.save_to_file()

    print(manager.read_users())
    manager.load_from_file()
    print(manager.read_users())


