import pymysql


connection = pymysql.connect(host = '127.0.0.1',
                             user = 'root',
                             password = 'Dodjinabadcopyzurku123',
                             database = 'library',
                             cursorclass=pymysql.cursors.DictCursor)
