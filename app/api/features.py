from fastapi import APIRouter, Depends
from app.core.dependencies import get_feature_service
from app.services.feature_service import FeatureService
from app.models.feature_models import FeatureListResponse

router = APIRouter()


@router.get("/features", response_model=FeatureListResponse)
async def list_features(
    service: FeatureService = Depends(get_feature_service)
):
    items = await service.list_features()
    return FeatureListResponse(items=items)