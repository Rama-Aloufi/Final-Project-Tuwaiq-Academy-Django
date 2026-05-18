from django.urls import path
from .views import (
    RegisterView,
    ChangePasswordView,
    BookListCreateView,
    BookDetailView,
    BookReviewListCreateView,
    ReviewDetailView
)

urlpatterns = [
    # Auth
    path('register/', RegisterView.as_view(), name='register'),
    path('change-password/', ChangePasswordView.as_view(), name='change_password'),

    # Books
    path('books/', BookListCreateView.as_view(), name='book_list'),
    path('books/<int:pk>/', BookDetailView.as_view(), name='book_detail'),

    # Reviews
    path('books/<int:book_id>/reviews/', BookReviewListCreateView.as_view(), name='book_reviews'),
    path('reviews/<int:pk>/', ReviewDetailView.as_view(), name='review_detail'),
]
