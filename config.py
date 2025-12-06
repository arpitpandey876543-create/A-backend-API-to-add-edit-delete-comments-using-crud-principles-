class Config:
    SQLALCHEMY_DATABASE_URI = "sqlite:///main.db"
    SQLACHEMY_BINDS = {
        "comments":
 "sqlite:///comments.db",
        "tasks": "sqlite:///tasks.db"
        
    }
    SQLACHEMY_TRACK_MODIFICATIONS = False
