from flask import Flask, request,jsonify,make_response
from models import db, User, Service, Booking, Payment, Vehicle
from flask_migrate import Migrate
from dotenv import load_dotenv

load_dotenv()
app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///sp.db'
migrate = Migrate(app=app, db=db)
db.init_app(app=app)


@app.route('/users', methods=['GET'])
def get_users():
    username=request.args.get('username')
    if username:
        users=User.query.filter_by(username=username).all()
    else:
        users=User.query.all()

    if not users:
        return make_response(jsonify({"howdy no users found"}), 404)

    user_list = [{"id":u.id, 'username':u.username, 'email':u.email,'phone':u.phone_number}for u in users]

    return make_response(jsonify(user_list),200)    

@app.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    user = User.query.filter_by(id=user_id).first()
    if not user:
        return make_response(jsonify({"error":"hehe user not in"}),404)
    
    return make_response(jsonify({"id":user.id,"username":user.username, "email":user.email,"phone":user.phone_number,"created_at": user.created_at}), 200)


# @app.route('/services',methods=['GET'])
# def get_services():

#     min.price=request.args.get('min_price',type=float)
#     max.price=request.args.get('max_price',type=float)

#     que=Service.query

if __name__ == '__main__':
    app.run(debug=True)