from app import app
from models import db, User, Service, Booking, Payment, Vehicle

with app.app_context():
    db.session.query(Vehicle).delete()
    db.session.query(Payment).delete()
    db.session.query(Booking).delete()
    db.session.query(Service).delete()
    db.session.query(User).delete()
    db.session.commit()

    users = [
        User(username='Sparrowlen', email='sparrowlen@example.com', phone_number='0740063099'),
        User(username='Levi', email='levi@example.com', phone_number='0792759258'),
        User(username='Ruth', email='ruth@example.com', phone_number='555-555-5555'),
        User(username='Daniel', email='daniel@example.com', phone_number='111-111-1111')
    ]
    db.session.add_all(users)
    db.session.commit()

    services = [
        Service(name="oil change", description="filter oil", price=1500.0, duration_time=30),
        Service(name="detailing", description="innerwash", price=1000.0, duration_time=30),
        Service(name="tire change", description="new tire", price=2000.0, duration_time=30),
        Service(name="led light", description="light restoration", price=1500.0, duration_time=30)
    ]
    db.session.add_all(services)
    db.session.commit()

    user1 = User.query.filter_by(username='Sparrowlen').first()
    user2 = User.query.filter_by(username='Levi').first()
    user3 = User.query.filter_by(username='Ruth').first()

    service1 = Service.query.filter_by(name='oil change').first()
    service2 = Service.query.filter_by(name='detailing').first()
    service3 = Service.query.filter_by(name='tire change').first()
    service4 = Service.query.filter_by(name='led light').first()

    bookings = [
        Booking(user_id=user1.id, service_id=service1.id, total_amount=1500.0, status='confirmed'),
        Booking(user_id=user2.id, service_id=service2.id, total_amount=1000.0, status='pending'),
        Booking(user_id=user3.id, service_id=service3.id, total_amount=2000.0, status='completed'),
        Booking(user_id=user1.id, service_id=service4.id, total_amount=1500.0, status='confirmed')
    ]
    db.session.add_all(bookings)
    db.session.commit()

    booking1 = Booking.query.filter_by(user_id=user1.id, service_id=service1.id).first()
    booking2 = Booking.query.filter_by(user_id=user2.id, service_id=service2.id).first()
    booking3 = Booking.query.filter_by(user_id=user3.id, service_id=service3.id).first()

    payments = [
        Payment(booking_id=booking1.id, amount=1500.0, phone_number='0740063099', payment_method='M-Pesa', status='completed'),
        Payment(booking_id=booking2.id, amount=1000.0, phone_number='0792759258', payment_method='Cash', status='pending'),
        Payment(booking_id=booking3.id, amount=2000.0, phone_number='555-555-5555', payment_method='Credit Card', status='completed')
    ]
    db.session.add_all(payments)
    db.session.commit()

    vehicles = [
        Vehicle(user_id=user1.id, plate_number='KCA 123A', model='Toyota Camry'),
        Vehicle(user_id=user2.id, plate_number='KCB 456B', model='Honda Civic'),
        Vehicle(user_id=user3.id, plate_number='KCC 789C', model='Ford Mustang')
    ]
    db.session.add_all(vehicles)
    db.session.commit()

    print("All tables seeded successfully.")