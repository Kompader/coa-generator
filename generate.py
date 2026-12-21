"""Generate a watermarked educational CoA only if expected demo tests are approved."""
import argparse
import sqlite3
from pathlib import Path
from xml.sax.saxutils import escape
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Table,TableStyle
ROOT=Path(__file__).resolve().parent

def prepare():
    conn=sqlite3.connect(":memory:");conn.row_factory=sqlite3.Row
    conn.executescript((ROOT/"schema.sql").read_text())
    return conn

def batch_data(conn,code):
    batch=conn.execute("SELECT b.code,p.name FROM batches b JOIN products p ON p.id=b.product_id WHERE b.code=?",(code,)).fetchone()
    if not batch:raise ValueError("Unknown batch")
    # Start from expected tests; LEFT JOIN reveals missing records.
    records=[dict(r) for r in conn.execute("""
    SELECT t.name,t.low,t.high,t.unit,m.value,m.status
    FROM batches b JOIN tests t ON t.product_id=b.product_id
    LEFT JOIN measurements m ON m.batch_id=b.id AND m.test_id=t.id
    WHERE b.code=? ORDER BY t.id
    """,(code,))]
    if not records:raise ValueError("No expected tests")
    blocked=[r["name"] for r in records if r["value"] is None or r["status"]!="Approved" or not r["low"]<=r["value"]<=r["high"]]
    if blocked:raise ValueError("Report blocked: incomplete, unapproved or outside limits: "+", ".join(blocked))
    return dict(batch),records

def generate(conn,code,output):
    batch,records=batch_data(conn,code)
    styles=getSampleStyleSheet()
    styles["Title"].textColor=colors.HexColor("#17483e")
    story=[Paragraph("Certificate of Analysis",styles["Title"]),
           Paragraph("<b>EDUCATIONAL DEMONSTRATION — NOT A GMP CERTIFICATE</b>",styles["Heading3"]),
           Spacer(1,18),Paragraph("Product: "+escape(batch["name"]),styles["Normal"]),
           Paragraph("Batch: "+escape(batch["code"]),styles["Normal"]),Spacer(1,22)]
    values=[["Test","Illustrative specification","Measured","Record status"]]
    for r in records:
        values.append([r["name"],f'{r["low"]:g} – {r["high"]:g} {r["unit"]}',f'{r["value"]:g} {r["unit"]}',r["status"]])
    table=Table(values,colWidths=[105,160,90,100],repeatRows=1)
    table.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),colors.HexColor("#17483e")),("TEXTCOLOR",(0,0),(-1,0),colors.white),("FONTNAME",(0,0),(-1,0),"Helvetica-Bold"),("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.HexColor("#eef6f3"),colors.white]),("BOTTOMPADDING",(0,0),(-1,-1),12),("TOPPADDING",(0,0),(-1,-1),12),("LINEBELOW",(0,-1),(-1,-1),0.6,colors.HexColor("#b9ccc8"))]))
    story += [table,Spacer(1,25),Paragraph("All expected demo test records are approved and within the stored illustrative limits. This document does not certify an actual product or authorize batch release.",styles["Normal"])]
    SimpleDocTemplate(str(output),pagesize=A4,title="Educational QC report").build(story)
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("batch",nargs="?",default="B-DEMO-001");p.add_argument("--output",default="demo_coa.pdf");a=p.parse_args()
    conn=prepare()
    try:generate(conn,a.batch,a.output)
    except ValueError as e:p.exit(2,f"{e}\n")
    finally:conn.close()
    print(f"Created {a.output}")
if __name__=="__main__":main()
