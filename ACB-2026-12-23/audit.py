import json,sys
from pathlib import Path
w=Path(__file__).parent
d=json.load(open(w/"raw/fa_q.json"))["data"];C=d["charts"];out=[]
q,a,r,ls,cs,ps,cap=(C[k] for k in ("loanStructureByQuality","asset","rateBadDebt","loanStructure","costStructure","profitStructure","capital"))
for i,p in enumerate(d["periods"]):
    G=[q[k][i] for k in ("standardLoans","watchLoans","substandardLoans","doubtfulLoans","lossLoans")]
    P=q["loanLossProvision"][i];bad=sum(G[2:]);gross=ls["totalLoans"][i];cl=sum(G)
    o=dict(period=f"{p['year']}Q{p['quarter']}",classified=cl,totalLoans=gross,unclassified=gross-cl,net_plus_prov=a["customerLoans"][i]+P,bad=bad,G2=G[1],
      npl=100*bad/gross,npl_src=r["nplPct"][i],g2=100*G[1]/gross,g2to5=100*(G[1]+bad)/gross,npl2_src=r["npl2Pct"][i],llr=100*P/bad,llr_src=r["llrPct"][i],
      std_gross=100*G[0]/gross,std_class=100*G[0]/cl,std_src=q["standardRatioPct"][i],std_net=100*G[0]/a["customerLoans"][i],
      fee_toi=100*ps["serviceIncome"][i]/C["businessResultQuarter"]["totalOperatingIncome"][i],other=ps["otherIncome"][i],
      credit_cost_annual=400*cs["creditProvisionExpense"][i]/gross,net_interbank=cap["interbankFunding"][i]-a["depositsLoansToOtherCIs"][i],
      oth_assets_pct=100*a["otherAssets"][i]/a["totalAssets"][i],vp_share=100*cap["valuablePapers"][i]/cap["totalCapital"][i])
    if i: o["prov_residual"]=P-q["loanLossProvision"][i-1]-cs["creditProvisionExpense"][i]
    out.append(o)
json.dump(out,open(w/"audit.json","w"),indent=1)
