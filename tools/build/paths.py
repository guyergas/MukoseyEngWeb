# נתיבים וכתובת האתר – מקום אחד לכל הסקריפטים
import os
B=os.path.dirname(os.path.abspath(__file__))
ROOT=os.path.dirname(os.path.dirname(B))+'/'   # שורש הריפו
OUT=os.path.join(B,'.out')+'/'                # קבצי ביניים (לא בגיט)
os.makedirs(OUT,exist_ok=True)
# כתובת האתר: לשנות כאן כשמחברים את הדומיין muk-eng.co.il
SITE_URL="https://guyergas.github.io/MukoseyEngWeb/"
# אינדוקס במנועי חיפוש: False עד העלייה לאוויר בדומיין (מוסיף noindex), True בהשקה
INDEXING=False
