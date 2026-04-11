from datetime import datetime

from pydantic import BaseModel, ConfigDict


class FavoriteOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    user_id: int
    tour_id: int
    created_at: datetime
