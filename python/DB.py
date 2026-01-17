from sqlalchemy import create_engine
DB_CONGIG={
    "username":"root",
    "password":"Mani%408248",
    "host":"localhost",
    "port":3306,
    "database":"etl_project"
}

engine = create_engine(
    f"mysql+mysqlconnector://{DB_CONGIG['username']}:{DB_CONGIG['password']}@{DB_CONGIG['host']}:{DB_CONGIG['port']}/{DB_CONGIG['database']}"
)
