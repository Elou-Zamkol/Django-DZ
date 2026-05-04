from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from products.models import Product
from .models import Review
from .forms import ReviewForm


@login_required
def add_review(request, product_pk):
    product = get_object_or_404(Product, pk=product_pk)

    if Review.objects.filter(product=product, user=request.user).exists():
        messages.error(request, 'Вы уже оставили отзыв на этот продукт.')
        return redirect('product_detail', pk=product_pk)

    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.product = product
            review.user = request.user
            review.save()
            messages.success(request, 'Отзыв успешно добавлен!')
            return redirect('product_detail', pk=product_pk)
    else:
        form = ReviewForm()

    return render(request, 'reviews/review_form.html', {
        'form': form,
        'product': product,
        'action': 'Добавить',
    })


@login_required
def edit_review(request, review_pk):
    review = get_object_or_404(Review, pk=review_pk)

    if review.user != request.user:
        messages.error(request, 'Вы можете редактировать только свои отзывы.')
        return redirect('product_detail', pk=review.product.pk)

    if request.method == 'POST':
        form = ReviewForm(request.POST, instance=review)
        if form.is_valid():
            form.save()
            messages.success(request, 'Отзыв успешно обновлен!')
            return redirect('product_detail', pk=review.product.pk)
    else:
        form = ReviewForm(instance=review)

    return render(request, 'reviews/review_form.html', {
        'form': form,
        'product': review.product,
        'action': 'Редактировать',
    })


@login_required
def delete_review(request, review_pk):
    review = get_object_or_404(Review, pk=review_pk)

    if review.user != request.user:
        messages.error(request, 'Вы можете удалять только свои отзывы.')
        return redirect('product_detail', pk=review.product.pk)

    if request.method == 'POST':
        product_pk = review.product.pk
        review.delete()
        messages.success(request, 'Отзыв успешно удален!')
        return redirect('product_detail', pk=product_pk)

    return render(request, 'reviews/review_confirm_delete.html', {'review': review})
