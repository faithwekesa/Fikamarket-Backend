from database import get_db_session
from app.models.listing import PaymentModel
from datetime import datetime

def add_payment(data):
    with get_db_session() as session:
        db_obj = PaymentModel(
            order_id=data.order_id,
            amount_paid=data.amount_paid,
            payment_method=data.payment_method,
            payment_status=data.payment_status,
            transaction_reference=data.transaction_reference,
            payment_date=str(datetime.now())
        )
        session.add(db_obj)
        session.flush()
        return db_obj.payment_id

def get_payments():
    with get_db_session() as session:
        rows = session.query(PaymentModel).all()
        return [row.__dict__ for row in rows]

def get_payment_by_id(payment_id):
    with get_db_session() as session:
        row = session.query(PaymentModel).filter(PaymentModel.payment_id == payment_id).first()
        return row.__dict__ if row else None

def remove_payment(payment_id):
    with get_db_session() as session:
        session.query(PaymentModel).filter(PaymentModel.payment_id == payment_id).delete()
