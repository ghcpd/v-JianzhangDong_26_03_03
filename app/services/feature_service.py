from typing import List
from app.models.feature_models import Feature
from app.clients.external_client import check_external


class FeatureService:

    def __init__(self, limit: int):
        self.limit = limit

    async def list_features(self) -> List[Feature]:
        await check_external()

        return [
            Feature(id=i, name=f"feature-{i}", enabled=True)
            for i in range(self.limit)
        ]