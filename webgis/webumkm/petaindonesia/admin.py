from django.contrib import admin

from .models import Provinsi, Kabkota, Kecamatan


@admin.register(Provinsi)
class ProvinsiAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'alt_name', 'latitude', 'longitude')
    search_fields = ('id', 'name', 'alt_name')
    ordering = ('id',)


@admin.register(Kabkota)
class KabkotaAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'province')
    search_fields = ('id', 'name', 'alt_name')
    ordering = ('id',)


@admin.register(Kecamatan)
class KecamatanAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'regency')
    search_fields = ('id', 'name', 'alt_name')
    ordering = ('id',)
