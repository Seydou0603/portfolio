from django.db import models
from django.utils.text import slugify
from django.urls import reverse

# Create your models here.
""""
    Section ACCEUL-----------------------------------------------------------------------------------------------
"""
# Correction pour Acceuil (orthographe "Présentation")
class Acceuil(models.Model):
    presentation = models.CharField(
        max_length=200, 
        verbose_name='Présentation',
        default="",  # Ou une valeur par défaut appropriée
        blank=True   # Optionnel si vous voulez permettre le vide
    )
    presentation = models.CharField(max_length=200, verbose_name='Présentation')  # Correction du nom
    titre = models.CharField(max_length=100, verbose_name='Titre')
    
    def __str__(self):
        return "Mon Accueil"  # Orthographe corrigée
    
    @classmethod
    def load(cls):
        obj, created = cls.objects.get_or_create(pk=1)
        return obj   
    
""""
    Section Competence-----------------------------------------------------------------------------------------------
"""
class Competences(models.Model):
    name = models.CharField(max_length=20, name='name')
    info = models.CharField(max_length=200, name='info')
    image = models.ImageField(
        upload_to='Competences_image/',
        verbose_name='Image',
        blank=True,
        null=True
    )
    class Meta:
        verbose_name = 'Competence'
        verbose_name_plural = 'Competences'

    def __str__(self):
        return f" {self.name} "

""""
    Section liens vers mes comptes sociaux-----------------------------------------------------------------------------------------------
"""
class Social_Links(models.Model):
    Twitter = models.URLField(blank=True ,null=True, verbose_name='Twitter')
    LinkedIn = models.URLField(blank=True , null=True, verbose_name='LinkedIn')
    Github = models.URLField(blank=True , null=True, verbose_name='Github')
    Instagram = models.URLField(blank=True , null=True, verbose_name='Instagram')
    Facebook = models.URLField(blank=True , null=True, verbose_name='Facebook')
    
    def save(self, *args, **kwargs):
        self.pk = 1  # Force l'ID à 1
        super().save(*args, **kwargs)
    
    @classmethod
    def load(cls):
        obj, created = cls.objects.get_or_create(pk=1)
        return obj
    
    
    class Meta:
        verbose_name = 'Liens sociaux'
        verbose_name_plural = 'liens sociaux'
    def __str__(self):
        return "Liens vers les réseaux sociaux"
    
    
""""
    Section Contact Informatio-----------------------------------------------------------------------------------------------
"""
class ContactInfo(models.Model):
    Email = models.EmailField(blank=True, null=True, verbose_name='Email')
    PhoneNumber = models.CharField(max_length=15, blank=True, null=True, verbose_name='Numero')
    localisation = models.CharField(max_length=20,null=True, blank=True,verbose_name='Localisation')
    
    class Meta:
        verbose_name = 'Conatct'
        verbose_name_plural = 'Contacts'
        
    def __str__(self):
        return f"Contact - {self.Email if self.Email else self.PhoneNumber}"
    
    @classmethod
    def load(cls):
        obj, created = cls.objects.get_or_create(pk=1)
        return obj   
    
""""
    Section Certificats-----------------------------------------------------------------------------------------------
"""
class Certificats(models.Model):
    CATEGORY_CHOICES = [
        ('back', 'Back-end'),
        ('front', 'Front-end'),
        ('a', 'Autres'),
    ]
    
    category = models.CharField(max_length=50,choices=CATEGORY_CHOICES, verbose_name='Category')
    titre = models.CharField(max_length=200, verbose_name='Titre')
    date = models.DateField(verbose_name='Date d\'obtention')
    image = models.ImageField(
        upload_to='certificats/',
        verbose_name='Fichier IMAGE',
        blank=True,
        null=True
        )
    information = models.TextField(verbose_name='Description')
    
    class Meta:
        verbose_name = 'Certificat'
        verbose_name_plural = 'Certificats'
        ordering = ['-date']
    
    def __str__(self):
        return f"{self.titre} ({self.date})"
       
""""
    Section Projects-----------------------------------------------------------------------------------------------
"""

""""
    Section Cv-----------------------------------------------------------------------------------------------
"""
class Profile(models.Model):
    photo = models.ImageField(
        upload_to='profile_photos/',
        verbose_name='Photo de profil',
        help_text='Téléchargez une photo professionnelle'
    )
    titre = models.CharField(max_length=100, verbose_name='Titre professionnel')
    description = models.TextField(verbose_name='Description personnelle')

    class Meta:
        verbose_name = "Profil"
        verbose_name_plural = "Profils"

    def __str__(self):
        return "Profil"
    
    @classmethod
    def load(cls):
        obj, created = cls.objects.get_or_create(pk=1)
        return obj   

class Experience(models.Model):
    poste = models.CharField(max_length=200, verbose_name="Poste")
    entreprise = models.CharField(max_length=200, verbose_name="Entreprise")
    periode = models.CharField(max_length=100, verbose_name="Période")
    description = models.TextField(verbose_name="Description")
    ordre = models.PositiveIntegerField(default=0, verbose_name="Ordre d'affichage")

    class Meta:
        verbose_name = "Expérience professionnelle"
        ordering = ['-ordre', '-periode']

    def __str__(self):
        return f"{self.poste} - {self.entreprise}"

class Formation(models.Model):
    diplome = models.CharField(max_length=200, verbose_name="Diplôme")
    institution = models.CharField(max_length=200, verbose_name="Institution")
    periode = models.CharField(max_length=100, verbose_name="Période")
    ordre = models.PositiveIntegerField(default=0, verbose_name="Ordre d'affichage")

    class Meta:
        verbose_name = "Formation"
        ordering = ['-ordre', '-periode']

    def __str__(self):
        return f"{self.diplome} - {self.institution}"

class Competence(models.Model):
    nom = models.CharField(max_length=100, verbose_name="Compétence")
    niveau = models.PositiveIntegerField(
        default=50,
        verbose_name="Niveau (%)",
        help_text="Valeur entre 0 et 100"
    )
    categorie = models.CharField(
        max_length=50,
        choices=[
            ('front', 'Front-end'),
            ('back', 'Back-end'),
            ('data', 'Data'),
            ('autres', 'Autres')
        ]
    )
    ordre = models.PositiveIntegerField(default=0, verbose_name="Ordre d'affichage")

    class Meta:
        verbose_name = "Compétence technique CV"
        verbose_name_plural = "Compétence techniques CV"
        ordering = ['ordre']

    def __str__(self):
        return f"{self.nom} ({self.niveau}%)"
    