from utils.dbUtil import get_Conn,release_Conn

def insertUser(data,phone,user_msg):
    
    conn = get_Conn()
    cur = conn.cursor()

    query = """
            INSERT INTO reviews(user_ph,product_id ,prod_name ,review)
            VALUES(%s,%s,%s,%s)
        """ 
    user_ph = phone
    product_id = data["product_id"]
    prod_name = data["name"]  
    review = user_msg
    cur.execute(query,(user_ph,product_id,prod_name,review))

    conn.commit()
    cur.close()
    release_Conn(conn)


def get_reviews_by_product_id(prod_id):
    conn = None
    try:
        conn = get_Conn()
        cur = conn.cursor()

        query = """
            SELECT id, user_pn, product_id, prod_name, review, posted_at
            FROM reviews
            WHERE product_id = %s
            ORDER BY posted_at DESC;
        """

        cur.execute(query, (prod_id,))
        rows = cur.fetchall()

        cur.close()
        return rows

    except Exception as e:
        print("Error fetching reviews:", e)
        raise

    finally:
        if conn:
            release_Conn(conn)
