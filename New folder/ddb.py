import uuid
from sqlalchemy import (
    Column, String, Boolean, Integer, Text, ForeignKey, TIMESTAMP
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from database import Base


class Department(Base):
    __tablename__ = "departments"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(Text, nullable=False)

    users = relationship("User", back_populates="department")
    assets = relationship("Asset", back_populates="department")


class User(Base):
    __tablename__ = "users"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(Text, nullable=False)
    department_id = Column(UUID(as_uuid=True), ForeignKey("departments.id"))

    department = relationship("Department", back_populates="users")
    assets = relationship("Asset", back_populates="user")


class Asset(Base):
    __tablename__ = "assets"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(Text, nullable=False)
    asset_code = Column(Text)
    category = Column(Text)
    department_id = Column(UUID(as_uuid=True), ForeignKey("departments.id"))
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"))
    is_component = Column(Boolean, default=False)

    department = relationship("Department", back_populates="assets")
    user = relationship("User", back_populates="assets")

    parent_links = relationship("AssetLink", foreign_keys="[AssetLink.parent_asset_id]", back_populates="parent")
    component_links = relationship("AssetLink", foreign_keys="[AssetLink.component_asset_id]", back_populates="component")

    history = relationship("AssetHistory", back_populates="asset")


class AssetLink(Base):
    __tablename__ = "asset_links"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    parent_asset_id = Column(UUID(as_uuid=True), ForeignKey("assets.id"))
    component_asset_id = Column(UUID(as_uuid=True), ForeignKey("assets.id"))
    slot_name = Column(Text)

    parent = relationship("Asset", foreign_keys=[parent_asset_id], back_populates="parent_links")
    component = relationship("Asset", foreign_keys=[component_asset_id], back_populates="component_links")


class AssetHistory(Base):
    __tablename__ = "asset_history"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    asset_id = Column(UUID(as_uuid=True), ForeignKey("assets.id"))
    action = Column(Text)

    from_user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"))
    to_user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"))

    from_parent_id = Column(UUID(as_uuid=True), ForeignKey("assets.id"))
    to_parent_id = Column(UUID(as_uuid=True), ForeignKey("assets.id"))

    slot_name = Column(Text)

    timestamp = Column(TIMESTAMP)
    notes = Column(Text)

    asset = relationship("Asset", back_populates="history")
    from_user = relationship("User", foreign_keys=[from_user_id])
    to_user = relationship("User", foreign_keys=[to_user_id])
    from_parent = relationship("Asset", foreign_keys=[from_parent_id])
    to_parent = relationship("Asset", foreign_keys=[to_parent_id])


class AssetCounter(Base):
    __tablename__ = "asset_counters"

    id = Column(Integer, primary_key=True, autoincrement=True)
    category = Column(Text)
    department_id = Column(UUID(as_uuid=True), ForeignKey("departments.id"), nullable=True)
    last_number = Column(Integer)
    updated_at = Column(TIMESTAMP)

