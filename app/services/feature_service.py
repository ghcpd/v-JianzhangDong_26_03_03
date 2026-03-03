from typing import List
from app.models.feature_models import Feature
from app.clients import external_client


class FeatureService:

    def __init__(self, limit: int):
        self.limit = limit

    async def list_features(self) -> List[Feature]:
        # call external client dynamically so tests can monkeypatch it
        await external_client.check_external()

        return [
            Feature(id=i, name=f"feature-{i}", enabled=True)
            for i in range(self.limit)
        ]