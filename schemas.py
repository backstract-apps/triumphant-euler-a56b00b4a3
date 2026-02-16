from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None


class ReadUsers(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None
    class Config:
        from_attributes = True


class Categories(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None


class ReadCategories(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    class Config:
        from_attributes = True


class Expenses(BaseModel):
    user_id: Optional[Union[int, float]]=None
    category_id: Optional[Union[int, float]]=None
    amount: Optional[float]=None


class ReadExpenses(BaseModel):
    user_id: Optional[Union[int, float]]=None
    category_id: Optional[Union[int, float]]=None
    amount: Optional[float]=None
    class Config:
        from_attributes = True


class MaysonRequestLogger(BaseModel):
    ts_utc: datetime.time
    method: Optional[str]=None
    path: Optional[str]=None
    status_code: Optional[Union[int, float]]=None
    duration_ms: Optional[float]=None
    client_ip: Optional[str]=None
    user_agent: Optional[str]=None
    content_length: Optional[Union[int, float]]=None
    query_params: Optional[str]=None
    style: Optional[str]=None
    message: Optional[str]=None


class ReadMaysonRequestLogger(BaseModel):
    ts_utc: datetime.time
    method: Optional[str]=None
    path: Optional[str]=None
    status_code: Optional[Union[int, float]]=None
    duration_ms: Optional[float]=None
    client_ip: Optional[str]=None
    user_agent: Optional[str]=None
    content_length: Optional[Union[int, float]]=None
    query_params: Optional[str]=None
    style: Optional[str]=None
    message: Optional[str]=None
    class Config:
        from_attributes = True




class PutExpensesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    category_id: Optional[Union[int, float]]=None
    amount: Optional[Any]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None

    class Config:
        from_attributes = True



class PostCategories(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None

    class Config:
        from_attributes = True



class PostExpenses(BaseModel):
    user_id: Optional[Union[int, float]]=None
    category_id: Optional[Union[int, float]]=None
    amount: Optional[Any]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    name: Optional[str]=None
    email: Optional[str]=None

    class Config:
        from_attributes = True



class PutCategoriesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetExpensesIdQueryParams(BaseModel):
    """Query parameter validation for get_expenses_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteExpensesIdQueryParams(BaseModel):
    """Query parameter validation for delete_expenses_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCategoriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_categories_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCategoriesIdQueryParams(BaseModel):
    """Query parameter validation for get_categories_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
