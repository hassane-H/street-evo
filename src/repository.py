from src.db import get_connection


def lister_seances():
    """Retourne toutes les séances de la plus récente à la plus ancienne."""
    with get_connection() as conn:
        with conn.cursor() as cur:
            # À compléter : SELECT id_seance, date_seance, note FROM seance ...
            cur.execute("""
                SELECT id_seance , date_seance , note
                FROM seance
                ORDER BY date_seance DESC
            """)
            return cur.fetchall()



def get_seance_par_date(date_seance: str):
    """Retourne les séries et exercices réalisés pour une date (YYYY-MM-DD)."""
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT s.numero_serie, e.nom, er.repetition, er.duree, er.charge
                FROM seance se
                JOIN serie s ON s.id_seance = se.id_seance
                JOIN exercice_realise er ON er.id_serie = s.id_serie
                JOIN exercice e ON er.nom = e.nom
                WHERE se.date_seance = %s
                ORDER BY s.numero_serie, er.ordre ASC;
            """, (date_seance,))
            return cur.fetchall()



if __name__ == "__main__":
    aff = get_seance_par_date("2026-10-30")
    print(aff)
    