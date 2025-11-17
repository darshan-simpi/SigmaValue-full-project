import os
import re
from rest_framework.decorators import api_view, parser_classes
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.response import Response
from rest_framework import status
import pandas as pd
from django.conf import settings

# Optional OpenAI usage
try:
    import openai
    OPENAI_AVAILABLE = True
except Exception:
    OPENAI_AVAILABLE = False

@api_view(['POST'])
@parser_classes([MultiPartParser, FormParser])
def analyze_view(request):
    """
    POST form-data:
      - query: text (e.g., "Analyze Wakad" or "Compare Wakad and Hinjewadi")
      - file: optional Excel file (.xlsx / .xls)

    Returns JSON: { summary, chart, table }
    """
    query = request.data.get('query', '') or ''
    excel_file = request.FILES.get('file', None)

    # Load dataframe
    try:
        if excel_file:
            df = pd.read_excel(excel_file)
        else:
            sample_path = os.path.join(settings.BASE_DIR, 'sample_data', 'real_estate_sample.xlsx')
            df = pd.read_excel(sample_path)
    except Exception as e:
        return Response({'error': f'Failed to read Excel: {str(e)}'}, status=status.HTTP_400_BAD_REQUEST)

    # Normalize column names
    df.columns = [c.strip().lower() for c in df.columns]

    # Expected columns: area, year, price, demand, size (best-effort)
    if 'area' not in df.columns or 'price' not in df.columns or 'year' not in df.columns:
        return Response({'error': 'Excel must contain at least columns: area, year, price'}, status=status.HTTP_400_BAD_REQUEST)

    # identify candidate areas from dataset
    areas = df['area'].astype(str).unique().tolist()

    # attempt to parse areas from query (case-insensitive match)
    matched = []
    qlow = query.lower()
    for a in areas:
        if a and a.lower() in qlow:
            matched.append(a)

    # support "compare a and b" naive parsing
    if not matched and 'compare' in qlow:
        # find words after compare, split by 'and' or comma
        after = qlow.split('compare', 1)[1]
        parts = re.split(r'\band\b|,', after)
        parts = [p.strip() for p in parts if p.strip()]
        for p in parts:
            for a in areas:
                if p == a.lower() or p in a.lower():
                    matched.append(a)

    # fallback: if nothing matched, take the top 1 area
    if not matched:
        matched = [areas[0]] if areas else []

    # Filter rows
    filt = df[df['area'].str.lower().isin([m.lower() for m in matched])]

    # Basic chart: average price per year per matched area
    chart = { 'labels': [], 'datasets': [] }
    if not filt.empty:
        labels = sorted(filt['year'].astype(int).unique().tolist())
        chart['labels'] = [str(y) for y in labels]
        for m in matched:
            sub = filt[filt['area'].str.lower() == m.lower()]
            agg = sub.groupby('year')['price'].mean().reindex(labels).fillna(0).tolist()
            chart['datasets'].append({'label': m, 'data': [round(float(x),2) for x in agg]})

    # Summary: if OpenAI available and key configured, produce nicer summary; otherwise produce computed summary
    summary = ''
    if OPENAI_AVAILABLE and settings.OPENAI_API_KEY:
        try:
            openai.api_key = settings.OPENAI_API_KEY
            prompt = f"Provide a short data-driven real estate summary for areas: {', '.join(matched)}.\nUse these stats:\n"
            stats_lines = []
            for m in matched:
                sub = filt[filt['area'].str.lower() == m.lower()]
                if not sub.empty:
                    avg_price = round(sub['price'].mean(),2)
                    latest_year = int(sub['year'].max())
                    latest_price = round(sub[sub['year']==latest_year]['price'].mean(),2)
                    stats_lines.append(f"{m}: avg price {avg_price}, latest ({latest_year}) {latest_price}")
            prompt += "\n".join(stats_lines)
            resp = openai.ChatCompletion.create(model='gpt-4o-mini', messages=[{'role':'user','content':prompt}], max_tokens=300)
            summary = resp['choices'][0]['message']['content'].strip()
        except Exception:
            summary = f"Summary for {', '.join(matched)} — avg price: {round(filt['price'].mean(),2) if not filt.empty else 0}. Rows: {len(filt)}"
    else:
        summary = f"Summary for {', '.join(matched)} — avg price: {round(filt['price'].mean(),2) if not filt.empty else 0}. Rows: {len(filt)}"

    # Table: return first 200 rows as JSON
    table = filt.head(200).fillna('').to_dict(orient='records')

    return Response({
        'summary': summary,
        'chart': chart,
        'table': table,
    })
