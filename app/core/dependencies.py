from app.core.config import get_settings
from app.services.feature_service import FeatureService


def get_feature_service():
    settings = get_settings()
    return FeatureService(limit=settings.feature_limit)