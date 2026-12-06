

def insert_user(con,date_of_birth,author_name):
    cursor = con.cursor()
    cursor.execute("Insert into users (name, dob) values(%s, %s)",(author_name,date_of_birth))
    con.commit()
    cursor.close()
    return cursor.lastrowid