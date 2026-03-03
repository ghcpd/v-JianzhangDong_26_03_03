import asyncio
from app.services.feature_service import FeatureService


def test_feature_limit():
    service = FeatureService(limit=3)
    features = asyncio.run(service.list_features())
    assert len(features) == 3