from models import User, AuthenticatedUser

users = [
    User(id=0, name="Gene"),
    User(id=1, name="Eugene"),
    AuthenticatedUser(id=2, name="Vladimir", aboutme="The President of Russia."),
]

next_id = max(user.id for user in users) + 1
