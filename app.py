from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Set the database URI
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///Booking.db'
# for multiple databases (if needed in future)
app.config['SQLALCHEMY_BINDS']= {
    'USER_QUERY': 'sqlite:///USER_QUERY.db',
    'packages': 'sqlite:///packages.db',
    'pkg_images': 'sqlite:///images.db'
}
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Define Model for booking
class booking(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False)
    phone = db.Column(db.String(10), nullable=False)
    number_of_people = db.Column(db.String(10), nullable=False)
    total_price = db.Column(db.Float, nullable=False)
    package_id = db.Column(
        db.Integer, db.ForeignKey('packages.id'), nullable=False
        )
    package_name = db.Column(db.String(100), nullable=False)
    def __repr__(self):
        return f'<Booking {self.id} {self.full_name} {self.email} {self.phone} {self.number_of_people}>'

# THE IMAGE TABLE FOR MULTIPLE IMAGES PER PACKAGE
class image(db.Model):
    __tablename__ = 'pkg_images'
    id = db.Column(db.Integer, primary_key = True)
    image_path = db.Column(db.String(100), nullable=False)
    image_id = db.Column(
        db.Integer, db.ForeignKey('packages.id'), nullable=False
    )
    def __repr__(self):
        return f'<image {self.id} {self.image_path} {self.image_id}>'




# for Products(place to book)
class package(db.Model):
    __tablename__ = 'packages'
    slug = db.Column(db.String(100), unique=True, nullable=False)
    id = db.Column(db.Integer, primary_key=True)
    package_name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.String(500), nullable=False)
    price = db.Column(db.Float, nullable=False)
    # FOR SINGLE IMAGE IN PACKAGE LISTING
    image_frame = db.Column(db.String(200), nullable=True)
    # FOR MULTIPLE IMAGES PER PACKAGE
    images = db.relationship('image', backref='package', lazy=True)

    def __repr__(self):
        return f'<packages {self.id} {self.package_name} {self.description} {self.price}>'


# Define Model for User Queries
class user_query(db.Model):
    __bind_key__ = 'USER_QUERY'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False)
    message = db.Column(db.String(1000), nullable=False)

    def __repr__(self):
        return f'<User_query {self.id} {self.name} {self.email} {self.message}>'



@app.route('/', methods=['GET','POST'])
def home():
    error_msg = None
    if request.method == 'POST':
        try:
            name = request.form['name']
            email = request.form['email']
            message = request.form['message']
            new_query = user_query(name=name, email=email, message=message)
            db.session.add(new_query)
            db.session.commit()
            return redirect(url_for('home'))
        except Exception as e:
            db.session.rollback()
            error_msg = f'Error occured while adding query: {e}'


    return render_template('index.html', error_msg=error_msg)

#   the shop page for get packages to book

# THE DESTINATIONS PAGE
@app.route('/Destinations')
def package_list():
    packages = package.query.all()
    
    return render_template('Destinations.html', package=packages)

@app.route('/Destinations_details/<string:package_slug>')
def package_details(package_slug):
    packages = package.query.filter_by(slug=package_slug).first()
    
    if package is None:
        return "package not found", 404
    
    return render_template('Destinations_details.html', package=packages)

# THE BOOKING PAGE





@app.route('/booking/<string:package_slug>', methods=['GET','POST'])
def booking_route(package_slug):
    # Use first_or_404 to handle invalid slugs gracefully
    package_entry = package.query.filter_by(slug=package_slug).first_or_404()

    error_msg = None
    if request.method == 'POST':
        try:
            people = int(request.form['number_of_people'])
            # CALCULATE TOTAL HERE (Server-side is secure)
            calculated_total = package_entry.price * people
            # CRITICAL FIX 1: Link the booking to the package ID
            new_booking = booking(
                full_name=request.form['full_name'],
                email=request.form['email'],
                phone=request.form['phone'],
                number_of_people=request.form['number_of_people'],
                total_price = calculated_total,
                package_id=package_entry.id,
                package_name=package_entry.package_name
            )
            
            # CRITICAL FIX 2: Removed double 'booking()' wrapping
            db.session.add(new_booking)
            db.session.commit()
            return redirect(url_for('thankyou', package_slug=package_slug))

        except Exception as e:
            db.session.rollback()
            error_msg = f'Error occured while adding booking: {e}'

    # Pass 'package_entry' to the template
    return render_template('booking.html', error_msg=error_msg, package=package_entry)
@app.route('/thankyou/<string:package_slug>')
def thankyou(package_slug):
    package_entry = package.query.filter_by(slug=package_slug).first_or_404()
    return render_template('thankyou.html', package=package_entry)



if __name__ == '__main__':
    # MUST CREATE THE DATABASE TABLES BEFORE FIRST RUN
    with app.app_context():
        db.create_all(bind_key='__all__')

    # adding packeges in the database
        if not package.query.first():
            p1 = package(
                slug = 'Tarapith',
                package_name = 'Tarapith temple',
                description = 'A spiritual journey to the sacred Tarapith temple, nestled in the heart of West Bengal. This package offers a blend of devotion, culture, and natural beauty, providing an unforgettable experience for pilgrims and travelers alike.',
                price = 2999.99,
                image_frame = 'tarapith.jpg'
            )
            p2 = package(
                slug = 'Dumaka',
                package_name = 'Hill Site',
                description = 'A serene escape to the picturesque hill station of Dumka, known for its lush landscapes and tranquil ambiance. This package includes guided tours, comfortable accommodations, and opportunities to explore local culture and cuisine.',
                price = 2999.99,
                image_frame = 'dumka.jpg'
            )
            
            db.session.add_all([p1,p2])
            db.session.commit()
        pkg = package.query.filter_by(slug="Tarapith").first()

        if not pkg.images:
            # 2. Create image records
            images = [
                image(image_path="tarapith/tarapith.jpg", image_id=pkg.id),
                image(image_path="tarapith/tarapith2.jpeg", image_id=pkg.id),
                image(image_path="tarapith/tarapith3.jpg", image_id=pkg.id),
                image(image_path="tarapith/tarapith4.jpg", image_id=pkg.id),
                image(image_path="tarapith/tarapith5.webp", image_id=pkg.id),
                image(image_path="tarapith/tarapith5.webp", image_id=pkg.id),

            ]

            # 3. Save to database
            db.session.add_all(images)
            db.session.commit()


    app.run(debug=True)

    





# @app.route('/mileage', methods=['GET','POST'])
# def mileage():
#     # initialize these so they're always defined when rendering the template
#     fule_needed_result = None
#     total_cost = None
#     error_msg = None
#     if request.method == 'POST':
#         try:
#             distance = float(request.form['Distance'])
#             mileage = float(request.form['mileage'])
#             price = float(request.form['price'])

#             if distance < 0 or mileage <= 0 or price < 0:
#                 error_msg = "Please enter Valid Positive Numbers"
#             else:
#                 fule_needed_result = distance / mileage
#                 total_cost = fule_needed_result * price
#                 error_msg = None
#         except ValueError:
#             error_msg = "Invalid input. Please enter numeric values."
#         except Exception as e:
#             error_msg = f" An error occured: {e}"
#     return render_template('mileage.html', 
#                            fule_needed_value=fule_needed_result,
#                             total_cost=total_cost,
#                             error=error_msg)