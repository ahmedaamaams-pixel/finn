import firebase_admin
from firebase_admin import credentials, firestore

def initialize_firebase():
    """
    Initializes the Firebase Admin SDK.
    Currently uses application default credentials or checks if already initialized.
    A service account key will be required for full production access.
    """
    if not firebase_admin._apps:
        try:
            # We initialize without credentials and it will try to find standard GOOGLE_APPLICATION_CREDENTIALS
            # Alternatively, the user can supply a serviceAccountKey.json later.
            firebase_admin.initialize_app()
            print("Firebase Admin SDK initialized successfully.")
        except Exception as e:
            print(f"Warning: Firebase Admin SDK failed to initialize: {e}")
            print("Please set GOOGLE_APPLICATION_CREDENTIALS or provide a service account key.")

# Initialize when this module is imported
initialize_firebase()

def get_db():
    try:
        return firestore.client()
    except Exception as e:
        print(f"Firestore Client Error: {e}")
        return None
