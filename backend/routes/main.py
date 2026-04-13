from flask import Blueprint, render_template
from models import Place, Accommodation, Experience, Product

main_bp = Blueprint('main', __name__)


@main_bp.route('/')
def index():
    places = Place.query.order_by(Place.rating.desc()).limit(6).all()
    stays  = Accommodation.query.filter_by(is_verified=True).limit(4).all()
    return render_template('index.html', places=places, stays=stays)


@main_bp.route('/explore')
def explore():
    category = None  # can add request.args.get('category') for filtering
    places = Place.query.order_by(Place.rating.desc()).all()
    return render_template('explore.html', places=places)


@main_bp.route('/stay')
def stay():
    acc_type = None
    stays = Accommodation.query.filter_by(is_verified=True).all()
    return render_template('stay.html', stays=stays)


@main_bp.route('/experiences')
def experiences():
    exps = Experience.query.all()
    return render_template('experiences.html', experiences=exps)


@main_bp.route('/marketplace')
def marketplace():
    products = Product.query.all()
    return render_template('marketplace.html', products=products)


@main_bp.route('/about')
def about():
    return render_template('about.html')


@main_bp.route('/contact')
def contact():
    return render_template('contact.html')
