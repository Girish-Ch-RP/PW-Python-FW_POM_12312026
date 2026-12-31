

class UserAPI:

    def __init__(self,api_client):
        self.api_client = api_client


    def get_user(self,user_id):
        return self.api_client.get(f"users/{user_id}")

    
    def get_all_users(self):
        return self.api_client.get("users")

    
    def create_user(self,payload):
        return self.api_client.post("users",payload)

    def update_user(self,user_id,payload):
        return self.api_client.put(f"users/{user_id}",payload)


    def delete_user(self,user_id):
        return self.api_client.delete(f"users/{user_id}")


