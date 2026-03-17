from .auth import auth_bp
from .admin_controllers.admin import admin_bp
from .admin_controllers.AdminLots import admin_bp_lots
from .admin_controllers.view_user import admin_bp_viewUser
from .admin_controllers.admin_dashboard import admin_bp_Dashboard
from .admin_controllers.view_all_bookings import admin_bp_bookings
from .admin_controllers.get_slot_detail import admin_bp_viewslot

from .user_controllers.user import user_bp
from .user_controllers.bookLot import user_bp_bookLot
from .user_controllers.download_export import user_bp_download
from .user_controllers.userDashboard import user_bp_dashboard





def register_blueprints(app):
    app.register_blueprint(auth_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(admin_bp_lots)
    app.register_blueprint(admin_bp_viewUser)
    app.register_blueprint(admin_bp_Dashboard)
    app.register_blueprint(admin_bp_bookings)
    app.register_blueprint(admin_bp_viewslot)
    
    app.register_blueprint(user_bp)
    app.register_blueprint(user_bp_bookLot)
    app.register_blueprint(user_bp_download)
    app.register_blueprint(user_bp_dashboard)
