from utils.dbUtil import get_Conn , release_Conn
## executed this one time!!
def create_table():

    conn = get_Conn()
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS reviews(
                id SERIAL PRIMARY KEY, 
                user_ph TEXT NOT NULL,
                product_id TEXT NOT NULL ,
                Prod_name TEXT,
                review TEXT NOT NULL ,
                posted_at TIMESTAMP DEFAULT NOW()
                );
    """)

    conn.commit()
    cur.close()
    release_Conn(conn)

create_table()
print("table created")
