from app import app, db,Todo

with app.app_context():
    new_task=Todo(content="Hi")
    db.session.add(new_task)
    db.session.commit()

    print("✅ Database data added successfully!")
