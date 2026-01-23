from django.urls import path
from .views import (
    ProductListView,
    ProductDetailView,
    CommentListCreateView,
    CommentDetailView,
)

urlpatterns = [
    # Product endpoints
    path('', ProductListView.as_view(), name='product-list'),
    path('', ProductDetailView.as_view(), name='product-detail'),

    # Comment endpoints
    path('', CommentListCreateView.as_view(), name='product-comments'),
    path('', CommentDetailView.as_view(), name='comment-detail'),
]

