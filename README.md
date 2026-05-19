#  Book Review API – Django REST Framework

##  How to Run the Project Locally
1. Clone the repository:
   git clone <your-repo-url>
   cd bookreview-api

2. Create and activate a virtual environment:
   python -m venv venv
   venv\Scripts\activate   # Windows

3. Install dependencies:
   pip install -r requirements.txt

4. Apply database migrations:
   python manage.py migrate

5. Create a superuser (admin):
   python manage.py createsuperuser

6. Run the development server:
   python manage.py runserver

7. The API will be available at:
   http://127.0.0.1:8000/api/


##  How to Test Each Endpoint (Postman or curl)
1. Register a new user  
   POST /api/register/  
   {
     "username": "Rama",
     "email": "Rama@example.com",
     "password": "password123"
   }

2. Login and get JWT token  
   POST /api/token/  
   {
     "username": "Rama",
     "password": "password123"
   }  
   Use the access token in all protected endpoints:  
   Authorization: Bearer <access_token>

3. Refresh token  
   POST /api/token/refresh/  
   {
     "refresh": "<refresh_token>"
   }

4. Change password  
   POST /api/change-password/

5. List all books  
   GET /api/books/

6. Retrieve a book  
   GET /api/books/<id>/

7. Create a book (Admin only)  
   POST /api/books/

8. Update a book (Admin only)  
   PUT /api/books/<id>/

9. Delete a book (Admin only)  
   DELETE /api/books/<id>/

10. List reviews for a book  
    GET /api/books/<book_id>/reviews/

11. Add a review (Authenticated)  
    POST /api/books/<book_id>/reviews/  
    {
      "rating": 5,
      "comment": "Great book!"
    }

12. Update a review (Owner only)  
    PUT /api/reviews/<id>/

13. Delete a review (Owner only)  
    DELETE /api/reviews/<id>/


##  Description of Authentication Mechanism Used
This project uses JWT (JSON Web Token) authentication provided by djangorestframework-simplejwt.

How it works:
1. The user logs in using:  
   POST /api/token/

2. The server returns:  
   - access token → used for all authenticated requests  
   - refresh token → used to get a new access token  

3. The client includes the access token in the header:  
   Authorization: Bearer <access_token>

4. When the access token expires, the client sends the refresh token to:  
   POST /api/token/refresh/

5. The server returns a new access token without requiring login again.

Protected endpoints:
- Adding reviews  
- Deleting own reviews  
- Changing password  
- Creating/updating/deleting books (Admin only)

Permissions:
- IsAuthenticated → for adding reviews & changing password  
- IsAdminUser → for managing books  
- IsReviewOwnerOrReadOnly → only the owner can edit/delete their review
