from django.db import migrations


def create_series_category_and_reclassify_breaking_bad(apps, schema_editor):
    Category = apps.get_model("api", "Category")
    Product = apps.get_model("api", "Product")

    series_category, _ = Category.objects.get_or_create(name="Series")

    # Existing catalogue entries such as "Breaking Bad S1" should be
    # classified as a series, not a movie. Keep all other products unchanged.
    for product in Product.objects.filter(name__icontains="Breaking Bad"):
        product.category = series_category
        product.product_type = "series"
        product.save(update_fields=["category", "product_type"])


def reverse_reclassification(apps, schema_editor):
    Category = apps.get_model("api", "Category")
    Product = apps.get_model("api", "Product")

    movies_category = Category.objects.filter(name__iexact="Movies").first()
    if movies_category:
        for product in Product.objects.filter(name__icontains="Breaking Bad"):
            product.category = movies_category
            product.product_type = "movie"
            product.save(update_fields=["category", "product_type"])

    Category.objects.filter(name="Series").delete()


class Migration(migrations.Migration):
    dependencies = [
        ("api", "0010_emailverification_code_and_more"),
    ]

    operations = [
        migrations.RunPython(
            create_series_category_and_reclassify_breaking_bad,
            reverse_reclassification,
        ),
    ]
