from django.urls import path
from .views import (
    ProductListView,
    ProductDetailView,
    CommentListCreateView,
    CommentDetailView,
)

urlpatterns = [
    # Product endpoints
    path('products/', ProductListView.as_view(), name='product-list'),
    path('products/<int:pk>/', ProductDetailView.as_view(), name='product-detail'),

    # Comment endpoints
    path('products/<int:product_id>/comments/', CommentListCreateView.as_view(), name='product-comments'),
    path('comment/<int:pk>/', CommentDetailView.as_view(), name='comment-detail'),
]

