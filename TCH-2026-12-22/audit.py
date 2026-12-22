# Phép tính bổ sung cho report.md; số BCTC chép từ evidence/*.pdf (tỷ đồng)
import json, sys
sys.path.insert(0, '/home/hiennx/Documents/coding-agent/pi-starter-kit/.pi/skills/stock/stock-analysis/scripts')
from sstock_lib import Work, price_frame
w = Work('/home/hiennx/Documents/coding-agent/pi-starter-kit/stock-reports/TCH-2026-12-22'); p = price_frame(w.load("price"))
o = {}
o["bien_BDS_6T26_6T25"] = (1012.830/1953.195, 1-108.208/220.775)
o["bien_xe_6T26_6T25"] = (44.368/358.710, 1-368.426/427.830)
o["bien_thue_6T26_6T25"] = (39.381/97.225, 1-63.226/87.677)
o["ty_trong_BDS_DT"] = (1953.195/2409.130, 220.775/736.282)
o["ty_trong_BDS_LNgop"] = 1012.830/1096.579
o["con_thieu_DT"], o["con_thieu_LNST"] = 5000-2409.130, 2000-914.209
o["do_phu"] = 5599.797/(5000-2409.130)
o["dat_KH_DT_LN"] = (2409.13/5000, 914.209/2000)
o["ty_le_me"] = 662.650/914.209
o["LNST_me_KH"] = 2000*662.650/914.209
o["PE_KH"] = 11237.1/o["LNST_me_KH"]; o["PE_SSV"] = 11237.1/1044; o["PE_TTM"] = 11237.1/(211.061-78.087+662.650)
o["LNST_me_TTM"] = 211.061-78.087+662.650
o["SSV_H2_me"] = 1044-662.65
o["tien_3103"], o["tien_3009"] = 1694.174+4228.139+284.300, 762.706+2203.187+330.426
o["CFO_6T_truoc_tien_dat"] = -3086.922+2992.897
o["BVPS"] = (15279.565-3120.944)/1003.312808; o["PB"] = 11.2/o["BVPS"]
o["ROE_ky"] = o["LNST_me_TTM"]/(15279.565-3120.944)
o["TTM_LNST_hn"] = 259.196-112.572+914.209
o["Q3_hopnhat_uoc"] = 914.209-164
o["ton_kho_BDS_tang"] = 14778.906-11115.846
o["du_an_moi"] = 1677.509-4.403+1328.753
o["NCII_ung_truoc"] = 3099.184-3905.890
o["RNAV_SSV_cp"] = 16857/1003.312808
o["phat_sinh_thue"] = 2.735+13.676+3.798
print(json.dumps(o, indent=1, default=str))
print(p.columns.tolist()); q = p.tail(45)
print(q[[c for c in ["date","close","adjClose","high","low"] if c in q]].to_string())
r = p[p.index >= "2025-12-21"].adjClose
print("day 52T", r.idxmin(), r.min(), "| day tu 25/9:", p[p.index >= "2026-09-25"].adjClose.idxmin(), p[p.index >= "2026-09-25"].adjClose.min(), "| dinh tu thang 9:", p[p.index >= "2026-09-01"].adjClose.idxmax())
