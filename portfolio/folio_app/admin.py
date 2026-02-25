from django.contrib import admin
from .models import Social_Links, ContactInfo, Certificats, Experience, Formation, Competence, Profile, Competences, Acceuil
from django.core.validators import validate_image_file_extension
from django.core.exceptions import ValidationError
from django.utils.html import format_html

# Enregistrement des modèles
@admin.register(Acceuil)
class AcceuilAdmin(admin.ModelAdmin):
    pass

@admin.register(Social_Links)
class SocialLinkAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        return not Social_Links.objects.exists()
    
    list_display = ('Twitter', 'LinkedIn', 'Github', 'Instagram', 'Facebook')

@admin.register(Competences) ##Section Competence
class CompetencesAdmin(admin.ModelAdmin):
    list_display = ('name', 'info')



@admin.register(ContactInfo)
class ContactInfoAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        return not ContactInfo.objects.exists()

@admin.register(Certificats)
class CertificatsAdmin(admin.ModelAdmin):
    list_display = ('category', 'titre', 'date', 'information')

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        return not Profile.objects.exists()
    
    def save_model(self, request, obj, form, change):
        if obj.photo:
            if obj.photo.size > 2*1024*1024:  # 2MB max
                raise ValidationError("La photo ne doit pas dépasser 2MB")
            validate_image_file_extension(obj.photo)
        super().save_model(request, obj, form, change)

@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ('poste', 'entreprise', 'periode', 'ordre')
    list_editable = ('ordre',)

@admin.register(Formation)
class FormationAdmin(admin.ModelAdmin):
    list_display = ('diplome', 'institution', 'periode', 'ordre')
    list_editable = ('ordre',)

@admin.register(Competence)
class CompetenceAdmin(admin.ModelAdmin):
    list_display = ('nom', 'niveau', 'categorie', 'ordre')
    list_editable = ('niveau', 'ordre')
    list_filter = ('categorie',)


