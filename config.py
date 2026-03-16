# import os

# class Config:

#     SQLALCHEMY_DATABASE_URI = os.getenv(
#         "DATABASE_URL",
#         "postgresql://postgres:123456@localhost:5433/test_db"
#     )
#     SQLALCHEMY_TRACK_MODIFICATIONS = False
    


import os
class Config:
    SQLALCHEMY_DATABASE_URI = "postgresql://tuyendb:kOM6VPsPFlthKYCG0hCxcX9tHuQOHhAW@dpg-d6rq4hsr85hc73eikokg-a/tuyet_db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False