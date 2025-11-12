from django.db import models
from django.urls import reverse
from django.utils.text import slugify

class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name="Nom")
    description = models.TextField(verbose_name="Description")
    image = models.ImageField(upload_to='categories/', verbose_name="Image")
    slug = models.SlugField(unique=True, blank=True)
    is_active = models.BooleanField(default=True, verbose_name="Actif")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Catégorie"
        verbose_name_plural = "Catégories"
        ordering = ['name']

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('store:category_detail', kwargs={'slug': self.slug})

class Product(models.Model):
    name = models.CharField('Nom', max_length=200)
    slug = models.SlugField('URL', max_length=200, unique=True)
    description = models.TextField('Description')
    price = models.DecimalField('Prix', max_digits=10, decimal_places=2)
    
    # Le champ correct est is_active, pas available
    is_active = models.BooleanField('Actif', default=True)
    is_featured = models.BooleanField('Produit vedette', default=False)
    
    stock = models.PositiveIntegerField('Stock', default=0)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, verbose_name='Catégorie')
    
    created_at = models.DateTimeField('Créé le', auto_now_add=True)
    updated_at = models.DateTimeField('Modifié le', auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Produit'
        verbose_name_plural = 'Produits'
    
    def __str__(self):
        return self.name


class ProductImage(models.Model):
    product = models.ForeignKey(Product, related_name='images', on_delete=models.CASCADE)
    image = models.ImageField(upload_to='products/', verbose_name="Image")
    alt_text = models.CharField(max_length=100, verbose_name="Texte alternatif")
    is_main = models.BooleanField(default=False, verbose_name="Image principale")

    class Meta:
        verbose_name = "Image de produit"
        verbose_name_plural = "Images de produits"

    def __str__(self):
        return f"Image de {self.product.name}" 
