from app import app, db, User

with app.app_context():
    # Create a new admin user
    new_admin = User(
        username='youradmin',
        email='youradmin@example.com',
        role='admin'
    )
    new_admin.set_password('12345')
    
    # Add to database
    db.session.add(new_admin)
    db.session.commit()
    
    print("Admin user created successfully!")