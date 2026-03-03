from django.db import models
class Author(models.Model):
  name = models.CharField("Nombre",default="Sin nombre",null=False,max_length=250)

  def __str__(self):
    return self.name

# Create your models here.
class Article(models.Model):
  name = models.CharField("Nombre",default="Sin nombre",null=False,max_length=250)
  content = models.TextField("Contenido",default="",null=True)
 #ForignKey
  author = models.ForeignKey(
        Author,
        null=True,                
        blank=True,               
        on_delete=models.SET_NULL, 
        related_name="articles"   
    )
  def __str__(self):
        return self.name
  
  
  

