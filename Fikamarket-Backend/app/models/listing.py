from sqlalchemy import Column, Integer, Float, String, ForeignKey
from database import Base, engine

class ProduceListingModel(Base):
    __tablename__ = "produce_listing"

    listing_id = Column(Integer, primary_key=True, index=True)
    farmer_id = Column(Integer, ForeignKey("farmer.farmer_id", ondelete="CASCADE"), nullable=False)
    collection_point_id = Column(Integer, ForeignKey("collection_point.collection_point_id", ondelete="CASCADE"), nullable=False)
    produce_name = Column(String, nullable=False)
    quantity = Column(Float, nullable=False)
    unit_of_measurement = Column(String, nullable=False)
    unit_price = Column(Float, nullable=False)
    date_listed = Column(String, nullable=False)
    status = Column(String, nullable=False)

class OrdersModel(Base):
    __tablename__ = "orders"

    order_id = Column(Integer, primary_key=True, index=True)
    buyer_id = Column(Integer, ForeignKey("buyer.buyer_id", ondelete="CASCADE"), nullable=False)
    collection_point_id = Column(Integer, ForeignKey("collection_point.collection_point_id", ondelete="CASCADE"), nullable=False)
    listing_id = Column(Integer, ForeignKey("produce_listing.listing_id", ondelete="CASCADE"), nullable=False)
    total_amount = Column(Float, nullable=False)
    order_status = Column(String, nullable=False)
    order_at = Column(String, nullable=False)
    date_of_collection = Column(String, nullable=False)

class PaymentModel(Base):
    __tablename__ = "payment"

    payment_id = Column(Integer, primary_key=True, index=True)
    order_id = Column(Integer, ForeignKey("orders.order_id", ondelete="CASCADE"), unique=True, nullable=False)
    amount_paid = Column(Float, nullable=False)
    payment_method = Column(String, nullable=False)
    payment_status = Column(String, nullable=False)
    transaction_reference = Column(String, unique=True, nullable=False)
    payment_date = Column(String, nullable=False)

class NotificationModel(Base):
    __tablename__ = "notification"

    notification_id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, nullable=False)
    order_id = Column(Integer, ForeignKey("orders.order_id", ondelete="SET NULL"), nullable=True)
    trigger_event = Column(String, nullable=False)
    message = Column(String, nullable=False)
    date_sent = Column(String, nullable=False)
    status = Column(String, nullable=False)

def create_table():
    Base.metadata.create_all(bind=engine, tables=[
        ProduceListingModel.__table__, OrdersModel.__table__, 
        PaymentModel.__table__, NotificationModel.__table__
    ])
