import json
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Image,Table,TableStyle,PageBreak
from reportlab.lib import colors
r=json.load(open("results.json")); L=r["log"]; S=getSampleStyleSheet()
disc=r["disc_aov"]
ins=[
f"{r['top_cat']} drives {r['top_cat_share']}% of revenue. Protect stock and ad spend there first.",
f"Seasonality is strong: Nov+Dec bring {r['nd_share']}% of annual revenue; {r['best_month']} is the peak (${r['best_month_rev']:,}) and {r['worst_month']} the low (${r['worst_month_rev']:,}).",
f"{r['top_country']} is the biggest market at {r['top_country_share']}% of revenue.",
f"'Champions' are {r['champ_cust_share']}% of customers but {r['champ_rev_share']}% of revenue. Keep them with early access and loyalty perks.",
f"Average net order value falls as discounts rise (${disc['0']} at 0% vs ${disc['20']} at 20%). Note this is net of discount; with this data we cannot tell if discounts add enough extra volume to pay off.",
]
rec=["Run a win-back email flow for the 'At risk (were good)' segment before the next peak season.",
"Plan inventory and campaign budget for Nov-Dec; test earlier Black Friday teasers in October.",
"Limit the 20% discount to clearance items and A/B test whether it lifts order count enough to justify the margin loss."]
d=SimpleDocTemplate("E-commerce_Sales_Analysis_Report.pdf",pagesize=A4,topMargin=40,bottomMargin=40)
e=[Paragraph("E-commerce Sales Analysis 2025",S["Title"]),
Paragraph("<b>Practice project on SYNTHETIC data.</b> The dataset is simulated, not from a real company. Tools: Python, Pandas, Matplotlib, Seaborn.",S["Normal"]),Spacer(1,10),
Paragraph("1. Data and cleaning",S["Heading2"]),
Paragraph(f"Raw file: {L['raw_rows']:,} orders. Removed duplicates ({L['raw_rows']-L['after_dedupe']:,}), dropped invalid quantities ({L['neg_qty_dropped']:,}), filled {L['missing_price']:,} missing prices with the category median, standardised category and country text, labelled missing country as Unknown. Clean file: {L['clean_rows']:,} orders, total net revenue ${L['total_revenue']:,}.",S["Normal"]),
Paragraph("2. Key insights",S["Heading2"])]
e+=[Paragraph("&bull; "+i,S["Normal"]) for i in ins]
e+=[Paragraph("3. Recommendations",S["Heading2"])]+[Paragraph(f"{n}. "+i,S["Normal"]) for n,i in enumerate(rec,1)]
e+=[PageBreak(),Paragraph("4. Charts",S["Heading2"])]
for c in ["1_category_revenue","2_monthly_revenue","3_country_revenue","4_segments","5_discount_aov"]:
    e+=[Image(f"charts/{c}.png",width=330,height=330*(0.5 if c!="4_segments" else 1)),Spacer(1,6)]
d.build(e)
open("insights.md","w").write("# Insights and recommendations (synthetic data, practice project)\n\n"+"\n".join("- "+i for i in ins)+"\n\n## Recommendations\n"+"\n".join(f"{n}. {i}" for n,i in enumerate(rec,1))+"\n")
