from firebase_admin import firestore
# Import FieldFilter here so you can use it across your endpoints easily
from google.cloud.firestore_v1.base_query import FieldFilter 
from app.db.firebase import firebase_sdk

db = firestore.client()