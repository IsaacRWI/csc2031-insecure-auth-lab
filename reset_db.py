import os
from app import create_app, db
from app.models import User

# Define the database file path
db_path = 'instance/users.db'

# Delete the existing database file if it exists
if os.path.exists(db_path):
    os.remove(db_path)
    print("Existing database deleted.")

# Create the app and initialize the database
app = create_app()
with app.app_context():
    db.create_all()
    # Create default admin and test user
    if User.query.count() == 0:
        admin = User(username='admin')
        admin.set_password('password123')
        user1 = User(username='user1')
        user1.set_password('letmein')
        db.session.add_all([admin,user1])
        db.session.commit()
        print("New database created with default admin and test user.")