from django.db import models

# Create your models here.
class User(models.Model):
    #TODO user class Auth, register to workspaces 
    username = models.UUIDField(primary_key=True)
    password = models.CharField(null=False)
    first_name = models.CharField(max_length = 50,null=False)
    last_name = models.CharField(max_length=50,null=False)
    email = models.CharField(max_length= 50,null = True , blank= True)
    about_me = models.CharField(max_length= 50,null = True , blank= True)
    country = models.CharField(max_length= 50,null = True , blank= True)
    city = models.CharField(max_length= 50,null = True , blank= True)

    created_at = models.DateField(null = False)

    class meta:
        db_table = "user"