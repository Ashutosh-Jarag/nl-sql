import mysql.connector

# query = '''
# SELECT
#   a.AirportName,
#   c.CountryName
# FROM airport AS a
# JOIN country AS c
#   ON a.CountryCode = c.CountryCode;
# '''

def query_execution(query):
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="airline"
    )   

    cursor = conn.cursor(dictionary=True)
    '''This function is used to query database for fetching the data'''
    cursor.execute(query)
    result = cursor.fetchall()
    cursor.close()
    conn.close()
    return result

