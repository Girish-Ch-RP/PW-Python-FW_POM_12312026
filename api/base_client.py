import requests

class APIBaseClient:

    def __init__(self,base_url,timeout=30):
        self.base_url =  base_url.rstrip("/")
        self.timeout= timeout
        self.session = requests.Session()

    def get(self,endpoint,params=None,headers=None):
        return self.session.get(
            f"{self.base_url}/{endpoint.lstrip('/')}",
            headers=headers,
            params=params,
            timeout=self.timeout,
        )

    def post(self,endpoint,payload=None,headers=None):
        return self.session.post(
            f"{self.base_url}/{endpoint.lstrip('/')}",
            headers=headers,
            json=payload,
            timeout=self.timeout,
        )
    
    def put(self,endpoint,payload=None,headers=None):
        return self.session.put(
            f"{self.base_url}/{endpoint.lstrip('/')}",
            headers=headers,
            json=payload,
            timeout=self.timeout,
        )
    
    def patch(self,endpoint,payload=None,headers=None):
        return self.session.patch(
            f"{self.base_url}/{endpoint.lstrip('/')}",
            headers=headers,
            json=payload,
            timeout=self.timeout,
        )


    def delete(self,endpoint,headers=None):
        return self.session.delete(
            f"{self.base_url}/{endpoint.lstrip('/')}",
            headers=headers,
            timeout=self.timeout,
        )


    def close(self):
        self.session.close()