from sqlalchemy import Column, Integer,String,Float,ForeignKey, Table
from sqlalchemy.orm import DeclarativeBase, relationship

class Base(DeclarativeBase):
    pass

package_truck = Table(
    "package_truck",Base.metadata, 
    Column("package_id",Integer,ForeignKey("packages.id"), primary_key=True), 
    Column("truck_id",Integer, ForeignKey("trucks.id"),primary_key=True))


class Warehouse(Base): 
    __tablename__ = "warehouse"
    id = Column(Integer,primary_key=True,autoincrement=True)
    warehouse_name = Column(String(255),nullable=False)
    location = Column(String(255), nullable=False)
    package = relationship("Package",back_populates="warehouses")


class Package(Base):
    __tablename__ = "packages"
    id = Column(Integer,primary_key=True,autoincrement=True)
    package_code = Column(String(255),nullable=False,unique=True)
    weight = Column(Float,nullable=False)
    warehouse_id = Column(Integer,ForeignKey("warehouse.id"),nullable=False)
    warehouses = relationship("Warehouse", back_populates="package")
    waybill = relationship("Waybill", back_populates="package")
    trucks = relationship("Truck",back_populates="packages", secondary=package_truck)



class Waybill(Base):
    __tablename__ = "waybills"
    id = Column(Integer,primary_key=True, autoincrement=True)
    tracking_number = Column(String(255),nullable=False,unique=True)
    shipping_status = Column(String(255),nullable=False)
    package_id = Column(Integer,ForeignKey("packages.id"),nullable=False,unique=True)
    package = relationship("Package",back_populates="waybill", uselist=False)


class Truck(Base):
    __tablename__ = "trucks"
    id = Column(Integer,primary_key=True, autoincrement=True)
    license_plate = Column(String(255),nullable=False,unique=True)
    packages = relationship("Package",back_populates="trucks", secondary=package_truck)


