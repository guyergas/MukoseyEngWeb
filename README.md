# אתר מוקוסאי הנדסה

אתר סטטי, בעברית ובאנגלית. קובצי ה-HTML נוצרים בסקריפט בנייה (ראו למטה).

- אפיון: [docs/site-spec.md](docs/site-spec.md).
- עיצוב: לפי ה-Brand book, [docs/brand-book.md](docs/brand-book.md).
- פריסה: כל push ל-`main` מפרסם את האתר אוטומטית ב-GitHub Pages (`.github/workflows/deploy.yml`).
- האתר חסום לאינדוקס (`noindex`) עד העלייה לאוויר בדומיין. ההסרה: `INDEXING=True` ב-`tools/build/paths.py`.

## מבנה

| קובץ | תוכן |
|---|---|
| `index.html` | דף הבית |
| `about.html` | מי אנחנו |
| `projects.html` | פרויקטים |
| `accessibility.html`, `privacy.html` | הצהרת נגישות ומדיניות פרטיות |
| `*-en.html` | אותם דפים באנגלית |
| `assets/js/` | אנימציות (`motion.js`) וטופס צור קשר (`form.js`) |
| `assets/img/` | לוגו, סמל, תמונות |
| `sitemap.xml`, `robots.txt` | למנועי חיפוש (נוצרים בבנייה) |

## עדכון דפים

הדפים נוצרים מהסקריפטים ב-`tools/build/`. עורכים שם ומריצים משורש הריפו:

```
sh tools/build/build.sh
```

- תוכן הדף הראשי: `themes.py` (תחומים, פרויקטים, לקוחות) ו-`dc.py` (מבנה).
- פסקאות הפרויקטים: `paras.py`. דפים פנימיים: `pages.py`. תרגום לאנגלית: `en.py`.
- כתובת האתר ומתג האינדוקס (`INDEXING`): `paths.py`. בחיבור הדומיין משנים שם בלבד.
- לא עורכים את קובצי ה-HTML ידנית: הבנייה הבאה דורסת אותם.
