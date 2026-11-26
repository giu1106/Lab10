from database.DB_connect import DBConnect
from model.filiale import Filiale

class DAO:
    """
    Implementare tutte le funzioni necessarie a interrogare il database.
    """

    @staticmethod
    def get_all_filiali() -> dict[int, Filiale] | None:
        cnx = DBConnect.get_connection()
        result = {}
        if cnx is None:
            print("❌ Errore di connessione al database.")
            return None

        cursor = cnx.cursor(dictionary=True)
        query = "SELECT * FROM filiale"
        try:
            cursor.execute(query)
            for row in cursor:
                filiale = Filiale(
                    id=row["id"],
                    codice=row["codice"],
                    nome=row["nome"],
                    citta=row["citta"],
                    provincia=row["provincia"],
                    latitudine=row["latitudine"],
                    longitudine=row["longitudine"],
                )
                result[filiale.id] = filiale
        except Exception as e:
            print(f"Errore durante la query get_all_filiali: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()

        return result

    @staticmethod
    def get_collegamenti_medi() -> list[dict] | None:

        cnx = DBConnect.get_connection()
        result = []
        if cnx is None:
            print("❌ Errore di connessione al database.")
            return None

        cursor = cnx.cursor(dictionary=True)
        query = """
            SELECT
                LEAST(id_filiale_origine, id_filiale_destinazione) AS f1,
                GREATEST(id_filiale_origine, id_filiale_destinazione) AS f2,
                AVG(importo) AS importo_medio
            FROM bonifico
            WHERE id_filiale_origine <> id_filiale_destinazione
            GROUP BY
                LEAST(id_filiale_origine, id_filiale_destinazione),
                GREATEST(id_filiale_origine, id_filiale_destinazione)
        """
        try:
            cursor.execute(query)
            for row in cursor:
                result.append({
                    "f1": row["f1"],
                    "f2": row["f2"],
                    "importo_medio": float(row["importo_medio"])
                })
        except Exception as e:
            print(f"Errore durante la query get_collegamenti_medi: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()

        return result