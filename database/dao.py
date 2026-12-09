from database.DB_connect import DBConnect
from model.stazione import Stazione
from model.tratta import Tratta


class DAO:

    def get_all_stazioni(self):
        cnx=DBConnect.get_connection()
        result=[]

        if cnx==None:
            print("Errore")
            return None

        cursor=cnx.cursor(dictionary=True)
        query=""" SELECT * FROM stazione """

        try:
            cursor.execute(query)
            for row in cursor:
                s=Stazione(row["id"], row["nome"], row["localita"], row["altitudine"], row["binari"], row["attiva"])
                result.append(s)
        except Exception as e:
            print(e)
            result=None
        finally:
            cursor.close()
            cnx.close()

        return result

    def get_tratte_by_anno(self, year):
        cnx=DBConnect.get_connection()
        result=[]

        if cnx==None:
            print("Errore")
            return None

        cursor=cnx.cursor(dictionary=True)
        query=""" SELECT * FROM tratta WHERE anno <= %s """

        try:
            cursor.execute(query, (year,))
            for row in cursor:
                t=Tratta(row["id"], row["id_stazione1"], row["id_stazione2"], row["distanza"], row["tipo"],
                           row["durata"], row["anno"])
                result.append(t)
        except Exception as e:
            print(e)
            result=None
        finally:
            cursor.close()
            cnx.close()

        return result


