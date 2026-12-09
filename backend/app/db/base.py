from sqlalchemy.orm import DeclarativeBase, sessionmaker
from sqlalchemy import MetaData, create_engine

NAMING_CONVENTION = {
    "ix":"ix_%(column_0_label)s",                  # index
    "uq":"uq_%(table_name)s_%(column_0_name)s",    # unique constraint
    "ck":"ck_%(table_name)s_%(column_0_name)s",    # check constraint
    "fk":"fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s", # foreign key constraint
    "pk":"pk_%(table_name)s" # primary key constraint
}

class Base(DeclarativeBase):
    metadata = MetaData(naming_convention=NAMING_CONVENTION)