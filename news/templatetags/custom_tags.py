from django import template

register = template.Library()


@register.filter
def get_category_name(categories, slug):
    for cat in categories:
        if cat.slug == slug:
            return cat.name
    return slug
