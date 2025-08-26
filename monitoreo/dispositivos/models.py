from django.db import models

class Categoria(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.nombre
    
class Zona(models.Model):
    nombre = models.CharField(max_length=100)
    def __str__(self):
        return self.nombre
    
class Dispositivo(models.Model):
    nombre = models.CharField(max_length=100)
    zona = models.ForeignKey(Zona, on_delete=models.CASCADE)
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE)
    limite_consumo = models.IntegerField(default=100)
    def __str__(self):
        return self.nombre

class Medicion(models.Model):
    medicion = models.IntegerField()
    dispositivo = models.ForeignKey(Dispositivo, on_delete=models.CASCADE)
    def __str__(self):
        return self.medicion

class Alerta(models.Model):
    dispositivo = models.ForeignKey(Dispositivo, on_delete=models.CASCADE)
    fecha = models.DateTimeField(auto_now_add=True)
    mensaje = models.TextField()
    activa = models.BooleanField(default=True)
    def __str__(self):
        return f"Alerta: {self.dispositivo.nombre} - {self.mensaje}"
    
def __str__(self):
    return self.nombre

