# import os

# class Config:

#     SQLALCHEMY_DATABASE_URI = os.getenv(
#         "DATABASE_URL",
#         "postgresql://postgres:123456@localhost:5433/test_db"
#     )
#     SQLALCHEMY_TRACK_MODIFICATIONS = False
    


import os
class Config:
    SQLALCHEMY_DATABASE_URI = "postgresql://test1:EG2KzOs6gBlYMseE1YiKyzheNdB2EX3H@dpg-d6pctn24d50c73a881ug-a/test_db_2krm"
    SQLALCHEMY_TRACK_MODIFICATIONS = False