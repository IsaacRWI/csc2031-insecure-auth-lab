from app import create_app, db
from app.models import User

app = create_app()

# Create the database and add default admin and test users
with app.app_context():
    db.create_all()
    if User.query.count() == 0:
        admin = User(username='admin')
        admin.set_password('password123')
        user1 = User(username='user1')
        user1.set_password('letmein')
        db.session.add_all([admin, user1])
        db.session.commit()

if __name__ == '__main__':
    app.run(debug=True)