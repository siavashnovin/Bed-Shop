from django.db import models
from django.core.validators import MinValueValidator,MaxValueValidator
from django.urls import reverse
from django.utils.text import slugify

# Create your models here.
class ProductCategory(models.Model):
    title = models.CharField(max_length=300,db_index=True,verbose_name='عنوان')
    url_title=models.CharField(max_length=300, verbose_name='عنوان در url')

    def __str__(self):
        # return self.title
            return f'( {self.title} , {self.url_title} )'

    class Meta:
        verbose_name = 'دسته بندی'
        verbose_name_plural = 'دسته بندی ها'

class Product(models.Model):
    title = models.CharField(max_length=200,verbose_name='عنوان')
    category = models.ForeignKey(ProductCategory,on_delete=models.CASCADE,null=True,verbose_name='دسته بندی')
    image =models.ImageField(upload_to='images/products',null=True,blank=True,verbose_name='تصویر محصول')
    price = models.BigIntegerField(default=0,verbose_name='قیمت')
    rating = models.IntegerField(
        validators=[MinValueValidator(0), MaxValueValidator(5)],default=0,verbose_name='رتبه'
    )
    short_description = models.CharField(max_length=360,verbose_name='توضیحات کوتاه')
    description = models.TextField(verbose_name='توضیحات')
    is_active = models.BooleanField(default=True,verbose_name='فعال / غیر فعال')
    is_deleted = models.BooleanField(default=False,verbose_name='حذف/ غیر حذف')
    slug = models.SlugField(default="",null=False ,db_index=True,blank=True, max_length=200,unique=True, verbose_name='نمایش در آدرس بار')

    def get_absolute_url(self):
        return reverse('product-detail', args=[self.slug])

    # def save(self,*args,**kwargs):
    #     self.slug = slugify(self.title)
    #     super().save(*args,**kwargs)
    def save(self, *args, **kwargs):
        if not self.slug:
            generated = slugify(self.title, allow_unicode=True)
            if generated:
                self.slug = generated
            else:
                super().save(*args, **kwargs)
                self.slug = f"product-{self.pk}"
                kwargs.pop("force_insert", None)
        super().save(*args, **kwargs)


    def __str__(self):
        return f"{self.title} ({self.price})"

    class Meta:
        verbose_name = 'محصول'
        verbose_name_plural = 'محصولات'
