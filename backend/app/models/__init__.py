"""Import every model so they register on Base.metadata (needed by Alembic)."""
from app.models.activity_log import AdminActivityLog  # noqa: F401
from app.models.admin import Admin  # noqa: F401
from app.models.article import Article  # noqa: F401
from app.models.batch import Batch  # noqa: F401
from app.models.course import Course  # noqa: F401
from app.models.donation import Donation  # noqa: F401
from app.models.donation_scheme import DonationScheme  # noqa: F401
from app.models.gallery import GalleryAlbum, GalleryItem  # noqa: F401
from app.models.guru_profile import GuruProfile  # noqa: F401
from app.models.media import MediaAsset  # noqa: F401
from app.models.payment import Payment  # noqa: F401
from app.models.payment_webhook import PaymentWebhookEvent  # noqa: F401
from app.models.registration import CourseRegistration  # noqa: F401
from app.models.role import Permission, Role, admin_roles, role_permissions  # noqa: F401
from app.models.story import Story  # noqa: F401
