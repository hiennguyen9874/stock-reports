"""Đối chiếu KDH: chuẩn hóa lợi nhuận, đòn bẩy, định giá. Đơn vị tỷ đồng; nguồn: BCTC HN Q3/2026, BCTC kiểm toán 2025."""
import json
from pathlib import Path
fy25=dict(ebt=2038.965,parent=1045.471,rev=4651.105,int_paid=818.164)
y25=dict(ebt=1055.491,parent=556.745,rev=2857.456,int_paid=614.036)
y26=dict(ebt=1346.797,parent=1208.654,rev=483.434,int_paid=862.150)
ttm={k:fy25[k]-y25[k]+y26[k] for k in fy25}
gain,bargain,comp,assoc=896.334,285.177,129.357,132.704
one_pre=gain+bargain+comp
# thuế: thuyết minh 31 "điều chỉnh hợp nhất" -263.03 ~ 20% x (gain+bargain+assoc) => gain/bargain không chịu thuế trong KQKD
tax_check=0.2*(gain+bargain+assoc)
one_post=gain+bargain+comp*0.8
one_post_alltax=gain*0.8+bargain+comp*0.8
o={}
o["ttm"]=ttm; o["one_pre"]=one_pre; o["tax_check_vs_263.034"]=tax_check; o["one_post"]=one_post
o["parent_9m_core"]=y26["parent"]-one_post
o["parent_ttm_core"]=ttm["parent"]-one_post
o["parent_ttm_core_if_gain_taxed"]=ttm["parent"]-one_post_alltax
o["ebt_9m_core"]=y26["ebt"]-one_pre; o["ebt_9m_core_ex_assoc"]=o["ebt_9m_core"]-assoc
mcap=15504; sh=1245.297704; eq=18783.612; eq_all=20144.961
o["pe_ttm"]=mcap/ttm["parent"]; o["pe_core"]=mcap/o["parent_ttm_core"]; o["pe_core_alt"]=mcap/o["parent_ttm_core_if_gain_taxed"]
o["pe_plan"]=mcap/1500; o["pe_shinhan27"]=mcap/2611; o["pe_shinhan27_exTTB"]=mcap/611; o["pe_acbs27"]=mcap/1429
o["bvps"]=eq/sh; o["pb"]=mcap/eq; o["pb_postESOP"]=mcap/(eq+130.368)
o["roe_core"]=o["parent_ttm_core"]/((eq+18034.132)/2)*100
o["core_yoy"]=(o["parent_ttm_core"]/955-1)*100
debt=17776.462; cash=6199.062; td=284.674
o["netdebt"]=debt-cash-td; o["nd_eq_parent"]=o["netdebt"]/eq*100; o["nd_eq_all"]=o["netdebt"]/eq_all*100
o["avg_debt5"]=(9884+10149.4+15348+16659+debt)/5; o["interest_paid_ttm"]=ttm["int_paid"]; o["impl_rate"]=ttm["int_paid"]/o["avg_debt5"]*100
o["ebt_core_ttm"]=ttm["ebt"]-one_pre
o["cover"]=(o["ebt_core_ttm"]+37.3)/ttm["int_paid"]
o["need_rev"]=4200-y26["rev"]; o["need_np"]=1500-y26["parent"]; o["advance_cover"]=1863.942/o["need_rev"]
col=9377.863+5566.830+5037.865+3527.781+2158.281+1959.703; o["collat_inv"]=col; o["collat_pct"]=col/29911.972*100
o["inv_ex_AnLap_chg"]=29912.683-5566.830-23260.016
o["fcf"]=1740.616-477.271
o["bt_added_nd_eq"]=(o["netdebt"]+13500)/eq*100
o["median_pb_implied_at_roe"]=None
print(json.dumps(o,indent=1,ensure_ascii=False)); Path(__file__).with_suffix(".json").write_text(json.dumps(o,indent=1,ensure_ascii=False))
