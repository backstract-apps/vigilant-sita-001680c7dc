from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Customers(BaseModel):
    name: Optional[str]=None
    phone: Optional[str]=None
    address: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadCustomers(BaseModel):
    name: Optional[str]=None
    phone: Optional[str]=None
    address: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Vendors(BaseModel):
    name: Optional[str]=None
    phone: Optional[str]=None
    address: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadVendors(BaseModel):
    name: Optional[str]=None
    phone: Optional[str]=None
    address: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class CustomerTransactions(BaseModel):
    customer_id: Optional[int]=None
    type: Optional[str]=None
    date: Optional[Any]=None
    payment_mode: Optional[str]=None
    amount: Optional[float]=None
    description: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadCustomerTransactions(BaseModel):
    customer_id: Optional[int]=None
    type: Optional[str]=None
    date: Optional[Any]=None
    payment_mode: Optional[str]=None
    amount: Optional[float]=None
    description: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class VendorTransactions(BaseModel):
    vendor_id: Optional[int]=None
    type: Optional[str]=None
    date: Optional[Any]=None
    payment_mode: Optional[str]=None
    amount: Optional[float]=None
    description: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadVendorTransactions(BaseModel):
    vendor_id: Optional[int]=None
    type: Optional[str]=None
    date: Optional[Any]=None
    payment_mode: Optional[str]=None
    amount: Optional[float]=None
    description: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostVendors(BaseModel):
    name: Optional[str]=None
    phone: Optional[str]=None
    address: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostCustomerTransactions(BaseModel):
    customer_id: Optional[int]=None
    type: Optional[str]=None
    date: Optional[str]=None
    payment_mode: Optional[str]=None
    amount: Optional[Any]=None
    description: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostVendorTransactions(BaseModel):
    vendor_id: Optional[int]=None
    type: Optional[str]=None
    date: Optional[str]=None
    payment_mode: Optional[str]=None
    amount: Optional[Any]=None
    description: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostCustomers(BaseModel):
    name: Optional[str]=None
    phone: Optional[str]=None
    address: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutCustomerTransactionsId(BaseModel):
    id: Optional[int]=None
    customer_id: Optional[int]=None
    type: Optional[str]=None
    date: Optional[str]=None
    payment_mode: Optional[str]=None
    amount: Optional[Any]=None
    description: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutVendorsId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    phone: Optional[str]=None
    address: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutCustomersId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    phone: Optional[str]=None
    address: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutVendorTransactionsId(BaseModel):
    id: Optional[int]=None
    vendor_id: Optional[int]=None
    type: Optional[str]=None
    date: Optional[str]=None
    payment_mode: Optional[str]=None
    amount: Optional[Any]=None
    description: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True

