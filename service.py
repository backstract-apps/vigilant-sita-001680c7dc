from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return None
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            return None


async def get_vendor_transactions(db: Session):

    query = db.query(models.VendorTransactions)

    vendor_transactions_all = query.all()
    vendor_transactions_all = (
        [new_data.to_dict() for new_data in vendor_transactions_all]
        if vendor_transactions_all
        else vendor_transactions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vendor_transactions_all": vendor_transactions_all},
    }
    return res


async def get_vendors(db: Session):

    query = db.query(models.Vendors)

    vendors_all = query.all()
    vendors_all = (
        [new_data.to_dict() for new_data in vendors_all] if vendors_all else vendors_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vendors_all": vendors_all},
    }
    return res


async def get_customer_transactions(db: Session):

    query = db.query(models.CustomerTransactions)

    customer_transactions_all = query.all()
    customer_transactions_all = (
        [new_data.to_dict() for new_data in customer_transactions_all]
        if customer_transactions_all
        else customer_transactions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customer_transactions_all": customer_transactions_all},
    }
    return res


async def get_customers(db: Session):

    query = db.query(models.Customers)

    customers_all = query.all()
    customers_all = (
        [new_data.to_dict() for new_data in customers_all]
        if customers_all
        else customers_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customers_all": customers_all},
    }
    return res


async def get_vendor_transactions_id(db: Session, id: int):

    query = db.query(models.VendorTransactions)
    query = query.filter(and_(models.VendorTransactions.id == id))

    vendor_transactions_one = query.first()

    vendor_transactions_one = (
        (
            vendor_transactions_one.to_dict()
            if hasattr(vendor_transactions_one, "to_dict")
            else vars(vendor_transactions_one)
        )
        if vendor_transactions_one
        else vendor_transactions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vendor_transactions_one": vendor_transactions_one},
    }
    return res


async def get_vendors_id(db: Session, id: int):

    query = db.query(models.Vendors)
    query = query.filter(and_(models.Vendors.id == id))

    vendors_one = query.first()

    vendors_one = (
        (
            vendors_one.to_dict()
            if hasattr(vendors_one, "to_dict")
            else vars(vendors_one)
        )
        if vendors_one
        else vendors_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vendors_one": vendors_one},
    }
    return res


async def get_customer_transactions_id(db: Session, id: int):

    query = db.query(models.CustomerTransactions)
    query = query.filter(and_(models.CustomerTransactions.id == id))

    customer_transactions_one = query.first()

    customer_transactions_one = (
        (
            customer_transactions_one.to_dict()
            if hasattr(customer_transactions_one, "to_dict")
            else vars(customer_transactions_one)
        )
        if customer_transactions_one
        else customer_transactions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customer_transactions_one": customer_transactions_one},
    }
    return res


async def get_customers_id(db: Session, id: int):

    query = db.query(models.Customers)
    query = query.filter(and_(models.Customers.id == id))

    customers_one = query.first()

    customers_one = (
        (
            customers_one.to_dict()
            if hasattr(customers_one, "to_dict")
            else vars(customers_one)
        )
        if customers_one
        else customers_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customers_one": customers_one},
    }
    return res


async def post_vendors(db: Session, raw_data: schemas.PostVendors):
    name: str = raw_data.name
    phone: str = raw_data.phone
    address: str = raw_data.address
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "name": name,
        "phone": phone,
        "address": address,
        "created_at": created_at,
        "updated_at": updated_at,
    }
    new_vendors = models.Vendors(**record_to_be_added)
    db.add(new_vendors)
    db.commit()
    db.refresh(new_vendors)
    vendors_inserted_record = new_vendors.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vendors_inserted_record": vendors_inserted_record},
    }
    return res


async def post_customer_transactions(
    db: Session, raw_data: schemas.PostCustomerTransactions
):
    customer_id: int = raw_data.customer_id
    type: str = raw_data.type
    date: str = raw_data.date
    payment_mode: str = raw_data.payment_mode
    amount: float = raw_data.amount
    description: str = raw_data.description
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "date": date,
        "type": type,
        "amount": amount,
        "created_at": created_at,
        "updated_at": updated_at,
        "customer_id": customer_id,
        "description": description,
        "payment_mode": payment_mode,
    }
    new_customer_transactions = models.CustomerTransactions(**record_to_be_added)
    db.add(new_customer_transactions)
    db.commit()
    db.refresh(new_customer_transactions)
    customer_transactions_inserted_record = new_customer_transactions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "customer_transactions_inserted_record": customer_transactions_inserted_record
        },
    }
    return res


async def post_vendor_transactions(
    db: Session, raw_data: schemas.PostVendorTransactions
):
    vendor_id: int = raw_data.vendor_id
    type: str = raw_data.type
    date: str = raw_data.date
    payment_mode: str = raw_data.payment_mode
    amount: float = raw_data.amount
    description: str = raw_data.description
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "date": date,
        "type": type,
        "amount": amount,
        "vendor_id": vendor_id,
        "created_at": created_at,
        "updated_at": updated_at,
        "description": description,
        "payment_mode": payment_mode,
    }
    new_vendor_transactions = models.VendorTransactions(**record_to_be_added)
    db.add(new_vendor_transactions)
    db.commit()
    db.refresh(new_vendor_transactions)
    vendor_transactions_inserted_record = new_vendor_transactions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "vendor_transactions_inserted_record": vendor_transactions_inserted_record
        },
    }
    return res


