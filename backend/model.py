from pydantic import BaseModel
class userdto:
    username : str
    password : str
class createuserdto(userdto):
    email:str 
    