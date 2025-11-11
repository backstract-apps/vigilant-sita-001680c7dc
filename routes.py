from fastapi import APIRouter, Request, Depends, HTTPException, UploadFile,Query, Form
from sqlalchemy.orm import Session
from typing import List,Annotated
import service, models, schemas
from fastapi import Query
from database import SessionLocal, engine
models.Base.metadata.create_all(bind=engine)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get('/vendor_transactions/')
async def get_vendor_transactions(db: Session = Depends(get_db)):
    try:
        return await service.get_vendor_transactions(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/vendors/')
async def get_vendors(db: Session = Depends(get_db)):
    try:
        return await service.get_vendors(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/customer_transactions/')
async def get_customer_transactions(db: Session = Depends(get_db)):
    try:
        return await service.get_customer_transactions(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/customers/')
async def get_customers(db: Session = Depends(get_db)):
    try:
        return await service.get_customers(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/vendor_transactions/id/')
async def get_vendor_transactions_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_vendor_transactions_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/vendors/id/')
async def get_vendors_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_vendors_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/customer_transactions/id/')
async def get_customer_transactions_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_customer_transactions_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/customers/id/')
async def get_customers_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_customers_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/vendors/')
async def post_vendors(raw_data: schemas.PostVendors, db: Session = Depends(get_db)):
    try:
        return await service.post_vendors(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/customer_transactions/')
async def post_customer_transactions(raw_data: schemas.PostCustomerTransactions, db: Session = Depends(get_db)):
    try:
        return await service.post_customer_transactions(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/vendor_transactions/')
async def post_vendor_transactions(raw_data: schemas.PostVendorTransactions, db: Session = Depends(get_db)):
    try:
        return await service.post_vendor_transactions(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/customers/')
async def post_customers(raw_data: schemas.PostCustomers, db: Session = Depends(get_db)):
    try:
        return await service.post_customers(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/customer_transactions/id/')
async def put_customer_transactions_id(raw_data: schemas.PutCustomerTransactionsId, db: Session = Depends(get_db)):
    try:
        return await service.put_customer_transactions_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/vendors/id/')
async def put_vendors_id(raw_data: schemas.PutVendorsId, db: Session = Depends(get_db)):
    try:
        return await service.put_vendors_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/customers/id/')
async def put_customers_id(raw_data: schemas.PutCustomersId, db: Session = Depends(get_db)):
    try:
        return await service.put_customers_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/vendor_transactions/id/')
async def put_vendor_transactions_id(raw_data: schemas.PutVendorTransactionsId, db: Session = Depends(get_db)):
    try:
        return await service.put_vendor_transactions_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/customer_transactions/id/')
async def delete_customer_transactions_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_customer_transactions_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/customers/id/')
async def delete_customers_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_customers_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/vendor_transactions/id/')
async def delete_vendor_transactions_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_vendor_transactions_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/vendors/id/')
async def delete_vendors_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_vendors_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

