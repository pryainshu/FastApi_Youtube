from pydantic import (
    BaseModel,
    Field,
    AnyUrl,
    field_validator,
    model_validator,
    computed_field,
    EmailStr,
)
from typing import Annotated, Literal, Optional, List
from uuid import UUID
from datetime import datetime

class Seller(BaseModel):
    idf: UUID
    name: Annotated[
        str,
        Field(
            min_length=5,
            max_length=50,
            title="Seller Name",
            description="Name of the Seller (5-50 chars)",
            examples=["Apple Store", "Xiaomi Store"]
        ),
    ]
    email:EmailStr
    website: AnyUrl


@field_validator("email", mode ="after")
@classmethod
def validate_seller_email_domain(cls, value:EmailStr):

    allowed_domains=[
        "mistore.in",
    "hpworld.in",
    "samsung.com/in",
    "lenovo.com/in",
    "asus.com/in",
    "dell.com/en-in",
    "acer.com/in",
    "oneplus.in",
    "realme.com/in",
    "oppo.com/in",
    "vivo.com/in",
    "sony.co.in",
    "lg.com/in",
    "croma.com",
    "reliancedigital.in",
    "flipkart.com",
    "amazon.in"
        ]
    
    domain =str(value).splt("@")[-1].lower()
    if domain not in allowed_domains:
        raise ValueError(f"Seller email domain not allowed ={domain}")
    return value


class dimensions(BaseModel):
    length :Annotated[float, Field(gt =0, strict=True, description="length cm")]
    width :Annotated[float, Field(gt =0, strict=True, description="widthc cm")]
    height :Annotated[float, Field(gt =0, strict=True, description="height cm")]

class Product(BaseModel):
    id: UUID
    sku: Annotated[
        str,
        Field(
            min_length=6, max_length=30, title="SKU", description="Stock Keeping Unit"
        ),
    ]
    name: Annotated[
        str,
        Field(
            min_length=3,
            max_length=80,
            title="Name",
            description="Readable product name (3-80)chrs",
            examples=["Xiaomi Model Pro", "Lenovo Model Max"],
        ),
    ]
    description: Annotated[
        str,
        Field(
            max_length=400,
            title="Description",
            description="Short Description about the product",
        ),
    ]
    category: Annotated[
        str,
        Field(
            min_length=5,
            max_length=50,
            description="Category like laptop/mobiles/accessories",
        ),
    ]
    brand: Annotated[
        str,
        Field(
            min_length=3,
            max_length=30,
            examples=["Xiaomi", "Apple"],
        ),
    ]
    price: Annotated[
        float,
        Field(
            gt=0,
            description="Base Price of the Product(INR)",
            strict=True,
        ),
    ]
    currency: Literal["INR"] = "INR"

    discount_percentage: Annotated[
        int, Field(ge=0, le=90, description="Discount in Percentage(0-90)")
    ]
    stock: Annotated[int, Field(ge=0, description="Stock of the product(<=0)")]
    is_active: Annotated[bool, Field(description="Is Product Active?")]
    rating: Annotated[float, Field(ge=0, le=5, description="Rating out of 5 ")]
    tags: Annotated[
        Optional[List[str]],
        Field(default=None, max_length=10, description="upto 10 tags"),
    ]
    img_urls: Annotated[List[AnyUrl], Field(max_length=1, description="Image Url")]

    dimensions :dimensions

    Seller : Seller

    created_at: datetime

    @field_validator('sku', mode="after")
    @classmethod
    def sku_validator(cls, value):
        if '-' not in value:
            raise ValueError(" Value must contain -")
        
        last =value.split("-")[-1]
        if not len(last)==3 and last.isdigit():
            raise ValueError("SKU must end with 3 digits  like (-324)")
        return value
        
    @model_validator(mode="after")
    @classmethod
    def inp_validator(cls, model:"Product"):
        if model.stock ==0 and model.is_active is True:
            raise ValueError("if model stock is zero , is_active cannot be True")
        
        if not model.price >100000 and model.discount_percentage<=0:
            raise ValueError("Product over 100000 should have a prominent discount")
        
        return model
        
    @computed_field
    @property
    def final_price(self) -> float:
        return round( self.price*(1-self.discount_percentage/100),2) 
    
    @computed_field
    @property
    def volume(self) -> float:
        return round( self.dimensions.height * self.dimensions.width * self.dimensions.length, 2) 
