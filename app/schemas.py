from typing import List, Optional
from pydantic import BaseModel, EmailStr


# User Schemas
class UserBase(BaseModel):
    name: str
    email: EmailStr

class UserCreate(UserBase):
    password: str

class User(UserBase):
    id: int

    class Config:
        orm_mode = True

# Product Schemas
class ProductBase(BaseModel):
    
    name: str
    description: Optional[str] = None
    price: float
    stock: Optional[int] = 0
    category_id: Optional[str] = None

class ProductCreate(ProductBase):
    pass

class Product(ProductBase):
    id: int

    class Config:
        orm_mode = True

# CartItem Schemas
class CartItemBase(BaseModel):
    product_id: int
    quantity: int

class CartItemCreate(CartItemBase):
    cart_id: int

class CartItem(CartItemBase):
    id: int

    class Config:
        orm_mode = True

# Cart Schemas
class CartBase(BaseModel):
    user_id: int

class CartCreate(CartBase):
    pass

class Cart(CartBase):
    id: int
    items: List[CartItem] = []

    class Config:
        orm_mode = True

# OrderItem Schemas
class OrderItemBase(BaseModel):
    product_id: int
    quantity: int
    price: float

class OrderItemCreate(OrderItemBase):
    order_id: int

class OrderItem(OrderItemBase):
    id: int

    class Config:
        orm_mode = True

# Order Schemas
class OrderBase(BaseModel):
    user_id: int
    total_amount: float
    status: Optional[str] = "pending"

class OrderCreate(OrderBase):
    pass

class Order(OrderBase):
    id: int
    items: List[OrderItem] = []

    class Config:
        orm_mode = True
