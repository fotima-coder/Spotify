from django.db import models


class Qoshiqchi(models.Model):
    ism = models.CharField(max_length=20)
    tugilgan_sana = models.IntegerField()
    davlat =  models.CharField(max_length=100)

    def __str__(self):
        return self.ism

class Albom(models.Model):
    nom = models.CharField(max_length=89)
    sana = models.DateField()
    rasm = models.ImageField(upload_to="albom/",null=True,blank=True)
    qoshiqchi = models.ForeignKey(Qoshiqchi, on_delete=models.CASCADE)

    def __str__(self):
        return self.nom

class Qoshiq(models.Model):
    nom = models.CharField(max_length=89)
    janr = models.CharField(max_length=89)
    davomiylik = models.DurationField(null=True,blank=True)
    fayl = models.FileField(upload_to="qoshiq/",null=True,blank=True)
    albom = models.ForeignKey(Albom, on_delete=models.CASCADE)

    def __str__(self):
        return self.nom