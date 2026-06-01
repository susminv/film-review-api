class ReviewNotFoundException(Exception):
    # Exception raised when a review is not found in the database.
    def __init__(self, review_id: int):
        self.review_id = review_id
        self.message = f"Review with ID {review_id} not found."
        super().__init__(self.message)

class FilmNotFoundException(Exception):
    # Exception raised when a film is not found in the database.
    def __init__(self, film_id: int):
        self.film_id = film_id
        self.message = f"Film with ID {film_id} not found."
        super().__init__(self.message)

class CustomerNotFoundException(Exception):
    # Exception raised when a customer is not found in the database.
    def __init__(self, customer_id: int):
        self.customer_id = customer_id
        self.message = f"Customer with ID {customer_id} not found."
        super().__init__(self.message)

class InvalidFileTypeException(Exception):
    # Exception raised when an uploaded file is not of an allowed type.
    def __init__(self, filename: str):
        self.filename = filename
        self.message = f"Invalid file type for file '{filename}'. Allowed types are: .jpg, .jpeg, .png."
        super().__init__(self.message)