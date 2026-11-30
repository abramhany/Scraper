from pydantic import BaseModel, Field

class Book_data(BaseModel):
    title : str = Field(min_length=3)
    product_url : str | None
    price_gbp : float| None
    availability_text : str| None
    rating_text : str| None
    description : str| None
    source_page : str| None
    fetched_at : str| None

