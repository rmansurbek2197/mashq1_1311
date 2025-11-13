class UserAccount:
    def __init__(self, username):
        self.username = username
        self.__password = None

    def set_password(self, new_password):
        if len(new_password) >= 8:
            self.__password = new_password
        else:
            raise ValueError("Parol kamida 8 belgidan iborat bo‘lishi kerak.")

    def __check_password(self, password):
        return self.__password == password

    def _verify(self, password):
        return self.__check_password(password)


class AuthenticationSystem:
    @staticmethod
    def login(user, password):
        if user._verify(password):
            print(f"{user.username} muvaffaqiyatli tizimga kirdi.")
        else:
            print("Parol noto‘g‘ri!")


user1 = UserAccount("Ali")
user1.set_password("strongpass")
AuthenticationSystem.login(user1, "strongpass")
AuthenticationSystem.login(user1, "xato")
