import psycopg

HADM_ID = 24181354

def get_diagnoses(conn, hadm_id):
    query= """
        SELECT dd.long_title FROM mimiciv_hosp.diagnoses_icd AS d
JOIN mimiciv_hosp.d_icd_diagnoses AS dd ON d.icd_code = dd.icd_code AND d.icd_version = dd.icd_version WHERE hadm_id = %s ORDER BY seq_num

    """
    cur = conn.execute(query, (hadm_id,))
    res = [row[0] for row in cur]
    return res


def get_medications(conn, hadm_id):
    query= """
    SELECT DISTINCT drug FROM mimiciv_hosp.prescriptions WHERE hadm_id = %s ORDER by drug

    """
    cur = conn.execute(query, (hadm_id,))
    res = [row[0] for row in cur]
    return res

with psycopg.connect("dbname=mimic") as conn:
    diagnoses = get_diagnoses(conn, HADM_ID)
    medications = get_medications(conn, HADM_ID)
    
    #print(len(diagnoses), "diagnoses")
    #print(len(medications), "medications")
    
    print(diagnoses)
    print(medications)