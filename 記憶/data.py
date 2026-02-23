lass DataManager:
    @staticmethod
    def validate_login(account, password):
        return account == "admin" and password == "123456"