async def post_customers(db: Session, raw_data: schemas.PostCustomers):
    name: str = raw_data.name
    phone: str = raw_data.phone
    address: str = raw_data.address
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "name": name,
        "phone": phone,
        "address": address,
        "created_at": created_at,
        "updated_at": updated_at,
    }
    new_customers = models.Customers(**record_to_be_added)
    db.add(new_customers)
    db.commit()
    db.refresh(new_customers)
    customers_inserted_record = new_customers.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customers_inserted_record": customers_inserted_record},
    }
    return res


async def put_customer_transactions_id(
    db: Session, raw_data: schemas.PutCustomerTransactionsId
):
    id: int = raw_data.id
    customer_id: int = raw_data.customer_id
    type: str = raw_data.type
    date: str = raw_data.date
    payment_mode: str = raw_data.payment_mode
    amount: float = raw_data.amount
    description: str = raw_data.description
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.CustomerTransactions)
    query = query.filter(and_(models.CustomerTransactions.id == id))
    customer_transactions_edited_record = query.first()

    if customer_transactions_edited_record:
        for key, value in {
            "id": id,
            "date": date,
            "type": type,
            "amount": amount,
            "created_at": created_at,
            "updated_at": updated_at,
            "customer_id": customer_id,
            "description": description,
            "payment_mode": payment_mode,
        }.items():
            setattr(customer_transactions_edited_record, key, value)

        db.commit()
        db.refresh(customer_transactions_edited_record)

        customer_transactions_edited_record = (
            customer_transactions_edited_record.to_dict()
            if hasattr(customer_transactions_edited_record, "to_dict")
            else vars(customer_transactions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "customer_transactions_edited_record": customer_transactions_edited_record
        },
    }
    return res


async def put_vendors_id(db: Session, raw_data: schemas.PutVendorsId):
    id: int = raw_data.id
    name: str = raw_data.name
    phone: str = raw_data.phone
    address: str = raw_data.address
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Vendors)
    query = query.filter(and_(models.Vendors.id == id))
    vendors_edited_record = query.first()

    if vendors_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "phone": phone,
            "address": address,
            "created_at": created_at,
            "updated_at": updated_at,
        }.items():
            setattr(vendors_edited_record, key, value)

        db.commit()
        db.refresh(vendors_edited_record)

        vendors_edited_record = (
            vendors_edited_record.to_dict()
            if hasattr(vendors_edited_record, "to_dict")
            else vars(vendors_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vendors_edited_record": vendors_edited_record},
    }
    return res


async def put_customers_id(db: Session, raw_data: schemas.PutCustomersId):
    id: int = raw_data.id
    name: str = raw_data.name
    phone: str = raw_data.phone
    address: str = raw_data.address
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Customers)
    query = query.filter(and_(models.Customers.id == id))
    customers_edited_record = query.first()

    if customers_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "phone": phone,
            "address": address,
            "created_at": created_at,
            "updated_at": updated_at,
        }.items():
            setattr(customers_edited_record, key, value)

        db.commit()
        db.refresh(customers_edited_record)

        customers_edited_record = (
            customers_edited_record.to_dict()
            if hasattr(customers_edited_record, "to_dict")
            else vars(customers_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customers_edited_record": customers_edited_record},
    }
    return res


async def put_vendor_transactions_id(
    db: Session, raw_data: schemas.PutVendorTransactionsId
):
    id: int = raw_data.id
    vendor_id: int = raw_data.vendor_id
    type: str = raw_data.type
    date: str = raw_data.date
    payment_mode: str = raw_data.payment_mode
    amount: float = raw_data.amount
    description: str = raw_data.description
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.VendorTransactions)
    query = query.filter(and_(models.VendorTransactions.id == id))
    vendor_transactions_edited_record = query.first()

    if vendor_transactions_edited_record:
        for key, value in {
            "id": id,
            "date": date,
            "type": type,
            "amount": amount,
            "vendor_id": vendor_id,
            "created_at": created_at,
            "updated_at": updated_at,
            "description": description,
            "payment_mode": payment_mode,
        }.items():
            setattr(vendor_transactions_edited_record, key, value)

        db.commit()
        db.refresh(vendor_transactions_edited_record)

        vendor_transactions_edited_record = (
            vendor_transactions_edited_record.to_dict()
            if hasattr(vendor_transactions_edited_record, "to_dict")
            else vars(vendor_transactions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "vendor_transactions_edited_record": vendor_transactions_edited_record
        },
    }
    return res


async def delete_customer_transactions_id(db: Session, id: int):

    query = db.query(models.CustomerTransactions)
    query = query.filter(and_(models.CustomerTransactions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        customer_transactions_deleted = record_to_delete.to_dict()
    else:
        customer_transactions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customer_transactions_deleted": customer_transactions_deleted},
    }
    return res


async def delete_customers_id(db: Session, id: int):

    query = db.query(models.Customers)
    query = query.filter(and_(models.Customers.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        customers_deleted = record_to_delete.to_dict()
    else:
        customers_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customers_deleted": customers_deleted},
    }
    return res


async def delete_vendor_transactions_id(db: Session, id: int):

    query = db.query(models.VendorTransactions)
    query = query.filter(and_(models.VendorTransactions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        vendor_transactions_deleted = record_to_delete.to_dict()
    else:
        vendor_transactions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vendor_transactions_deleted": vendor_transactions_deleted},
    }
    return res


async def delete_vendors_id(db: Session, id: int):

    query = db.query(models.Vendors)
    query = query.filter(and_(models.Vendors.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        vendors_deleted = record_to_delete.to_dict()
    else:
        vendors_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vendors_deleted": vendors_deleted},
    }
    return res
