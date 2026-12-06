from faker import Faker
import random
import datetime

faker = Faker()
book_genres = [
    "fantasy",
    "science fiction",
    "mystery",
    "thriller",
    "romance",
    "historical fiction",
    "horror",
    "literary fiction",
    "non-fiction",
    "biography",
    "memoir",
    "self-help",
    "young adult",
    "dystopian",
    "adventure",
    "crime",
    "philosophy",
    "psychology",
    "classic",
    "graphic novel",
]

adjectives = [
    "ancient",
    "silent",
    "crimson",
    "hidden",
    "electric",
    "hollow",
    "bitter",
    "golden",
    "fragile",
    "restless",
    "shadowy",
    "velvet",
    "wandering",
    "distant",
    "sharp",
    "quiet",
    "stormy",
    "forgotten",
    "bright",
    "endless",
]

nouns = [
    "lantern",
    "horizon",
    "mirror",
    "archive",
    "harbor",
    "cipher",
    "ember",
    "chronicle",
    "compass",
    "echo",
    "citadel",
    "river",
    "key",
    "monolith",
    "storm",
    "garden",
    "signal",
    "crown",
    "threshold",
    "voyage",
]




def generate_book_title():
    return f"{random.choice(adjectives)} {random.choice(nouns)}"
def generate_author_name():
    return faker.name()
def generate_book_genre():
    return random.choice(book_genres)
def generate_dob():
    return faker.date_between(start_date=datetime.date(1920,1,1),end_date=datetime.date(2009,1,1))


def insert_book(con,book_title,genre,author_name):
    cursor = con.cursor()
    cursor.execute("Insert into books(name,category,author) values(%s,%s,%s)",(book_title,genre,author_name))
    con.commit()
    cursor.close()

def get_all_books(con):
    with con.cursor() as cursor:
        cursor.execute("select * from books")
        rows = cursor.fetchall()
    return rows

def get_book(con,book_id):
    with con.cursor() as cursor:
        cursor.execute("select * from books where id = %s",book_id)
        book = cursor.fetchone()
    return book

def delete_a_book(con,book_id):
    with con.cursor() as cursor:
        cursor.execute("delete from books where id = %s",book_id)
        con.commit()
