from sqlalchemy import create_engine,text
from sys import exit
from os import system

engine = create_engine(
    "mysql+pymysql://yu:@localhost/user"
)

conn = None

try:
    # with engine.connect() as conn:
    conn = engine.connect()
    if conn:
        print("Connected!")

except Exception as e:
    print("Error:",e)
    exit()

finally:
    engine.dispose()

while True:
    system("clear")
    print("="*15)
    print("1. Add user")
    print("2. View user")
    print("3. Exit system")
    print("="*15)
    op = input("Choose one: ")

    match op:
        case "1":
            try:
                print()
                user_name = input("user_name: ")
                user_email = input("user_email: ")
                user_password = input("user_password: ")
                conn.execute(
                    text("""
                        INSERT INTO users(user_name,user_email,user_password)
                        VALUES (:user_name,:user_email,:user_password)
                    """),
                    {
                        "user_name": user_name,
                        "user_email": user_email,
                        "user_password": user_password
                    }
                )
                conn.commit()
                print("User added!\n")
            except Exception as e:
                print("Error:",e)
        
        case "2":
            result = conn.execute(
                text("""
                    SELECT * FROM users
                """)
            )
            users = result.fetchall()

            print()
            print(f"{"ID":<10}{"NAME":<15}{"EMAIL":<20}{"PASSWORD":>20}")
            print("="*65)
            for user in users:
                print(f"{user[0]:<10}{user[1]:<15}{user[2]:<20}{user[3]:>20}")
        
        case "3":
            exit()

    input("Press any key to continue...")


# ========== ceate table =============
# conn.execute(
#     text("""
#     create table if not exists users(
#         user_id int primary key auto_increment,
#         user_name varchar(100) not null,
#         user_email varchar(255) unique not null,
#         user_password varchar(100) not null
#     )
#     """)
# )
# conn.commit()
# print("Table create successfully!")

# ================ insert into =============
# user_name = input("user_name: ")
# user_email  = input("user_email: ")
# user_password = input("user_password: ")
# conn.execute(
#     text("""
#         INSERT INTO users(user_name,user_email,user_password)
#         VALUE (:user_name,:user_email,:user_password)
#     """),
#     {
#         "user_name": user_name,
#         "user_email": user_email,
#         "user_password": user_password
#     }
# )
# conn.commit()
# print("User added!")

# ========= select all ============
# resutl = conn.execute(
#     text("""
#     SELECT * FROM users
#     """)
# )
# rows = resutl.fetchall()
# print(rows[0])