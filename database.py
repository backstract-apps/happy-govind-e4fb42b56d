

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-715f7c90ecfd4e199ac7d69b9427758f-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzM4MzI4MjksInAiOnsicm9hIjp7Im5zIjpbIjAxOWQwMGFjLWUwMDEtN2MzOC05MzgwLTkzNmJhZDJhMWVjZiJdfSwicnciOnsibnMiOlsiMDE5ZDAwYWMtZTAwMS03YzM4LTkzODAtOTM2YmFkMmExZWNmIl19fSwicmlkIjoiNWZlOTg4ZmMtNzE1ZS00NzU3LTg1ZWMtYTM2N2VkNTAxMmY1In0.0D9D3U-9ApqkG82tZTGG-S9xSIqn48sZTjtd--IILdaGo4T24pkcPv8P12ELb3im3OZ3XW8X9-W0RJEFvLFrCA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

