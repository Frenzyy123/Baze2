from faker import Faker
import random
import pymysql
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

connection = pymysql.connect(host = '127.0.0.1',user = 'root',password = 'Dodjinabadcopyzurku123',database = 'library')


def generate_book_title():
    return f"{random.choice(adjectives)} {random.choice(nouns)}"

def generate_author_name():
    return faker.name()
def generate_book_genre():
    return random.choice(book_genres)
def generate_dob():
    return faker.date_between(start_date=datetime.date(1920,1,1),end_date=datetime.date(2009,1,1))

def insert_user(con,date_of_birth,author_name):
    cursor = con.cursor()
    cursor.execute("Insert into users (name, dob) values(%s, %s)",(author_name,date_of_birth))
    con.commit()
    cursor.close()

def insert_book(con,book_title,genre,author_name):
    cursor = con.cursor()
    cursor.execute("Insert into books(name,category,author) values(%s,%s,%s)",(book_title,genre,author_name))
    con.commit()
    cursor.close()


tit = generate_book_title()
author = generate_author_name()
dob = generate_dob()
cat = generate_book_genre()
insert_book(connection,tit,cat,author)
insert_user(connection,dob,author)

