

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-e86b3ea94c5c41ecaaa5e3751cc82b6a-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzYyNDgxMzIsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ5MGEzLTc2MDEtNzkwOC04Yjg3LTFhN2I1ZDg3MzBjOCJdfSwicnciOnsibnMiOlsiMDE5ZDkwYTMtNzYwMS03OTA4LThiODctMWE3YjVkODczMGM4Il19fSwicmlkIjoiNmUyZWI0YTktYTE0Yy00NmRiLTg3ZjgtOWRlYTQwZjdiOTY5In0.s7cE2GFur95WV3wl0eQlju48XDP_oKCnDe-wQ8xmlJH8xjGhl2-g-NQU_3sWb1PzrGtAhmQo-7vBywirBXEcDQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

