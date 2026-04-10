import os  

basedir = os.path.abspath(os.path.dirname(__file__))

class Config:
    # Set the URI for the SQLite database; it will be stored in 'data.db' in the basedir directory
    SQLALCHEMY_DATABASE_URI = 'sqlite:///' + os.path.join(basedir, 'data.db')
    
    # Disable modification tracking to save memory (not necessary for most cases)
    SQLALCHEMY_TRACK_MODIFICATIONS = False