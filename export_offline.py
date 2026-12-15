"""Create a self-contained, offline review companion for the Streamlit project."""
from pathlib import Path
import base64, json
from data_loader import load_data
from analysis import product_metrics, summarize

root=Path(__file__).parent
o,p,c=load_data(); data=product_metrics(o,p)
def img(name, alt):
    encoded=base64.b64encode((root/"exports"/name).read_bytes()).decode("ascii")
    return '<img src="data:image/png;base64,'+encoded+'" alt="'+alt+'" loading="lazy">'
def metric(name,val,sub):
    return '<article class="kpi"><span>'+name+'</span><strong>'+val+'</strong><small>'+sub+'</small></article>'
html="""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>UGC Analytics | Offline review</title>
<style>
:root{color-scheme:dark;--bg:#0b1020;--panel:#151d32;--text:#edf2ff;--muted:#a8b6d4;--purple:#a89aff;--border:#283553}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--text);font-family:system-ui,Arial,sans-serif;line-height:1.55}
header{background:var(--panel);border-bottom:1px solid var(--border);padding:20px clamp(20px,5vw,64px);display:flex;align-items:center;justify-content:space-between;gap:20px;flex-wrap:wrap}
.brand{font-weight:800;font-size:1.25rem}.tag{color:var(--muted);font-size:.82rem}nav{display:flex;gap:8px;flex-wrap:wrap}button,select,input{font:inherit}button,select,input{border:1px solid var(--border);background:var(--panel);color:var(--text);border-radius:8px;padding:10px 13px}button{cursor:pointer}button:hover,button[aria-current="page"]{background:#463b84;border-color:#a89aff}
main{max-width:1280px;margin:auto;padding:24px clamp(16px,4vw,48px) 48px}h1{font-size:clamp(28px,4vw,42px);line-height:1.1;margin:18px 0}h2{font-size:1.25rem}.notice{background:#23243c;padding:14px 19px;border-left:3px solid var(--purple);color:#d2dcf2;border-radius:4px;margin:16px 0 24px;font-size:.94rem}
.grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}.kpi{border:1px solid var(--border);background:var(--panel);border-radius:12px;padding:18px;display:grid;gap:5px}.kpi span{color:var(--muted);font-size:.85rem}.kpi strong{font-size:clamp(24px,4vw,36px)}.kpi small{color:#a89aff}.charts{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;margin-top:24px}.charts img,.full{width:100%;display:block;border:1px solid var(--border);border-radius:12px}.tools{display:flex;gap:12px;flex-wrap:wrap;align-items:center;margin:20px 0}.tablewrap{overflow:auto;border:1px solid var(--border);border-radius:10px}table{border-collapse:collapse;width:100%;min-width:740px;font-size:.92rem}td,th{padding:12px;text-align:right;border-bottom:1px solid var(--border)}th:first-child,td:first-child{text-align:left}th{background:var(--panel)}footer{color:var(--muted);border-top:1px solid var(--border);padding-top:20px;margin-top:32px;font-size:.85rem}.page[hidden]{display:none}.summary{background:var(--panel);padding:24px;border-radius:12px;margin-top:20px}pre{white-space:pre-wrap;background:var(--panel);padding:22px;border-radius:10px;overflow:auto}.positive{color:#43d9b0}.negative{color:#ff788e}
@media(max-width:800px){.grid,.charts{grid-template-columns:1fr}.kpi strong{font-size:2rem}}
</style></head><body><header><div><div class="brand">UGC Business Analytics</div><div class="tag">TCAS70 · Data Science &amp; Innovation</div></div><nav aria-label="Dashboard pages">
<button data-page="overview" aria-current="page">Overview</button><button data-page="products">Products</button><button data-page="market">Global market</button><button data-page="insights">Insights</button><button data-page="science">Data science</button></nav></header><main>
<div class="notice"><strong>Offline review companion</strong> · Interactive comparison table &amp; print charts. For the full Streamlit dashboard and interactive world choropleth, install dependencies using README.md. Date range unverified; no daily values reconstructed.</div>
<section class="page" id="overview"><h1>Business overview</h1><div class="grid">"""
html+=metric("Revenue","121,479 Robux","−17.3% reported change")+metric("Units sold","6,874","−16.4% reported change")+metric("Listed products","48","10 individually visible")+metric("Best-selling product","Miku","3,176 units")+metric("Community visits","2,249","−26.7% reported change")+metric("Unique visitors","975","−26.0% reported change")
html+='</div><div class="charts">'+img("revenue_distribution.png","Revenue distribution")+img("product_sales.png","Top visible sales")+'</div><p>Average revenue per sale: <strong>17.67 Robux</strong>. Other 38 products are only represented as an aggregate residual: 21,607 Robux and 1,232 units.</p></section>'
html+='<section class="page" id="products" hidden><h1>Product analytics</h1><p>Only the 10 rows visible in the revenue-sorted source table.</p><div class="charts">'+img("product_revenue.png","Revenue ranking")+img("product_growth.png","Sales growth")+'</div><h2>Compare products</h2><div class="tools"><label>Search <input id="search" type="search" placeholder="Product name"></label><label>Sort by <select id="sort"><option value="revenue_robux">Revenue</option><option value="units_sold">Units</option><option value="sales_growth_pct">Growth</option><option value="avg_revenue_per_sale">Average revenue per sale</option></select></label><button id="download">Download filtered CSV</button></div><div class="tablewrap"><table><thead><tr><th>Product</th><th>Units</th><th>Robux</th><th>Growth</th><th>Revenue share</th><th>Robux/unit</th></tr></thead><tbody id="rows"></tbody></table></div></section>'
html+='<section class="page" id="market" hidden><h1>Global market analysis</h1><p>Miku only; exact country panel measure is undefined. Unreported countries are not zero.</p>'+img("global_market.png","Miku country distribution")+'<p>Top 3 reported countries: 56.4%. The 10 displayed countries account for 73.3%; other countries ≈26.7%.</p></section>'
html+='<section class="page" id="insights" hidden><h1>Business insights</h1>'+img("business_insights.png","Verified insights vs hypotheses")+'<p>Collect price, cost, impressions and consistent observation windows before assessing profit or causation.</p></section>'
html+='<section class="page" id="science" hidden><h1>Data science &amp; programming</h1><div class="charts">'+img("data_workflow.png","Data workflow")+img("python_code.png","Python code example")+'</div><div class="summary">Data comes from four screenshot sources. AI assisted code, validation and design. Applicant should complete the supplied exercises and explain the formulas independently.</div></section>'
html+='<footer>Source: Roblox Creator Analytics · manually verified screenshots · not an official Roblox application</footer></main><script>const products='+json.dumps(data,ensure_ascii=False)+';'
html+="""const pages=document.querySelectorAll('.page'),tabs=document.querySelectorAll('nav button');
tabs.forEach(button=>button.addEventListener('click',()=>{pages.forEach(page=>page.hidden=page.id!==button.dataset.page);tabs.forEach(tab=>tab.removeAttribute('aria-current'));button.setAttribute('aria-current','page');}));
const search=document.getElementById('search'),sort=document.getElementById('sort'),body=document.getElementById('rows');
let filtered=[];
function render(){filtered=products.filter(p=>p.product.toLowerCase().includes(search.value.toLowerCase())).sort((a,b)=>b[sort.value]-a[sort.value]);body.replaceChildren();filtered.forEach(p=>{const row=document.createElement('tr');[p.product,p.units_sold.toLocaleString(),p.revenue_robux.toLocaleString(),(p.sales_growth_pct>0?'+':'')+p.sales_growth_pct.toFixed(1)+'%',p.revenue_share_pct.toFixed(2)+'%',p.avg_revenue_per_sale.toFixed(2)].forEach((value,i)=>{const cell=document.createElement('td');cell.textContent=value;if(i===3)cell.className=p.sales_growth_pct>=0?'positive':'negative';row.append(cell);});body.append(row);});}
search.addEventListener('input',render);sort.addEventListener('change',render);
document.getElementById('download').addEventListener('click',()=>{const keys=['product','units_sold','revenue_robux','sales_growth_pct','revenue_share_pct','avg_revenue_per_sale'];const csv=[keys.join(','),...filtered.map(p=>keys.map(key=>'"'+String(p[key]).replaceAll('"','""')+'"').join(','))].join(String.fromCharCode(10));const url=URL.createObjectURL(new Blob([csv],{type:'text/csv;charset=utf-8'}));const a=document.createElement('a');a.href=url;a.download='product_comparison.csv';a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);});
render();
</script></body></html>"""
(root/"offline_preview.html").write_text(html,encoding="utf-8")
print("Offline preview generated.")

